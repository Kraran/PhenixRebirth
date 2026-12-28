"""Regression checks for the shared sky renderer."""
import random

import pygame

import sky_light
import starfield
from settings import asset_path


def test_both_rings_fit_and_the_right_arc_is_continuous():
    source = pygame.image.load(asset_path("sprites", "planets", "fantasy_rings.png"))
    for span in (148, 180, 210):
        image = sky_light.world(source, 'fantasy_rings', span)
        pad = span//4
        alpha = pygame.surfarray.array_alpha(image)
        mask = pygame.mask.from_surface(image, 0)
        assert mask.connected_component().count() == mask.count()
        assert image.get_bounding_rect().width > span*.93
        assert image.get_bounding_rect().height > span*.93
        assert not alpha[:pad+1].any() and not alpha[-pad-1:].any()
        assert not alpha[:,:pad+1].any() and not alpha[:,-pad-1:].any()
        for y in range(round(151*span/430), round(181*span/430)):
            assert alpha[pad+round(.82*span):,pad+y].max() == 255


def test_dust_is_cached_and_does_not_change_game_randomness():
    state = random.getstate()
    tile = sky_light.dust(320, 180)
    assert tile is sky_light.dust(320, 180)
    assert random.getstate() == state
    assert 20 < pygame.surfarray.array3d(tile).max() < 200


def test_dust_follows_the_ship_and_stops_in_free_flight():
    pygame.display.init()
    if pygame.display.get_surface() is None:
        pygame.display.set_mode((64, 64))
    sky = starfield.Starfield()
    sky.set_free(True)
    sky.update(1/60, 400, player_y=300)
    origin = sky.sky_x, sky.sky_y
    sky.update(1/60, 400, player_y=300)
    assert (sky.sky_x, sky.sky_y) == origin
    sky.update(1/60, 310, player_y=200)
    assert 0 < sky.sky_x < 3 and 0 < sky.sky_y < 3
    sky.update(1/60, 400, player_y=300)
    assert (sky.sky_x, sky.sky_y) == origin


def test_planet_light_preserves_opacity_and_source():
    source = pygame.Surface((64, 64), pygame.SRCALPHA)
    pygame.draw.circle(source, (90, 90, 90), (32, 32), 30)
    lit = sky_light.world(source, 'earth', 80)
    assert source.get_at((8, 32)) == (90, 90, 90, 255)
    assert lit.get_at((0, 0)).a == 0
    assert lit.get_at((60, 60)).a == 255
    assert lit.get_at((22, 60)).b > lit.get_at((97, 60)).b

