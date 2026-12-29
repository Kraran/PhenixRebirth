"""Spectre in the asteroid belts, paint missions and Space War."""
import random

import pygame
import pytest

import asteroids as ast
import spectre_mini as mini
from test_bonus_asteroids import _launch
from test_smoke import run  # noqa: F401


def test_spectre_assets_and_legacy_saucer_are_distinct(run):
    mini.warm()
    assert len(mini.hull()) == 192 and len(mini.cannon()) == 46
    assert len(mini.breakup()) == 72
    for frames in (mini.hull(), mini.cannon(), mini.breakup()):
        assert len({pygame.image.tobytes(s, 'RGBA') for s in frames}) > 20
    assert mini.hull()[0].get_bounding_rect(128).width in range(98, 103)
    assert ast.saucer_frame(.4).get_width() == 117
    assert mini.breakup()[-1].get_bounding_rect(40).width == 0


@pytest.mark.parametrize('period', (1.5, 1.5/1.4, .25, .06))
def test_charge_and_flash_follow_actual_shot(period):
    v = mini.Spectre(170)
    assert v.gun_index(1.2) == 0
    assert v.gun_index(.01) > 30
    v.fired(period)
    assert v.gun_index(period) == 33
    v.advance(period*.4, 0)
    assert v.gun_index(period*.6) < 33
    assert v.gun_index(.01*period) > 30


def test_bank_is_smooth_and_returns_to_level_at_the_screen_edge():
    s = ast.Saucer(True, random.Random(1), y=68)
    s.vy = -110
    s.update(1/60, random.Random(2))
    start = s.visual.bank
    assert 0 < start < 6
    for _ in range(50):
        s.update(1/60, random.Random(2))
    assert s.y == 60 and abs(s.visual.bank) < .02


def test_twins_animate_independently_and_leave_noncolliding_wrecks(run):
    _launch(run)
    g = run.game
    run.frames(2)
    f = g.formation
    f.level = 5
    a,b = f.send_saucers()
    a.x, b.x = 280, 1000
    a.fire_in, b.fire_in = .001, .36
    run.frames(1)
    assert a.visual.recoil > 0 and b.visual.recoil == 0
    score = g.score
    f.blow_saucer(g, a)
    f.blow_saucer(g, a)
    assert f.saucers == [b] and len(f.wrecks) == 1
    f.blow_saucer(g, b)
    assert not f.saucers and len(f.wrecks) == 2
    assert g.score == score + 2 * ast.SAUCER_POINTS
    g.player.invulnerable = 5
    run.frames(75)
    assert not f.wrecks


def test_paint_spectre_signals_the_grid_volley_and_breaks_up_once(run):
    import invaders as inv
    from test_invaders import _playing
    g, f = _playing(run)
    m = f.mothership = inv.Mothership(1)
    m.x = 450
    f.shot_timer = .03
    run.frames(1)
    assert 0 < m.signal_in < .03 and not m.visual.recoil
    run.frames(1)
    assert m.visual.recoil > 0 and len(f.bullets) == 1
    assert f.bullets[0].owner_id in {id(e) for e in f.enemies}
    assert f.mothership_hit(m.x) == 1000
    assert f.mothership_hit(m.x) == 0 and not m.get_hitbox()
    run.frames(25)
    assert f.mothership is None and f.wreck is not None
    run.frames(50)
    assert f.wreck is None


def test_orbital_spectre_recoils_and_wraps_its_fragments(run):
    import spacewar as sw
    from test_bonus_spacewar import _launch as launch_space
    launch_space(run)
    run.frames(2)
    g = run.game
    f = g.formation
    f.start_level(5, g.player)
    b = next(b for b in f.birds if b.kind == sw.SAUCER)
    b.think = lambda dt, target: (0, False, True)
    b.x, b.y, b.ast_vx, b.ast_vy = 1, 200, 0, 50
    b.ast_angle = 0.0  # Aim into the screen. A torpedo fired off the left edge disappears immediately.
    run.frames(1)
    assert b.visual.bank and b.visual.recoil and any(t.owner is b for t in f.torpedoes)
    for _ in range(sw.SAUCER_HP - 1):
        sw._hurt_bird(g, f, b)
        assert b.hit and not f.wrecks
    sw._hurt_bird(g, f, b)
    sw._kill_bird(g, f, b)
    assert len(f.wrecks) == 1 and not b.alive
    canvas = pygame.Surface((1280, 720), pygame.SRCALPHA)
    f.wrecks[0].draw(canvas, f.time + .12, ast._blit_wrapped)
    assert canvas.get_bounding_rect(40).width == 1280
    run.frames(75)
    assert not f.wrecks
