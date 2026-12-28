"""
Per-frame play logic of Game.update() once a run is active: ship updates,
stage transitions, the saucer boss, bullet/collision resolution and the
end-of-frame effects.

Extracted from game.py (Game.update). Functions take the Game object as `game`
and behave exactly as before; Game.update() calls them in the same order and
keeps every early `return` of the original.
"""
import gyro
import random
import wingman
import swarm_bonus

import pygame

from settings import (BASE_HEIGHT, BASE_WIDTH, PLAYER_INVULN_TIME, SCREEN_SHAKE_DECAY, stage_speed_mult)
from achievements import BOLDLY_GO_STAGE
from enemy import BigBird, Enemy
import guardian
from guardian import FireLaser, Guardian
import laser_split
from explosion import Explosion, TeslaCoilFx
from i18n import t
from loot import FallingItem


def tick_ships(game):
    """Update every ship (input, edge kills, Tesla effect) and the electric hum."""
    keys = pygame.key.get_pressed()

    if game.stage_transition is None:
        ai_move = ai_shoot = None
        if game.attract_mode:
            ai_move, ai_shoot = game._attract_ai()
        for ship in game._ships():
            ship.rumble_level = int(getattr(game, "rumble_level", 3))
            ship.autofire = True if game.attract_mode else bool(getattr(game, "autofire", True))
            ship.pad_slot = 0
            duo = swarm_bonus.binding_of(game, ship)    # (BONUS FINAL - Nuée at two: player 1's own device)
            if duo is not None:
                ship.input_scheme, joy = duo
                mode = "gamepad" if duo[0] == "pad" else "keyboard"
            elif getattr(game, "play_mode", "solo") != "coop":
                mode = game.input_mode
                joy = game.joystick
                if mode == "gamepad" and joy is None:
                    mode = "keyboard"                # the only pad is gone: the keys take over
                ship.input_scheme = "solo"
            else:
                scheme = getattr(ship, "input_scheme", "solo")
                joy = getattr(ship, "_joy", None)
                mode = "gamepad" if scheme == "pad" else "keyboard"
            if joy is not None:
                ship.pad_slot = max(0, game.pads.index_of(joy))        # the table of buttons of this pad's place
            if game.attract_mode and ship is game.player:
                edge_killed = ship.update(
                    game.dt, keys, mode, joy,
                    allow_shoot=(game.input_grace <= 0),
                    ai_move=ai_move, ai_shoot=ai_shoot,
                )
            else:
                edge_killed = ship.update(
                    game.dt, keys, mode, joy,
                    allow_shoot=(game.input_grace <= 0),
                )
            cd = float(getattr(ship, "shield_ripple_cd", 0.0) or 0.0)
            if cd > 0:
                ship.shield_ripple_cd = max(0.0, cd - game.dt)
            if edge_killed:
                game._note_scalable("razor")
                kind = "gameover" if ship.dying else "edge"
                game._ship_boom(ship, kind)
                game.shake_amount = 22.0 if ship.dying else 14.0
                game.sounds.play("explosion_big" if ship.dying else "explosion", x=ship.x)
                side = getattr(ship, "last_edge_side", 0) or getattr(ship, "edge_side", -1)
                game.tesla_fx = TeslaCoilFx(side, ship.y)
                game.sounds.play_electric(True, x=ship.x)
                if getattr(ship, "just_lost_life", False):
                    _life_lost(game)
                if getattr(ship, "edge_contact", False) and getattr(ship, "edge_flash", 0) > 0:
                    game.stage_touched_edge = True
                if getattr(ship, "flag_gauge_max", False):
                    ship.flag_gauge_max = False
                    if not getattr(ship, "phenix_auto_refill", False):
                        game._note_scalable("gauge_max")
                if getattr(game, "play_mode", "") == "coop" and getattr(ship, "just_lost_life", False):
                    game._on_coop_life_lost(ship)
    tesla_on = game.tesla_fx is not None and not game.tesla_fx.is_finished()
    flash_on = any(p.edge_flash > 0.08 and not p.dying for p in game._ships())
    game.sounds.play_electric(tesla_on or flash_on, x=game._sfx_electric_x())


