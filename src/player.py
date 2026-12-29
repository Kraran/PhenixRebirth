"""
Player ship: movement, single-shot (optional autofire), edge lightning /
kill timer, thruster animation, Phenix transform or Shield dome, death.

Input: keyboard (QWERTY + AZERTY ZQSD) and gamepad. Coop uses input_scheme
kb1 / kb2 / pad. Wall slowdown and tesla FX are cleared on life loss so
they never leak to the next life or the other hot-seat player.
Shield hulls show edge sparks but never slow or die on the wall.
"""
import pygame
import combat_fx
import flight_fx
import os
import math
import random
import numpy as np
from settings import *

from settings import asset_path
from errlog import log_exc
import bindings
import pic_cache
import engine_flame
from phenix_art import (PHENIX_MORPH_IN_SEC, PHENIX_MORPH_OUT_SEC, SHIELD_IN_SEC, SHIELD_IN_STEPS, SHIELD_OUT_SEC,
                        SHIELD_OUT_STEPS, dissolve, lead_in, morph_sequence)
SHIP_PATH = asset_path("sprites", "player_ship.png")
SHIP_PHOENIX_PATHS = {
    "argent": asset_path("sprites", "player_ship.png"),
    "blue": asset_path("sprites", "player_ship_blue.png"),
    "gold": asset_path("sprites", "player_ship_gold.png"),
}
SHIP_SHIELD_PATHS = {
    "red": asset_path("sprites", "player_ship_shield.png"),
    "green": asset_path("sprites", "player_ship_shield_green.png"),
    "violet": asset_path("sprites", "player_ship_shield_violet.png"),
}
SHIP_SHIELD_PATH = SHIP_SHIELD_PATHS["red"]

def shift_fire_hsv(surf, h_add, s_mul=1.0, v_mul=1.0):
    """Hue-shift warm / fire pixels only. Leaves chrome and outlines."""
    if surf is None:
        return surf
    return pic_cache.kept(("fire_hsv", pic_cache.key_of(surf), h_add, s_mul, v_mul),
                          lambda: _shift_fire_hsv(surf, h_add, s_mul, v_mul))


def _shift_fire_hsv(surf, h_add, s_mul, v_mul):
    out = surf.copy()
    try:
        rgb = pygame.surfarray.pixels3d(out)
        alpha = pygame.surfarray.pixels_alpha(out)
    except Exception:
        return surf
    # Match colorsys in double precision, including the red-first tie break.
    x, y = np.nonzero((alpha >= 16) & (rgb.max(axis=2) >= 77))
    colors = rgb[x, y] / 255.0
    value = colors.max(axis=1)
    span = value - colors.min(axis=1)
    sat = span / value
    keep = sat >= 0.22
    colors, value, span, sat = colors[keep], value[keep], span[keep], sat[keep]
    rc, gc, bc = ((value[:, None] - colors) / span[:, None]).T
    hue = np.where(rc == 0, bc - gc, np.where(gc == 0, 2 + rc - bc, 4 + gc - rc)) / 6 % 1
    warm = (hue < 0.20) | (hue > 0.90)
    h = ((hue[warm] + h_add) % 1) * 6
    s = np.minimum(1, sat[warm] * s_mul)
    v = np.minimum(1, value[warm] * v_mul)
    sector = h.astype(int)
    f = h - sector
    p, q, t = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    channels = [np.choose(sector % 6, options) for options in
                ((v, q, p, p, t, v), (t, v, v, q, p, p), (p, p, t, v, v, q))]
    rgb[x[keep][warm], y[keep][warm]] = np.stack(channels, axis=1) * 255
    del rgb, alpha
    return out


def recolor_phenix_frames(frames, tint):
    """Argent = original. Gold / blue = fire hue shift."""
    if not frames:
        return list(frames or [])
    if tint == "gold":
        return [shift_fire_hsv(fr, 0.055, 1.12, 1.06) for fr in frames]
    if tint == "blue":
        return [shift_fire_hsv(fr, 0.52, 0.90, 1.08) for fr in frames]
    return list(frames)



