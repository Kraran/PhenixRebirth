"""Use the real presenter on an offscreen display with a known playfield."""
import random

import pygame
import pytest

import bezel_art
from game import Game


@pytest.fixture
def game():
    pygame.init()
    pygame.display.set_mode((64,64))
    g = Game.__new__(Game)
    g.game_surface = pygame.Surface((1280,720)).convert()
    g.game_surface.fill((87, 190, 43))
    g.display_mode = "fullscreen"
    g._gpu_backend = "cpu"
    g.bezel_style = "phoenix"
    yield g
    g._close_cabinet()


@pytest.mark.parametrize("style", bezel_art.THEMES)
def test_motion_is_confined_to_glass_and_stops_with_the_bezel(game, style, monkeypatch):
    class Clip:
        failed = False
        closed = False

        def __init__(self, path, size):
            assert path.endswith(f"bezel_{style}.mp4")
            self.surface = pygame.Surface(size)

        def pump(self, t):
            self.surface.fill("white" if t else "black")
            return True

        def close(self):
            self.closed = True

    monkeypatch.setattr(bezel_art.videoclip, "ClipPlayer", Clip)
    game.screen = pygame.Surface((1707,720)).convert()
    game.bezel_style = style
    game._load_bezel_images()
    game._flip_frame()
    cabinet = game._cabinet
    cabinet.update(0)
    for panel in (cabinet.left, cabinet.right):
        first = panel.output.copy()
        cabinet.update(1)
        assert first.get_at((100,360)) != panel.output.get_at((100,360))
        assert first.get_at((100,20)) == panel.output.get_at((100,20))
        cabinet.update(0)
    clip = cabinet.clip
    game.bezel_motion = False
    game._flip_frame()
    assert clip.closed and cabinet.clip is None
    still = pygame.image.tobytes(game.screen, "RGB")
    game._flip_frame()
    assert cabinet.clip is None and pygame.image.tobytes(game.screen, "RGB") == still
    game.bezel_motion = True
    game._flip_frame()
    clip = cabinet.clip
    assert clip is not None and not clip.closed
    game._invalidate_present_cache()
    assert clip.closed and game._cabinet is None


def test_random_theme_survives_reload_and_motion_switch(game):
    game.screen = pygame.Surface((1720,720)).convert()
    game.bezel_style = "random"
    state = random.getstate()
    for motion in (False, True, False):
        game.bezel_motion = motion
        previous = game._bezel_theme()
        game._roll_run_bezel()
        theme = game._bezel_theme()
        assert theme in bezel_art.THEMES and theme != previous
        game._flip_frame()
        assert game._cabinet.path.endswith(f"bezel_{theme}.mp4")
        if not motion:
            assert game._cabinet.clip is None
        game._load_bezel_images()
        assert game._bezel_theme() == theme and game.bezel_motion == motion
    assert random.getstate() == state


def test_missing_decoder_keeps_artwork(game, monkeypatch):
    monkeypatch.setattr(bezel_art.videoclip, "find_ffmpeg", lambda: None)
    game.screen = pygame.Surface((1720,720)).convert()
    game._load_bezel_images()
    game._flip_frame()
    assert game._cabinet.clip is None
    assert game._bezel_blit_left.get_at((100,360)).r > 30


@pytest.mark.parametrize("size", [(1360,720),(1707,720),(2560,1080),(3440,1440),(5120,1440)])
def test_sides_fit_and_shake_is_clipped(game, size):
    game.screen = pygame.Surface(size).convert()
    game._load_bezel_images()
    game._flip_frame()
    r = game.view_rect
    assert game.bezel_active
    assert game._bezel_blit_left.get_width() == r.x
    assert game._bezel_blit_right.get_width() == size[0]-r.right
    for shake in (-12,12):
        game._flip_frame(shake, 3)
        for x in (r.x-1, r.right):
            assert game.screen.get_at((x,r.centery))[:3] != (87,190,43)
        assert game.screen.get_clip() == game.screen.get_rect()


def test_each_style_preserves_every_pixel_of_the_game(game):
    game.screen = pygame.Surface((1720,720)).convert()
    state = random.getstate()
    sides = set()
    for style in bezel_art.THEMES:
        game.bezel_style = style
        game._load_bezel_images()
        game._flip_frame()
        center = game.screen.subsurface(game.view_rect)
        assert pygame.image.tobytes(center,"RGB") == pygame.image.tobytes(game.game_surface,"RGB")
        sides.add(pygame.image.tobytes(game._bezel_blit_left,"RGB"))
    assert len(sides) == 4
    assert random.getstate() == state


@pytest.mark.parametrize("mode,style,width", [("fullscreen","blue",1280),
                                             ("fullscreen","off",1720),
                                             ("borderless","fire",1720)])
def test_no_side_art_outside_wide_fullscreen(game, mode, style, width):
    game.screen = pygame.Surface((width,720)).convert()
    game.bezel_style = style
    game.display_mode = mode
    game._load_bezel_images()
    game._flip_frame()
    assert not game.bezel_active
    assert game.screen.get_at((0,360))[:3] == ((87,190,43) if width == 1280 else (0,0,0))
