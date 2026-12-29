"""Bastion artwork. The simulation owns positions, damage and all animation clocks."""
from functools import lru_cache
from math import sin, cos, tau, exp
import random

import pygame as pg
from pygame.draw import circle, rect, line, polygon, arc

import combat_fx as fx
import scramble_base as sb
import spectre

cold = (67, 213, 255)
hot = (255, 88, 18)
ruby = (255, 43, 60)
ice = (80, 255, 235)
purple = (173, 99, 255)
steel = (75, 107, 144)
black = (3, 7, 17)


def mul(c, r):
    return tuple((max(0, min(255, round(v * r))) for v in c))


def add(c, d, r):
    return tuple((min(255, round(a * (1 - r) + b * r)) for a, b in zip(c, d)))


def lit(s, x, y, R, c, v):
    fx.light(s, round(x), round(y), R, c, max(0, min(1, round(v * 12) / 12)))


def points(x, y, w, h, d):
    return [(x + d, y), (x + w - d - 1, y), (x + w - 1, y + d), (x + w - 1, y + h - 1 - d), (x + w - 1 - d, y + h - 1), (x + d, y + h - 1), (x, y + h - 1 - d), (x, y + d)]


def block(s, x, y, w, h, c, d=3):
    p = points(x, y, w, h, d)
    polygon(s, mul(c, 0.36), p)
    pg.draw.lines(s, add(c, (204, 229, 255), 0.54), False, [p[6], p[7], p[0], p[1], p[2]])
    polygon(s, c, points(x + 2, y + 2, w - 4, h - 4, max(1, d - 1)))
    line(s, mul(c, 0.71), (x + 3, y + h - 3), (x + w - 4, y + h - 3))


def bolt(s, x, y, n=2):
    circle(s, black, (x, y), n)
    circle(s, (129, 145, 164), (x, y - 1), n - 1)


def strip(s, x, y, w, h, c):
    rect(s, black, (x - 1, y - 1, w + 2, h + 2))
    rect(s, c, (x, y, w, h))
    line(s, add(c, (255, 255, 255), 0.55), (x, y), (x + w - 1, y))


def pipe(s, a, b, w, c):
    for d, j in [(w + 3, 0.14), (w, 0.54), (int(w * 0.64), 0.91), (int(w * 0.31), 1.35), (1, 1.9)]:
        line(s, mul(c, j), a, b, d)

