import random

import pygame
import pytest

from starfield import Comet
from scramble_view import comet_frames


def test_random_appearance_and_scale():
    state = random.getstate()
    try:
        random.seed(765)
        samples = [Comet() for _ in range(80)]
        assert {c.variant for c in samples} == {"boreal", "ice"}
        assert all(c.frames is not Comet._load("solar") for c in samples)
        for variant in Comet.VARIANTS:
            scales = {c.scale for c in samples if c.variant == variant}
            assert 0.72 <= min(scales) < 0.76 < 0.91 < max(scales) <= 0.95
    finally:
        random.setstate(state)


@pytest.mark.parametrize("name", Comet.VARIANTS)
def test_comet_loop(name, monkeypatch):
    monkeypatch.setattr(random, "choice", lambda options: name)
    comet = Comet()
    assert comet.frames is Comet._load(name)
    assert len(comet.frames) == 120
    screen = pygame.Surface((1280, 720))
    comet.x = comet.y = 0
    comet.vx = comet.vy = 0
    for i in range(241):
        comet.draw(screen)
        assert comet._last_frame == i // 2 % 120
        comet.update(1 / 60)
    assert comet._image.get_size() == (int(480 * comet.scale), int(270 * comet.scale))


@pytest.mark.parametrize("down,right", [(True, True), (True, False), (False, True), (False, False)])
def test_raid_uses_solar_at_collision_point(down, right):
    frames, (x, y) = comet_frames(down, right)
    assert len(frames) == 120
    for pic in frames[::15]:
        r, g, b, a = pic.get_at((round(x + (10 if right else -10)), round(y)))
        assert a > 175 and r > b