LOOT_NOTE_TIME = 2.4


def tick_loot(game):
    """Adventure: an item falls some time into the mission (see story_items.plan_drop). The ship catches it by touching
    it; it goes on sale in the hangar when the mission ends. An item that reaches the bottom is lost."""
    adv = getattr(game, "adventure", None)
    if not adv:
        return
    note = getattr(game, "loot_note", None)
    if note is not None:
        note["t"] -= game.dt
        if note["t"] <= 0:
            game.loot_note = None
    adv["loot_clock"] = float(adv.get("loot_clock", 0.0) or 0.0) + game.dt
    plan = adv.get("loot_plan")
    ship = game.player
    due = bool(plan) and adv["loot_clock"] >= plan["t"]
    if plan and not due and plan.get("last_wave"):
        form = getattr(game, "formation", None)            # a BONUS mission: it falls at the latest when the last wave is in
        due = getattr(form, "waves", None) is not None and getattr(form, "wave", 0) >= form.waves
        if not due and form is not None and form.all_dead() and squad_clear(game):
            due = True                                     # the last bird is down before its time: it falls now
    if plan and getattr(game, "loot", None) is None and due and ship and ship.alive:
        adv["loot_plan"] = None
        x = FallingItem.pick_x(ship.x, ship.speed, ship.y)
        game.loot = FallingItem(plan["id"], x)
        game.loot.holds_clear = bool(plan.get("last_wave"))      # a BONUS item: the mission cannot end while it falls
    item = getattr(game, "loot", None)
    if item is None:
        return
    item.update(game.dt)
    if ship and ship.alive and not ship.dying and item.rect().colliderect(ship.get_hitbox()):
        adv["loot"] = item.item
        game.loot = None
        game.loot_note = {"text": t("story_item_caught").format(name=t("item_%s_name" % item.item)), "t": LOOT_NOTE_TIME}
        game.sounds.play("1up", x=ship.x)
    elif not item.alive:
        game.loot = None


def loot_holds_the_clear(game):
    """True while the item of a BONUS mission (the reactor...) has still to fall or is falling. The mission cannot end
    before: the last bird may be down before the item had time to come down to the ship, and the pilot must always get
    the chance to catch it (it leaves the screen by the bottom after a few seconds, so the wait is short)."""
    adv = getattr(game, "adventure", None)
    if not adv:
        return False
    item = getattr(game, "loot", None)
    if item is not None:
        return bool(getattr(item, "holds_clear", False))     # (an item of the random loot does not hold anything)
    plan = adv.get("loot_plan")
    return bool(plan) and bool(plan.get("last_wave"))


def tick_fly_up(game):
    """Stage transition: ships fly off the top, then the next stage is set up."""
    game.transition_timer += game.dt
    for ship in game._ships():
        if ship.alive or ship.dying:
            ship.y -= 420 * game.dt
            ship.engine_intensity = 1.0
            ship.boost_engines(game.dt, True)               # long jets while flying up
    game._tick_stars(follow=True)
    if all((not s.alive) or s.y < -80 for s in game._ships()):
        if getattr(game, "adventure", None):
            if not game._next_adventure_wave():
                game._end_adventure(True)
                return
        else:
            game.stage += 1
            game._note_scalable("stage2", game.stage, absolute=True)
            if game.stage > 1 and (game.stage - 1) % 5 == 0:
                game._note_scalable("loop")
            if game.stage >= BOLDLY_GO_STAGE:
                game._note_scalable("boldly_go", game.stage, absolute=True)
            game._setup_stage(game.stage)
        for ship in game._ships():
            ship.y = BASE_HEIGHT + 60
            hw = float(getattr(ship, "width", 60) or 60) * 0.5
            ship.x = max(hw + 4.0, min(float(BASE_WIDTH) - hw - 4.0, float(ship.x)))
        game._entry_age = 0.0
        game.stage_transition = "arrive"
        game.transition_timer = 0.0
    # still draw explosions etc lightly
    for exp in game.explosions[:]:
        exp.update(game.dt)
        if exp.is_finished():
            game.explosions.remove(exp)


