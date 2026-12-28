"""Regression checks for the ship's local lighting."""
import math
import random

import pygame

import flight_fx


def test_dome_impact_follows_the_contact_side_and_leaves_the_frame_untouched():
    frame = pygame.Surface((96, 128), pygame.SRCALPHA)
    frame.fill((70, 165, 250, 90))
    original = pygame.image.tostring(frame, "RGBA")

    def render(bearing, hit):
        canvas = pygame.Surface((160, 160))
        flight_fx.dome(canvas, (80, 80), frame, 1.25, hit, bearing)
        return pygame.surfarray.array3d(canvas).astype(int)

    plain = render(0, 0)
    left = render(math.pi, .08) - plain
    right = render(0, .08) - plain
    assert left[:80].sum() > 0 and not left[80:].any()
    assert right[80:].sum() > 0 and not right[:80].any()
    assert pygame.image.tostring(frame, "RGBA") == original


def test_dome_does_not_light_a_hidden_frame():
    canvas = pygame.Surface((160, 160))
    flight_fx.dome(canvas, (80, 80), pygame.Surface((96, 128), pygame.SRCALPHA), 0, .1, 0)
    assert not pygame.surfarray.array3d(canvas).any()


def test_flight_light_is_stable_on_pause_and_uses_no_game_randomness():
    frame = pygame.Surface((100, 120), pygame.SRCALPHA)
    pygame.draw.circle(frame, (255, 180, 90), (50, 60), 17)
    state = random.getstate()

    def render(step):
        canvas = pygame.Surface((240, 240))
        flight_fx.phoenix(canvas, (120, 120), frame, False, step)
        return pygame.image.tostring(canvas, "RGB")

    assert render(.5) == render(.5) != render(.8)
    assert not any(render(0))
    assert random.getstate() == state