@lru_cache(None)
def tile(col, row):
    s = pg.Surface((26, 20))
    c = mul(steel, [0.87, 1.08, 0.82, 1][(col + row // 2) % 4])
    C = cold
    s.fill((3, 8, 17))
    block(s, 0, 0, 25, 19, c, 3)
    polygon(s, mul(c, 0.64), [(3, 4), (22, 4), (22, 7), (14, 7), (11, 11), (3, 11)])
    line(s, mul(c, 1.55), (3, 12), (11, 12))
    if row % 4 == 0:
        strip(s, 4, 6, 16, 3, C)
    elif row % 4 == 2:
        for j in range(3):
            line(s, black, (6 + 4 * j, 9), (9 + 4 * j, 5), 2)
    else:
        line(s, mul(c, 0.51), (4, 6), (16, 6))
    if col == 0:
        strip(s, 1, 6, 2, 7, ruby if row % 4 else C)
    if col == 3:
        strip(s, 21, 7, 2, 5, C)
    for x, y in [(4, 3), (20, 14)]:
        bolt(s, x, y, 1)
    return s

@lru_cache(None)
def chamber():
    s = pg.Surface((236, 646))
    c = steel
    C = cold
    s.fill((4, 9, 20))
    for y in range(0, 646, 54):
        block(s, 16, y, 198, 53, mul(c, 0.25), 8)
        for j in range(6):
            line(s, black, (45, y + 9 + j * 6), (185, y + 9 + j * 6), 3)
        for x in (16, 173):
            block(s, x, y, 42, 52, mul(c, 0.68), 6)
            for i in range(4):
                line(s, black, (x + 7, y + i * 7 + 10), (x + 30, y + i * 7 + 10), 3)
    for side in (-1, 1):
        x = 110 + side * 87
        pipe(s, (x, 0), (x, 646), 13, c)
        pipe(s, (x - side * 21, 0), (x - side * 21, 646), 7, c)
        for j in range(13):
            y = j * 52 - 8
            strip(s, x - side * 21 - 1, y + 3, 3, 41, C)
            block(s, x - 9, y, 20, 18, c)
            bolt(s, x - 5, y + 9)
            bolt(s, x + 5, y + 9)
        x = 110 + side * 101
        for y in range(0, 646, 108):
            block(s, x - 11, y, 24, 106, c, 6)
            block(s, x - 7, y + 6, 16, 93, mul(c, 0.47), 3)
            for i in range(8):
                strip(s, x - 4, y + 12 + i * 7, 10, 3, C if i < 5 else mul(C, 0.3))
            strip(s, x - 3, y + 79, 8, 9, ruby)
        for j in range(5):
            y = 66 + j * 124
            for q in range(3):
                a = x - side * 10
                qy = y + q * 7
                pipe(s, (a, qy), (a - side * 29, qy + 24), 4, mul(c, 0.9))
    for y in (0, 605):
        block(s, 0, y, 235, 41, c, 6)
        block(s, 30, y + 3, 160, 29, mul(c, 0.36), 8)
        for i in range(17):
            strip(s, 45 + i * 7, y + 11, 4, 10, ruby)
        for x in (14, 201):
            bolt(s, x, y + 17, 4)
        for i in range(10):
            line(s, (245, 175, 59), (58 + i * 10, y + 38), (64 + i * 10, y + 33), 4)
    for x in (1, 221):
        pipe(s, (x, 0), (x, 646), 5, mul(c, 0.8))
    return s


def zap(s, a, b, C, t, n=10):
    x, y = a
    u, v = b
    p = [a] + [(x + (u - x) * i / n + 6 * sin(13 * i + int(t * 18)), y + (v - y) * i / n + 6 * cos(9 * i + int(t * 16))) for i in range(1, n)] + [b]
    pg.draw.lines(s, mul(C, 0.55), False, p, 3)
    pg.draw.aalines(s, add(C, (255, 255, 255), 0.6), False, p)


def halo(s, x, y, t, frames):
    col = cold
    rim = ruby
    r = 96
    for j in (-1, 1):
        block(s, x + j * 90 - 12, y - 39, 25, 78, steel)
        for i in range(6):
            strip(s, x + j * 90 - 6, y - 29 + i * 10, 13, 5, rim)
    for R, C in [(94, (2, 5, 14)), (92, steel), (88, (8, 13, 26)), (85, mul(col, 0.34)), (81, (6, 9, 19))]:
        circle(s, C, (x, y), R)
    for i in range(12):
        a = t * 0.22 + i * tau / 12
        for R, C, w in [(92, add(steel, (189, 220, 239), 0.4), 3), (88, rim, 3), (82, col, 1)]:
            arc(s, C, (x - R, y - R, 2 * R, 2 * R), a, a + 0.405, w)
    for i in range(36):
        a = t * -0.45 + i * tau / 36
        circle(s, col, (round(x + 79 * cos(a)), round(y + 79 * sin(a))), 2 if i % 4 == 0 else 1)
    lit(s, x, y, 126, rim, 0.8)
    for j in (-1, 1):
        for i in (-1, 1):
            a = x + j * 69
            d = y + i * 66
            block(s, a - 11, d - 11, 23, 23, steel, 6)
            circle(s, black, (a, d), 7)
            circle(s, col, (a, d), 4)
            lit(s, a, d, 21, col, 0.68 + 0.28 * sin(5 * t))
            if int(t * 4) % 6 == 0:
                zap(s, (a, d), (x + j * 88, y + i * 123), col, t)
    if not frames:
        return
    img = frames[int(t * len(frames) * 2) % len(frames)]
    s.blit(img, img.get_rect(center=(x, y)))
    v = int(70 * sin(2 * t))
    line(s, mul(cold, 0.46), (x - 25, y + v), (x + 25, y + v))
    for j in (-1, 1):
        lit(s, x + j * 28, y + v, 13, col, 0.6)


def cannon(s, x, y, t, turret):
    C = ruby
    pulse = min(1, max(0, 1 - turret.fire_in / 0.85))
    x += round(5 * exp(-turret.fired * 22)) if turret.fired is not None else 0
    block(s, x - 13, y - 17, 19, 34, steel, 5)
    block(s, x - 29, y - 13, 25, 26, mul(steel, 1.2), 6)
    for j in (-1, 1):
        pipe(s, (x - 36, y + 5 * j), (x - 15, y + 5 * j), 6, steel)
        strip(s, x - 33, y + 5 * j - 1, 12, 2, C)
        strip(s, x - 36, y + 5 * j - 2, 3, 4, (236, 229, 200))
    circle(s, black, (x - 11, y), 8)
    circle(s, C, (x - 11, y), 5)
    circle(s, (255, 234, 216), (x - 11, y), 2)
    lit(s, x - 11, y, 21, C, 0.4 + 0.5 * pulse)
    lit(s, x - 36, y, 29, C, pulse ** 6)
    if turret.fired is not None and turret.fired < 0.16:
        lit(s, x - 36, y, 34, C, 1 - turret.fired / 0.16)

@lru_cache(120)
def cloud(R, cold, idx):
    stamp = pg.transform.smoothscale(fx._blast(32, cold, idx), (4 * R + 1, 4 * R + 1))
    stamp.fill((107 if R < 80 else 176,) * 3, special_flags=pg.BLEND_RGB_MULT)
    return stamp


def burst(s, x, y, t, R, d, cold=False):
    if 0 <= t < d:
        stamp = cloud(R, cold, round(12 * t / d))
        s.blit(stamp, stamp.get_rect(center=(round(x), round(y))), special_flags=pg.BLEND_RGB_ADD)


def ring(s, x, y, t, R, d, C):
    if 0 <= t < d:
        fx.wave(s, (x, y), int(4 + R * (1 - (1 - t / d) ** 2)), 2, mul(C, 1 - t / d))


def explode(s, x, y, u):
    C = ruby
    rng = random.Random(137)
    if u < 1.1:
        for i in range(12):
            a = i * tau / 12
            X = x + round(145 * cos(a))
            Y = y + round(280 * sin(a))
            zap(s, (x, y), (X, Y), mul(ice if i % 2 else purple, max(0, 1 - u)), u + i)
            lit(s, X, Y, 35, ice, 1 - u)
        ring(s, x, y, u, 230, 0.86, ice)
    burst(s, x, y, u, 110, 1.2, False)
    ring(s, x, y, u, 260, 1.1, C)
    if u < 0.26:
        for j in range(13):
            line(s, mul((250, 212, 159), (0.26 - u) * 3 * (1 - j / 13)), (x - int(366 * exp(-j * 0.43)), y + j), (1279, y + j))
    for j in range(18):
        Y = 45 + 36 * j
        X = rng.randint(1044, 1276)
        t = u - 0.17 - abs(Y - y) * 0.002 - rng.uniform(0, 0.27)
        burst(s, X, Y, t, 62, 0.78, False)
        burst(s, X - 30, Y + 10, t - 0.22, 45, 0.85)
        if t > 0:
            lit(s, X, Y, 76, hot, max(0, 0.86 - 0.55 * t))
    for i in range(150):
        a = rng.uniform(0, tau)
        v = rng.uniform(58, 394)
        Y = rng.randrange(65, 656)
        X = rng.randrange(956, 1240)
        dt = u - abs(Y - y) * 0.0023 - rng.uniform(0.13, 0.74)
        if not 0 < dt < 1.5:
            continue
        vx = v * cos(a) - 71
        vy = v * sin(a)
        X += vx * dt
        Y += vy * dt + 85 * dt * dt
        if i % 4 == 0:
            ang = a + dt * 9
            poly = [(X + 12 * cos(ang + n * tau / 4), Y + 9 * sin(ang + n * tau / 4)) for n in range(4)]
            polygon(s, mul(steel, 1 - dt * 0.59), poly)
            line(s, mul(C, 1 - dt * 0.56), poly[0], poly[1], 2)
        else:
            fx.ember(s, X, Y, vx, vy + 170 * dt, 3, C if i % 2 else (255, 187, 78), 1 - dt / 1.5)
    burst(s, x - 59, 357, u - 1.11, 130, 1.12)
    ring(s, x - 59, 357, u - 1.11, 360, 1.3, (255, 139, 49))
    for j in range(32):
        t = u - 1.3 - j * 0.033
        if t <= 0:
            continue
        X = 1200 + int(55 * sin(22 * j) - t * 59)
        Y = 70 + j * 18 - int(t * 80)
        r = int(12 + t * 29)
        puff = pg.Surface((2 * r, 2 * r), pg.SRCALPHA)
        for n in range(r, 0, -3):
            circle(puff, (77, 73, 83, int(125 * (1 - n / r) * min(1, t * 3) * max(0, 1 - t * 0.58))), (r, r), n)
        s.blit(puff, (X - r, Y - r))
        lit(s, X, Y, 13, C, max(0, 1 - t * 0.75))

@lru_cache(None)
def plates():
    return [pg.transform.smoothscale(pg.transform.rotate(pair[0], -90), (sb.RUBY_W - 1, 3 * sb.RUBY_H))
            for pair in spectre._ruby_plates()]


def warm():
    chamber()
    plates()
    for radius in (22, 45, 62, 110, 130):
        for frame in range(13):
            cloud(radius, False, frame)


def draw_belt(s, base, cam):
    belt = base.belt
    x, y = round(belt.x - cam), round(belt.top)
    if x > s.get_width() or (base.dead_for is not None and base.dead_for >= 1.4):
        return
    width, height = sb.RUBY_W * 2, belt.height
    t = base.boss.t
    films = plates()
    # Vertical supersampling keeps subpixel motion smooth at 40 px/s.
    layer = pg.Surface((width, height * 3))
    layer.fill((5, 8, 17))
    for i, row in enumerate(belt.rows):
        pos = (i * sb.RUBY_H * 3 + round(belt.offset * 3)) % (height * 3)
        for j, plate in enumerate(row):
            if not plate.alive:
                continue
            pulse = (0.5 + 0.5 * cos(pos * 0.012 - t * 6 + j * 0.4)) ** 3
            img = films[round((len(films) - 1) * pulse)]
            layer.blit(img, (j * sb.RUBY_W, pos))
            if pos + img.get_height() > height * 3:
                layer.blit(img, (j * sb.RUBY_W, pos - height * 3))
    s.blit(pg.transform.smoothscale(layer, (width, height)), (x, y))
    for edge in (x - 2, x + width):
        line(s, (125, 67, 87), (edge, y), (edge, y + height - 1), 2)
    for end in (y, y + height - 13):
        block(s, x - 4, end, width + 8, 13, (104, 51, 75))
        strip(s, x + 3, end + 4, width - 7, 4, ruby)
        lit(s, x + width // 2, end + 6, 21, ruby, 0.65 + 0.34 * sin(t * 9))


def draw_chamber(s, base, cam, frames):
    boss = base.boss
    x, y, t = round(boss.x - cam), round(boss.y), boss.t
    left, top = round(base.panel_x - cam), round(base.top)
    if left >= s.get_width():
        return
    panel = chamber()
    if base.dead_for is not None:
        # Tear the shutters away from the point of impact, outward along the rails.
        for j in range(17):
            age = max(0, base.dead_for - 0.18 - abs(top + j * 38 + 19 - y) * 0.0027)
            if age < 1:
                piece = panel.subsurface((0, j * 38, 236, 38)).copy()
                piece.set_alpha(round(255 * (1 - age)))
                s.blit(piece, (left + round(age ** 2 * 217), top + j * 38))
        return
    s.blit(panel, (left, top))
    for side in (-1, 1):
        for i in range(6):
            lit(s, x + side * 66, top + 54 + (t * 71 + i * 90) % 536, 23, cold, 0.74)
            lit(s, x + side * 87, top + 72 + 99 * i, 34, hot, 0.38 + 0.32 * sin(t * 4 + i))
    if boss.alive:
        halo(s, x, y, t, frames[int(boss.hit_flash > 0)])


def draw_effects(s, base, cam):
    boss = base.boss
    for b in base.bricks:
        if not b.alive:
            continue
        if b.blow_at is not None and b.blow_at - base.dead_for < 0.2:
            lit(s, b.x - cam, b.y, 23, hot, 1 - (b.blow_at - base.dead_for) * 5)
        elif b.row % 4 == 0:
            lit(s, b.x - cam, b.y, 13, cold, 0.28 + 0.26 * cos(b.row * 0.47 - boss.t * 5))
    for start, wx, y, energy in base.impacts:
        x, age = wx - cam, boss.t - start
        burst(s, x, y, age, 22, 0.45)
        for i in (-1, 0, 1):
            fx.ember(s, x - 180 * age, y + age * i * 155, -185, i * 155, 2,
                     ruby if energy else hot, 1 - age / 0.45)
    if base.dead_for is not None and base.dead_for < sb.DONE_AFTER:
        explode(s, round(boss.x - cam), round(boss.y), base.dead_for)
