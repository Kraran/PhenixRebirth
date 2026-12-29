"""Visual time, material impacts and isolation of the Space War planets."""
import math
import random

import pygame
import pytest

import spacewar as sw
import spacewar_giants as giants


@pytest.fixture(scope="module", autouse=True)
def screen():
    pygame.init()
    if pygame.display.get_surface() is None:
        pygame.display.set_mode((64, 64))


@pytest.mark.parametrize("key", sw.PLANET_KEYS)
def test_cloud_loop_and_limb_impact(key):
    old = sw.PLANET
    sw.set_planet(key)
    try:
        world = giants.warm(key)
        assert world.radius == sw.STAR_R
        canvas = pygame.Surface((384, 256))
        center = canvas.get_rect().center

        def pixels(time, impact=None):
            canvas.fill("black")
            world.draw(canvas, center, time, impact)
            return pygame.image.tobytes(canvas, "RGB")

        assert pixels(0) != pixels(1/60)
        assert pixels(0) == pixels(.000001)
        assert pixels(0) == pixels(.0)  # paused
        def cloud(time):
            world.clouds.draw(canvas, center, time/giants.PERIOD[key])
            return pygame.image.tobytes(world.clouds.buffer, "RGB")
        assert cloud(0) != cloud(1/60)
        assert cloud(giants.PERIOD[key]) == cloud(0)
        assert cloud(giants.PERIOD[key] - .000001) == cloud(0)
        assert (world.rings is not None) == (key == "saturn")

        form = sw.SpaceWarFormation(rng=random.Random(12))
        form.time = 3.0
        form.rock = sw.SpaceRock(sw.CX, sw.CY-sw.STAR_R, 0, 100, form.rng)
        form.break_rock(on_star=True)
        assert form.planet_impact == (3, -math.pi/2)
        state = form.rng.getstate()
        clean = pixels(3.21)
        impact = pixels(3.21, form.planet_impact)
        assert clean != impact == pixels(3.21, form.planet_impact)
        assert pixels(4.1) == pixels(4.1, form.planet_impact)
        assert state == form.rng.getstate()
        form.start_level(1)
        assert form.planet_impact is None
        form.rock = sw.SpaceRock(10, 10, 0, 10, form.rng)
        form.break_rock()
        assert form.planet_impact is None
    finally:
        sw.set_planet(old)
