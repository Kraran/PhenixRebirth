"""Both ways into the classic leaderboard use the same columns."""
import pygame

import highscores_screen
import menu_ui
from test_smoke import run  # noqa: F401


def test_result_highlights_only_in_run_and_keeps_all_fifteen_rows(run, monkeypatch):
    game = run.game
    game.hs_entries = [
        dict(name="ACE", score=(15-i)*1000, ship="shield", tint="violet", coop=True, veteran=True)
        for i in range(15)
    ]
    game.hs_just_added = [dict(game.hs_entries[i], pid=n) for n, i in enumerate((2,14), 1)]
    game.hs_submitted = False
    rows, highlights = [], []
    draw_row = game._draw_hs_row
    highlight = menu_ui.highlight

    def row(surface, y, rank, *args, **kwargs):
        rows.append((rank, y))
        draw_row(surface, y, rank, *args, **kwargs)

    def lit(surface, rect, **kwargs):
        highlights.append(pygame.Rect(rect))
        return highlight(surface, rect, **kwargs)

    monkeypatch.setattr(game, "_draw_hs_row", row)
    monkeypatch.setattr(menu_ui, "highlight", lit)
    highscores_screen.draw_highscores(game, after_run=True)
    assert [rank for rank, y in rows] == list(range(1,16))
    assert [r.centery for r in highlights] == [rows[i][1]+game.font.get_height()//2 for i in (2,14)]
    assert highlights[-1].bottom < highscores_screen.hint_bar.BAND_Y
    rows.clear()
    highlights.clear()
    game.hs_entries = game.hs_entries[:3]
    highscores_screen.draw_highscores(game)
    assert not highlights
    assert len(rows) == 15