def tick_arrive(game):
    """Stage transition: ships enter from the bottom."""
    # Ship enters from bottom
    target_y = BASE_HEIGHT - 95
    for ship in game._ships():
        if ship.alive:
            ship.y -= 380 * game.dt
            ship.engine_intensity = 1.0
            ship.boost_engines(game.dt, False)              # the long jets die back as the ship arrives
    game._tick_stars(follow=True)
    game.formation.update(game.dt, game.player.x)
    game._drain_detach_pops()
    if all((not s.alive) or s.y <= target_y for s in game._ships()):
        for ship in game._ships():
            if ship.alive:
                ship.y = target_y
                feet = ship.y + float(getattr(ship, "height", 90) or 90) * 0.48
                game.explosions.append(game._boom(ship.x - 18, feet, kind="dust"))
                game.explosions.append(game._boom(ship.x + 18, feet, kind="dust"))
        game.stage_transition = None
        game.input_grace = 0.4
    for exp in game.explosions[:]:
        exp.update(game.dt)
        if exp.is_finished():
            game.explosions.remove(exp)


def tick_boss_saucer(game):
    """Saucer boss: cries, angry queue and bird spawning."""
    game.boss_saucer.update(game.dt, game.player.x)
    game._boss_cry_quiet = getattr(game, "_boss_cry_quiet", 0.0) + game.dt
    # Idle yell only after a long silence (ready / angry / yell all reset the clock)
    if game._boss_cry_quiet > 8.0 and random.random() < 0.045 * game.dt:
        game._play_boss_cry("boss_yell", volume=0.88, x=game.boss_saucer.boss.x)
    q = getattr(game, "_boss_angry_queue", None)
    if q:
        nxt = []
        for wait in q:
            wait -= game.dt
            if wait <= 0:
                game._play_boss_cry("boss_angry", volume=0.9, x=game.boss_saucer.boss.x)
            else:
                nxt.append(wait)
        game._boss_angry_queue = nxt
    # Preview the next launch only while there is room for a reinforcement.
    game.boss_bird_timer -= game.dt
    alive_birds = len(game.formation.get_alive_enemies()) if game.boss_bird_timer <= .42 else 0
    port = game.boss_saucer.prepare_port(game.dt, game.boss_bird_timer, alive_birds < 6)
    if game.boss_bird_timer <= 0:
        rate = float(getattr(game.boss_saucer, "bird_rate", 1.0) or 1.0)
        game.boss_bird_timer = random.uniform(0.9, 1.8) / max(0.15, rate)
        if alive_birds < 6:
            x = random.uniform(60, BASE_WIDTH - 60)
            st = 1 if random.random() < 0.67 else 2
            bird = Enemy(x, -30, formation_index=alive_birds + random.randint(0, 6), stage=st)
            bird.speed_mult = stage_speed_mult(game.stage) * game.difficulty_speed_mult()
            bird.state = "formation"
            bird.start_dive(x)  # dive in their spawn lane, not a shared player X
            if port:
                bird.launch_from_port(port.x + port.port.offset, port.y + 4)
            game.formation.enemies.append(bird)
            for deco in game.boss_saucer.decorations:
                if deco.alive and deco.scanner:
                    deco.scanner.search = .65


def squad_clear(game):
    """True when the Guardians that came with the wave are all down (or none came)."""
    sq = guardian.squad(game)
    return sq is None or sq.clear()


# the explosions that are not the ship's: the shield ripple and the landing puff never hold the end of a level
_NOT_ENEMY_BLASTS = ("shield", "dust")


def blasts_running(game):
    """True while the explosion of an enemy (or of a part of the saucer) still plays: the ship waits for it to finish
    before flying up to the next level. The Guardians count too: the debris of one shot down (chips, embers, smoke, its
    wings tumbling away) and the birds or gargoyles their lasers burned, still falling to ash."""
    if any(isinstance(e, Explosion) and e.kind not in _NOT_ENEMY_BLASTS and not e.is_finished()
           for e in getattr(game, "explosions", None) or []):
        return True
    return guardian_blasts_running(game)


