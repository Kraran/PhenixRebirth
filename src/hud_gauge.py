"""Ship energy, drawn below the action on the outside edge of each player's side."""
import math

import pygame

from hud_display import center, mix, plate, text
from settings import BASE_WIDTH


COLORS = {
    "red": (255, 74, 56), "green": (65, 230, 114), "violet": (202, 98, 255),
    "gold": (255, 192, 34), "blue": (42, 171, 255), "argent": (255, 118, 30),
}


def draw_phenix_gauge(game, ship=None, gx=18, gy=100, align="left"):
    ship = ship or getattr(game, "player", None)
    if ship is None or getattr(ship, "no_gauge", False):
        return
    surf = game.game_surface
    right = align == "right" or gx > BASE_WIDTH//2
    shield = getattr(ship, "uses_shield", False) or getattr(ship, "ship_id", "") == "shield"
    gauge = max(0., min(10., float(ship.phenix_gauge)))
    active = ship.is_phenix
    offline = shield and not getattr(ship, "adventure_dome", True)
    cooldown = max(0., ship.phenix_cooldown)
    ready = ship.can_activate_phenix()
    color = COLORS.get(ship.palette, COLORS["argent"])
    if offline:
        color = (92, 113, 140)
    clock = ship.engine_time
    white = (241, 252, 255)
    accent = mix(color, white, .26) if ready or active else mix(color, (46,65,88), .45)
    cx = gx+7
    top = gy+12
    # The number is separate from the cells, including at the two-digit maximum.
    surf.blit(plate(40, 32, accent), (cx-20, top-35))
    value = "–" if offline else str(math.ceil(gauge) if active else int(gauge))
    center(surf, text(game, value, 20, mix(accent,white,.6), 30, True), cx, top-19)
    surf.blit(plate(30, 138, accent), (cx-15, top-5))
    for i in range(10):
        y = top + (9-i)*13
        rect = pygame.Rect(cx-9, y, 18, 10)
        pygame.draw.rect(surf, (28,46,68), rect, border_radius=2)
        pygame.draw.line(surf, (48,69,94), (cx-7,y+9), (cx+6,y+9))
        charge = 0 if offline else min(1., gauge-i)
        if charge <= 0:
            continue
        height = max(1, round(10*charge))
        rect.y += 10-height
        rect.height = height
        tint = mix(color, white, .42*(i/9)**2)
        if cooldown and not active:
            tint = mix(tint,(66,96,134),.5)
        if active or ready:
            glint = max(0, 1-abs(i-((clock*9)%17-3))/1.6)
            tint = mix(tint, white, .58*glint)
        pygame.draw.rect(surf, mix(tint,(0,0,0),.35), rect, border_radius=2)
        if height > 2:
            pygame.draw.rect(surf, tint, rect.inflate(-4,-2), border_radius=1)
        pygame.draw.line(surf, mix(tint,white,.58), (cx-6,rect.top), (cx+5,rect.top))
        if height >= 6:
            pygame.draw.line(surf, mix(tint,white,.44), (cx-5,rect.top+2), (cx-5,rect.bottom-3))
    if not shield:
        # The third segment is the minimum for activation.
        sign = -1 if right else 1
        x, y = cx+sign*14, top+7*13
        pygame.draw.polygon(surf, white if ready or active else accent,
                            [(x,y), (x+sign*7,y-5), (x+sign*7,y+5)])
    label = text(game, "SHIELD" if shield else "PHENIX", 16, mix(accent,white,.43), 87, True)
    width = label.get_width()+41
    x = cx+15-width if right else cx-15
    y = top+135
    surf.blit(plate(width, 27, accent), (x,y))
    center(surf, label, x+width//2+(-8 if right else 8), y+13)
    # A lit diamond denotes availability. During cooldown it becomes a clock.
    dot = (x+width-17 if right else x+16, y+13)
    if cooldown and not active and not offline:
        pygame.draw.circle(surf, (56,80,109), dot, 6, 2)
        period = ship.SHIELD_COOLDOWN if shield else ship.PHENIX_COOLDOWN_SEC
        arc = math.tau * min(1., cooldown / max(.05, period))
        pygame.draw.arc(surf, accent, (dot[0]-6,dot[1]-6,12,12), math.pi/2, math.pi/2+arc, 2)
    else:
        dx, dy = dot
        pts = [(dx,dy-6), (dx+5,dy), (dx,dy+6), (dx-5,dy)]
        pygame.draw.polygon(surf, accent, pts, 0 if active or ready else 1)
        if ready or active:
            pygame.draw.circle(surf, white, dot, 2)
