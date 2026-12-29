"""Lighting and instrument artwork for the front end, at playfield resolution."""
from functools import lru_cache
import math

import numpy as np
import pygame

from settings import BASE_WIDTH, BASE_HEIGHT

ICE = (85, 211, 255)
GOLD = (255, 208, 83)
TINTS = {"argent": (185, 225, 255), "gold": GOLD, "blue": (70, 155, 255),
         "red": (255, 93, 64), "green": (73, 247, 151), "violet": (206, 117, 255)}


@lru_cache(maxsize=2)
def horizon(title):
    import art_cache
    return art_cache.picture(("horizon", 1, title, BASE_WIDTH, BASE_HEIGHT), lambda: _horizon(title))


def _horizon(title):
    """A backlit limb, with clouds foreshortened towards the horizon."""
    w, h = BASE_WIDTH, BASE_HEIGHT
    rng = np.random.default_rng(726)
    radius = 1050 if title else 1380
    top = 274 if title else 493
    x = np.arange(w, dtype='f')[:, None] - w/2
    y = np.arange(h, dtype='f')[None, :] - top
    depth = radius - np.hypot(x, y-radius)
    land = np.clip(depth, 0, None)
    # Map turbulent noise to the receding surface of the planet.
    u = np.clip((x+w/2 + x*land*.00038).astype(int)+120, 0, w+239)
    v = np.minimum(h-1, (np.sqrt(land)*31).astype(int))
    clouds = np.zeros((w,h), dtype='f')
    for cell in (128, 64, 32, 16, 8, 4):
        grid = rng.integers(0, 256, ((w+240)//cell, h//cell), dtype='uint8')
        pic = pygame.surfarray.make_surface(np.repeat(grid[...,None], 3, axis=2))
        tile = pygame.surfarray.array3d(pygame.transform.smoothscale(pic, (w+240,h)))[:,:,0]
        clouds += (tile[u,v].astype('f')/255-.5)*(cell/128)**.47
    sea = np.clip(.34 + clouds, 0, 1.4)*np.exp(-land/118)
    d = abs(depth)
    air = np.exp(-d/32) + .36*np.exp(-d/105)
    rim = np.exp(-d/4)*.85 + np.exp(-d/1.35)
    light = np.exp(-((x+385)/200)**2)
    rgb = np.empty((w,h,3), dtype='f')
    for i, (sky, edge, glint, rock) in enumerate(zip((16,64,151), (106,214,255), (190,94,5), (30,74,129))):
        rgb[:,:,i] = (5,10,26)[i] + air*(sky + light*glint) + edge*rim + rock*sea
    alpha = np.where(depth >= 0, 255, np.minimum(255,air*310))
    if not title:
        rgb *= .48
        alpha[depth < 0] *= .83
    out = pygame.Surface((w,h), pygame.SRCALPHA)
    pygame.surfarray.blit_array(out, np.minimum(255,rgb).astype('uint8'))
    pygame.surfarray.pixels_alpha(out)[:] = alpha.astype('uint8')
    return out


def logo_flames(frame):
    """Continue clipped flame tips into a clear margin, keeping the title layout fixed."""
    w, h = frame.get_size()
    pad = 22
    extended = pygame.Surface((w, h+2*pad), pygame.SRCALPHA)
    extended.blit(frame, (0,pad))
    # Follow the outward sweep of the wings and the curl of the tail. Sample
    # only the last few rows so the lettering is never reflected into the fire.
    x = np.arange(w)[:,None]
    d = np.arange(pad)[None,:]
    src = pygame.surfarray.pixels2d(frame)
    dst = pygame.surfarray.pixels2d(extended)
    for top in (True, False):
        drift = np.tanh((x-w/2)/40)*1.12 if top else -.48
        bend = drift*d + (1-np.cos(d*.32))*1.6
        u = np.clip(np.rint(x-bend).astype(int),0,w-1)
        v = d//3 if top else h-1-d//3
        rows = pad-1-d if top else pad+h+d
        dst[x,rows] = src[u,v]
    del dst, src
    alpha = pygame.surfarray.pixels_alpha(extended)
    for rows in (pad-1-d, pad+h+d):
        reach = pad-7 + 2*np.sin(x*.45) + 2*np.cos(x*.17)
        fade = np.clip(1-d/reach,0,1)**1.45
        alpha[x,rows] = (alpha[x,rows]*fade).astype('uint8')
    del alpha
    return extended


@lru_cache(maxsize=1)
def sunrise():
    x,y = np.mgrid[-250:251, -105:106].astype('f')
    d = np.hypot(x,y)
    bloom = np.exp(-d/38)
    beam = np.exp(-abs(y)/1.8-abs(x)/109)
    core = np.exp(-d/7)*1.8
    rgb = np.stack([255*(core+bloom+beam), 245*(core+.6*bloom+.83*beam),
                    230*(core+.25*bloom+.62*beam)], axis=2)
    rgb *= (np.clip((105-abs(y))/55, 0, 1)*np.clip((250-abs(x))/70, 0, 1))[:,:,None]
    return pygame.surfarray.make_surface(np.minimum(255,rgb).astype('uint8'))


def backdrop(game):
    surf = game.game_surface
    title = game.menu_screen == "main"
    surf.blit(horizon(title), (0,0))
    if not title:
        return
    clock = game.starfield.elapsed
    glow = sunrise()
    dx = round(8*math.sin(clock*.6))
    surf.blit(glow, glow.get_rect(center=(255+dx,347-round(.4*dx))), special_flags=pygame.BLEND_RGB_ADD)
    # Flecks rise from the two wings. No gameplay random numbers are consumed.
    if getattr(game, "april_gag", "") == "boom":
        return
    for i in range(54):
        t = (i*.618 + clock*(.21 + .03*(i%7))) % 1
        x = 640 + (-1 if i%2 else 1)*(99+i*41%104 + t*85) + math.sin(i+t*6)*8
        y = 287 - 95*(i%5)/4 - 214*t
        k = math.sin(math.pi*t)
        col = (int(254*k), int((108+i%4*30)*k), int(48*k))
        pygame.draw.line(surf, col, (x,y), (x+1,y-1-i%3), 1 if i%4 else 2)


def rule(surf, center_y, text_width, color=ICE, center_x=BASE_WIDTH//2):
    """Tapered rails on either side of a heading."""
    for side in (-1, 1):
        start = center_x + side*(text_width//2+24)
        if not 0 <= start < BASE_WIDTH:
            continue
        span = min(175, start-16 if side < 0 else BASE_WIDTH-start-16)
        if span < 20:
            continue
        for i in range(span):
            k = (1-i/span)**1.5
            surf.set_at((start+side*i, center_y), tuple(int(c*k) for c in color))
        for i in range(3):
            x = start+side*(i*8)
            col = tuple(round(c*(1-i*.23)) for c in color)
            pygame.draw.polygon(surf, col, [(x,center_y-4),(x+3,center_y),(x,center_y+4),(x-3,center_y)])


def glyph(surface, name, x, y, color):
    """Line symbols for title and pause menus."""
    def path(points, closed=False):
        pygame.draw.lines(surface, color, closed, [(x+a,y+b) for a,b in points], 2)
    if name == "help":
        pygame.draw.circle(surface, color, (x,y), 11, 2)
        path([(0,-2),(0,6)])
        pygame.draw.circle(surface, color, (x,y-6), 2)
    elif name in ("play","resume"):
        path([(-7,-10),(10,0),(-7,10)], True)
        path([(-2,-3),(3,0),(-2,3)], True)
    elif name == "story":
        pygame.draw.circle(surface,color,(x,y),8,2)
        path([(-8,0),(-14,6),(-10,7),(5,1),(14,-6),(11,-7),(7,-6)])
    elif name == "extras":
        path([(0,-12),(3,-4),(12,-4),(5,2),(7,10),(0,5),(-7,10),(-5,2),(-12,-4),(-3,-4)],True)
    elif name == "options":
        for i, offset in enumerate((-5,5,-2)):
            line = i*8-8
            path([(-10,line),(10,line)])
            pygame.draw.circle(surface,color,(x+offset,y+line),3)
    elif name == "quit":
        pygame.draw.arc(surface,color,(x-10,y-9,21,21),2.02,7.40,2)
        path([(0,-12),(0,1)])


@lru_cache(maxsize=18)
def instrument(color, active):
    """Projected docking grid and a radial scale behind the ship."""
    w,h = 360,320
    s = pygame.Surface((w,h),pygame.SRCALPHA)
    x,y = np.mgrid[-180:180,-160:160].astype('f')
    r = np.hypot(x,y)
    k = np.exp(-r*r/9600)*(.36 if active else .13)
    rgb = np.array([4,12,25]) + k[...,None]*np.array(color)
    pygame.surfarray.blit_array(s, rgb.astype('uint8'))
    pygame.surfarray.pixels_alpha(s)[:] = np.minimum(255, np.maximum(0,(169-r)*8)).astype('uint8')
    dim = tuple(c//4 for c in color)
    for radius in (88,116,132):
        pygame.draw.circle(s,dim,(180,160),radius,1)
    for i in range(60):
        a = i*math.tau/60
        def point(d):
            return round(180+math.cos(a)*d), round(160+math.sin(a)*d)
        pygame.draw.line(s, color if i%5 == 0 else dim, point(118),point(128 if i%5 == 0 else 123),2 if i%5==0 else 1)
    for side in (-1,1):
        for i in range(-5,6):
            bx, by = 180+side*148, 160+i*9
            pygame.draw.line(s, dim, (bx,by), (bx+side*(12 if i==0 else 5),by))
    return s


def scope(surf, cx, cy, tint, active, clock):
    color = TINTS[tint] if active else (89,148,193)
    surf.blit(instrument(color, active), (cx-180,cy-160))
    if active:
        for i in range(3):
            a = clock*.55 + i*math.tau/3
            pygame.draw.arc(surf, color, (cx-134,cy-134,268,268), a, a+.61, 3)
            x, y = round(cx+133*math.cos(a)), round(cy-133*math.sin(a))
            pygame.draw.circle(surf,(229,252,255),(x,y),2)


def swatches(surf, cx, cy, available, tint, active):
    for i, key in enumerate(available):
        x = cx + int((i-(len(available)-1)/2)*51)
        color = TINTS[key]
        if tint == key:
            pygame.draw.rect(surf, (250,252,255) if active else (120,159,186),
                             (x-21,cy-10,42,20), 2, border_radius=4)
        pygame.draw.rect(surf, color, (x-16,cy-5,32,10), border_radius=2)
        pygame.draw.line(surf,tuple((c+255)//2 for c in color),(x-14,cy-4),(x+13,cy-4))


@lru_cache(maxsize=1)
def defeat_light():
    """Darken the field and light the edges like hot metal."""
    x = np.linspace(-1, 1, BASE_WIDTH, dtype='f')[:,None]
    y = np.linspace(-1, 1, BASE_HEIGHT, dtype='f')[None,:]
    d = np.maximum(abs(x), abs(y))
    heat = np.exp(-abs(y)*7) * (.35 + abs(x)) + d**10*.38
    layer = pygame.Surface((BASE_WIDTH,BASE_HEIGHT), pygame.SRCALPHA)
    rgb = np.stack((9+125*heat, 6+18*heat, 19+5*heat), axis=2)
    pygame.surfarray.blit_array(layer, rgb.astype('uint8'))
    pygame.surfarray.pixels_alpha(layer)[:] = (153+53*d**4).astype('uint8')
    return layer


def defeat_frame(surface, width, clock, pulse):
    """Swept wing blades, warning rails and drifting sparks around the title."""
    cx, cy = surface.get_rect().center
    red = (255, round(58+52*pulse), 45)
    for sign in (-1,1):
        reach = min(210, cx-width//2-24)
        if reach < 35:
            continue
        x = cx + sign*(width//2+9)
        for i in range(4):
            y = cy-44+i*25
            tip = x+sign*int(reach*(1-.18*i))
            blade = [(x,y),(tip,y-36+i*7),(tip-sign*24,y-12+i*7),(x,y+17)]
            pygame.draw.polygon(surface, (141-19*i,25,24), blade)
            pygame.draw.lines(surface, red, False, blade[:2], 3)
            pygame.draw.line(surface, (255,190,103), (x,y), (x+sign*24,y-4), 2)
        for i in range(48):
            t = (i*.618+clock*(.32+.06*(i%6)))%1
            px = x+sign*(i*47%reach + 60*t)
            py = cy+70-i%4*19-163*t
            k = math.sin(math.pi*t)
            pygame.draw.line(surface, (int(255*k),int((76+36*(i%4))*k),int(48*k)),
                             (px,py),(px+sign*2,py-2-i%4),1+i%2)
        for offset in (-60,60):
            end = cx + sign*width//2
            y = cy+offset
            pygame.draw.line(surface,red,(cx,y),(end,y),2)
            pygame.draw.line(surface,(255,212,147),(end,y),(end-sign*54,y),3)
