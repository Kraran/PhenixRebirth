"""Animated background asteroids and their still-image fallbacks."""
import random

import pygame
import pytest

import starfield
from starfield import ANIMATED, Planet, Starfield
from test_smoke import run  # noqa: F401  (fixture)

DINK = "asteroid_dinkinesh.png"
PALLAS = "asteroid_pallas.png"


@pytest.fixture
def only(monkeypatch):
    """Planets that can only be this rock (and no cache left from another test)."""
    def pick(filename):
        monkeypatch.setattr(starfield, "PLANET_FILES", [filename])
        monkeypatch.setattr(Planet, "_cache", {})
        return Planet()
    return pick


def test_the_film_file_holds_exactly_the_announced_cells(run):
    info = ANIMATED[DINK]
    Planet._cache.clear()
    film = Planet._load_film(DINK)
    assert len(film) == info["frames"] == 1440
    assert film[0].get_size() == (168,120)
    assert film.archive.testzip() is None


def test_a_dinkinesh_rock_has_its_film_and_keeps_the_size_of_the_still(run, only):
    for _ in range(20):
        p = only(DINK)
        assert p.film is not None and len(p.film) == ANIMATED[DINK]["frames"]
        # the still scaled to 28..72 px; the cell is a little bigger (it holds the path of the moon)
        assert 28 * 1.5 <= p.h <= 72 * 1.8
        assert (p.w, p.h) == p._cell().get_size()


def test_the_cells_have_a_transparent_background_and_a_rock(run, only):
    p = only(DINK)
    for i in (0, 360, 720, 1080):
        cell = p.film[i]
        assert cell.get_at((0, 0)).a == 0
        opaque = sum(1 for x in range(0, cell.get_width(), 3) for y in range(0, cell.get_height(), 3)
                     if cell.get_at((x, y)).a == 255)
        assert opaque > 100


@pytest.mark.parametrize("name,period", [(DINK, 48), (PALLAS, 24)])
def test_one_turn_is_slow_and_comes_back_to_where_it_began(run, only, name, period):
    info = ANIMATED[name]
    p = only(name)
    start = p._cell()
    step = info["period"] / info["frames"]
    assert info["period"] == period and step == pytest.approx(1/30)
    for i in range(info["frames"]):
        frame = p._cell()
        assert p._last_cell == (p.first_cell+i) % info["frames"]
        p.update(step/2)
        assert p._cell() is frame
        p.update(step/2)
    assert pygame.image.tobytes(p._cell(), "RGBA") == pygame.image.tobytes(start, "RGBA")


def test_the_picture_changes_thirty_times_a_second(run, only):
    p = only(DINK)
    changes, last = 0, id(p._cell())
    for _ in range(60 * 10):                                          # ten seconds at 60 fps
        p.update(1 / 60)
        p.y = -500                                                   # stay alive and out of the way
        now = id(p._cell())
        changes += now != last
        last = now
    assert changes == 300


def test_a_cell_is_scaled_once_and_then_kept(run, only):
    p = only(DINK)
    p.t = 5.0
    assert p._cell() is p._cell()


def test_two_rocks_do_not_turn_in_step(run, only):
    firsts = set()
    for _ in range(12):
        p = only(DINK)
        firsts.add(p.first_cell)
    assert len(firsts) > 3


def test_turning_and_drawing_do_not_touch_the_random_numbers(run, only):
    p = only(DINK)
    state = random.getstate()
    surf = pygame.Surface((1280, 720))
    for _ in range(300):
        p.update(1 / 30)
        p.y = 300
        p.draw(surf)
    assert random.getstate() == state


def test_the_flipped_rock_flips_every_cell(run, only):
    for _ in range(40):
        p = only(DINK)
        if p.flipped:
            break
    else:
        pytest.skip("no flipped rock in 40 draws")
    p.t = 10.0
    cell = p._cell()
    plain = pygame.transform.smoothscale(p.film[(p.first_cell + int(10.0 / ANIMATED[DINK]["period"] * len(p.film))) % len(p.film)], (p.w, p.h))
    assert pygame.image.tobytes(cell, "RGBA") == pygame.image.tobytes(pygame.transform.flip(plain, True, False), "RGBA")


def test_pallas_rotates_without_clipping(run, only):
    p = only(PALLAS)
    assert len(p.film) == 720
    for i in (0, 180, 360, 540):
        bounds = p.film[i].get_bounding_rect()
        assert 0 < bounds.left < bounds.right < 192
        assert 0 < bounds.top < bounds.bottom < 192
    assert pygame.image.tobytes(p.film[0], "RGBA") != pygame.image.tobytes(p.film[180], "RGBA")


def test_mars_stays_still(run, only):
    p = only("mars.png")
    assert p.film is None
    p.t = 20.0
    assert p._cell() is p.image


@pytest.mark.parametrize("name", [DINK, PALLAS])
def test_a_missing_film_file_falls_back_to_the_still(run, only, monkeypatch, name):
    monkeypatch.setitem(ANIMATED, name, dict(ANIMATED[name], archive="nothing_here.zip"))
    p = only(name)
    assert p.film is None and p._cell() is p.image


def test_the_whole_starfield_still_updates_and_draws(run):
    sf = Starfield()
    surf = pygame.Surface((1280, 720))
    for _ in range(120):
        sf.update(1 / 60, 640)
        sf.draw(surf)
