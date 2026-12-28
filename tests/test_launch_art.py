import random

import pygame
import pytest

import launch_art


@pytest.mark.parametrize("direction", [-1, 1])
def test_sweep_only_adds_light_above_footer(direction):
    s = pygame.Surface((1280,720))
    s.fill((42,42,42))
    original = pygame.image.tostring(s, "RGB")
    for phase in (0., 1.):
        launch_art.sweep(s, direction, phase, 674)
        assert pygame.image.tostring(s, "RGB") == original
    launch_art.sweep(s, direction, .5, 674)
    pixels = pygame.surfarray.array3d(s)
    assert pixels.min() == 42 and pixels.max() > 42
    assert pixels[:,674:].max() == 42


def test_launch_does_not_consume_game_random_numbers():
    s = pygame.Surface((1280,720))
    seed = random.getstate()
    launch_art.orbit(s, 1., None)
    assert random.getstate() == seed


def test_intro_rail_advances_without_covering_the_center():
    s = pygame.Surface((1280,720))
    for p in (0., .5, 1.):
        s.fill((10,20,30))
        launch_art.cinema(s, p, None)
        assert s.get_at((640,360))[:3] == (10,20,30)
        assert s.get_at((155+round(970*p),709)).r > 140