def guardian_blasts_running(game):
    """The debris of the Guardians shot down, or the ash of what their lasers burned, still on the screen."""
    for owner in (guardian.squad(game), getattr(game, "formation", None)):
        if owner is None or not hasattr(owner, "guardians"):
            continue
        if any(getattr(e, "alive", False) for e in getattr(owner, "effects", None) or []):
            return True
        if any(not g.alive and g.fx_active() for g in owner.guardians):
            return True
    return False


def begin_stage_clear(game):
    """Non-boss stage cleared: start the fly-up transition."""
    game._clear_enemy_fire()
    adv = getattr(game, "adventure", None) or {}
    if adv.get("asteroids") or adv.get("spacewar") or adv.get("lander") or adv.get("scramble"):
        game._end_adventure(True)           # the Asteroids mission just ends: no flight up, no change of level
        return
    game._on_stage_cleared()
    if not adv or adv.get("endless"):
        game._play_level_vo(int(getattr(game, "stage", 1) or 1) + 1)     # (and the levels of an endless mission)
    game._boss_departure = False
    game.transition_timer = 0.0
    game.stage_transition = "fly_up"
    for ship in game._ships():
        ship.destroy_bullet()


def boss_cataclysm(game):
    """Boss killed: cataclysm explosion, kill the birds, start the outro."""
    # Cataclysm: explode many cells + boss area
    import random as _r
    living = [c for c in game.boss_saucer.cells if c.alive]
    for c in living:
        c.alive = False
        if _r.random() < 0.35:
            burst = game._boom(c.x, c.y, kind="enemy")
            burst.hull_fragment = True
            game.explosions.append(burst)
    for d in game.boss_saucer.decorations:
        if d.alive:
            d.alive = False
            game.explosions.append(game._boom(d.x, d.y, kind="enemy"))
    bx = game.boss_saucer.boss.x
    by = game.boss_saucer.boss.y
    for _ in range(8):
        game.explosions.append(game._boom(
            bx + _r.uniform(-120, 120),
            by + _r.uniform(-40, 80),
            kind="gameover" if _ < 3 else "collision"
        ))
    game.shake_amount = 30.0
    game.sounds.play("explosion_big", x=bx)
    for e in game.formation.get_alive_enemies():
        e.kill()
    sq = guardian.squad(game)
    if sq is not None:
        sq.kill_all()                       # (the Guardians that came with the boss fall with it)
    game.boss_saucer = None
    game.bosses_defeated += 1
    game._note_scalable("boss_down")
    if game.difficulty == "veteran":
        game._note_scalable("veteran_clear")
    game._note_scalable("ten_flags")
    game._clear_enemy_fire()
    game.stage_transition = "boss_outro"
    game.transition_timer = 0.0


def tick_boss_outro(game):
    """Boss outro spectacle, then fly up to the next stage."""
    game.transition_timer += game.dt
    game._tick_stars(follow=True)
    for exp in game.explosions[:]:
        exp.update(game.dt)
        if exp.is_finished():
            game.explosions.remove(exp)
    # After spectacle, ship flies to next stage
    if game.transition_timer > 1.8 and not blasts_running(game):     # (and the last explosions of the saucer have ended)
        game._clear_enemy_fire()
        game._on_stage_cleared()
        adv = getattr(game, "adventure", None)
        if not adv or adv.get("endless"):                  # a mission never announces the next level (but an endless one)
            game._play_level_vo(int(getattr(game, "stage", 1) or 1) + 1)
        game._boss_departure = True
        game.transition_timer = 0.0
        game.stage_transition = "fly_up"
        for ship in game._ships():
            ship.destroy_bullet()


