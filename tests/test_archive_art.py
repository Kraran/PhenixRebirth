import pygame
import pytest

import archive_art


@pytest.mark.parametrize("count,boss,goal", [(97, False, 100), (100, False, 150), (3, True, 5)])
def test_scanner_uses_next_threshold_and_never_fills_early(monkeypatch, count, boss, goal):
    labels = []
    monkeypatch.setattr(archive_art, "label", lambda surface, font, text, *args: labels.append(text))
    surface = pygame.Surface((400, 100))
    archive_art.next_tier(surface, None, 200, 30, count, boss)
    assert labels == [f"{count}  /  {goal}"]
    assert surface.get_at((20, 60))[:3] == archive_art.MINT
    assert surface.get_at((376, 60))[:3] != archive_art.MINT


def test_missing_preview_keeps_the_play_symbol(monkeypatch):
    monkeypatch.setattr(archive_art.ss, "scene_slides", lambda scene, mode: [("missing", "caption")])
    surface = pygame.Surface((256, 160))
    archive_art.preview(surface, {"scene": "example"}, "normal", 16, 17)
    assert surface.get_at((128, 80))[:3] == archive_art.GOLD
