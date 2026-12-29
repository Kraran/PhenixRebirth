"""Bake additive Space War flight and detonation frames from the approved prototypes."""
from pathlib import Path
import numpy as np
import pygame as pg
import random
from math import sin, cos, pi, exp
from functools import lru_cache
colors = [(39, 181, 255), (255, 15, 66), (255, 75, 14), (255, 34, 123), (159, 60, 255)]
white = (255, 255, 255)

def col(c, a):
    return tuple((max(0, min(255, round(v * a))) for v in c))

def mix(c, d, a):
    return tuple((min(255, round(v * (1 - a) + w * a)) for v, w in zip(c, d)))

@lru_cache(60)
def glow(w, h, c, a):
    x, y = np.mgrid[-1:1:complex(2 * w), -1:1:complex(2 * h)]
    v = np.maximum(0, 1 - np.hypot(x, y)) ** 2.5
    return pg.surfarray.make_surface(np.minimum(255, v[..., None] * np.array(c) * a).astype('uint8'))

def light(s, x, y, w, h, c, a=1):
    w = max(2, round(w))
    h = max(2, round(h))
    s.blit(glow(w, h, c, round(a, 1)), (round(x - w), round(y - h)), special_flags=pg.BLEND_RGB_ADD)

class Pen:

    def __init__(self, s, x, y, k):
        self.s = s
        self.x = x
        self.y = y
        self.k = k

    def p(self, a, b):
        return (round(self.x + a * self.k), round(self.y + b * self.k))

    def poly(self, c, *ps):
        pg.draw.polygon(self.s, c, [self.p(*p) for p in ps])

    def line(self, c, w, *ps):
        pg.draw.lines(self.s, c, False, [self.p(*p) for p in ps], max(1, round(w * self.k)))

    def glow(self, x, y, w, h, c, a=1):
        light(self.s, *self.p(x, y), w * self.k, h * self.k, c, a)

    def ellipse(self, x, y, w, h, c, th=0):
        pg.draw.ellipse(self.s, c, (*self.p(x - w, y - h), round(2 * w * self.k), round(2 * h * self.k)), max(1, round(th * self.k)) if th else 0)

