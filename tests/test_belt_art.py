"""Adventure belt rendering and material inheritance."""
import random
from types import SimpleNamespace
import pygame
import pytest
import asteroids as ast
import belt_art as art


@pytest.fixture(scope="module", autouse=True)
def screen():
    pygame.init()
    if not pygame.display.get_surface():
        pygame.display.set_mode((64,64))


@pytest.mark.parametrize('mission,weights', [
    ('ast_1', (70,15,15)), ('ast_2', (25,60,15)), ('ast_3', (20,20,60)),
    ('bonus_ast_endless', (34,33,33)),
])
def test_belt_weights_do_not_affect_flight(mission, weights):
    f = ast.AsteroidFormation(rng=random.Random(23), mission=mission, endless=mission.startswith('bonus'))
    assert f.weights == weights
    state = f.rng.getstate()
    sample = [f._family() for _ in range(20000)]
    for i, pct in enumerate(weights):
        assert abs(sample.count(i)/200 - pct) < 1.5
    assert f.rng.getstate() == state
    f._family = lambda: art.GIVRE
    f.new_wave()
    f.spawn_rock(None)
    assert all(r.family == art.GIVRE for r in f.rocks)


def test_all_models_turn_in_volume_without_clipping():
    art.warm()
    models = set()
    for family in range(3):
        for shape in range(3):
            for size, w in art.CELLS.items():
                frames = art.frames(family, shape, size)
                assert len(frames) == 240
                assert all(s.get_size() == (w,w) for s in frames)
                assert len({pygame.mask.from_surface(s).count() for s in frames[::30]}) >= 4
                if size == 3:
                    for s in frames:
                        assert s.get_rect().contains(s.get_bounding_rect().inflate(2,2))
                    models.add(pygame.image.tobytes(frames[0], 'RGB'))
    assert len(models) == 9


def test_material_channels_are_preserved_by_the_bake_and_downsampling():
    for size in art.CELLS:
        for variant in range(3):
            for family in (art.MAGMA, art.GIVRE):
                samples = art.frames(family, variant, size)[::30]
                colors = [pygame.transform.average_color(s, consider_alpha=True) for s in samples]
                warmth = sum(red-blue for red, green, blue, alpha in colors)
                assert warmth > 0 if family == art.MAGMA else warmth < 0


def test_fragmentation_and_effects():
    results = set()
    for family in range(3):
        f = ast.AsteroidFormation(rng=random.Random(1))
        points = []
        game = SimpleNamespace(sounds=SimpleNamespace(play=lambda *args, **kw: None),
                               player=None, _add_score=lambda ship, score: points.append(score))
        f.rocks.append(ast.Rock(3,150,150,10,10,f.rng,family=family))
        for size in (3,2,1):
            rock = f.rocks[-1]
            assert rock.size == size
            f.break_rock(game,rock)
            assert all(p.family == family for p in f.sparks + f.rocks)
        assert points == [10,20,40] and len(f.rocks) == 2
        f.rocks.clear()
        s = pygame.Surface((300,300))
        f.draw(s)
        results.add(pygame.image.tobytes(s,'RGB'))
    assert len(results) == 3
