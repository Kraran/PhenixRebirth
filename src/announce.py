"""Colours and sizes of the on-screen announcements (one table for the whole game).

A colour means one thing everywhere:

    gain        1UP, points, a caught item             cyan
    success     mission / level won                    bright green
    reward      achievement, new record, new mission   pink
    info        level, mission name, counters          blue
    danger      failure, death, broken dome, pad lost  bright red
    special     cheat codes and their banners          orange
    neutral     system messages, hints, details        grey

and an announcement has one of three sizes, whatever its colour:

    major       64 px, a strong plate   GAME OVER, mission won, new record
    standard    32 px, a medium plate   1UP, achievements, codes
    discreet    28 px, a light plate    pad unplugged, screenshot

The HUD of the ships (score, gauge, name) is NOT part of this table: its colours tell the hull and the player
apart, so they stay as they are (see Game._palette_score_color and hud_gauge). The colours below are kept far
from them (tests/test_announce.py measures it).
"""
from collections import OrderedDict

import pygame

from settings import BASE_WIDTH

GAIN = (25, 255, 236)
SUCCESS = (70, 255, 0)
REWARD = (255, 25, 148)
INFO = (90, 120, 255)
DANGER = (255, 20, 10)
SPECIAL = (255, 132, 0)
NEUTRAL = (140, 145, 170)

COLORS = {
    "gain": GAIN,
    "success": SUCCESS,
    "reward": REWARD,
    "info": INFO,
    "danger": DANGER,
    "special": SPECIAL,
    "neutral": NEUTRAL,
}

# font: name of the Game font; plate: opacity of the dark plate (0-255); pad: margins around the text;
# border: width of the thin frame in the colour of the announcement.
LEVELS = {
    "major": {"font": "big_font", "plate": 165, "pad": (32, 18), "border": 2},
    "standard": {"font": "medium_font", "plate": 125, "pad": (24, 12), "border": 2},
    "discreet": {"font": "font", "plate": 90, "pad": (16, 8), "border": 1},
}
FONT_ORDER = ("big_font", "medium_font", "font", "menu_font")      # what an announcement that is too wide steps down to
MAX_WIDTH = BASE_WIDTH - 80

# The banner kinds of the game (Game.cheat_kind) -> (colour type, level).
KIND_STYLE = {
    "1up": ("gain", "standard"),
    "ach": ("reward", "standard"),
    "live": ("special", "standard"),
    "phen": ("special", "standard"),
    "stage": ("special", "standard"),
    "vn": ("special", "standard"),
    "pad": ("danger", "discreet"),
    "system": ("neutral", "discreet"),
}
DEFAULT_STYLE = ("neutral", "discreet")

# Story toasts (StoryHub.toast_kind) -> colour type; the results of a mission are standard, the rest discreet.
TOAST_COLOR = {
    "success": "success",
    "danger": "danger",
    "reward": "reward",
    "gain": "gain",
    "special": "special",
    "info": "info",
}
TOAST_LEVEL = {"success": "standard", "danger": "standard"}

_plates = {}
_alpha_images = OrderedDict()
_alpha_bytes = 0
_ALPHA_MAX_BYTES = 4 * 1024 * 1024
_ALPHA_MAX_ITEMS = 96


def _with_alpha(source, alpha):
    """Reuse opacity variants of immutable cached text/plates; keep memory bounded."""
    global _alpha_bytes
    key = (source, int(alpha))
    image = _alpha_images.get(key)
    if image is not None:
        _alpha_images.move_to_end(key)
        return image
    image = source.copy()
    image.set_alpha(key[1])
    size = image.get_pitch() * image.get_height()
    if size > _ALPHA_MAX_BYTES:
        return image
    while _alpha_images and (_alpha_bytes + size > _ALPHA_MAX_BYTES
                             or len(_alpha_images) >= _ALPHA_MAX_ITEMS):
        _, expired = _alpha_images.popitem(last=False)
        _alpha_bytes -= expired.get_pitch() * expired.get_height()
    _alpha_images[key] = image
    _alpha_bytes += size
    return image



def style_of(kind):
    """(colour type, level) of a banner kind."""
    return KIND_STYLE.get(str(kind or ""), DEFAULT_STYLE)


def color_of(ctype):
    return COLORS.get(ctype, NEUTRAL)