def missile(s, x, y, k, kind, t):
    m, e = styles[kind]
    tip = (255, 255, 255) if kind == 4 else (100, 110, 140)
    p = Pen(s, x, y, k * (0.78 if e else 1))
    c = colors[kind]
    b = mix(c, white, 0.64)
    pulse = 0.5 + 0.5 * sin(8 * pi * t)
    steel = (63, 77, 112) if not e else (102, 27, 51)
    shell = (216, 232, 248) if not e else (255, 100, 54)
    rng = random.Random(int(t * 22))
    p.glow(-9, 0, 24, 12, c, 0.95)
    if m == 0:
        L = 40 + pulse * 5
        p.glow(-24, 0, 23, 5, c, 1)
        for v in (-1, 1):
            p.poly(steel, (-5, v * 1.6), (-12, v * 6.6), (-15, v * 6.6), (-12, v * 1))
            p.line(shell, 1, (-6, v * 2), (-12, v * 6), (-15, v * 6))
            p.line(c, 0.65, (-13, v * 4.8), (-11, v * 2.7))
            p.poly(steel, (5, v * 1), (1, v * 4.5), (-1, v * 4.5), (0, v * 2))
        p.poly(c, (-11, -1.7), (-L, 0), (-11, 1.7))
        p.poly(white, (-11, -1.2), (-24 - 4 * pulse, 0), (-11, 1.2))
        for j in range(7):
            u = (t * 2 + j / 7) % 1
            p.line(col(c, (1 - u) * 0.8), 0.54, (-14 - u * 30, sin(j * 2.4) * 3 * u), (-18 - u * 30, sin(j * 2.4) * 4 * u))
        p.poly(steel, (-12, -2.4), (7, -2.4), (16, 0), (7, 2.4), (-12, 2.4))
        p.poly(shell, (-11, -2.1), (8, -2.1), (13, 0), (6, 0.65), (-11, 0.65))
        p.poly(tip if not e else c, (7, -2.2), (12, -1.55), (17, 0), (12, 1.55), (7, 2.2))
        p.line(white, 0.65, (-10, -1.45), (9, -1.45), (15, 0))
        for a in [-9, -6, 5]:
            p.line(steel, 0.8, (a, -2), (a, 2))
        p.line(c, 1.2, (-7.5, -2), (-7.5, 2))
        p.line(b, 0.7, (-4, 1.5), (2, 1.5))
        p.glow(-13, 0, 7, 5, c, 1.5)
        p.glow(11, 0, 9, 6, c if e else tip, 0.7)
    elif m == 1:
        p.glow(-12, 0, 36, 6, c, 0.9)
        p.glow(4, 0, 16, 15, c, 1)
        p.poly(c, (-35, 0), (-2, -2), (12, 0), (-2, 2))
        p.line(white, 1.5, (-22, 0), (11, 0))
        for j in range(3):
            u = (j / 3 + t * 2) % 1
            p.ellipse(-10 - 24 * u, 0, 1.6, 4.2 * (1 - u) + 0.6, col(c, 1 - u), 0.48)
        for v in [-1, 1]:
            p.poly(steel, (-14, 6 * v), (-7, 1 * v), (0, 1 * v), (8, 3 * v), (13, 1.3 * v), (9, 4 * v), (1, 5 * v), (-6, 4 * v))
            p.line(shell, 1, (-13, v * 5.7), (-5, v * 3), (2, v * 4.3), (9, v * 3.5), (13, v * 1.6))
            p.line(c, 0.75, (-8, v * 2.4), (0, v * 2.4))
            p.line(white if e else tip, 1.1, (4, v * 4), (8, v * 3.7))
        p.ellipse(5, 0, 4.6, 3.8, c)
        p.ellipse(5, 0, 3.5, 2.7, white)
        p.glow(5, 0, 9, 8, c, 1.3)
        p.ellipse(5, 0, 2.1 + sin(t * 4 * pi), 6.4 + pulse, b, 0.52)
        p.line(b, 0.64, (8, 0), (16 + pulse, 0))
    else:
        p.glow(-14, 0, 28, 8, c, 0.68)
        for v in [-1, 1]:
            pts = [(-10, v * 3)] + [(-10 - i * 3, v * (3 + 1.6 * sin(i * 0.88 - t * 8 * pi) + rng.uniform(-1, 1))) for i in range(1, 12)]
            for j in range(len(pts) - 1):
                p.line(col(c, 1.1 - j * 0.085), 1.2, pts[j], pts[j + 1])
                p.line(col(white, 0.98 - j * 0.094), 0.45, pts[j], pts[j + 1])
            p.poly(steel, (12, 0), (-9, v * 6.6), (-13, v * 5.2), (-2, v * 1.8), (-6, 0))
            p.poly(shell, (13, 0), (-10, v * 6.4), (-5, v * 3.7))
            p.line(c, 1.15, (-11, v * 5.1), (-1, v * 2.2))
            p.glow(-9, 4 * v, 7, 5, c, 1.8)
        p.poly(c, (-9, 0), (6, -2), (18, 0), (6, 2))
        p.line(white, 1, (-5, 0), (15, 0))
        p.line(tip if not e else b, 0.7, (7, -1.55), (16, 0))
        p.glow(7, 0, 10, 6, c, 1.3)
    if kind == 4:
        p.glow(-4, 0, 26, 10, c, 1.3)
        p.line(white, 1.6, (-19, 0), (12, 0))
        for j in (-1, 1):
            p.ellipse(j * 4, 0, 2.4 + j * sin(t * 4 * pi), 6.5 + j * pulse, b, 0.75)
            p.glow(j * 4, 0, 6, 6, c, 1.1)
        p.ellipse(0, 0, 2.8, 2.8, white)

