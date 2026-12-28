"""Rendering effects must be repeatable and independent of simulation randomness."""
import random

import pygame
import pytest

from explosion import Explosion


@pytest.mark.parametrize("kind", ["enemy", "bullet", "flame", "shield", "gameover", "electric",
                                  "collision", "edge", "dust", "hull"])
def test_burst_is_repeatable_at_screen_edge(kind):
    burst = Explosion(5, 6, "enemy" if kind == "hull" else kind)
    burst.hull_fragment = kind == "hull"
    burst.update(.07)
    state = random.getstate()
    def draw():
        surface = pygame.Surface((160, 120))
        burst.draw(surface)
        return pygame.image.tostring(surface, "RGB")
    pixels = draw()
    assert any(pixels)
    assert pixels == draw()
    assert random.getstate() == state
    burst.update(3)
    assert not any(draw())
