import pygame

import credits_screen
import extras_art
from test_smoke import run  # noqa: F401


def test_record_follows_position_and_stops_when_held():
    surface = pygame.Surface((708, 284))

    def frame(pos):
        surface.fill((0, 0, 0))
        extras_art.turntable(surface, surface.get_rect(), pos, [0.4] * 40)
        return pygame.image.tostring(surface, "RGB")

    assert frame(12.0) == frame(12.0)
    assert frame(12.0) != frame(12.5)


def test_credits_scroll_across_horizon_and_loop(run, monkeypatch):
    game = run.game
    unlocked = []
    monkeypatch.setattr(game, "_unlock_ach_meta", unlocked.append)
    lines, heights, total = game._credits_layout()
    header = next(i for i, (kind, _) in enumerate(lines) if kind == "header")
    game.credits_from_start = True
    game.credits_scroll = 480 - sum(heights[:header])
    for offset in (-120, 0, 120):
        game.credits_x = offset
        credits_screen.draw_credits(game)
    assert not unlocked
    game.credits_scroll = -total - 1
    credits_screen.draw_credits(game)
    assert unlocked == ["credits_watch"]
    assert game.credits_scroll == credits_screen.BASE_HEIGHT
