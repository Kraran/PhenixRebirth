import pygame
import pytest

import terminal_art
from game import mame_addon
from test_smoke import run  # noqa: F401


@pytest.mark.parametrize("label,expected", [
    ("Phoenix (Arcade, 1980)", ("Phoenix", "Arcade", "1980")),
    ("Test (v2) (C64, 1984)", ("Test (v2)", "C64", "1984")),
    ("Test (Arcade)", ("Test", "Arcade", "")),
    ("Test", ("Test", "", "")),
])
def test_cabinet_metadata(label, expected):
    assert terminal_art.split_label(label) == expected


def test_cabinet_preview_fallbacks(run, monkeypatch):
    game = run.game
    game.menu_screen = "addon"
    game.menu_index = 0
    s = pygame.Surface((1280, 720))
    monkeypatch.setattr(mame_addon, "available_sets", lambda: [])
    monkeypatch.setattr(game, "_addon_clip_frame", lambda: None)
    monkeypatch.setattr(game, "_addon_snap", lambda sid: None)
    game._draw_addon_menu(s)
    monkeypatch.setattr(mame_addon, "available_sets", lambda: [("demo", "Test (Arcade, 1980)")])
    game._draw_addon_menu(s)
    image = pygame.Surface((400, 280))
    image.fill((90, 12, 72))
    monkeypatch.setattr(game, "_addon_snap", lambda sid: image)
    game._draw_addon_menu(s)
    assert s.get_at((988, 333))[:3] == (90, 12, 72)
    clip = pygame.Surface((400, 280))
    clip.fill((45, 70, 27))
    monkeypatch.setattr(game, "_addon_clip_frame", lambda: clip)
    game._draw_addon_menu(s)
    assert s.get_at((988, 333))[:3] == (45, 70, 27)