def mix(a, b, k):
    """Colour a -> b by k (0..1)."""
    return tuple(int(round(x + (y - x) * k)) for x, y in zip(a, b))


def shade(color, k):
    """The colour at brightness k (1 = itself)."""
    return tuple(max(0, min(255, int(round(c * k)))) for c in color)


def fit_font(game, level, text, max_width=MAX_WIDTH, pad_x=0):
    """The font of the level, stepping down while the text (and its margins) is wider than the screen allows."""
    name = LEVELS[level]["font"]
    start = FONT_ORDER.index(name) if name in FONT_ORDER else 0
    font = getattr(game, name, None) or game.font
    for fname in FONT_ORDER[start:]:
        font = getattr(game, fname, None) or font
        if font.size(str(text))[0] + 2 * pad_x <= max_width:
            break
    return font


def metal(surf, accent):
    """Paint a cut metal bezel on a transparent surface, leaving its centre dark."""
    w, h = surf.get_size()
    cut = min(16, h//4, w//5)
    pts = [(cut,0),(w-cut-1,0),(w-1,cut),(w-1,h-cut-1),
           (w-cut-1,h-1),(cut,h-1),(0,h-cut-1),(0,cut)]
    base = (5, 12, 26)
    pygame.draw.polygon(surf, base+(218,), pts)
    for y in range(1, h//2):
        ink = mix(base, accent, .22*(1-2*y/h)**3)
        x = max(1, cut-y)
        pygame.draw.line(surf, ink+(230,), (x,y),(w-x-1,y))
    pygame.draw.lines(surf, shade(accent,.68), True, pts, 2)
    for x, sign in ((cut,1),(w-1-cut,-1)):
        end = x+sign*min(70,w//5)
        pygame.draw.line(surf, mix(accent,(255,255,255),.6), (x,0),(end,0),2)
        pygame.draw.line(surf, accent, (x,h-2),(end,h-2),2)
        for i in range(3):
            a = x+sign*(3+6*i)
            pygame.draw.line(surf, accent, (a,6),(a+sign*3,3),2)


def plate(width, height, level, color, *, framed=False):
    """The dark plate behind an announcement (kept from one frame to the next)."""
    spec = LEVELS[level]
    key = (int(width), int(height), level, tuple(color), framed)
    surf = _plates.get(key)
    if surf is None:
        surf = pygame.Surface((key[0], key[1]), pygame.SRCALPHA)
        rect = surf.get_rect()
        if framed or color == SUCCESS:
            metal(surf, (83, 255, 174) if color == SUCCESS else color)
        else:
            pygame.draw.rect(surf, (0, 0, 0, spec["plate"]), rect, border_radius=8)
            if spec["border"]:
                pygame.draw.rect(surf, tuple(color) + (110,), rect, spec["border"], border_radius=8)
        if len(_plates) >= 48:
            _plates.clear()
        _plates[key] = surf
    return surf


def draw(game, surface, text, ctype, level, center, color=None, glow=0.0, show_plate=True, alpha=255):
    """One announcement: the plate, then the text, centred on `center`. `color` overrides the colour of the text
    (a pulse or a blink of the colour of the type); `glow` (0..1) adds the soft halo of the banners."""
    alpha = max(0, min(255, round(alpha * 0.92)))
    base = color_of(ctype)
    col = color if color is not None else base
    pad_x, pad_y = LEVELS[level]["pad"]
    font = fit_font(game, level, text, pad_x=pad_x)
    img = game._txt(font, text, col)
    cx, cy = center
    if show_plate:
        p = plate(img.get_width() + pad_x * 2, img.get_height() + pad_y * 2, level, base)
        if alpha < 255:                          # a fade: the plate fades with the text
            p = _with_alpha(p, alpha)
        surface.blit(p, (cx - p.get_width() // 2, cy - p.get_height() // 2))
    if glow > 0:
        halo = _with_alpha(img, int((50 + 60 * glow) * alpha / 255))
        for ox, oy in ((-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, 1)):
            surface.blit(halo, (cx - img.get_width() // 2 + ox, cy - img.get_height() // 2 + oy))
    if alpha < 255:
        img = _with_alpha(img, alpha)
    else:
        img.set_alpha(255)
    surface.blit(img, (cx - img.get_width() // 2, cy - img.get_height() // 2))
    return img
