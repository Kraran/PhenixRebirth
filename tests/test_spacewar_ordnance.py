"""Visual regressions for the Space War launch, coast and impact effects."""
import random
from types import SimpleNamespace

import pygame
import pytest

import antimatter
import spacewar as sw
import spacewar_ordnance as fx
from settings import BASE_HEIGHT, BASE_WIDTH


@pytest.fixture(scope="module", autouse=True)
def screen():
    pygame.init()
    if not pygame.display.get_surface():
        pygame.display.set_mode((64, 64))


def test_torpedo_assignment_and_flight():
    models = []
    for owner in ("player", SimpleNamespace(kind=1), SimpleNamespace(kind=2), SimpleNamespace(kind=sw.SAUCER)):
        shot = sw.Torpedo(100, 50, 180, 0, owner)
        models.append(shot.model)
    assert models == [fx.LANCE, fx.RUBY, fx.AMBER, fx.FULGUR]
    images = set()
    for model in models + [fx.OMEGA]:
        canvas = pygame.Surface((200, 100))
        frames = set()
        for i in range(60):
            canvas.fill("black")
            shot.age = i/60
            fx.draw_shot(canvas, shot, model, (120, 213, 255))
            frames.add(pygame.image.tobytes(canvas, "RGB"))
        assert len(frames) >= 20
        images.add(pygame.image.tobytes(canvas, "RGB"))
    assert len(images) == 5


def test_only_lance_wraps_its_trail():
    canvas = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
    for model in (fx.LANCE, fx.OMEGA, fx.FULGUR, fx.AMBER, fx.RUBY):
        canvas.fill("black")
        shot = sw.Torpedo(1, 200, 300, 0, "player")
        shot.age = .35
        fx.draw_shot(canvas, shot, model, (255, 190, 130))
        assert (sum(canvas.get_at((BASE_WIDTH-10, 200))[:3]) > 0) == (model == fx.LANCE)


@pytest.mark.parametrize("model", range(5))
def test_lifetimes_and_flash_colors(model):
    canvas = pygame.Surface((300, 300))
    state = random.getstate()
    for target, length in fx.DURATION.items():
        events = fx.Effects()
        events.add(0, SimpleNamespace(x=150, y=150), target, model)
        for i in range(round(60*length)):
            events.draw(canvas, i/60)
        events.update(length)
        assert not events.events
    assert random.getstate() == state


def test_omega_expires_like_the_standard_blast():
    blast = antimatter.Blast(250, 250, antimatter.BLAST_RADIUS, omega=True)
    canvas = pygame.Surface((500, 500))
    for i in range(91):
        canvas.fill("black")
        blast.draw(canvas)
        blast.update(1/60)
    assert blast.is_finished()
    canvas.fill("black")
    blast.draw(canvas)
    assert pygame.transform.average_color(canvas)[:3] == (0, 0, 0)
