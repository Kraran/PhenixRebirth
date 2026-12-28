import random

import pygame
import pytest

from starfield import BlackHole, Nebula, Starfield


@pytest.fixture(autouse=True)
def display():
    pygame.display.init()
    if not pygame.display.get_surface():
        pygame.display.set_mode((64, 64))
    state = random.getstate()
    yield
    random.setstate(state)


def test_random_discs():
    random.seed(921)
    discs = [BlackHole() for _ in range(1000)]
    assert dict(zip(BlackHole.NAMES, BlackHole.WEIGHTS)) == dict(amber=45, azure=30, eclipse=25)
    for name in BlackHole.NAMES:
        group = [d for d in discs if d.name == name]
        assert len({d.angle for d in group}) > 100
        assert all(.92 <= d.scale <= 1.18 and .92 <= d.rate <= 1.08 for d in group)


@pytest.mark.parametrize("name", BlackHole.NAMES)
def test_opaque_shadow_and_animation(name, monkeypatch):
    monkeypatch.setattr(random, "choices", lambda *a, **k: [name])
    n = Nebula("galaxy_blackhole.png")
    n.x, n.y = 640, 360
    h = n.hole
    assert len(h.movie) == 180
    assert h.movie.archive.testzip() is None
    h.rate = 1
    dst = pygame.Surface((1280,720))
    def frame(t):
        n._anim = t
        dst.fill("white")
        n.draw(dst)
        assert max(dst.get_at((640,360))[:3]) < 4
        return pygame.image.tobytes(n.image,"RGBA")
    start = frame(0)
    assert frame(1/60) == start
    assert frame(1/30) != start
    assert frame(6) == start


def test_lens_moves_stars_only_in_the_render():
    sf = Starfield()
    sf.nebula = n = Nebula("galaxy_blackhole.png")
    n.x,n.y = 640,360
    radius = n.hole.radius
    screen = pygame.Surface((1280,720))
    star = pygame.Surface((1,1))
    star.fill("white")
    draw = n.hole.star_blitter(screen,n.x,n.y)
    draw(star,(12,10))
    assert screen.get_at((12,10))[:3] == (255,255,255)
    draw(star,(645,360))
    assert screen.get_at((645,360))[:3] == (0,0,0)
    assert screen.get_at((round(642.5 + radius*1.32),360)).r > 0
    stars = [(s.x,s.y) for s in sf.stars]
    sf.draw(screen)
    assert stars == [(s.x,s.y) for s in sf.stars]
    assert max(screen.get_at((640,360))[:3]) < 4


def test_missing_film_keeps_original_sprite(monkeypatch):
    monkeypatch.setattr(BlackHole, "_films", dict.fromkeys(BlackHole.NAMES))
    n = Nebula("galaxy_blackhole.png")
    assert n.hole is None and n.image.get_width() > 0
