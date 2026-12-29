"""Spectre equipment fires in the actual stage 5 collision and draw paths."""
import random

import pygame

import antimatter
import braise
from test_smoke import run  # noqa: F401
import update_play


def _stage(game):
    game.play_mode = 'solo'
    game._begin_run()
    game.stage = 5
    game._setup_stage(5)
    game.stage_transition = None
    return game.boss_saucer


def test_each_equipment_burns_once_and_tracks_the_saucer(run):
    g = run.game
    boss = _stage(g)
    assert braise.sheet('smoke') is not None
    for target in boss.decorations:
        g.player.shots = [dict(x=target.x, y=target.y-8, resolved=False, flame=False)]
        update_play.player_bullets_vs_enemies(g)
        assert not target.alive
        assert boss.fires[-1].kind == target.kind
        assert not g.explosions[-1].tongues
    assert len(boss.fires) == 8
    assert {f.kind for f in boss.fires} == set(braise.MOUNTS)
    boss.update(.35)
    boss.draw_body(g.game_surface)
    state = random.getstate()
    frames = set()
    for f in boss.fires:
        assert f.anchor and boss.titane.base.get_at(f.anchor).a > 128
        a, b = pygame.Surface((1280,720)), pygame.Surface((1280,720))
        f.draw(a, boss.titane, 220, 100, boss.time)
        f.draw(b, boss.titane, 231, 103, boss.time)
        def patch(surface, dx, dy):
            x, y = f.anchor
            tile = surface.subsurface((dx+x-72, dy+y-124, 144, 160))
            return pygame.image.tobytes(tile, "RGB")
        first = patch(a, 220, 100)
        assert any(first) and first == patch(b, 231, 103)
        frames.add(first)
    assert len(frames) == 4
    assert random.getstate() == state
    for _ in range(153):
        boss.update(1/60)
    assert not boss.fires


def test_antimatter_reanchors_the_fire_to_surviving_metal(run):
    g = run.game
    boss = _stage(g)
    port = boss._ports[0]
    antimatter._blast_saucer(g, boss, port.x, port.y)
    assert any(f.kind == 'port' for f in boss.fires)
    boss.draw_body(g.game_surface)
    fire = next(f for f in boss.fires if f.kind == 'port')
    assert fire.anchor is not None
    old = fire.anchor
    for plate in boss.titane.plates:
        if plate.local.collidepoint(old):
            plate.alive = False
    boss._invalidate_cells()
    boss.draw_body(g.game_surface)
    assert fire.anchor != old
    if fire.anchor is not None:
        assert boss.titane.base.get_at(fire.anchor).a > 128
