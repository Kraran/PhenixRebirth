"""Exhaust and leaks remain continuous at different display frequencies."""
import random

import pygame
import pytest

import damage_smoke
import gyro
from test_gyro import _Game, _Ship


@pytest.mark.parametrize("fps", [30, 60, 120, 144])
def test_module_trail_is_continuous_then_fades(fps):
    pygame.init()
    pygame.display.set_mode((64, 64))
    ship, game = _Ship(), _Game()
    pair = gyro.Gyro("shield", 2, 2, ship)
    m = pair.modules[0]
    pair.hit(game, m, "shot")
    for i in range(fps//2):
        ship.x += 240/fps
        pair.update(game, ship, 1/fps)
    assert 24 <= len(pair.smoke) <= 25
    xs = [p[0] for p in pair.smoke]
    assert max(abs(b-a) for a,b in zip(xs,xs[1:])) < 6
    assert 0 <= m.x-5-xs[-1] < 6
    assert max(xs) < pair.modules[1].x
    pair.hit(game, m, "shot")
    for _ in range(fps):
        pair.update(game, ship, 1/fps)
    assert not pair.smoke


def test_smoke_draw_is_repeatable_and_does_not_consume_game_randomness():
    state = random.getstate()
    trail = [[40, 20, 0, 90, 0.2, .8, 6.7, 133]]
    def frame():
        s = pygame.Surface((80, 80), pygame.SRCALPHA)
        damage_smoke.draw(s, trail)
        return pygame.image.tobytes(s, "RGBA")
    first = frame()
    assert first == frame() and any(first)
    damage_smoke.advance(trail, .1)
    assert first != frame()
    assert state == random.getstate()
