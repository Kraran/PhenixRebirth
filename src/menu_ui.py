"""Cached metal frames, gold focus lighting and shared menu rows."""
import menu_art
import pygame

MENU_ALPHA = 229                  # keep the stars faintly visible
PANEL_FILL = (6, 14, 29)
PANEL_EDGE = (74, 123, 164)
SEL_FILL = (56, 35, 12)
SEL_EDGE = (255, 210, 80)
TITLE = (255, 170, 80)            # the title of every menu screen, classic game and Adventure alike
DANGER = (235, 110, 100)          # red is kept for what destroys something (erase the scores, delete a save)
TEXT = (184, 209, 235)
TEXT_SEL = (255, 236, 161)
TEXT_OFF = (90, 90, 105)          # a greyed entry
TEXT_OFF_SEL = (190, 175, 120)    # a greyed entry under the cursor

_layers = {}


def _layer(w, h, fill, alpha, radius, edge, edge_w):
    key = (w, h, fill, alpha, radius, edge, edge_w)
    img = _layers.get(key)
    if img is None:
        img = pygame.Surface((max(1, w), max(1, h)), pygame.SRCALPHA)
        cut = min(radius+2, w//5, h//4)
        corners = [(cut,0),(w-cut-1,0),(w-1,cut),(w-1,h-cut-1),(w-cut-1,h-1),
                   (cut,h-1),(0,h-cut-1),(0,cut)]
        pygame.draw.polygon(img, fill+(alpha,), corners)
        if edge and edge_w > 0:
            focus = edge == SEL_EDGE
            shine = (255,182,45) if focus else (64,132,203)
            for y in range(1, min(h//2, 60)):
                k = (.24 if focus else .14)*(1-y/min(h//2,60))**2
                col = tuple(round(v+(c-v)*k) for v,c in zip(fill,shine))
                pad = max(1, cut-y)
                pygame.draw.line(img,col+(alpha,), (pad,y),(w-pad-1,y))
            pygame.draw.lines(img,edge,True,corners,edge_w)
            rail = min(66, w//5)
            for x, sign in ((cut,1),(w-cut-1,-1)):
                pygame.draw.line(img, (255,239,155) if focus else menu_art.ICE,
                                 (x,0),(x+sign*rail,0),2)
                pygame.draw.line(img,shine,(x,h-2),(x+sign*rail,h-2))
            if h >= 24 and w >= 80:
                for x in (4,w-6):
                    d = min(28, h//5)
                    pygame.draw.line(img, shine if focus else menu_art.ICE,
                                     (x,h//2-d),(x,h//2+d),2)
            if focus and w > 96:
                pygame.draw.line(img,SEL_EDGE,(cut+2,1),(w-cut-3,1))
        if len(_layers) > 160:
            _layers.clear()
        _layers[key] = img
    return img


def panel(surface, rect, radius=12, edge=PANEL_EDGE, alpha=MENU_ALPHA, fill=PANEL_FILL, edge_w=2):
    """A translucent chamfered panel (the background of a list, a question, a table)."""
    r = pygame.Rect(rect)
    surface.blit(_layer(r.w, r.h, tuple(fill), int(alpha), radius, tuple(edge) if edge else None, edge_w), r.topleft)
    return r


def highlight(surface, rect, radius=6):
    """The lit frame behind the chosen row."""
    return panel(surface, rect, radius=radius, edge=SEL_EDGE, alpha=MENU_ALPHA, fill=SEL_FILL, edge_w=2)


def row_colour(selected, disabled=False):
    if disabled:
        return TEXT_OFF_SEL if selected else TEXT_OFF
    return TEXT_SEL if selected else TEXT


def draw_rows(game, surface, font, labels, top, spacing, index, x=None, left=None,
              disabled=(), pad_x=22, pad_y=3, min_width=0, back_panel=True, panel_pad=(26, 14), symbols=()):
    """A list of choices, centred on `x` (default: the middle of the screen) or aligned on `left`.

    Returns the rect of the whole list (with its panel margin). The rows are `spacing` px apart starting at `top`;
    `index` is the chosen row; `disabled` holds the indexes drawn greyed."""
    imgs = [game._txt(font, str(label), row_colour(i == index, i in disabled)) for i, label in enumerate(labels)]
    if not imgs:
        return pygame.Rect(0, top, 0, 0)
    row_h = max(i.get_height() for i in imgs)
    inner_w = max(min_width, max(i.get_width() for i in imgs)) + pad_x * 2
    if left is None:
        cx = surface.get_width() // 2 if x is None else int(x)
        bar_x = cx - inner_w // 2
    else:
        bar_x = int(left) - pad_x
    n = len(imgs)
    box = pygame.Rect(bar_x, top - pad_y, inner_w, spacing * (n - 1) + row_h + pad_y * 2)
    outer = box.inflate(panel_pad[0] * 2, panel_pad[1] * 2)
    if back_panel:
        panel(surface, outer)
    if 0 <= index < n:
        highlight(surface, pygame.Rect(bar_x, top + index * spacing - pad_y, inner_w, row_h + pad_y * 2))
    for i, img in enumerate(imgs):
        y = top + i * spacing + (row_h - img.get_height()) // 2
        if symbols:
            col = SEL_EDGE if i == index else (96,151,192)
            menu_art.glyph(surface, symbols[i], bar_x+30, y+img.get_height()//2, col)
            x, cy = bar_x + inner_w-30, y+img.get_height()//2
            if i == index:
                for j in (0,7):
                    pygame.draw.lines(surface,col,False,[(x+j-4,cy-7),(x+j+2,cy),(x+j-4,cy+7)],2)
            else:
                pygame.draw.line(surface,col,(x-4,cy),(x+4,cy),2)
        if left is None:
            surface.blit(img, (cx - img.get_width() // 2, y))
        else:
            surface.blit(img, (int(left), y))
    return outer
