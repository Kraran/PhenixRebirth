"""Arcade combat lighting. All coordinates come from the simulation."""
from functools import lru_cache
import math

import numpy as np
import pygame

import bullet_halo


def light(surface, x, y, radius, colour, power):
    stamp = bullet_halo.halo_surface(radius, colour, power)
    surface.blit(stamp, (int(x)-radius, int(y)-radius), special_flags=pygame.BLEND_RGB_ADD)


def growing_wing(surface, wing, root, cy, flap, side, stage, progress, overlap=0):
    """Unfold the membrane from the shoulder. Sparks follow the growing edge."""
    p = min(1., progress)
    ease = p*p*(3-2*p)
    w = round(wing.get_width()*(.13+.87*ease))
    h = round(wing.get_height()*(.15+.85*p))
    inset = round(overlap*w/wing.get_width())
    x = root-w+inset if side < 0 else root-inset
    # The joint is 18 px above the centre of the torso. Scale around it.
    anchor = -18 if overlap == 11 else 0
    y = int(cy+anchor-round((wing.get_height()//2+anchor)*h/wing.get_height())+flap*p)
    membrane = pygame.transform.smoothscale(wing, (w,h))
    color = (90,200,255) if stage == 3 else (238,82,255)
    pulse = min(1., p*6, (1-p)*6)
    membrane.fill(tuple(round(c*.42*pulse) for c in color), special_flags=pygame.BLEND_RGB_ADD)
    surface.blit(membrane, (x,y))
    edge = pygame.mask.from_surface(membrane, 90).outline()
    if not edge:
        return
    # Use the wing clock, never the simulation's random stream.
    power = round(pulse*8)/8
    for i in range(7):
        u,v = edge[int(len(edge)*((i/7 + .28*p) % 1))]
        dx,dy = x+u,y+v
        light(surface, dx, dy, 9, color, power*.75)
        t = (p*3+i*.618) % 1
        spark = tuple(round(c*power*(1-t)) for c in color)
        surface.fill(spark, (dx+round(side*t*9),dy-round(12*t),2,2), pygame.BLEND_RGB_ADD)


def hostile(surface, x, y, boss=False):
    """Split violet wake behind a pink spearhead. The wake only adds light."""
    x, y = int(x), int(y)
    h = 14 if boss else 12
    bullet_halo.draw_halo(surface, x, y + h//2)
    for k in range(12):
        v = 12-k
        surface.fill((8*v, v, 11*v), (x-2, y-k-1, 1, 1), pygame.BLEND_RGB_ADD)
        surface.fill((8*v, v, 11*v), (x+2, y-k-1, 1, 1), pygame.BLEND_RGB_ADD)
    pink = bullet_halo.HALO_COLOR
    core = (255, 180, 255)
    pygame.draw.polygon(surface, pink, [(x-3,y), (x,y+3), (x+3,y),
                                        (x+3,y+h-5), (x,y+h-1), (x-3,y+h-5)])
    pygame.draw.line(surface, core, (x,y+2), (x,y+h-2), 3 if boss else 2)
    pygame.draw.line(surface, (255,244,255), (x,y+h-5), (x,y+h-2))
    if boss:
        pygame.draw.lines(surface, core, False, [(x-3,y+4), (x,y+7), (x+3,y+4)])


def lance(surface, x, y, tip, ux=0, uy=-1, length=16, flame=False):
    """Leading edge at (x,y), with the luminous wake opposite the flight vector."""
    def point(t, side=0):
        return round(x-ux*t-uy*side), round(y-uy*t+ux*side)

    w = 5 if flame else 3
    light(surface, *point(5), 24 if flame else 18, tip, .64)
    for k in range(3):
        light(surface, *point(length-1+k*5), 9-k*2, tip, (.46, .28, .14)[k])
    pygame.draw.polygon(surface, tip, [point(0), point(5,w), point(length-4,w-1),
                                       point(length), point(length-4,1-w), point(5,-w)])
    pygame.draw.line(surface, (255,255,255), point(1), point(length-4), 3 if flame else 2)
    pygame.draw.line(surface, (255,248,225), point(5,-2), point(5,2))
    if flame:
        for side in (-1, 1):
            pygame.draw.polygon(surface, tuple((v+255)//2 for v in tip), [point(5,side), point(9,side*3), point(17,side*2)])


_shells = {}


@lru_cache(maxsize=224)
def _blast(radius, cold, frame):
    """Expanding turbulent shell around a contracting white core, in additive RGB."""
    stamp = _shells.get((radius, cold, frame))
    if stamp is not None:
        return stamp
    return _render_blast(radius, cold, frame)


def _render_blast(radius, cold, frame):
    half = radius*2
    x, y = np.mgrid[-half:half+1, -half:half+1].astype('f') / radius
    t = frame / 12
    angle = np.arctan2(y, x)
    r = np.hypot(x, y)
    waves = (.11*np.sin(7*angle+3*t) + .08*np.cos(11*angle-5*t)
             + .05*np.sin(19*angle+8*t) + .03*np.cos(33*angle))
    d = r*(1 + waves)
    shell = np.exp(-((d-.55-.65*t)/.21)**2)
    core = np.exp(-(d/(.55-.31*t))**2)
    streak = np.exp(-abs(y)*27 - x*x*1.3)
    heat = (1-t)**1.25
    colour = (46,155,255) if cold else (255,87,15)
    edge = (121,239,255) if cold else (255,206,75)
    rgb = np.empty((*r.shape, 3), dtype='uint8')
    glow = np.exp(-2*r*r)*1.25 + .8*shell
    white = core*320 + streak*125
    rim = shell**4
    for i in range(3):
        rgb[:,:,i] = np.minimum(255, heat*(white + glow*colour[i] + rim*edge[i]*.53))
    return pygame.surfarray.make_surface(rgb)


def warm_blasts():
    """Prepare the shells actually drawn by Explosion.draw, including boss debris."""
    if not _shells:
        import art_cache
        sizes = ((False, (*range(8, 16), 28, 42, 48, 70)), (True, (20, 22, 32)))
        keys = [(r, cold, frame) for cold, radii in sizes for r in radii for frame in range(13)]
        frames = art_cache.sequence(("shells", 1, sizes), len(keys),
                                    lambda: [_render_blast(*key) for key in keys], alpha=False)
        _shells.update(zip(keys, frames))
    # First shock wave should not have to allocate its buffers mid-frame.
    for side in range(64, 705, 64):
        _scratch(side)


def blast(surface, pos, radius, cold, life):
    stamp = _blast(radius, cold, round(12*(1-life)))
    surface.blit(stamp, stamp.get_rect(center=pos), special_flags=pygame.BLEND_RGB_ADD)


@lru_cache(maxsize=16)
def _scratch(side):
    return pygame.Surface((side, side))


def wave(surface, pos, radius, width, colour):
    """A thin shock front with a soft inner reflection and two bright arcs."""
    if not any(colour):
        return
    side = ((2*radius+8+63)//64)*64
    buf = _scratch(side)
    c = side//2
    area = pygame.Rect(c-radius-2, c-radius-2, 2*radius+5, 2*radius+5)
    buf.fill((0,0,0), area)
    pygame.draw.circle(buf, tuple(v//5 for v in colour), (c,c), radius, width+3)
    pygame.draw.circle(buf, tuple(v*3//4 for v in colour), (c,c), radius, 1)
    rect = (c-radius, c-radius, 2*radius, 2*radius)
    for start in (.45, math.pi+.45):
        pygame.draw.arc(buf, colour, rect, start, start+1.05, 2)
    surface.blit(buf, (pos[0]-radius-2, pos[1]-radius-2), area, pygame.BLEND_RGB_ADD)


def ember(surface, x, y, vx, vy, size, colour, fade):
    """Tapered incandescent fragment, fading to a pinpoint as it slows."""
    x, y = int(x), int(y)
    r = max(1, int(size*.55))
    head = (x, y)
    tail = (int(x-vx*.044), int(y-vy*.044))
    tint = tuple(int(c*fade) for c in colour)
    if r >= 2:
        light(surface, x, y, r*4, colour, .42)
    pygame.draw.line(surface, tuple(c//2 for c in tint), tail, head, r)
    pygame.draw.line(surface, tint, ((tail[0]+x)//2, (tail[1]+y)//2), head, r)
    hot = tuple(int((c*.45+140)*fade) for c in colour)
    pygame.draw.circle(surface, hot, head, r)

