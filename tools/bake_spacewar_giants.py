"""Bake Space War gas giants from procedural equirectangular cloud fields. Run from repository root."""
from pathlib import Path
import numpy as np
import pygame as pg
from numpy import sin, cos, exp, pi, sqrt
keys = ['jupiter', 'saturn', 'uranus', 'neptune']
radii = [76, 64, 40, 38]
tints = [(255, 154, 80), (255, 211, 130), (66, 255, 235), (66, 123, 255)]
clip = lambda x: np.clip(x, 0, 1)

def tex(k):
    H, W = (512, 1024)
    rng = np.random.default_rng(576 + k)
    y, x = np.mgrid[:H, :W].astype('f')

    def noise(n, m):
        a = rng.standard_normal((m + 1, n)).astype('f')
        u, v = (x * n / W, y * m / H)
        i, j = (u.astype(int), v.astype(int))
        u -= i
        v -= j
        u = u * u * (3 - 2 * u)
        v = v * v * (3 - 2 * v)
        return (a[j, i] * (1 - u) + a[j, (i + 1) % n] * u) * (1 - v) + (a[j + 1, i] * (1 - u) + a[j + 1, (i + 1) % n] * u) * v
    a = noise(12, 28)
    b = noise(44, 100)
    c = noise(144, 230)
    d = noise(450, 480)
    f = a * 0.6 + b * 0.32 + c * 0.17 + d * 0.08
    v = (y - 256) / 163
    u = x * 2 * pi / W - pi
    w = v + (0.018 if k != 1 else 0.005) * f + 0.009 * sin(6 * u + 10 * v)
    if k == 0:
        s = 0.6 + 0.19 * cos(w * 16) + 0.12 * sin(30 * w) + 0.085 * sin(w * 94) + 0.04 * sin(207 * w) + 0.08 * f + 0.045 * c
        s -= 0.42 * exp(-((abs(w) - 0.28) / 0.083) ** 2) + 0.18 * abs(v)
        palette = ['4c2634', 'a44b2a', 'd98a50', 'f4c38b', 'ffedca', 'fff8dc']
    elif k == 1:
        s = 0.72 - 0.36 * abs(w) + 0.06 * cos(w * 31) + 0.032 * sin(w * 115) + 0.035 * f + 0.035 * sin(190 * w) + 0.13 * exp(-(w / 0.15) ** 2)
        palette = ['364059', '8f7057', 'c69251', 'eabb76', 'ffe6a4', 'fff3cd']
    elif k == 2:
        s = 0.43 + 0.075 * f + 0.066 * sin(16 * w) + 0.026 * sin(70 * w) + 0.28 * clip((w - 0.3) * 2) + 0.09 * sin(w * 3)
        palette = ['075780', '078596', '2ababe', '70e4d8', 'c4fff2', 'edffff']
    else:
        s = 0.34 + 0.092 * f + 0.08 * cos(18 * w) + 0.035 * sin(w * 92) + 0.54 * clip((a + 0.5 * b - 1.42) * 1.5) * exp(-((w + 0.25) / 0.52) ** 2)
        palette = ['090f56', '1533a7', '115de1', '2c9fff', '91dfff', 'edffff']

    def rgb(hex):
        return list(bytes.fromhex(hex))

    def colors(s, p):
        return np.stack([np.interp(s, np.linspace(0, 1, len(p)), q) for q in zip(*map(rgb, p))], -1)
    result = colors(s, palette)
    if k in (0, 3):
        for i, (cx, cy, rx, ry) in enumerate([(-0.32, 0.34, 0.275, 0.126), (1.3, -0.48, 0.145, 0.075), (-1.65, -0.33, 0.16, 0.09), (2.6, 0.32, 0.21, 0.115)]):
            dx = (u - cx) / rx
            dy = (v - cy) / ry
            r = np.hypot(dx, dy) + 0.065 * f
            q = np.arctan2(dy, dx)
            storm = 0.29 + 0.18 * sin(16 * r + q * 2 + f) + 0.12 * f + 0.55 * exp(-((r - 1) / 0.23) ** 2)
            p = ['761e18', 'c73715', 'fc8038', 'ffe3ab', 'ffefc0'] if k == 0 else ['050e48', '06175a', '0e318c', '65c3ff', 'ffffff']
            alpha = clip((1.4 - r) * 3)[..., None]
            result = result * (1 - alpha) + colors(storm, p) * alpha
    return result.astype('f')

