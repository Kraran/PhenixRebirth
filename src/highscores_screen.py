"""
High-score screen: ship icons, table rows and the 15-row list.

Extracted from game.py (Game._hs_ship_icon, Game._draw_hs_row and the
"highscores" branch of Game.draw). Functions take the Game object as `game`
and behave exactly as before; Game keeps thin methods with the old names.
"""
import pygame

import hint_bar
import menu_ui
import menu_art
import fonts

from settings import BASE_WIDTH, asset_path
from i18n import t
from highscores import load_highscores
from errlog import log_exc


def hs_ship_icon(game, sid, tint=None):
    """Tiny hull for the high-score table — same visual height after crop."""
    cache = getattr(game, "_hs_ship_icons", None)
    if cache is None:
        cache = game._hs_ship_icons = {}
    key_sid = "shield" if sid == "shield" else "phoenix"
    if key_sid == "shield":
        tn = tint if tint in ("red", "green", "violet") else "red"
        files = {
            "red": "player_ship_shield.png",
            "green": "player_ship_shield_green.png",
            "violet": "player_ship_shield_violet.png",
        }
    else:
        tn = tint if tint in ("argent", "blue", "gold") else "argent"
        files = {
            "argent": "player_ship.png",
            "blue": "player_ship_blue.png",
            "gold": "player_ship_gold.png",
        }
    key = key_sid + "_" + tn
    if key in cache:
        return cache[key]
    path = asset_path("sprites", files[tn])
    try:
        raw = pygame.image.load(path).convert_alpha()
    except Exception:
        raw = pygame.Surface((12, 18), pygame.SRCALPHA)
        pygame.draw.polygon(raw, (200, 200, 220), [(6, 0), (12, 18), (0, 18)])
    try:
        r = raw.get_bounding_rect(min_alpha=24)
        if r.width > 1 and r.height > 1:
            raw = raw.subsurface(r).copy()
    except Exception:
        log_exc("highscores_screen.hs_ship_icon")
    h = 22
    w = max(8, int(raw.get_width() * h / max(1, raw.get_height())))
    cache[key] = pygame.transform.smoothscale(raw, (w, h))
    return cache[key]


def draw_hs_row(game, surface, y, rank, name, score, col, score_right_x=None, coop=False, ship=None, ship2=None, veteran=False, tint=None):
    """Fixed columns keep initials, points and mode indicators aligned."""
    cx = BASE_WIDTH // 2
    right = score_right_x if score_right_x is not None else cx + 166
    mid = y + game.font.get_height() // 2
    medal = score is not None and rank <= 3
    metal = ((255, 211, 88), (192, 219, 248), (240, 149, 91))[rank-1] if medal else col
    x = cx - 238
    if medal:
        pygame.draw.polygon(surface, metal, [(x-22,mid-10),(x+22,mid-10),(x+15,mid+4),
                                             (x,mid+13),(x-15,mid+4)])
        pygame.draw.line(surface, (255,247,205), (x-21,mid-10), (x+21,mid-10))
    number = game._txt(fonts.text(18), str(rank), (12,21,35) if medal else col)
    surface.blit(number, number.get_rect(center=(x,mid-1)))
    initials = game._txt(game.font, name or "---", col)
    surface.blit(initials, (cx-175, y))
    points = game._txt(game.font, "—" if score is None else game.format_score(score), col)
    surface.blit(points, (right-points.get_width(), y))
    if score is None:
        return
    if ship in ("phoenix", "shield") or not coop:
        icon = game._hs_ship_icon(ship or "phoenix", tint)
        surface.blit(icon, icon.get_rect(center=(right+35,mid)))
    if coop:
        game._draw_coop_mark(surface, right+53, y)
    if veteran:
        game._draw_vet_mark(surface, right+82, y)


def draw_highscores(game, after_run=False):
    """One leaderboard for Extras and the end of a run."""
    surface = game.game_surface
    cx = BASE_WIDTH // 2
    if after_run:
        surface.blit(menu_art.horizon(False), (0,0))
    title = game._txt(game.big_font, t("high_scores"), menu_ui.TITLE)
    cy = 54 if after_run else 68
    menu_art.rule(surface, cy, title.get_width())
    surface.blit(title, title.get_rect(center=(cx,cy)))
    added = getattr(game, "hs_just_added", None) or []
    if after_run:
        if len(added) >= 2:
            parts = [f"P{e['pid']} {game.format_score(e['score'])}" for e in sorted(added, key=lambda e: e['pid'])]
            label = t("your_scores") + " : " + "  —  ".join(parts)
        else:
            label = f"{t('your_score')} : {game.format_score(game.score)}"
        score = game._txt(game.font, label, menu_ui.TEXT_SEL)
        surface.blit(score, score.get_rect(center=(cx,115)))
    entries = game.hs_entries or ([] if after_run else load_highscores())
    top = 143 if after_run else 119
    menu_ui.panel(surface, (cx-300,top,600,15*32+24), radius=16)
    for i in range(15):
        entry = entries[i] if i < len(entries) else {}
        name, points = entry.get("name","---"), entry.get("score")
        recent = after_run and points is not None and (
            any(e.get("score") == points and e.get("name") == name for e in added)
            or (game.hs_submitted and points == game.score and name == "".join(game.hs_name)))
        y = top + 12 + i*32
        rect = pygame.Rect(cx-284,y,568,31)
        col = menu_ui.TEXT if points is not None else (97,123,150)
        if recent:
            menu_ui.highlight(surface, rect)
            col = menu_ui.TEXT_SEL
        elif points is not None and i < 3:
            menu_ui.panel(surface, rect, edge=None, fill=((52,40,22),(28,44,66),(49,31,29))[i], alpha=210)
        elif i % 2:
            menu_ui.panel(surface, rect, edge=None, fill=(19,39,61), alpha=140)
        game._draw_hs_row(surface, rect.centery-game.font.get_height()//2, i+1, name, points, col,
                          coop=bool(entry.get("coop")), ship=entry.get("ship"), ship2=entry.get("ship2"),
                          veteran=bool(entry.get("veteran")), tint=entry.get("tint"))
    hint_bar.draw_for(game, surface)
    if not after_run:
        game._draw_cheat_message()
