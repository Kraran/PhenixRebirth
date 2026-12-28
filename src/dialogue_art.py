"""Adventure dialogue lighting, speaker portraits and film titles."""
from functools import lru_cache

import pygame

import fonts
import menu_ui
from menu_art import ICE
from terminal_art import fit

GOLD = menu_ui.SEL_EDGE
STEEL = (54, 105, 139)
MINT = (106, 235, 198)
# Head centres and square portrait sizes on the game's 1280 x 720 canvas.
PORTRAITS = {
    "vn_1_bar": (1039, 341, 215),
    "vn_2_hangar": (365, 159, 286),
    "vn_3_pont": (430, 222, 298),
    "vn_4_refuge": (811, 263, 172),
    "vn_5_depart": (518, 209, 282),
    "atelier_wallems": (908, 380, 299),
    "kamarasov": (1043, 235, 247),
    "kamarasov_veteran": (1089, 321, 232),
}
# Keep the composition stable across pages, including the widest answer list.
OFFSETS = {"vn_2_hangar": -107, "vn_3_pont": -174, "vn_4_refuge": 151, "vn_5_depart": -260}


@lru_cache(maxsize=2)
def stage(image, name):
    """Light the exposed side of the still, dissolving the far edge into the panel side."""
    w, h = image.get_size()
    dx = OFFSETS.get(name, 0)
    out = pygame.Surface((w,h))
    out.fill((5, 12, 24))
    out.blit(image, (dx,0))
    light = image.copy()
    light.set_alpha(66)
    out.blit(light, (dx,0))
    if dx:
        ramp = pygame.Surface((320,1), pygame.SRCALPHA)
        for i in range(320):
            u = i/319
            ramp.set_at((i if dx < 0 else 319-i,0), (5,12,24,round(255*u*u*(3-2*u))))
        out.blit(pygame.transform.scale(ramp, (320,h)), (w+dx-320 if dx < 0 else dx,0))
    return out


@lru_cache(maxsize=16)
def portrait(image, name, size):
    x,y,side = PORTRAITS[name]
    box = pygame.Rect(0,0,side,side)
    box.center = x,y
    box.clamp_ip(image.get_rect())
    crop = pygame.transform.smoothscale(image.subsurface(box), (size,size))
    lit = crop.copy()
    lit.set_alpha(112)
    crop.blit(lit, (0,0))
    return crop


def identity(s, image, name, x, y, size, ink=ICE):
    if name not in PORTRAITS:
        return
    pic = portrait(image,name,size)
    r = pic.get_rect(center=(x,y))
    pygame.draw.rect(s, (3,12,25), r.inflate(12,12), border_radius=6)
    s.blit(pic,r)
    pygame.draw.rect(s, STEEL, r.inflate(6,6), 1, border_radius=4)
    for dx,dy in ((-1,-1),(1,1)):
        a,b = x+dx*(size//2+3), y+dy*(size//2+3)
        pygame.draw.lines(s, ink, False, [(a-dx*13,b),(a,b),(a,b-dy*13)],2)


def header(s, r, image, name, title, page, total, fraction, ending):
    ink = GOLD if ending else ICE
    identity(s,image,name,r.x+49,r.y+36,48,ink)
    title = fit(title, r.w-235)
    s.blit(title,title.get_rect(midleft=(r.x+94,r.y+36)))
    counter = fonts.text(18).render(f"{page+1:02} / {total:02}", True, ink)
    s.blit(counter,counter.get_rect(midright=(r.right-26,r.y+36)))
    x,y = r.left+24,r.top+71
    width = r.w-48
    pygame.draw.line(s,STEEL,(x,y),(x+width,y))
    pygame.draw.line(s,ink,(x,y),(x+round(width*fraction),y),2)
    for i in range(total):
        a = x+round(width*(i+1)/total)
        pygame.draw.rect(s, GOLD if i<=page else STEEL, (a-2,y-3,4,7))


def choice(s, rect, number, active, review):
    ink = MINT if active and review else GOLD if active else ICE
    fill = (14,52,53) if active and review else (54,37,12) if active else (9,25,46)
    pygame.draw.rect(s, fill, rect, border_radius=8)
    pygame.draw.rect(s, ink if active else STEEL, rect, 2 if active else 1, border_radius=8)
    x,y = rect.x+23,rect.centery
    pygame.draw.circle(s,ink,(x,y),14,0 if active else 1)
    if active and review:
        pygame.draw.lines(s,(5,21,28),False,[(x-7,y),(x-2,y+5),(x+7,y-6)],3)
    else:
        digit = fonts.text(18).render(str(number),True,(5,21,28) if active else ink)
        s.blit(digit,digit.get_rect(center=(x,y)))


@lru_cache(maxsize=1)
def _spotlight(width, height):
    """Reused light mask. The lower edge follows the first line of the scroll."""
    ramp = pygame.Surface((1, height))
    for y in range(height):
        intensity = round(155*min(1, (height-y-1)/115))
        ramp.set_at((0,y), (intensity,)*3)
    return pygame.transform.scale(ramp, (width,height)), pygame.Surface((width,height))


def light_scene(surface, backdrop, top, band_width):
    # Compensate for the reading shade above the text, without altering a cached frame.
    h = max(0, min(surface.get_height(), int(top)-12))
    if h == 0:
        return
    x = (surface.get_width()-band_width)//2
    mask, light = _spotlight(band_width,surface.get_height())
    area = (x,0,band_width,h)
    light.blit(backdrop, (0,0), area)
    light.blit(mask,(0,0),(0,mask.get_height()-h,band_width,h),special_flags=pygame.BLEND_RGB_MULT)
    surface.blit(light, (x,0), (0,0,band_width,h), special_flags=pygame.BLEND_RGB_ADD)


def film_caption(s, title, cy, fade, prompt=False):
    """Keep title graphics entirely inside the original five-second window."""
    title = fit(title, 1060)
    w,h = title.get_width()+126, title.get_height()+24
    layer = pygame.Surface((w,h), pygame.SRCALPHA)
    menu_ui.panel(layer, layer.get_rect(), edge=GOLD if prompt else STEEL, alpha=220, edge_w=1)
    for side in (-1,1):
        for i in range(3):
            x = w//2+side*(w//2-18-i*9)
            pygame.draw.line(layer, GOLD if not i else ICE, (x-3,h//2+6),(x+3,h//2-6),3)
    layer.blit(title,title.get_rect(center=(w//2,h//2)))
    layer.set_alpha(round(255*max(0,min(1,fade))))
    s.blit(layer,layer.get_rect(center=(640,cy)))