class Orbit:

    def __init__(self, k, scale=1):
        self.k = k
        self.R = radii[k]
        self.tex = tex(k)
        R = radii[k] * scale
        h = round(R * 1.45)
        w = round(R * (2.59 if k == 1 else 1.48))
        self.size = (w * 2, h * 2)
        y, x = np.mgrid[-h:h, -w:w].astype('f')
        # Swirl the vortex core, fading to the surrounding atmospheric flow.
        x = (x + 0.5) / R
        y = (y + 0.5) / R
        th = [0.095, 0.32, 1.35, -0.3][k]
        X = x * cos(th) - y * sin(th)
        Y = x * sin(th) + y * cos(th)
        r = np.hypot(x, y)
        self.base = np.zeros((h * 2, w * 2, 4), 'f')
        self.base[:, :, :3] = tints[k]
        self.base[:, :, 3] = 210 * exp(-np.maximum(r - 1, 0) * 12)
        self.body = mask = r < 1 + 0.5 / R
        z = sqrt(clip(1 - r[mask] ** 2))
        y0 = Y[mask]
        x0 = X[mask]
        self.alpha = clip((1 - r[mask]) * R + 0.5)[:, None]
        tilt = [0.115, 0.275, -0.24, 0.15][k]
        self.v = np.arcsin(np.clip(y0 * cos(tilt) - z * sin(tilt), -1, 1))
        self.u = np.arctan2(x0, z * cos(tilt) + y0 * sin(tilt))
        self.direction = -1 if k == 2 else 1
        l = -0.68 * x[mask] - 0.42 * y[mask] + 0.6 * z
        self.light = (0.105 + 0.94 * (np.logaddexp(0, 12 * (l + 0.07)) / 12) ** 0.65)[:, None]
        self.rim = (1 - z) ** 3.6 * (0.68 + 0.54 * l)
        self.outline = (1 - z) ** 1.85
        if k == 1:
            ring = np.hypot(X, Y / 0.27)
            a = (ring - 1.22) / 1.18
            self.rings = ms = (a > 0) & (a < 1) & ((Y > 0) | (r > 1))
            a = a[ms]
            self.theta = np.arctan2(Y[ms] / 0.27, X[ms])
            shade = clip((np.hypot(Y[ms] / 0.27 - X[ms] * 0.35, X[ms] * 0.56) - 0.93) * 7)
            shade = np.where((X[ms] > 0) & (Y[ms] < 0), 0.18 + 0.82 * shade, 1)
            level = 0.88 + 0.062 * sin(65 * a) + 0.06 * sin(36 * a) + 0.026 * sin(123 * a)
            level *= np.interp(a, [0, 0.15, 0.23, 0.54, 0.61, 0.64, 0.69, 0.7, 0.9, 0.92, 0.94, 1], [0.12, 0.4, 0.85, 1.1, 1.14, 0.11, 0.08, 0.8, 0.93, 0.35, 0.92, 0.47])
            self.base[ms, :3] = np.array([255, 222, 166]) * shade[:, None]
            self.base[ms, 3] = clip(level) * 255
            self.light *= 1 - 0.48 * clip((self.v[:, None] - 0.02) * 60) * clip((0.14 - self.v[:, None]) * 68) * clip((0.4 - x0[:, None]) * 5)

    def body_frame(self, phase):
        # Oscillating shear gives neighbouring bands different velocities without a seam at wrap.
        k = self.k
        u = self.u - self.direction * phase + 0.019 * sin(phase * 3) * cos(15 * self.v)
        v = self.v.copy()
        if k in (0, 3):
            x = ((u + 0.32 + pi) % (2 * pi) - pi) / 0.275
            y = (v - 0.34) / 0.126
            angle = 0.7 * sin(phase * 4) * exp(-1.6 * (x * x + y * y))
            u += 0.275 * (x * (cos(angle) - 1) - y * sin(angle))
            v += 0.126 * (x * sin(angle) + y * (cos(angle) - 1))
        col = (u / (2 * pi) + 0.5) * 1024 % 1024
        row = clip(v / pi + 0.5) * 511
        i = col.astype(int) % 1024
        j = np.minimum(row.astype(int), 510)
        f = (col % 1)[:, None]
        g = (row - j)[:, None]
        ix = (i + 1) % 1024
        m = self.tex
        c = ((m[j, i] * (1 - f) + m[j, ix] * f) * (1 - g) + (m[j + 1, i] * (1 - f) + m[j + 1, ix] * f) * g) * self.light
        c += self.rim[:, None] * np.array(tints[k]) + self.outline[:, None] * [12, 25, 48]
        if k in (2, 0):
            q = self.u * 4 + phase * (9 if k == 2 else 7)
            p = abs(v) - 1.04 + 0.04 * sin(q) + 0.025 * sin(q * 3 + phase * 4)
            aur = (exp(-(p / 0.038) ** 2) + 0.45 * exp(-(p / 0.135) ** 2)) * (0.58 + 0.28 * sin(3 * q) + 0.14 * cos(8 * q))
            c += aur[:, None] * ([60, 100, 124] if k == 0 else [40, 255, 171])
        a = np.zeros((*self.body.shape, 3), 'f')
        a[self.body] = c * self.alpha + np.array(tints[k]) * 0.67 * (1 - self.alpha)
        if k == 1:
            rings = self.rings & self.body
            alpha = self.base[rings, 3:4] / 255
            a[rings] = a[rings] * (1 - alpha) + self.base[rings, :3] * 0.92 * alpha
        return image(a, 'RGB')

    def bake(self):
        k = self.k
        key = keys[k]
        # Black opaque backing allows RGB interpolation without blending the alpha mask twice.
        background = self.base.copy()
        background[self.body] = [0, 0, 0, 255]
        if k == 1:
            background[self.rings & ~self.body, :3] *= 0.92
            shine = pg.Surface((320 * 6, 152 * 6), depth=24)
            for i in range(36):
                glint = np.zeros((*self.body.shape, 3), 'f')
                weight = (0.5 + 0.5 * cos(self.theta * 3 - 2 * pi * i / 36)) ** 5
                glint[self.rings] = self.base[self.rings, :3] * (weight[:, None] * 0.16 * self.base[self.rings, 3:4] / 255)
                shine.blit(crop(image(glint, 'RGB'), 320, 152), (i % 6 * 320, i // 6 * 152))
            pg.image.save(shine, str(DEST / 'rings.png'))
        base = image(background, 'RGBA')
        pg.image.save(base, str(DEST / (key + '_sky.png')))
        side = 2 * self.R + 2
        atlas = pg.Surface((side * 20, side * 20), depth=24)
        for i in range(400):
            frame = crop(self.body_frame(i * 2 * pi / 400), side, side)
            atlas.blit(frame, (i % 20 * side, i // 20 * side))
            if i == 0:
                base.blit(frame, frame.get_rect(center=base.get_rect().center), special_flags=pg.BLEND_RGB_ADD)
                if k != 1:
                    alpha = pg.surfarray.pixels_alpha(base)
                    alpha[~self.body.T] = 0
                    del alpha
                dim = [160, 320, 100, 100][k]
                poster = pg.Surface((dim, dim), pg.SRCALPHA)
                poster.blit(base, base.get_rect(center=(dim // 2, dim // 2)))
                pg.image.save(poster, str(DEST / (key + '_poster.png')))
        pg.image.save(atlas, str(DEST / (key + '_clouds.png')))
        print(key, flush=True)

def image(a, fmt):
    return pg.image.frombuffer(np.clip(a, 0, 255).astype('uint8').tobytes(), (a.shape[1], a.shape[0]), fmt)

def crop(img, w, h):
    r = pg.Rect(0, 0, w, h)
    r.center = img.get_rect().center
    return img.subsurface(r)
DEST = Path('assets/sprites/spacewar')
if __name__ == '__main__':
    for k in range(4):
        Orbit(k).bake()
