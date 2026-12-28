"""Compact instruments for the 1280 px playfield. Drawn below all projectiles."""
from functools import lru_cache

import pygame

import fonts
from i18n import t
from settings import BASE_WIDTH

CYAN = (68, 210, 255)
AMBER = (255, 190, 65)
MID = BASE_WIDTH // 2


def mix(a, b, amount):
    return tuple(round(x + (y - x) * amount) for x, y in zip(a, b))


@lru_cache(maxsize=96)
def plate(w, h, color):
    """An inset display with a chamfered steel lip and a recessed light strip."""
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    cut = min(9, h // 3)
    for inset, ink in ((0, (1, 4, 12, 225)), (1, (59, 88, 123)), (2, (8, 17, 34, 243))):
        x, y = w-1-inset, h-1-inset
        pygame.draw.polygon(s, ink, [(inset,cut), (cut,inset), (x-cut,inset), (x,cut),
                                     (x,y-cut), (x-cut,y), (cut,y), (inset,y-cut)])
    # Reflected light in the upper bevel and a darker lower half.
    for y in range(3, h//2):
        margin = max(3, cut+2-y)
        ink = mix((27,49,78), (10,21,39), y/(h//2))
        pygame.draw.line(s, ink, (margin,y), (w-margin-1,y))
    pygame.draw.line(s, (128, 164, 196), (cut, 1), (w-cut-2, 1))
    pygame.draw.line(s, (27, 48, 77), (cut, 3), (w-cut-2, 3))
    for side in (0, 1):
        x = w-4 if side else 3
        inward = -1 if side else 1
        for offset in range(2, 5):
            ink = mix((8,17,34), color, .36/offset)
            pygame.draw.line(s, ink, (x+inward*offset,cut+1), (x+inward*offset,h-cut-2))
        pygame.draw.line(s, color, (x, cut+1), (x, h-cut-2), 2)
    a = max(cut+2, w//4)
    pygame.draw.line(s, mix((0,0,0), color, .38), (a-2,h-4), (w-a+2,h-4), 2)
    pygame.draw.line(s, color, (a,h-3), (w-a,h-3))
    return s


def text(game, label, size, color, limit, title=False):
    """Keep translated names and long scores within their own instrument."""
    font = fonts.title(size) if title else fonts.text(size)
    image = game.text_cache.get(font, label, color)
    if image.get_width() > limit:
        return pygame.transform.smoothscale(image, (limit, image.get_height()))
    return image


def center(surf, image, x, y):
    surf.blit(image, image.get_rect(center=(x,y)))


def _score(game, points, palette, player=None, live=True):
    surf = game.game_surface
    color = game._palette_score_color(palette, bright=live)
    label = t("score_label").upper() if player is None else "P%d" % player
    tag = text(game, label, 15 if player is None else 19, color, 94, True)
    digits = text(game, game.format_score(points), 29, mix(color,(255,255,255),.3 if live else 0), 242, True)
    width = max(123, digits.get_width())
    w = width + tag.get_width() + 55
    x = MID-w//2 if player is None else (12 if player == 1 else BASE_WIDTH-w-12)
    y = 6
    surf.blit(plate(w, 42, color), (x,y))
    divider = x + tag.get_width() + 26
    center(surf, tag, x + 17 + tag.get_width()//2, y+21)
    pygame.draw.line(surf, (73, 99, 129), (divider, y+9), (divider, y+32))
    dx = divider + 11 + (width - digits.get_width())//2
    # A short glint travels along the lower edge when the score rises.
    clock = pygame.time.get_ticks()
    if not hasattr(game, "_hud_points"):
        game._hud_points = {}
    flashes = game._hud_points
    previous, start = flashes.get(player, (points, -1000))
    if points != previous:
        start = clock if points > previous else -1000
    flashes[player] = points, start
    if live and 0 <= clock-start < 270:
        u = (clock-start)/270
        sx = x + w//4 + int(u*w/2)
        pygame.draw.line(surf, (255,255,235), (sx-9,y+39), (sx+9,y+39), 2)
    surf.blit(digits, (dx, y+20-digits.get_height()//2))


def scores(game):
    """Return whether the stage belongs between two player scores."""
    if game.play_mode == "coop" and game.player2:
        for i, ship in enumerate((game.player, game.player2), 1):
            _score(game, ship.score, ship.palette, i)
        return True
    if game.hotseat and game.slots[0] and game.slots[1]:
        for i, slot in enumerate(game.slots[:2]):
            live = i == game.current_p
            palette = getattr(slot.get("player"), "palette", None) or game._tint_for_pid(i+1)
            _score(game, game.score if live else slot["score"], palette, i+1, live)
        return True
    _score(game, game.score, game.player.palette)
    entries = getattr(game, "hs_entries", None)
    if (entries and not getattr(game, "adventure", None) and not game.arcade_style and not game.used_cheat
            and not game.attract_mode and game.difficulty == "normal" and not getattr(game, "phenix_cheat", False)):
        record = t("story_ast_record").format(pts=game.format_score(entries[0]["score"]))
        best = text(game, record, 20, (255,221,143), 300)
        w = best.get_width()+55
        x = BASE_WIDTH-w-12
        surf = game.game_surface
        surf.blit(plate(w, 36, AMBER), (x,9))
        # Cup, two handles and foot.
        for dx in (15, 26):
            pygame.draw.rect(surf, AMBER, (x+dx,21,7,8), 2, border_radius=3)
        pygame.draw.polygon(surf, AMBER, [(x+18,19),(x+30,19),(x+28,28),(x+24,31),(x+20,28)])
        pygame.draw.line(surf, (255,250,197), (x+19,20), (x+28,20))
        pygame.draw.line(surf, AMBER, (x+24,30), (x+24,34), 2)
        pygame.draw.line(surf, AMBER, (x+19,35), (x+29,35), 2)
        center(surf, best, x+40+best.get_width()//2, 27)
    return False


def stage(game, name, two):
    surf = game.game_surface
    flags = game.bosses_defeated
    span = 32 if flags >= 10 else 18*flags
    label = text(game, name, 23, (170,231,255), (480 if two else 365)-span)
    w = label.get_width()+span+55
    x = MID-w//2 if two else 12
    surf.blit(plate(w,36,CYAN), (x,9))
    for i in range(3):
        a = x+13+6*i
        pygame.draw.polygon(surf, mix((17,50,91), CYAN, .4+.3*i),
                            [(a,33),(a+4,33),(a+9,20),(a+5,20)])
    center(surf, label, x+38+label.get_width()//2, 27)
    fx = x+45+label.get_width()
    if flags >= 10:
        game._draw_boss_flag(surf, fx, 13, big=True)
    else:
        for i in range(flags):
            game._draw_boss_flag(surf, fx+i*18, 19, big=False)


def record(game, image, y):
    if image.get_width() > 385:
        image = pygame.transform.smoothscale(image, (385, image.get_height()))
    width = image.get_width()+28
    x = BASE_WIDTH-12-width
    game.game_surface.blit(plate(width, 36, AMBER), (x,y-6))
    center(game.game_surface, image, x+width//2, y+12)


@lru_cache(maxsize=24)
def _lit_icon(icon):
    lit = icon.copy()
    lit.fill((42,53,66,0), special_flags=pygame.BLEND_RGBA_ADD)
    return lit


def lives(game):
    surf = game.game_surface
    n = max(0, game.player.lives)
    if game.player.infinite_lives:
        center(surf, text(game,t("lives_inf"),18,(110,255,150),180), MID,60)
        return
    if not n:
        return
    icon = _lit_icon(game.life_icon)
    step = icon.get_width()+5
    amount = n if n <= 7 else 1
    count = text(game, "×%d" % n, 18, (225,243,255), 88) if n > 7 else None
    w = amount*step-5 + (count.get_width()+5 if count else 0)
    x = MID - w//2
    surf.blit(plate(w+30, 28, (90,150,202)), (x-15,46))
    for i in range(amount):
        img = icon
        if game.life_flash_timer > 0 and (count or i == game.life_flash_index) and int(game.life_flash_timer*8)%2 == 0:
            img = icon.copy()
            img.fill((230,220,100,0), special_flags=pygame.BLEND_RGBA_ADD)
        surf.blit(img, (x+i*step, 60-img.get_height()//2))
    if count:
        center(surf, count, x+step+count.get_width()//2, 60)


def meter(surface, rect, fraction, color, border, empty=(23,37,56)):
    """Horizontal instrument used for fuel, course progress and armour."""
    pygame.draw.rect(surface, empty, rect)
    fill = rect.inflate(-2,-2)
    fill.width = round(fill.width * max(0., min(1., fraction)))
    if fill.width:
        pygame.draw.rect(surface, color, fill)
        pygame.draw.line(surface, mix(color,(255,255,255),.6), fill.topleft, (fill.right-1,fill.y))
        pygame.draw.line(surface, mix(color,(0,0,0),.5), (fill.x,fill.bottom-1), (fill.right-1,fill.bottom-1))
    pygame.draw.rect(surface, border, rect, 1)
    if rect.width >= 80:
        for i in range(1,10):
            x = rect.x + i*rect.width//10
            pygame.draw.line(surface, (6,15,32), (x,rect.y+1), (x,rect.y+3))