def boom(s, x, y, k, kind, age):
    if not 0 <= age < 0.68:
        return
    m, e = styles[kind]
    p = Pen(s, x, y, k)
    u = age / 0.68
    v = 1 - u
    c = colors[kind]
    b = mix(c, white, 0.58)
    heat = (255, 151, 35) if m == 0 else c
    rng = random.Random(436)
    R = (1 - v ** 3) * 42
    p.glow(0, 0, 47, 47, c, 1.35 * v)
    if kind == 4:
        p.ellipse(0, 0, R, R, col(b, v), 1.2)
        p.glow(0, 0, 52 * v, 52 * v, c, 1.7 * v)
    elif m == 0:
        p.ellipse(0, 0, R, R, col(heat, 0.94 * v), 0.9)
        for i in range(14):
            a = rng.random() * 6.28
            r = R * rng.uniform(0.16, 0.53)
            X, Y = (r * cos(a), r * sin(a))
            p.glow(X, Y, 12 * v, 12 * v, heat, 1.25 * v)
            p.glow(X, Y, 6 * v, 6 * v, (255, 239, 130), 1.25 * v)
    elif m == 1:
        for j in range(3):
            r = R - j * 6
            if r > 2:
                p.ellipse(0, 0, r, r, col(b, v * (1 - 0.28 * j)), 1.1 if j == 0 else 0.6)
        p.glow(0, 0, 54, 4, c, 2 * v)
        p.glow(0, 0, 5, 33, c, 1.3 * v)
    else:
        for i in range(9):
            a = i * 2 * pi / 9 + tweak(i, age)
            r = R * rng.uniform(0.6, 1.28)
            pts = [(0, 0)]
            for j in range(1, 9):
                q = a + 0.21 * sin(j * 4 + int(age * 20) + i)
                pts.append((r * j / 8 * cos(q), r * j / 8 * sin(q)))
            p.line(col(c, v), 1.55, *pts)
            p.line(col(b, v), 0.52, *pts)
            p.glow(*pts[-1], 5, 5, c, 1.3 * v)
    for i in range(36 if m == 0 else 21):
        a = rng.random() * 6.28
        r = R * rng.uniform(0.32, 1.45)
        X, Y = (r * cos(a), r * sin(a))
        color = heat if i % 3 else b
        p.line(col(color, v), rng.uniform(0.45, 1.1), (X, Y), (X * (1 - 0.26 * v), Y * (1 - 0.26 * v)))
        if i % 3 == 0:
            p.glow(X, Y, 4, 4, c, v)
    p.glow(0, 0, 23 * v, 23 * v, b, 2.3 * v)
    p.glow(0, 0, 13 * v, 13 * v, white, 2.5 * v)
    p.glow(0, 0, 61, 2.4, white, 2 * exp(-age * 10))

def tweak(i, t):
    return sin(i * 14) * 0.2 + t * 0.38
styles = [(0, False), (1, True), (1, True), (2, True), (0, False)]

def bake():
    dest = Path('assets/sprites/spacewar')
    for flight in (True, False):
        w, h, n = (160, 44, 60) if flight else (144, 144, 42)
        columns = 10 if flight else 7
        sheet = pg.Surface((w * columns, h * 6 * len(styles)), depth=24)
        for kind in range(len(styles)):
            for i in range(n):
                tile = pg.Surface((w * 3, h * 3))
                if flight:
                    missile(tile, 342, 66, 6, kind, i / 60)
                else:
                    boom(tile, 216, 216, 3, kind, i / 60)
                sheet.blit(pg.transform.smoothscale(tile, (w, h)), (i % columns * w, (kind * 6 + i // columns) * h))
        pg.image.save(sheet, str(dest / ('torpedoes.png' if flight else 'detonations.png')))
if __name__ == '__main__':
    bake()