class Player:
    BANK_DEGREES = 19.0

    def __init__(self, x, y, ship_id="phoenix", tint="argent"):
        self.x = float(x)
        self.y = float(y)
        self.ship_id = "phoenix"
        self.image = pygame.image.load(SHIP_PATH).convert_alpha()
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.speed = PLAYER_SPEED

        # Phenix form: flight loop + morph sequence (ship ↔ firebird)
        self.phenix_frames = []
        self.morph_frames = []  # 1→4 becoming Phenix
        self.phenix_anim_time = 0.0
        self.PHENIX_ANIM_FPS = 10.0
        self.morph_timer = 0.0
        self.morph_duration = 0.0
        self.morph_dir = 0  # +1 to phenix, -1 to ship, 0 idle
        self._morph_lead = []  # pictures that join the flight picture on show to the way back
        self.MORPH_IN_SEC = PHENIX_MORPH_IN_SEC
        self.MORPH_OUT_SEC = PHENIX_MORPH_OUT_SEC
        phenix_dir = asset_path("sprites", "phenix")
        if os.path.isdir(phenix_dir):
            for name in sorted(os.listdir(phenix_dir)):
                path = os.path.join(phenix_dir, name)
                try:
                    fr = pygame.image.load(path).convert_alpha()
                except Exception as e:
                    print("phenix asset skip:", name, e)
                    continue
                if name.startswith("phenix_") and name.endswith(".png"):
                    self.phenix_frames.append(fr)
                elif name.startswith("morph_") and name.endswith(".png"):
                    self.morph_frames.append(fr)
        self._phenix_src = list(self.phenix_frames)
        self._morph_src = list(self.morph_frames)

        # Active shots: list of {x, y, resolved, flame} (+ "module": a shot of an escort module, src/gyro.py)
        self.gun_points = None           # () -> [(x, y)]: the cannons of the escort modules (src/gyro.py), or None
        self.gun_colours = None
        # Normal: max 1. Phenix: max 2 (pair from rear wings), one volley on screen.
        self.shots = []
        
        # Phenix gauge (0–10). Each valid kill +1, each miss -1 (no combo required).
        self.phenix_gauge = 0
        self.combo_streak = 0  # kept for compatibility; no longer used for fill
        self.phenix_timer = 0.0  # remaining transform time (seconds)
        self.phenix_duration = 0.0  # total duration at activation
        self.phenix_start_level = 0  # gauge level spent at activation
        self.PHENIX_SPEED_MULT = 1.35
        self.PHENIX_END_INVULN = 0.45
        self.phenix_sec_per_point = 0.6  # duration per gauge level
        self.phenix_min_gauge = 0  # novice keeps at least 1
        self.phenix_auto_refill = False  # PHEN cheat
        self.PHENIX_REFILL_TIME = 3.0  # seconds 0→10
        self.phenix_cooldown = 0.0
        self.PHENIX_COOLDOWN_SEC = 1.25
        
        self.lives = PLAYER_MAX_LIVES
        self.vertical_range = None       # Adventure BONUS reward: (top, bottom) of the ship's centre, it flies up and down there
        # The Asteroids mission (src/asteroids.py): the ship flies free, turns, pushes, and wraps around the screen
        self.asteroid_mode = False
        self.ast_angle = -math.pi / 2    # where the nose points (radians, 0 = right, -pi/2 = up)
        self.ast_vx = 0.0
        self.ast_vy = 0.0
        self.ast_fire = False            # a shot is asked for this frame (the mission makes it)
        self.sw_physics = False          # the SpaceWar level (src/spacewar.py): the pull of a star, no friction
        self.lander = None               # the Lunar Lander level (src/lander.py): its formation, which flies the ship
        self.scramble = None             # the Scramble level (src/scramble.py): its formation (the scroll, the nose to the right)
        self.sw_crash = False            # ... and the ship has touched the star
        self._ast_held = False
        self._ast_canvas = None
        self.bullet_speed_mult = 1.0     # Adventure loot (Singularity Core): faster bullets, so the ship fires more often
        self.electric_immune = False     # Adventure loot (Tesla Seal): the electric walls do nothing
        self.infinite_lives = False
        self.use_shared_lives = False
        self.input_scheme = "solo"  # solo | kb1 | kb2 | pad
        self.palette = "argent"  # argent|blue|gold or red|green|violet
        self.pid = 0
        self.score = 0
        self.life_flags = [False, False]
        self.just_lost_life = False
        self._shoot_held = False
        self.autofire = True
        self._joy = None
        self._rumble_enabled = True
        self.invulnerable = 0.0
        self.alive = True
        
        self.rect = self.image.get_rect(center=(self.x, self.y))
        
        # Hitbox covers fuselage + wings (shots must not pass through wings)
        self.hitbox_w = max(28, int(self.width * 0.78))
        self.hitbox_h = max(32, int(self.height * 0.52))
        # Engine animation (the jets: src/engine_flame.py)
        self.moving = False
        self.engine_time = 0.0
        self.engine_intensity = 0.0
        self.climbing = False        # True while the reactor (Adventure) moves the ship up: long jets, as in the flight up a stage
        self.engine_burst = 0.0      # 0..1: flying up to the next stage (long jets), see boost_engines
        
        # Edge collision / lightning
        self.edge_contact = False
        self.edge_side = 0
        self.edge_timer = 0.0
        self.EDGE_KILL_TIME = 0.50
        self.edge_flash = 0.0
        self.last_edge_side = 0
        self.edge_death = False
        self.slowdown_timer = 0.0
        self.SLOWDOWN_DURATION = 1.7
        self.SLOWDOWN_FACTOR = 0.35
        
        # Death disappearance
        self.dying = False
        self.death_timer = 0.0
        self.guardian_burn = None
        self.blast_hide = 0.0                  # seconds the hull stays hidden while the blast of game._ship_boom plays
        self.DEATH_DURATION = 0.70
        self.death_flash = False
        self._white_image = None
        # Apply hull last so engine count / shield frames are not overwritten
        # by the defaults above (coop / hot-seat construct with ship_id).
        self.shield_flash = 0
        self.shield_bearing = -math.pi / 2
        self.shield_punch = 0.0
        self.set_ship(ship_id or "phoenix", tint=tint)

    def set_ship(self, ship_id, tint="argent"):
        """Load hull PNG. Phoenix: argent/blue/gold. Shield: red/green/violet."""
        self.bank_angle = self._bank_rate = 0.0
        self.guardian_burn = None
        sid = "shield" if ship_id == "shield" else "phoenix"
        self.ship_id = sid
        self.bank_model = sid
        if sid == "shield":
            tint = tint if tint in SHIP_SHIELD_PATHS else "red"
            self.shield_tint = tint
            self.phoenix_tint = "argent"
            self.palette = tint
            path = SHIP_SHIELD_PATHS[tint]
        else:
            tint = tint if tint in SHIP_PHOENIX_PATHS else "argent"
            self.phoenix_tint = tint
            self.palette = tint
            path = SHIP_PHOENIX_PATHS[tint]
        try:
            self.image = pygame.image.load(path).convert_alpha()
        except Exception as e:
            print("set_ship load failed:", e)
            return
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.hitbox_w = max(28, int(self.width * 0.78))
        self.hitbox_h = max(32, int(self.height * 0.52))
        self._white_image = None
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))
        self._load_shield_frames()
        if sid == "shield":
            self.phenix_gauge = 10.0
            self.phenix_min_gauge = 0
            self.phenix_cooldown = 0.0
            self.SHIELD_DURATION = 2.0
            self.SHIELD_COOLDOWN = 5.0
            self.MORPH_IN_SEC = SHIELD_IN_SEC
            self.MORPH_OUT_SEC = SHIELD_OUT_SEC
        else:
            src_p = getattr(self, "_phenix_src", None) or list(self.phenix_frames or [])
            src_m = getattr(self, "_morph_src", None) or list(self.morph_frames or [])
            if not getattr(self, "_phenix_src", None):
                self._phenix_src = list(src_p)
                self._morph_src = list(src_m)
            self.phenix_frames = recolor_phenix_frames(src_p, tint)
            # the drawn pictures of the change, with pictures between them: ship, drawn ones, first flight picture
            drawn = recolor_phenix_frames(src_m, tint)
            self.morph_frames = morph_sequence(
                self.image, drawn, self.phenix_frames[0] if self.phenix_frames else None, flash=True) or drawn
        self._prepare_engines()

    @property
    def uses_shield(self):
        return getattr(self, "ship_id", "phoenix") == "shield"

    def _dome_on_show(self):
        """The dome picture drawn now (while it forms, or in the loop), or None."""
        frames = getattr(self, "morph_frames", None) or []
        if getattr(self, "morph_dir", 0) > 0 and frames and self.morph_duration > 0:
            prog = min(1.0, self.morph_timer / self.morph_duration)
            return frames[min(len(frames) - 1, int(prog * len(frames)))]
        loop = getattr(self, "phenix_frames", None) or []
        if loop:
            return loop[int(self.phenix_anim_time * self.PHENIX_ANIM_FPS) % len(loop)]
        return None

    def _load_shield_frames(self):
        self.shield_on_frames = []
        self.shield_loop_frames = []
        self.shield_off_frames = []
        sdir = asset_path("sprites", "shield")
        if not os.path.isdir(sdir):
            return
        for name in sorted(os.listdir(sdir)):
            path = os.path.join(sdir, name)
            try:
                fr = pygame.image.load(path).convert_alpha()
            except Exception:
                continue
            if name.startswith("morph_"):
                self.shield_on_frames.append(fr)
            elif name.startswith("loop_"):
                self.shield_loop_frames.append(fr)
            elif name.startswith("off_"):
                self.shield_off_frames.append(fr)
        if self.shield_loop_frames:
            fr0 = self.shield_loop_frames[0]
            self.shield_dome_w = fr0.get_width()
            self.shield_dome_h = fr0.get_height()
        if self.uses_shield:
            # the dome forming and going away, with pictures between the drawn ones
            self.shield_in_seq = dissolve(self.shield_on_frames, SHIELD_IN_STEPS) or list(self.shield_on_frames)
            self.shield_out_seq = dissolve(self.shield_off_frames, SHIELD_OUT_STEPS) or list(self.shield_off_frames)
            self.morph_frames = list(self.shield_in_seq)
            self.phenix_frames = list(self.shield_loop_frames)

    def update(self, dt, keys, input_mode="keyboard", joystick=None, allow_shoot=True, ai_move=None, ai_shoot=None):
        if not self.alive:
            return False
        self.blast_hide = max(0.0, self.blast_hide - dt)
        if self.guardian_burn is not None:
            self.guardian_burn.update(dt)
            if self.guardian_burn.finished:
                self.guardian_burn = None
                self.dying = False
                self.alive = self.lives > 0
                if self.alive:
                    self.x, self.y = BASE_WIDTH / 2, BASE_HEIGHT - 95
                    self.rect.center = (round(self.x), round(self.y))
                    # Only ordinary attacks respect this respawn protection.
                    self.invulnerable = PLAYER_INVULN_TIME
            return False
        self.shield_punch = max(0.0, float(getattr(self, "shield_punch", 0.0) or 0.0) - dt)
        
        # Death animation — no control
        if self.dying:
            self.death_timer += dt
            self.death_flash = (int(self.death_timer * 18) % 2) == 0
            self.engine_intensity = max(0.0, self.engine_intensity - dt * 2.0)
            if self.death_timer >= self.DEATH_DURATION:
                self.alive = False
                self.dying = False
            return False
            
        if self.invulnerable > 0:
            self.invulnerable = max(0.0, self.invulnerable - dt)
        if getattr(self, "phenix_cooldown", 0) > 0:
            self.phenix_cooldown = max(0.0, self.phenix_cooldown - dt)
        if getattr(self, "_special_lock", 0) > 0:
            self._special_lock = max(0.0, self._special_lock - dt)

        # Morph ship ↔ Phenix (must advance every frame)
        if getattr(self, "morph_dir", 0) != 0:
            self.morph_timer += dt
            if self.morph_timer >= self.morph_duration:
                if self.morph_dir < 0:
                    # Morph-out done → normal ship
                    self.morph_dir = 0
                    self.morph_timer = 0.0
                    self.phenix_timer = 0.0
                    self.phenix_duration = 0.0
                    self.phenix_start_level = 0
                    if getattr(self, "phenix_saved_gauge", None) is not None:
                        self.phenix_gauge = max(
                            float(self.phenix_min_gauge),
                            min(10.0, float(self.phenix_saved_gauge)),
                        )
                        self.phenix_saved_gauge = None
                    else:
                        self.phenix_gauge = float(self.phenix_min_gauge)
                    if self.uses_shield:
                        self.phenix_cooldown = float(getattr(self, "SHIELD_COOLDOWN", 5.0))
                        self.phenix_gauge = 0.0
                    else:
                        self.phenix_cooldown = float(getattr(self, "PHENIX_COOLDOWN_SEC", 1.25))
                else:
                    # Morph-in done → full Phenix flight loop
                    self.morph_dir = 0
                    self.morph_timer = 0.0

        # Phenix / Shield form countdown — only while fully transformed (not during morph)
        if self.phenix_timer > 0 and getattr(self, "morph_dir", 0) == 0:
            self.phenix_timer = max(0.0, self.phenix_timer - dt)
            if not hasattr(self, "phenix_anim_time"):
                self.phenix_anim_time = 0.0
            self.phenix_anim_time += dt
            if self.phenix_duration > 0:
                self.phenix_gauge = self.phenix_start_level * (self.phenix_timer / self.phenix_duration)
            if self.phenix_timer <= 0:
                self.end_phenix(grant_invuln=True)
            elif not self.uses_shield:
                self._purr_cd = getattr(self, "_purr_cd", 0.0) - dt
                if self._purr_cd <= 0:
                    self._purr_cd = 0.32
                    self.rumble(0.16, 0.28, 300)
        elif self.uses_shield and getattr(self, "morph_dir", 0) == 0:
            cd = float(getattr(self, "phenix_cooldown", 0) or 0)
            total = float(getattr(self, "SHIELD_COOLDOWN", 5.0))
            if cd > 0:
                self.phenix_gauge = 10.0 * (1.0 - min(1.0, cd / max(0.05, total)))
            else:
                self.phenix_gauge = 10.0
        elif self.phenix_auto_refill and self.alive and not self.dying and getattr(self, "morph_dir", 0) == 0:
            rate = 10.0 / max(0.1, self.PHENIX_REFILL_TIME)
            if self.phenix_gauge < 10.0:
                self.phenix_gauge = min(10.0, self.phenix_gauge + rate * dt)
        
        if self.asteroid_mode:
            return self._update_asteroid(dt, keys, input_mode, joystick, allow_shoot)

        dx = 0.0
        dy = 0.0
        shoot_pressed = False

        self._joy = joystick
        self._rumble_enabled = ai_move is None
        # Attract-mode AI overrides human input when provided
        if ai_move is not None:
            # Same units as keyboard: -1 / 0 / +1 (speed applied later)
            dx = float(ai_move)
            shoot_pressed = bool(ai_shoot) if allow_shoot else False
            _ai = True
        else:
            _ai = False
        
        if not _ai and input_mode == "gamepad" and joystick is None:
            pass        # a ship on a pad that is unplugged: no input at all (the keys of another player never move it)
        elif not _ai and input_mode == "gamepad":
            try:
                axis = joystick.get_axis(0)
                if abs(axis) > 0.25:
                    dx = 1.0 if axis > 0 else -1.0
                # D-pad hat
                if joystick.get_numhats() > 0:
                    hat = joystick.get_hat(0)
                    if hat[0] < 0:
                        dx = -1.0
                    elif hat[0] > 0:
                        dx = 1.0
                if self.vertical_range is not None:
                    if abs(joystick.get_axis(1)) > 0.25:
                        dy = 1.0 if joystick.get_axis(1) > 0 else -1.0
                    if joystick.get_numhats() > 0 and joystick.get_hat(0)[1] != 0:
                        dy = -1.0 if joystick.get_hat(0)[1] > 0 else 1.0
                # Face buttons: 0=A, 1=B, 2=X, 3=Y — also shoulder
                # B (1) reserved for Phenix activation (edge-triggered in Game)
                for b in bindings.current.pad_buttons(int(getattr(self, "pad_slot", 0) or 0), "fire"):
                    if joystick.get_numbuttons() > b and joystick.get_button(b):
                        shoot_pressed = True
                        break
            except Exception:
                log_exc("player.update")
        elif not _ai:
            # the keys of this ship's keyboard (Options > Game > Keys and buttons; default: the left-hand keys for a
            # coop ship on "kb1", the arrows for every other one — solo, hot-seat, coop player on "kb2")
            profile = bindings.KB1 if getattr(self, "input_scheme", "solo") == "kb1" else bindings.KB2

            def held(action):
                return any(keys[k] for k in bindings.current.keys(profile, action))

            dx = float(held("right")) - float(held("left"))
            if self.vertical_range is not None:
                dy = float(held("down")) - float(held("up"))
            shoot_pressed = held("fire")

        if self.uses_shield and self.is_phenix:
            dx = 0.0
            dy = 0.0
        self.moving = dx != 0.0 or dy != 0.0
        
        if self.slowdown_timer > 0:
            self.slowdown_timer = max(0.0, self.slowdown_timer - dt)
            speed_mult = self.SLOWDOWN_FACTOR
        else:
            speed_mult = 1.0
        if self.is_phenix and not self.uses_shield:
            speed_mult *= self.PHENIX_SPEED_MULT
            
        old_x = self.x
        self.x += dx * self.speed * speed_mult * dt
        self.climbing = False
        if self.vertical_range is not None and dy != 0.0:
            top, bottom = self.vertical_range
            before = self.y
            self.y = max(float(top), min(float(bottom), self.y + dy * self.speed * speed_mult * dt))
            self.climbing = self.y < before          # the reactor pushes the ship up: the long jets of the flight up a stage
        
        margin = 36
        left_limit = margin
        right_limit = BASE_WIDTH - margin
        
        self.edge_contact = False
        self.edge_side = 0
        
        if self.x <= left_limit:
            self.x = left_limit
            if dx < 0:
                self.edge_contact = True
                self.edge_side = -1
                self.last_edge_side = -1
        elif self.x >= right_limit:
            self.x = right_limit
            if dx > 0:
                self.edge_contact = True
                self.edge_side = 1
                self.last_edge_side = 1
        
        if self.edge_contact and self.invulnerable <= 0:
            # Arcade Shield: sparks only — no slow, no wall death, no gauge dump.
            # Adventure can downgrade that: instant (kill) or slow (phoenix wall).
            wall = getattr(self, "adventure_wall", None)
            shield_immune = self.electric_immune or (self.uses_shield and wall not in ("slow", "instant"))
            if shield_immune:
                self.edge_flash = 1.0
                self.edge_timer = 0.0
            elif self.is_phenix and not self.uses_shield:
                self.end_phenix(grant_invuln=True)
                self.edge_timer = 0.0
                self.edge_flash = 0.35
                self.slowdown_timer = max(self.slowdown_timer, 0.5)
            else:
                if self.phenix_gauge > self.phenix_min_gauge or self.combo_streak > 0:
                    self.phenix_gauge = float(self.phenix_min_gauge)
                    self.combo_streak = 0
                self.edge_timer += dt
                if self.uses_shield and wall == "instant":
                    # Adventure hangar: touching the edge kills at once.
                    self.edge_timer = max(self.edge_timer, self.EDGE_KILL_TIME)
                self.edge_flash = min(1.0, self.edge_timer / 0.25)
                self.edge_flash = 1.0
                if self.slowdown_timer <= 0:
                    self.slowdown_timer = self.SLOWDOWN_DURATION
                    self.rumble(0.38, 0.62, int(self.SLOWDOWN_DURATION * 1000))
                else:
                    self.slowdown_timer = max(self.slowdown_timer, 0.35)
        else:
            self.edge_timer = max(0.0, self.edge_timer - dt * 2.5)
            # Lightning lasts as long as the slowdown
            if self.slowdown_timer > 0:
                frac = self.slowdown_timer / max(0.05, self.SLOWDOWN_DURATION)
                self.edge_flash = max(0.28, min(1.0, frac))
            else:
                self.edge_flash = max(0.0, self.edge_flash - dt * 4.0)
        
        self.rect.center = (int(self.x), int(self.y))
        
        self.engine_time += dt
        target = 1.0 if self.moving else 0.25
        self.engine_intensity += (target - self.engine_intensity) * min(1.0, 8.0 * dt)
        if self.uses_shield and self.is_phenix:
            self.engine_intensity = 0.0
        self.boost_engines(dt, self.climbing, dx if self.x != old_x else 0.)
        
        # Update shots
        for shot in self.shots[:]:
            shot["prev_y"] = shot["y"]
            shot["y"] -= BULLET_SPEED * self.bullet_speed_mult * dt
            if shot["y"] < -30:
                if not shot.get("resolved") and not shot.get("module"):
                    self.register_miss()                 # (a shot of a module that misses costs nothing)
                self.shots.remove(shot)
        
        fire = bool(allow_shoot and shoot_pressed and not self.own_shots())
        if fire:
            if getattr(self, "autofire", True) or not getattr(self, "_shoot_held", False):
                self.shoot()
        self._shoot_held = bool(shoot_pressed)
        
        return self._check_edge_kill()

    # --- the Asteroids mission: a ship that flies free (src/asteroids.py) ---
    def _read_asteroid_input(self, input_mode, joystick):
        """(turn -1..1, push 0/1, fire) from the keys or the pad."""
        turn, push, fire = 0.0, False, False
        self._joy = joystick
        if input_mode == "gamepad" and joystick is None:
            return turn, push, fire                  # a ship on a pad that is unplugged: no input at all
        if input_mode == "gamepad":
            try:
                axis = joystick.get_axis(0)
                if abs(axis) > 0.25:
                    turn = 1.0 if axis > 0 else -1.0
                if abs(joystick.get_axis(1)) > 0.25 and joystick.get_axis(1) < 0:
                    push = True
                if joystick.get_numhats() > 0:
                    hat = joystick.get_hat(0)
                    if hat[0] != 0:
                        turn = 1.0 if hat[0] > 0 else -1.0
                    if hat[1] > 0:
                        push = True
                for b in bindings.current.pad_buttons(int(getattr(self, "pad_slot", 0) or 0), "fire"):
                    if joystick.get_numbuttons() > b and joystick.get_button(b):
                        fire = True
                        break
            except Exception:
                log_exc("player._read_asteroid_input")
            return turn, push, fire
        profile = bindings.KB1 if getattr(self, "input_scheme", "solo") == "kb1" else bindings.KB2

        def held(action):
            return any(keys_now[k] for k in bindings.current.keys(profile, action))

        keys_now = self._ast_keys
        turn = float(held("right")) - float(held("left"))
        push = bool(held("up"))
        fire = bool(held("fire"))
        return turn, push, fire

    def _update_asteroid(self, dt, keys, input_mode, joystick, allow_shoot):
        """One frame of the free flight: turn, push (keeps its speed, slows down a little), wrap around the screen."""
        import asteroids as ast
        self._ast_keys = keys
        self.vertical_range = None
        self.climbing = False
        if self.scramble is not None:
            return self._update_scramble(dt, input_mode, joystick, allow_shoot)
        turn, push, fire = self._read_asteroid_input(input_mode, joystick)
        if self.lander is not None:
            push = self.lander.fly(self, dt, turn, push)             # (the gravity, the fuel, the ground: the ship stays in the middle)
            self.x, self.y = BASE_WIDTH / 2.0, BASE_HEIGHT / 2.0
            self.ast_vx, self.ast_vy = self.lander.vx, self.lander.vy
        elif self.sw_physics:
            import spacewar
            if spacewar.fly(self, dt, turn, push, 1.0, spacewar.PLAYER_THRUST, spacewar.PLAYER_RADIUS):          # (the pull of the star, the inertia, no friction)
                self.sw_crash = True
        else:
            self.ast_angle = (self.ast_angle + turn * ast.TURN_SPEED * dt + math.pi) % (2 * math.pi) - math.pi
            if push:
                self.ast_vx += math.cos(self.ast_angle) * ast.THRUST * dt
                self.ast_vy += math.sin(self.ast_angle) * ast.THRUST * dt
            drag = math.exp(-ast.DRAG * dt)
            self.ast_vx *= drag
            self.ast_vy *= drag
            speed = math.hypot(self.ast_vx, self.ast_vy)
            limit = ast.MAX_SPEED * self.speed_scale_asteroid()
            if speed > limit:
                self.ast_vx *= limit / speed
                self.ast_vy *= limit / speed
            self.x = (self.x + self.ast_vx * dt) % BASE_WIDTH
            self.y = (self.y + self.ast_vy * dt) % BASE_HEIGHT
        self.rect.center = (int(self.x), int(self.y))
        self.moving = bool(push)
        self.engine_time += dt
        target = 1.0 if push else 0.25
        self.engine_intensity += (target - self.engine_intensity) * min(1.0, 8.0 * dt)
        if self.uses_shield and self.is_phenix:
            self.engine_intensity = 0.0
        self.boost_engines(dt, bool(push))               # pushing: the long jets of the flight up a stage
        want = bool(allow_shoot and fire and not self.dying)
        self.ast_fire = want and (getattr(self, "autofire", True) or not self._ast_held)
        self._ast_held = bool(fire)
        return False

    def _read_scramble_input(self, input_mode, joystick):
        """(dx -1..1, dy -1..1, fire) from the keys or the pad: the Scramble level flies in the four directions."""
        dx, dy, fire = 0.0, 0.0, False
        self._joy = joystick
        if input_mode == "gamepad" and joystick is None:
            return dx, dy, fire                      # a ship on a pad that is unplugged: no input at all
        if input_mode == "gamepad":
            try:
                ax, ay = joystick.get_axis(0), joystick.get_axis(1)
                if abs(ax) > 0.25:
                    dx = 1.0 if ax > 0 else -1.0
                if abs(ay) > 0.25:
                    dy = 1.0 if ay > 0 else -1.0
                if joystick.get_numhats() > 0:
                    hat = joystick.get_hat(0)
                    if hat[0] != 0:
                        dx = 1.0 if hat[0] > 0 else -1.0
                    if hat[1] != 0:
                        dy = -1.0 if hat[1] > 0 else 1.0
                for b in bindings.current.pad_buttons(int(getattr(self, "pad_slot", 0) or 0), "fire"):
                    if joystick.get_numbuttons() > b and joystick.get_button(b):
                        fire = True
                        break
            except Exception:
                log_exc("player._read_scramble_input")
            return dx, dy, fire
        profile = bindings.KB1 if getattr(self, "input_scheme", "solo") == "kb1" else bindings.KB2
        keys_now = self._ast_keys

        def held(action):
            return any(keys_now[k] for k in bindings.current.keys(profile, action))

        dx = float(held("right")) - float(held("left"))
        dy = float(held("down")) - float(held("up"))
        return dx, dy, bool(held("fire"))

    def _update_scramble(self, dt, input_mode, joystick, allow_shoot):
        """One frame of the Scramble level: the ship moves on the screen at the speed of the workshop (the Phenix form a
        little faster, the dome of the Shield holds it still, as everywhere), nose to the right; the formation fires."""
        dx, dy, fire = self._read_scramble_input(input_mode, joystick)
        if self.uses_shield and self.is_phenix:
            dx = dy = 0.0
        mult = self.SLOWDOWN_FACTOR if self.slowdown_timer > 0 else 1.0
        if self.slowdown_timer > 0:
            self.slowdown_timer = max(0.0, self.slowdown_timer - dt)
        if self.is_phenix and not self.uses_shield:
            mult *= self.PHENIX_SPEED_MULT
        old_y = self.y
        forward = self.scramble.fly(self, dt, dx, dy, self.speed * mult)
        self.rect.center = (int(self.x), int(self.y))
        self.moving = dx != 0.0 or dy != 0.0
        self.engine_time += dt
        target = 1.0 if forward else 0.55
        self.engine_intensity += (target - self.engine_intensity) * min(1.0, 8.0 * dt)
        if self.uses_shield and self.is_phenix:
            self.engine_intensity = 0.0
        # In the Raid the nose points right, so lateral movement is vertical.
        self.boost_engines(dt, forward, dy if self.y != old_y else 0.)
        want = bool(allow_shoot and fire and not self.dying)
        self.ast_fire = want and (getattr(self, "autofire", True) or not self._ast_held)
        self._ast_held = bool(fire)
        return False

    def speed_scale_asteroid(self):
        """The workshop's speed (40 % .. 100 %) scales the top speed of the free flight a little (from 0.8 to 1.2)."""
        return 0.8 + 0.4 * max(0.0, min(1.0, (float(self.speed) / float(PLAYER_SPEED) - 0.4) / 0.6))

    def ast_recenter(self):
        """A life was lost: back to the middle of the screen, still, nose up."""
        self.x, self.y = BASE_WIDTH / 2.0, BASE_HEIGHT / 2.0
        self.ast_vx = self.ast_vy = 0.0
        self.ast_angle = -math.pi / 2
        self.rect.center = (int(self.x), int(self.y))

    def _draw_asteroid(self, surface):
        """Draw the ship as usual on a canvas of its own, then turn the canvas to the nose and put it on the screen (and
        again on the other side when it sticks out: the screen wraps)."""
        size = (320, 360)
        canvas = self._ast_canvas
        if canvas is None:
            canvas = self._ast_canvas = pygame.Surface(size, pygame.SRCALPHA)
        canvas.fill((0, 0, 0, 0))
        saved = (self.x, self.y, self.asteroid_mode)
        self.x, self.y, self.asteroid_mode = size[0] / 2.0, size[1] / 2.0, False
        try:
            if self.lander is not None and not self.dying:
                # The struts turn with the hull and end at its two collision points.
                import lander
                for foot in lander.FEET:
                    dx, dy = lander.HULL[foot]
                    x, y = int(self.x + dx), int(self.y + dy)
                    joint = (self.x + dx * 0.62, self.y + 21)
                    pygame.draw.line(canvas, (24, 35, 57), joint, (x, y), 5)
                    pygame.draw.line(canvas, (182, 208, 236), joint, (x, y), 2)
                    pygame.draw.rect(canvas, (49, 66, 94), (x - 5, y - 3, 11, 4))
                    pygame.draw.line(canvas, (255, 193, 66), (x - 4, y - 3), (x + 4, y - 3))
            self.draw(canvas)
        finally:
            self.x, self.y, self.asteroid_mode = saved
        if self.lander is not None:              # (Lunar Lander: the ship is drawn at the size of the zoom)
            img = pygame.transform.rotozoom(canvas, -math.degrees(self.ast_angle) - 90.0, self.lander.ship_scale())
        elif self.sw_physics:
            import spacewar                      # (SpaceWar: the ship is drawn at half its size)
            img = pygame.transform.rotozoom(canvas, -math.degrees(self.ast_angle) - 90.0, spacewar.PLAYER_SCALE)
        else:
            img = pygame.transform.rotate(canvas, -math.degrees(self.ast_angle) - 90.0)
        w, h = img.get_size()
        if self.scramble is not None:            # (Scramble: the screen does not wrap)
            surface.blit(img, (int(self.x - w / 2), int(self.y - h / 2)))
            return
        xs, ys = [0], [0]
        if self.x > BASE_WIDTH - w / 2:
            xs.append(-BASE_WIDTH)
        elif self.x < w / 2:
            xs.append(BASE_WIDTH)
        if self.y > BASE_HEIGHT - h / 2:
            ys.append(-BASE_HEIGHT)
        elif self.y < h / 2:
            ys.append(BASE_HEIGHT)
        for ox in xs:
            for oy in ys:
                surface.blit(img, (int(self.x + ox - w / 2), int(self.y + oy - h / 2)))

    def _check_edge_kill(self):
        wall = getattr(self, "adventure_wall", None)
        shield_dies = self.uses_shield and wall in ("instant", "slow")
        if self.edge_timer >= self.EDGE_KILL_TIME and self.alive and not self.dying:
            if self.invulnerable <= 0 and not self.is_phenix and (not self.uses_shield or shield_dies):
                self.hit()
                self.edge_timer = 0.0
                self.slowdown_timer = 0.0
                self.last_edge_side = self.last_edge_side or self.edge_side or -1
                if self.dying:
                    # Tesla + ship arcs only for this edge-death animation
                    self.edge_death = True
                    self.edge_flash = 1.0
                else:
                    self.edge_death = False
                    self.edge_flash = 0.0
                return True  # damage applied
        return False

    def own_shots(self):
        """The shots of the ship itself (not those of its escort modules)."""
        return [s for s in self.shots if not s.get("module")]

    def shoot(self):
        if self.dying or self.own_shots():
            return
        modules = [s for s in self.shots if s.get("module")]
        by = self.y - self.height // 2 - 4
        if self.is_phenix and not self.uses_shield:
            # Dual fire from rear wings
            wing = max(12, int(self.width * 0.28))
            self.shots = modules + [
                {"x": self.x - wing, "y": by + 4, "resolved": False, "flame": True},
                {"x": self.x + wing, "y": by + 4, "resolved": False, "flame": True},
            ]
        else:
            self.shots = modules + [
                {"x": self.x, "y": by, "resolved": False, "flame": False},
            ]
        # the escort modules (src/gyro.py): one more shot each, from a module whose last shot is gone (a shot of a module
        # that flies to the top of the screen never holds back the shots of the ship)
        guns = getattr(self, "gun_points", None)
        if guns is not None:
            flying = {s["module"] for s in modules}
            for side, gx, gy in guns():
                if side not in flying:
                    self.shots.append({"x": gx, "y": gy, "resolved": False, "flame": False, "module": side})
        if getattr(self, "sounds", None):
            self.sounds.play("shoot", volume=0.45, x=self.x)

    def rumble(self, low, high, duration_ms):
        """Gamepad vibration if a pad is present. Silent no-op otherwise.
        Intensity 0–5 (3 = default)."""
        if not getattr(self, "_rumble_enabled", True):
            return
        level = int(getattr(self, "rumble_level", 3) or 0)
        if level <= 0:
            return
        joy = getattr(self, "_joy", None)
        if joy is None:
            return
        scale = level / 3.0
        low = max(0.0, min(1.0, float(low) * scale))
        high = max(0.0, min(1.0, float(high) * scale))
        try:
            if hasattr(joy, "rumble"):
                joy.rumble(low, high, int(duration_ms))
        except Exception:
            log_exc("player.rumble")

    def stop_rumble(self):
        joy = getattr(self, "_joy", None)
        if joy is None:
            return
        try:
            if hasattr(joy, "stop_rumble"):
                joy.stop_rumble()
        except Exception:
            log_exc("player.stop_rumble")

    def destroy_bullet(self, result=None, index=None):
        """Remove one shot (index) or all. result: 'valid' | 'neutral' | None."""
        if not self.shots:
            return
        if index is None:
            # Clear all (stage transition, etc.) — no miss penalty
            for s in self.shots:
                s["resolved"] = True
            self.shots.clear()
            return
        if index < 0 or index >= len(self.shots):
            return
        shot = self.shots[index]
        if result == "valid":
            self.register_valid_hit()
            shot["resolved"] = True
        elif result == "neutral":
            shot["resolved"] = True
        self.shots.pop(index)

    def register_miss(self):
        """Shot left the screen with no valid/neutral contact — -1 gauge."""
        if self.is_phenix or self.uses_shield:
            return  # no gauge change during form
        self.combo_streak = 0
        self.phenix_gauge = max(float(self.phenix_min_gauge), float(self.phenix_gauge) - 1.0)

    @property
    def is_phenix(self):
        if not self.alive or self.dying:
            return False
        if getattr(self, "morph_dir", 0) != 0:
            return True
        return self.phenix_timer > 0

    def can_activate_phenix(self):
        if not self.alive or self.dying or self.is_phenix:
            return False
        if getattr(self, "phenix_cooldown", 0) > 0:
            return False
        if self.uses_shield:
            if getattr(self, "adventure_dome", True) is False:
                return False
            return True
        return self.phenix_gauge >= 3

    def try_activate_phenix(self):
        """Phenix: spend gauge. Shield: 2s bubble, then 5s cooldown."""
        if not self.can_activate_phenix():
            return False
        if self.uses_shield:
            dur = float(getattr(self, "SHIELD_DURATION", 2.0) or 2.0)
            self.phenix_start_level = 10
            self.phenix_duration = dur
            self.phenix_timer = dur
            self.SHIELD_DURATION = dur
            self.phenix_gauge = 10.0
            self.combo_streak = 0
            self.phenix_anim_time = 0.0
            self.morph_frames = list(getattr(self, "shield_in_seq", None) or getattr(self, "shield_on_frames", None) or [])
            self.phenix_frames = list(getattr(self, "shield_loop_frames", None) or [])
            self.morph_dir = 1 if self.morph_frames else 0
            self.morph_timer = 0.0
            self._morph_lead = []
            self.morph_duration = self.MORPH_IN_SEC if self.morph_frames else 0.0
            self._special_lock = 0.40
            if getattr(self, "sounds", None):
                try:
                    self.sounds.play("phenix_activate", x=self.x)
                except Exception:
                    log_exc("player.try_activate_phenix")
            return True
        level = int(self.phenix_gauge)
        self.phenix_start_level = level
        self.phenix_duration = self.phenix_sec_per_point * level
        self.phenix_timer = self.phenix_duration
        # Keep gauge full at start; update() drains it toward 0
        self.phenix_gauge = float(level)
        self.combo_streak = 0
        self.phenix_anim_time = 0.0
        self.morph_dir = 1
        self.morph_timer = 0.0
        self.morph_duration = self.MORPH_IN_SEC if self.morph_frames else 0.0
        self._special_lock = 0.40
        if getattr(self, "sounds", None):
            self.sounds.play("phenix_activate", x=self.x)
        return True

    def end_phenix(self, grant_invuln=False, keep_gauge=False):
        """End Phenix form — reverse morph 4→1.

        keep_gauge=True: player cancelled early — conserve remaining gauge.
        """
        # Already morphing out
        if getattr(self, "morph_dir", 0) < 0:
            return

        was_active = (
            self.phenix_timer > 0 or self.phenix_duration > 0
            or getattr(self, "morph_dir", 0) > 0
        )
        if not was_active:
            return

        # Snapshot remaining gauge before clearing timers
        if keep_gauge:
            # Prefer live gauge (already tracks remaining time); fallback to timer ratio
            remaining = float(self.phenix_gauge)
            if remaining <= 0 and self.phenix_duration > 0 and self.phenix_timer > 0:
                remaining = self.phenix_start_level * (self.phenix_timer / self.phenix_duration)
            self.phenix_saved_gauge = max(
                float(self.phenix_min_gauge), min(10.0, remaining)
            )
        else:
            self.phenix_saved_gauge = None

        shown_dome = self._dome_on_show() if self.uses_shield else None      # before the pictures are changed
        if self.uses_shield and getattr(self, "shield_off_frames", None):
            # stored like the Phenix's, in the order of the way in: the way out plays them backwards, so the dome
            # goes from the drawn picture nearest the flight to the one that is nearly gone
            self.morph_frames = list(reversed(getattr(self, "shield_out_seq", None) or self.shield_off_frames))
        if getattr(self, "morph_frames", None):
            start_timer, self._morph_lead = 0.0, []
            if self.uses_shield:
                if shown_dome is not None:
                    self._morph_lead = lead_in(shown_dome, self.morph_frames[-1])
            else:
                n = len(self.morph_frames)
                if getattr(self, "morph_dir", 0) > 0:
                    # cancelled in the middle of the change: go back from the picture on show, not from the end
                    prog = min(1.0, self.morph_timer / self.morph_duration) if self.morph_duration > 0 else 0.0
                    start_timer = (n - 1 - min(n - 1, int(prog * n))) / float(n) * self.MORPH_OUT_SEC
                elif getattr(self, "phenix_frames", None):
                    shown = self.phenix_frames[int(self.phenix_anim_time * self.PHENIX_ANIM_FPS) % len(self.phenix_frames)]
                    self._morph_lead = lead_in(shown, self.morph_frames[-1])
            self.morph_dir = -1
            self.morph_timer = start_timer
            self.morph_duration = self.MORPH_OUT_SEC
            self.phenix_timer = 0.0
            if getattr(self, "sounds", None):
                self.sounds.play("phenix_end", x=self.x)
            if grant_invuln and self.alive and not self.dying:
                self.invulnerable = max(self.invulnerable, self.PHENIX_END_INVULN)
            return

        # No morph frames — instant end
        self.morph_dir = 0
        self.morph_timer = 0.0
        self.phenix_timer = 0.0
        self.phenix_duration = 0.0
        self.phenix_start_level = 0
        if self.phenix_saved_gauge is not None:
            self.phenix_gauge = self.phenix_saved_gauge
            self.phenix_saved_gauge = None
        else:
            self.phenix_gauge = float(self.phenix_min_gauge)
        if self.uses_shield:
            self.phenix_cooldown = float(getattr(self, "SHIELD_COOLDOWN", 5.0))
            self.phenix_gauge = 0.0
        else:
            self.phenix_cooldown = float(getattr(self, "PHENIX_COOLDOWN_SEC", 1.25))
        if getattr(self, "sounds", None):
            self.sounds.play("phenix_end", x=self.x)
        if grant_invuln and self.alive and not self.dying:
            self.invulnerable = max(self.invulnerable, self.PHENIX_END_INVULN)

    def cancel_phenix(self):
        """Manual early exit (B again) — keep remaining gauge."""
        if not self.is_phenix:
            return False
        if getattr(self, "_special_lock", 0) > 0:
            return False  # same key hold / key-repeat must not cut the form
        if getattr(self, "morph_dir", 0) < 0:
            return False  # already exiting
        self.end_phenix(grant_invuln=True, keep_gauge=True)
        return True


    def register_valid_hit(self):
        """Body/core kill — +1 gauge (cap 10) and +1 combo_streak (Sans faute)."""
        if self.is_phenix or self.uses_shield:
            return  # no refill during form
        before = float(self.phenix_gauge)
        self.phenix_gauge = min(10.0, before + 1.0)
        self.combo_streak = int(getattr(self, "combo_streak", 0) or 0) + 1
        if before < 10.0 and self.phenix_gauge >= 10.0 and not self.uses_shield:
            self.flag_gauge_max = True

    def blast_pose(self):
        """(angle, scale) of the hull as it is drawn: turned to the nose in the free missions (Asteroids, SpaceWar), and at half
        its size in SpaceWar; (None, 1.0) in the usual game."""
        angle = (-math.degrees(self.ast_angle) - 90.0) if getattr(self, "asteroid_mode", False) else None
        if getattr(self, "lander", None) is not None:
            return angle, self.lander.ship_scale()
        return angle, (0.5 if getattr(self, "sw_physics", False) else 1.0)

    def burn_by_guardian(self, blaze=False):
        """Destroy one life regardless of Shield, Phenix, blink or infinite-life cheats. `blaze`: the ship is hit by the fire
        bolt of a Guardian and dies in the flames (it burns, chars and falls apart in scattered ash, src/fire_death.py);
        otherwise the hull ends in the big blast of the SpaceWar level."""
        if not self.alive or self.dying or self.guardian_burn is not None:
            return False
        # Capture the visible hull/form before cancelling every defensive state.
        if blaze:
            from ship_burn import ShipBurn
            self.guardian_burn = ShipBurn(self)
        else:
            from ship_blast import ShipBlast
            self.guardian_burn = ShipBlast(self, *self.blast_pose())
        self.lives = max(0, self.lives - 1)
        self.just_lost_life = True
        self.dying = True
        self.death_timer = 0.0
        self.invulnerable = 0.0
        self.clear_wall_status()
        self.shots.clear()
        self.phenix_gauge = float(self.phenix_min_gauge)
        self.combo_streak = 0
        self.phenix_timer = self.phenix_duration = 0.0
        self.morph_dir = 0
        self.morph_timer = self.morph_duration = 0.0
        self._morph_lead = []
        self.phenix_saved_gauge = None
        self._special_lock = 0.0
        self.shield_flash = 0
        self.shield_punch = 0.0
        self.engine_intensity = 0.0
        if self.uses_shield:
            self.phenix_cooldown = self.SHIELD_COOLDOWN
        self.rumble(1.0, 1.0, 640)
        return True

    def hit(self):
        """Apply damage. Returns True if this hit started the death sequence."""
        # Phenix: immune to normal hits (bullets / dives). Hull/edge handled separately.
        if self.is_phenix:
            return False
        if self.invulnerable > 0 or not self.alive or self.dying:
            return False
        # Never carry wall slowdown / lightning into the next life
        self.clear_wall_status()
            
        if not self.infinite_lives:
            if not self.use_shared_lives:
                self.lives -= 1
            self.just_lost_life = True
        self.invulnerable = PLAYER_INVULN_TIME
        # Any life loss clears Phenix gauge / combo (novice keeps floor)
        self.phenix_gauge = float(self.phenix_min_gauge)
        self.combo_streak = 0
        self.phenix_timer = 0.0
        
        if self.lives <= 0 and not getattr(self, 'infinite_lives', False):
            self.lives = 0
            self.dying = True
            self.death_timer = 0.0
            self.invulnerable = 0.0
            self.rumble(1.0, 1.0, 640)
            return True
        self.rumble(0.85, 1.0, 360)
        return False

    def clear_wall_status(self):
        """Drop leftover edge lightning / slowdown so it cannot leak to next life or hot-seat swap."""
        self.slowdown_timer = 0.0
        self.edge_timer = 0.0
        self.edge_flash = 0.0
        self.edge_contact = False
        self.edge_death = False
        self.edge_side = 0

    def _get_white_image(self):
        if self._white_image is None:
            white = self.image.copy()
            white.fill((255, 255, 255, 0), special_flags=pygame.BLEND_RGB_MAX)
            self._white_image = white
        return self._white_image

    def boost_engines(self, dt, on, lateral=0.):
        """Flight up to the next stage: the jets grow to twice their length (`on`), and come back when it is over."""
        self.engine_burst = max(0.0, min(1.0, self.engine_burst + (5.0 * dt if on else -3.0 * dt)))
        # Exact critically damped spring about the nose-tail axis. Keep the angular
        # velocity through reversals and level out during automatic climbs.
        target = self.BANK_DEGREES * max(-1., min(1., lateral))
        delta = self.bank_angle - target
        omega = 20.
        decay = math.exp(-omega * dt)
        drift = (self._bank_rate + omega * delta) * dt
        self.bank_angle = target + (delta + drift) * decay
        self._bank_rate = (self._bank_rate - omega * drift) * decay
        if abs(self.bank_angle-target) < .035 and abs(self._bank_rate) < 1.:
            self.bank_angle, self._bank_rate = target, 0.

    @property
    def roll(self):
        # Half-degree bins share projected sprites across pilots and frames.
        return 0. if self.dying else round(self.bank_angle*2)*.5

    def _prepare_engines(self):
        """Have the pictures of the jets of this hull (and of the Phenix, for the Phoenix) ready: nothing is made mid-mission."""
        try:
            engine_flame.prepare("shield" if self.uses_shield else "phoenix", self.palette)
            if not self.uses_shield:
                engine_flame.prepare("phenix", self.palette)
        except Exception:
            log_exc("player._prepare_engines")

    def _engine_plan(self):
        """What the engines show now: (kind of jet, [(x, y) of each nozzle from the middle of the ship], size of the jets)."""
        if self.uses_shield:
            kind, spec = "shield", engine_flame.NOZZLES["shield"]
            return None if self.is_phenix else (kind, list(zip(spec["xs"], spec["ys"])), 1.0)
        hull, phenix = engine_flame.NOZZLES["phoenix"], engine_flame.NOZZLES["phenix"]
        if not self.is_phenix:
            return "phoenix", list(zip(hull["xs"], hull["ys"])), 1.0
        if getattr(self, "morph_dir", 0) == 0:
            return "phenix", list(zip(phenix["xs"], phenix["ys"])), 1.0
        # the change: the nozzles and the jets go from the hull's to the Phenix's
        prog = 0.0 if self.morph_duration <= 0 else min(1.0, self.morph_timer / self.morph_duration)
        f = prog if self.morph_dir > 0 else 1.0 - prog
        nozzles = [(a + (b - a) * f, c + (d - c) * f) for a, c, b, d in zip(hull["xs"], hull["ys"], phenix["xs"], phenix["ys"])]
        return "phenix", nozzles, hull["half"] / phenix["half"] + (1.0 - hull["half"] / phenix["half"]) * f

    def _draw_engines(self, surface, grow=1.0, thrust=None):
        """The jets of the engines, behind the hull. `grow` scales the ship (while it dies), `thrust` replaces the real one."""
        plan = self._engine_plan()
        if plan is None:
            return
        kind, nozzles, size = plan
        thrust_given = thrust
        if thrust is None:
            thrust = self.engine_intensity
            if thrust < engine_flame.SHOW_FROM:
                return                                           # engines off: no jets at all
            if kind == "phenix":
                thrust = max(thrust, 0.85)                       # the Phenix always burns hard
        # Match the sprite's pixel origin even at fractional flight speeds.
        cx, cy = int(self.x), int(self.y)
        for i, (nx, ny) in enumerate(nozzles):
            tx, ty, scale = flight_fx.nozzle(self.bank_model, self.roll, nx, ny)
            engine_flame.draw(surface, kind, self.palette, cx + tx * grow, cy + ty * grow, thrust,
                              self.engine_time, engine=i, size=size * grow * scale,
                              burst=self.engine_burst if thrust_given is None else 0.0)

    def _draw_edge_lightning(self, surface):
        if self.edge_flash < 0.05 and not (self.dying and self.edge_death):
            return
        if self.dying and not self.edge_death:
            return
        
        intensity = max(self.edge_flash, 0.85 if (self.dying and self.edge_death) else 0.0)
        side = self.edge_side or self.last_edge_side
        cx, cy = self.x, self.y
        num_arcs = 3 + int(intensity * 5)
        
        for i in range(num_arcs):
            angle = random.uniform(0, math.pi * 2)
            dist = random.uniform(18, 38 + intensity * 20)
            x1 = cx + math.cos(angle) * 12
            y1 = cy + math.sin(angle) * 10
            x2 = cx + math.cos(angle) * dist
            y2 = cy + math.sin(angle) * dist * 0.7
            
            points = [(x1, y1)]
            steps = random.randint(3, 5)
            for s in range(1, steps):
                t = s / steps
                mx = x1 + (x2 - x1) * t + random.uniform(-8, 8)
                my = y1 + (y2 - y1) * t + random.uniform(-6, 6)
                points.append((mx, my))
            points.append((x2, y2))
            
            if random.random() > intensity * 0.7:
                continue
            
            color = (200, 230, 255) if random.random() < 0.4 else (80, 160, 255)
            width = 2 if color[0] > 150 else 1
            pygame.draw.lines(surface, color, False, points, width)
        
        if random.random() < intensity * 0.35:
            r = int(22 + intensity * 18 + random.uniform(-4, 4))
            pygame.draw.circle(surface, (120, 190, 255), (int(cx), int(cy)), r, 1)
        
        if side != 0:
            wall_x = 8 if side < 0 else BASE_WIDTH - 8
            for _ in range(2):
                y_off = random.uniform(-25, 25)
                points = [
                    (cx + side * 15, cy + y_off * 0.3),
                    (cx + side * 25 + random.uniform(-5, 5), cy + y_off * 0.6),
                    (wall_x, cy + y_off + random.uniform(-8, 8)),
                ]
                pygame.draw.lines(surface, (150, 210, 255), False, points, 1)

    def draw(self, surface):
        if not self.alive:
            return
        if self.guardian_burn is not None:
            # (the SpaceWar level: the dust turns with the nose of the ship)
            self.guardian_burn.draw(surface, *self.blast_pose())
            return
        if self.blast_hide > 0:                  # (the hull is in the blast of game._ship_boom: the ship is not drawn)
            return
        if self.asteroid_mode:
            self._draw_asteroid(surface)
            return
        
        # Death disappearance
        if self.dying:
            t = self.death_timer / self.DEATH_DURATION
            alpha = max(0, int(255 * (1.0 - t)))
            scale = 1.0 + 0.45 * t
            
            if t < 0.5:                                          # dying engine sputter: the jets die down, behind the hull
                self._draw_engines(surface, grow=scale, thrust=0.6 * (1.0 - t))
            img = self._get_white_image() if (self.death_flash and t < 0.55) else self.image
            w = max(1, int(self.width * scale))
            h = max(1, int(self.height * scale))
            scaled = pygame.transform.smoothscale(img, (w, h))
            scaled.set_alpha(alpha)
            surface.blit(scaled, (int(self.x - w // 2), int(self.y - h // 2)))
            
            if self.edge_death:
                self._draw_edge_lightning(surface)
            return
        
        # Blink when invulnerable
        if self.invulnerable > 0 and int(self.invulnerable * 12) % 2 == 0:
            return
        
        punch = 3 if float(getattr(self, "shield_punch", 0.0) or 0.0) > 0 else 0
        flash = int(getattr(self, "shield_flash", 0) or 0) > 0
        if self.lander is None:
            self._draw_engines(surface)
        elif self.lander.phase == "flying":
            # Keep the exhaust above the landing deck on final approach.
            clip = surface.get_clip()
            floor = int(self.y + self.lander.terrain.ground(self.lander.x) - self.lander.y)
            try:
                surface.set_clip(clip.clip((0, 0, surface.get_width(), max(0, floor))))
                self._draw_engines(surface)
            finally:
                surface.set_clip(clip)

        def _blit_ship_layer(img, extra=0, do_flash=False):
            if img is None:
                return
            iw, ih = img.get_width(), img.get_height()
            if extra:
                spr = pygame.transform.smoothscale(img, (iw + extra * 2, ih + extra * 2))
            else:
                spr = img
            pos = spr.get_rect(center=center).topleft
            surface.blit(spr, pos)
            if do_flash:
                glow = spr.copy()
                glow.fill((255, 255, 255, 210), special_flags=pygame.BLEND_RGBA_MULT)
                surface.blit(glow, pos, special_flags=pygame.BLEND_ADD)

        center = (int(self.x), int(self.y))
        morph_frames = getattr(self, "morph_frames", None) or []
        morph_dir = getattr(self, "morph_dir", 0)
        if morph_dir != 0 and morph_frames:
            n = len(morph_frames)
            prog = 0.0 if self.morph_duration <= 0 else min(1.0, self.morph_timer / self.morph_duration)
            # every picture gets its turn: the first is the ship (or no dome), the last the first picture of the
            # flight (or of the dome); the way back opens with the pictures that join the one on show to it
            lead = self._morph_lead if morph_dir < 0 else []
            k = min(len(lead) + n - 1, int(prog * (len(lead) + n)))
            idx = int(prog * n) if morph_dir > 0 else n - 1 - (k - len(lead))
            idx = max(0, min(n - 1, idx))
            img = lead[k] if lead and k < len(lead) else morph_frames[idx]
            step = idx / max(1, n-1)
        elif self.is_phenix and getattr(self, "phenix_frames", None):
            n = len(self.phenix_frames)
            idx = int(self.phenix_anim_time * self.PHENIX_ANIM_FPS) % n
            img = self.phenix_frames[idx]
            step = 1.0
        else:
            img = None

        if img is not None and self.uses_shield:
            _blit_ship_layer(flight_fx.rolled(self.image, self.bank_model, self.roll), punch, flash)
            _blit_ship_layer(img, punch, flash)
            flight_fx.dome(surface, center, img, self.engine_time, self.shield_punch, self.shield_bearing)
        elif img is not None:
            img = flight_fx.rolled(img, self.bank_model, self.roll)
            _blit_ship_layer(img)
            flight_fx.phoenix(surface, center, img, self.palette == "blue", step)
        else:
            _blit_ship_layer(flight_fx.rolled(self.image, self.bank_model, self.roll))

        self._draw_edge_lightning(surface)
        self.shield_flash = 0

        for shot in self.shots:
            bx, by = int(shot["x"]), int(shot["y"])
            if shot.get("flame"):
                pal = getattr(self, "palette", "argent")
                tip = {"blue": (55, 145, 255), "gold": (255, 190, 45)}.get(pal, (255, 102, 24))
                combat_fx.lance(surface, bx, by, tip, flame=True)
            elif shot.get("module") and getattr(self, "gun_colours", None):
                combat_fx.lance(surface, bx, by, self.gun_colours[0])
            else:
                pal = getattr(self, "palette", "argent")
                tip = {
                    "blue": (120, 170, 255),
                    "gold": (255, 200, 90),
                    "red": (255, 120, 110),
                    "green": (120, 255, 150),
                    "violet": (210, 130, 255),
                    "argent": (210, 220, 235),
                }.get(pal, (180, 220, 255))
                combat_fx.lance(surface, bx, by, tip)

    def get_bullet_rects(self):
        """List of (index, rect) for active shots."""
        if self.dying:
            return []
        out = []
        for i, shot in enumerate(self.shots):
            bx, by = shot["x"], shot["y"]
            prev = shot.get("prev_y", by)
            top = min(float(prev), float(by))
            h = max(16.0, abs(float(prev) - float(by)) + 16.0)
            pad = 5 if shot.get("flame") else 4
            out.append((i, pygame.Rect(int(bx) - pad, int(top), pad * 2, int(h))))
        return out

    @property
    def bullet(self):
        """Compat: truthy if any shot on screen (attract AI, etc.)."""
        return self.shots[0] if self.shots else None

    def get_hitbox(self):
        if self.dying or not self.alive:
            return pygame.Rect(0, 0, 0, 0)
        if self.uses_shield and self.is_phenix:
            # Dome matches loop FX (96x128), inset so the outer glow is not solid
            dw = int(getattr(self, "shield_dome_w", 96) * 0.84)
            dh = int(getattr(self, "shield_dome_h", 128) * 0.80)
            dw = max(self.hitbox_w + 8, dw)
            dh = max(self.hitbox_h + 8, dh)
            return pygame.Rect(
                int(self.x - dw // 2),
                int(self.y - dh // 2),
                dw, dh,
            )
        return pygame.Rect(
            int(self.x - self.hitbox_w // 2),
            int(self.y - self.hitbox_h // 2),
            self.hitbox_w,
            self.hitbox_h
        )