def _shot_at_guardian(game, ship, shot_i, bullet_rect, bird):
    """A shot against a Guardian: a wing first (it falls off, nothing else happens), else the body: one of its 3 HP."""
    for side, box in (("left", bird.get_left_wing_hitbox()), ("right", bird.get_right_wing_hitbox())):
        if bullet_rect.colliderect(box) and bird.hit_wing(side):
            ship.destroy_bullet("neutral", index=shot_i)
            game.explosions.append(game._boom(bird.x + (-52 if side == "left" else 52), bird.y - 10, kind="enemy"))
            game.shake_amount = 3.0
            game.sounds.play("enemy_explosion", volume=0.5, x=bird.x)
            return True
    if not bullet_rect.colliderect(bird.get_hitbox()):
        return False
    ship.destroy_bullet("valid", index=shot_i)
    if bird.hit():
        game._hitstop()
        game._add_score(ship, game._enemy_kill_points(bird))
        game._note_bird_kill()
        if bird.diving:
            game._note_scalable("butcher")
        game._note_scalable("clean_shot", int(getattr(ship, "combo_streak", 0) or 0), absolute=True)
        game.explosions.append(game._boom(bird.x, bird.y, kind="enemy", delay_frames=1))
        game.shake_amount = 7.0
        game.sounds.play("enemy_explosion", x=bird.x)
    else:
        game._hitstop(0.05)
        game.explosions.append(game._boom(bird.x, bird.y, kind="enemy"))
        game.shake_amount = 4.0
        game.sounds.play("enemy_explosion", volume=0.6, x=bird.x)
    return True


def player_bullets_vs_enemies(game):
    """Player bullets against the boss, big birds and regular birds (and those of Sacha, the wingman)."""
    for ship in game._ships() + wingman.shooters(game):
      for shot_i, bullet_rect in ship.get_bullet_rects():
        hit_something = False
        # Boss saucer armor / core
        if game.boss_saucer is not None and game.boss_saucer.alive:
            result = game.boss_saucer.hit_bullet(bullet_rect)
            if result is not None:
                kind, target = result
                if kind == "cell":
                    ship.destroy_bullet("neutral", index=shot_i)
                    if getattr(target, "is_purple", False):
                        game.explosions.append(game._boom(target.x, target.y, kind="electric"))
                        game.shake_amount = 4.5
                        game.sounds.play("shield_zap", volume=0.75, x=target.x)
                    else:
                        game.explosions.append(game._boom(target.x, target.y, kind="enemy"))
                        game.shake_amount = 3.5
                        game.sounds.play("enemy_explosion", volume=0.4, x=target.x)
                    game._add_score(ship, 1)
                    game._note_scalable("wrecker")
                elif kind == "deco":
                    ship.destroy_bullet("neutral", index=shot_i)
                    effect = "electric" if getattr(target, "scanner", None) or getattr(target, "generator", None) else "flame"
                    game.explosions.append(game._boom(target.x, target.y, kind=effect))
                    game.shake_amount = 5.0
                    game.sounds.play("enemy_explosion", volume=0.45, x=target.x)
                    game._add_score(ship, game._deco_points())
                    game._note_scalable("cutter")
                    delay = 0.72 + random.uniform(0.18, 0.65)
                    game._boss_angry_queue.append(delay)
                    if getattr(game.boss_saucer, "flag_ports_pair", False):
                        game.boss_saucer.flag_ports_pair = False
                        game._note_scalable("port_pair")
                elif kind == "boss":
                    game._hitstop(0.045)
                    ship.destroy_bullet("valid", index=shot_i)
                    target.kill()
                    game._add_score(ship, game._boss_kill_points())
                    game.explosions.append(game._boom(target.x, target.y, kind="gameover"))
                    game.shake_amount = 20.0
                    game.sounds.play("explosion_big", x=ship.x)
                hit_something = True
        if hit_something:
            break  # indices shifted; next frame continues

        for enemy in guardian.targets(game):              # (the formation's, then the Guardians of the wave)
            if isinstance(enemy, Guardian):
                if _shot_at_guardian(game, ship, shot_i, bullet_rect, enemy):
                    hit_something = True
                    break
                continue
            if isinstance(enemy, BigBird):
                if bullet_rect.colliderect(enemy.get_left_wing_hitbox()):
                    if enemy.hit_wing("left"):
                        ship.destroy_bullet("neutral", index=shot_i)
                        game.explosions.append(game._boom(enemy.x - 35, enemy.y, kind="enemy"))
                        game.shake_amount = 3.0
                        game.sounds.play("enemy_explosion", volume=0.5, x=enemy.x)
                    else:
                        ship.destroy_bullet("neutral", index=shot_i)
                    hit_something = True
                    break
                if bullet_rect.colliderect(enemy.get_right_wing_hitbox()):
                    if enemy.hit_wing("right"):
                        ship.destroy_bullet("neutral", index=shot_i)
                        game.explosions.append(game._boom(enemy.x + 35, enemy.y, kind="enemy"))
                        game.shake_amount = 3.0
                        game.sounds.play("enemy_explosion", volume=0.5, x=enemy.x)
                    else:
                        ship.destroy_bullet("neutral", index=shot_i)
                    hit_something = True
                    break
                if bullet_rect.colliderect(enemy.get_body_hitbox()):
                    enemy.kill()
                    game._hitstop()
                    ship.destroy_bullet("valid", index=shot_i)
                    game._add_score(ship, game._enemy_kill_points(enemy))
                    game._note_bird_kill()
                    if getattr(enemy, "diving", False):
                        game._note_scalable("butcher")
                    game._note_scalable("clean_shot", int(getattr(ship, "combo_streak", 0) or 0), absolute=True)
                    game.explosions.append(game._boom(enemy.x, enemy.y, kind="enemy", delay_frames=1))
                    game.shake_amount = 7.0
                    game.sounds.play("enemy_explosion", x=enemy.x)
                    hit_something = True
                    break
                # Catch-all: silhouette overlap that slipped between wing/body boxes
                if bullet_rect.colliderect(enemy.get_hitbox()):
                    enemy.kill()
                    game._hitstop()
                    ship.destroy_bullet("valid", index=shot_i)
                    game._add_score(ship, game._enemy_kill_points(enemy))
                    game._note_bird_kill()
                    if getattr(enemy, "diving", False):
                        game._note_scalable("butcher")
                    game._note_scalable("clean_shot", int(getattr(ship, "combo_streak", 0) or 0), absolute=True)
                    game.explosions.append(game._boom(enemy.x, enemy.y, kind="enemy", delay_frames=1))
                    game.shake_amount = 7.0
                    game.sounds.play("enemy_explosion", x=enemy.x)
                    hit_something = True
                    break
            else:
                if bullet_rect.colliderect(enemy.get_hitbox()):
                    enemy.kill()
                    game._hitstop()
                    ship.destroy_bullet("valid", index=shot_i)
                    game._add_score(ship, game._enemy_kill_points(enemy))
                    game._note_bird_kill()
                    if getattr(enemy, "diving", False):
                        game._note_scalable("butcher")
                    game._note_scalable("clean_shot", int(getattr(ship, "combo_streak", 0) or 0), absolute=True)
                    game.explosions.append(game._boom(enemy.x, enemy.y, kind="enemy", delay_frames=1))
                    game.shake_amount = 5.5
                    game.sounds.play("enemy_explosion", x=enemy.x)
                    hit_something = True
                    break
        if hit_something:
            break


