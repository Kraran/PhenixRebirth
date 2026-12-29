"""Adventure asteroid materials. Geometry and lighting are baked by tools/bake_belts.py."""
import math
from functools import lru_cache

import pygame

import combat_fx
from settings import asset_path

SELENITE, MAGMA, GIVRE = range(3)
WEIGHTS = {
    'ast_1': (70, 15, 15),
    'ast_2': (25, 60, 15),
    'ast_3': (20, 20, 60),
    'bonus_ast_endless': (34, 33, 33),
}
FRAMES = 240
COLUMNS = 16
CELLS = {3: 132, 2: 78, 1: 44}
LIGHT = ((181, 207, 240), (255, 101, 19), (62, 202, 255))


@lru_cache(1)
def _source(family, shape):
    # Share a single decode across sizes without retaining nine full atlases for Space War.
    path = asset_path('sprites', 'asteroids', f'belt_{family}_{shape}.png')
    atlas = pygame.image.load(path).convert_alpha()
    if atlas.get_size() != (COLUMNS*CELLS[3], FRAMES//COLUMNS*CELLS[3]):
        raise ValueError(f'Invalid belt atlas: {path}')
    return atlas


@lru_cache(None)
def frames(family, shape, size):
    side = CELLS[size]
    atlas = _source(family, shape)
    if size != 3:
        atlas = pygame.transform.smoothscale(atlas, (COLUMNS*side, FRAMES//COLUMNS*side))
    return tuple(atlas.subsurface((i%COLUMNS*side, i//COLUMNS*side, side, side)) for i in range(FRAMES))


def warm(sizes=CELLS):
    # Space War uses only the smallest rocks.
    for family in range(3):
        for shape in range(3):
            for size in sizes:
                frames(family, shape, size)


@lru_cache(120)
def _cloud(family, radius):
    image = pygame.Surface((radius*2, radius*2), pygame.SRCALPHA)
    tint = ((169, 167, 162), (91, 61, 58), (136, 190, 237))[family]
    for r in range(radius, 0, -1):
        pygame.draw.circle(image, (*tint, int(125*(1-r/radius)**1.4)), (radius,radius), r)
    return image


def dust(screen, p, a):
    radius = max(2, round(p.size*(1.9-a)))
    cloud = _cloud(p.family, radius)
    cloud.set_alpha(round(225*a))
    screen.blit(cloud, (round(p.x)-radius, round(p.y)-radius))


def glint(screen, x, y, strength):
    if strength < .12:
        return
    x, y = round(x), round(y)
    length = max(1, round(7*strength))
    c = tuple(round(v*strength) for v in (179, 246, 255))
    combat_fx.light(screen, x, y, 11, (70, 167, 255), round(strength*5)/10)
    pygame.draw.line(screen, c, (x-length,y), (x+length,y))
    pygame.draw.line(screen, c, (x,y-length), (x,y+length))


def fragment(screen, p, a):
    age = p.max-p.life
    phase = p.size*31
    if p.family == MAGMA:
        # Dense droplets cool from white gold to red and leave short lava trails.
        hot = (255, 209, 66) if a > .76 else (255, 86, 15)
        combat_fx.ember(screen, p.x, p.y, p.vx*1.6, p.vy*1.6, p.size*a*1.5, hot, a)
        return
    ice = p.family == GIVRE
    angle = phase + age*(9 if ice else 5)
    dx, dy = math.cos(angle), math.sin(angle)
    r = p.size*(.4+.85*a)
    length = r*(2.3 if ice else 1.25)
    width = r*(.55 if ice else .91)
    def point(u, v):
        return round(p.x+u*dx-v*dy), round(p.y+u*dy+v*dx)
    head, tail = point(length,0), point(-length*.73,0)
    dark, bright = ((63,124,224),(175,250,255)) if ice else ((83,97,126),(219,216,205))
    pygame.draw.polygon(screen, tuple(int(c*a) for c in dark), (head,point(0,width),tail,point(-r,-width*.4)))
    pygame.draw.polygon(screen, tuple(int(c*a) for c in bright), (head,point(0,-width),tail))
    if ice:
        glint(screen, *head, a*max(0,math.cos(angle*2))**8)


def flash(screen, p, a):
    color = LIGHT[p.family]
    radius = round(p.size*(.42+1.15*(1-a)))
    combat_fx.light(screen, p.x, p.y, round(p.size*1.6), color, round(a*10)/10)
    if a > .45:
        combat_fx.light(screen, p.x, p.y, round(p.size*.82), (255,251,231), round(a*8)/10)
    if p.family == MAGMA:
        combat_fx.wave(screen, (int(p.x),int(p.y)), radius, 2, tuple(int(c*a) for c in color))
    elif p.family == GIVRE:
        for i in range(8):
            angle = i*math.pi/4 + .21
            dx, dy = math.cos(angle)*radius, math.sin(angle)*radius
            pygame.draw.aaline(screen, tuple(int(c*a) for c in color),
                               (p.x+.45*dx,p.y+.45*dy), (p.x+dx,p.y+dy))