def player_bullets_vs_mothership(game):
    """Space Invaders missions: the miniature saucer. A shot is worth 500..1000 points, by how centred it is."""
    form = game.formation
    mother = getattr(form, "mothership", None)
    if mother is None or not mother.alive or mother.dying:
        return
    for ship in game._ships():
        for shot_i, bullet_rect in ship.get_bullet_rects():
            if bullet_rect.colliderect(mother.get_hitbox()):
                ship.destroy_bullet("valid", index=shot_i)
                pts = form.mothership_hit(bullet_rect.centerx)
                game._add_score(ship, pts)
                game.explosions.append(game._boom(mother.x, mother.y, kind="gameover"))
                game.shake_amount = 8.0
                game.sounds.play("explosion_big", x=mother.x)
                return


def boss_floor_check(game):
    """Unbroken saucer touching the bottom of the screen, or an invader reaching the ship's line, kills the ship(s)."""
    invaded = bool(getattr(game.formation, "invaded", False))
    if (((game.boss_saucer is not None and game.boss_saucer.alive
            and game.boss_saucer.touches_floor(BASE_HEIGHT)) or invaded)
            and game.stage_transition is None):
        spared = False
        for ship in game._ships():
            if not ship.alive or ship.dying:
                continue
            if getattr(ship, "infinite_lives", False):
                spared = True                            # (infinite lives: hit, not lost; the enemy goes back up)
                ship.invulnerable = max(float(ship.invulnerable), PLAYER_INVULN_TIME)
                game._ship_boom(ship, "bullet")
                continue
            if game.play_mode == "coop":
                ship.hit()
                game._on_coop_life_lost(ship)
            else:
                ship.lives = 0
                ship.dying = True
                ship.death_timer = 0.0
                ship.invulnerable = 0.0
                ship.rumble(1.0, 1.0, 640)
            ship.phenix_gauge = float(getattr(ship, "phenix_min_gauge", 0))
            ship.combo_streak = 0
            ship.phenix_timer = 0.0
            game._ship_boom(ship, "gameover")
        game.shake_amount = 24.0
        game.sounds.play("explosion_big", x=BASE_WIDTH // 2)
        if spared:
            # a ship flies on (infinite lives): the invasion is pushed back, else it would go on below the screen,
            # the mission never over (and this every frame)
            if invaded and hasattr(game.formation, "push_back"):
                game.formation.push_back()
            boss = game.boss_saucer
            if boss is not None and boss.alive and boss.touches_floor(BASE_HEIGHT) and hasattr(boss, "push_back"):
                boss.push_back()


def enemy_attacks_vs_players(game):
    """Boss hull / bullets, enemy bullets and divers against the ship(s)."""
    gyro.attacks(game)          # the escort modules first: a module in the way stops the shot or the bird (src/gyro.py)
    wingman.attacks(game)       # then Sacha (src/wingman.py): what hits his ship damages it, it never blows up (src/wingman.py)
    for ship in game._ships():
        if not ship.alive or ship.dying:
            continue
        player_hitbox = ship.get_hitbox()
        if game.boss_saucer is not None and game.boss_saucer.alive:
            hull = game.boss_saucer.get_hull_hitbox()
            if hull.width > 0 and player_hitbox.colliderect(hull):
                if ship.infinite_lives:
                    ship.hit()
                    game._ship_boom(ship, "bullet")
                    game.shake_amount = 14.0
                    game.sounds.play("explosion", x=ship.x)
                    ship.y = min(BASE_HEIGHT - 80, ship.y + 40)
                else:
                    if game.play_mode == "coop":
                        ship.hit()
                        game._on_coop_life_lost(ship)
                    else:
                        ship.lives = 0
                        ship.dying = True
                        ship.death_timer = 0.0
                        ship.invulnerable = 0.0
                        ship.rumble(1.0, 1.0, 640)
                    ship.phenix_gauge = float(getattr(ship, "phenix_min_gauge", 0))
                    ship.combo_streak = 0
                    ship.phenix_timer = 0.0
                    game._ship_boom(ship, "gameover")
                    game.shake_amount = 24.0
                    game.sounds.play("explosion_big", x=ship.x)
            for b in game.boss_saucer.bullets[:]:
                if b.alive and b.get_hitbox().colliderect(player_hitbox):
                    b.alive = False
                    if ship.is_phenix and getattr(ship, "uses_shield", False):
                        bh = b.get_hitbox()
                        game._shield_absorb(ship, bh.centerx, bh.centery)
                        game._add_score(ship, 5)
                    elif (not ship.is_phenix) and ship.invulnerable <= 0 and ship.alive and not ship.dying:
                        ship.hit()
                        if game.play_mode == "coop":
                            game._on_coop_life_lost(ship)
                        kind = "gameover" if ship.dying else "bullet"
                        game._ship_boom(ship, kind)
                        game.shake_amount = 22.0 if ship.dying else 12.0
                        game.sounds.play("explosion_big" if ship.dying else "explosion", x=ship.x)
                    break
        held = laser_split.split(game, ship)          # (the reflective coating: the lasers split on the dome / the form)
        for bullet in game.formation.bullets[:]:
            if id(bullet) in held:
                continue
            if bullet.alive and bullet.get_hitbox().colliderect(player_hitbox):
                if isinstance(bullet, FireLaser):              # a Guardian's laser (a wave with Guardians)
                    if ship.burn_by_guardian(blaze=True):
                        _life_lost(game)
                        game.shake_amount = max(game.shake_amount, 22.0)
                        game.sounds.play("explosion_big", x=ship.x)
                    # Pierces the ship as it pierces birds; no shield absorption
                    # or score/gauge reward. One life only per destruction.
                    break
                bullet.alive = False
                if ship.is_phenix and getattr(ship, "uses_shield", False):
                    bh = bullet.get_hitbox()
                    game._shield_absorb(ship, bh.centerx, bh.centery)
                    game._add_score(ship, 5)
                elif (not ship.is_phenix) and ship.invulnerable <= 0 and ship.alive and not ship.dying:
                    ship.hit()
                    if game.play_mode == "coop":
                        game._on_coop_life_lost(ship)
                    kind = "gameover" if ship.dying else "bullet"
                    game._ship_boom(ship, kind)
                    game.shake_amount = 22.0 if ship.dying else 12.0
                    game.sounds.play("explosion_big" if ship.dying else "explosion", x=ship.x)
                break
        for enemy in guardian.targets(game):
            if enemy.diving and enemy.get_hitbox().colliderect(player_hitbox):
                try:
                    enemy.kill(flash=False)
                except TypeError:
                    enemy.kill()
                    enemy.hit_flash_frames = 0
                    enemy.alive = False
                    enemy.dying = False
                game.explosions.append(game._boom(enemy.x, enemy.y, kind="collision"))
                game.sounds.play("enemy_explosion", x=enemy.x)
                if ship.is_phenix:
                    game.shake_amount = max(game.shake_amount, 8.0)
                    if getattr(ship, "uses_shield", False):
                        game._add_score(ship, game._enemy_kill_points(enemy))
                        game._note_bird_kill()
                        if getattr(enemy, "diving", False):
                            game._note_scalable("butcher")
                else:
                    ship.hit()
                    if game.play_mode == "coop":
                        game._on_coop_life_lost(ship)
                    pkind = "gameover" if ship.dying else "collision"
                    game._ship_boom(ship, pkind)
                    game.shake_amount = 26.0 if ship.dying else 18.0
                    game.sounds.play("explosion_big", x=ship.x)
                break


def _life_lost(game):
    """A life was lost: in this wave (achievement "Insensible") and, in the Adventure, in this mission."""
    game.stage_life_lost = True
    spec = getattr(game, "adventure", None)
    if isinstance(spec, dict):
        spec["life_lost"] = True              # the mission is no longer flawless (Adventure page)


def tick_effects_and_hotseat(game):
    """End of frame: life-lost flags, explosions, Tesla, shake, hot-seat hand-off."""
    if any(getattr(s, "just_lost_life", False) for s in game._ships()):
        _life_lost(game)
    for s in game._ships():
        if getattr(s, "flag_gauge_max", False):
            s.flag_gauge_max = False
            if not getattr(s, "phenix_auto_refill", False):
                game._note_scalable("gauge_max")

    for exp in game.explosions[:]:
        exp.update(game.dt)
        if exp.is_finished():
            game.explosions.remove(exp)
    if game.tesla_fx is not None:
        game.tesla_fx.update(game.dt)
        if game.tesla_fx.is_finished():
            game.tesla_fx = None
            game.sounds.play_electric(False)

    # Soft performance cap: keep newest explosions only
    if len(game.explosions) > 24:
        game.explosions = game.explosions[-24:]

    if game.shake_amount > 0:
        game.shake_amount = max(0.0, game.shake_amount - SCREEN_SHAKE_DECAY * game.dt)

    # Life lost mid-frame (enemy bullet / dive) — hold, then hand off
    if (game.hotseat and not game.attract_mode and not game.game_over
            and not game.hotseat_wait and game.hotseat_hold <= 0
            and game.stage_transition is None
            and getattr(game.player, "just_lost_life", False)
            and game.player.alive and not game.player.dying):
        game._hotseat_arm_hold("switch", game.HOTSEAT_HOLD_LIFE)
