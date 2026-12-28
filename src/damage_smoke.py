"""Soft exhaust and hull leaks. Smoke stays in world space after emission."""
from functools import lru_cache
import math

import numpy as np
import pygame


@lru_cache(maxsize=6)
def _cloud(shape):
    """Project overlapping lobes of vapour, lit from above and on the rim."""
    rng = np.random.default_rng(815 + shape)
    y, x = np.mgrid[-1:1:52j, -1:1:52j]
    density = np.exp(-5.5 * (x*x + y*y))
    for count, width, gain in ((9, .32, .56), (18, .16, .25), (30, .07, .09)):
        for _ in range(count):
            angle = rng.uniform(0, math.tau)
            radius = rng.uniform(.14, .68)
            dx, dy = x-radius*math.cos(angle), y-radius*math.sin(angle)
            density += gain*np.exp(-(dx*dx + dy*dy) / (width*rng.uniform(.65, 1.15))**2)
    density *= np.clip((1-x*x-y*y)*2.1, 0, 1)**2
    dy, dx = np.gradient(density)
    light = np.clip(2.4*dy + 1.8*dx + .24*(1-density), -.48, .85)
    opacity = 1 - np.exp(-1.32*density)
    return light, opacity


@lru_cache(maxsize=24)
def _source(shape, tone):
    light, opacity = _cloud(shape)
    base = (51, 89, 128, 164)[tone]
    rgb = (base + light[..., None]*83) * np.array([.92, 1., 1.12]) + (2, 4, 8)
    rgba = np.dstack((rgb, opacity*255)).clip(0, 255).astype('uint8')
    return pygame.image.frombytes(rgba.tobytes(), (52, 52), 'RGBA')


@lru_cache(maxsize=640)
def _stamp(shape, tone, radius):
    return pygame.transform.smoothscale(_source(shape, tone), (2*radius, 2*radius))


def prepare():
    for shape in range(6):
        for tone in range(4):
            _source(shape, tone)


def advance(trail, dt):
    if not trail:
        return
    for p in trail:
        p[4] += dt
    trail[:] = [p for p in trail if p[4] < p[5]]


def draw(surface, trail):
    for x, y, vx, vy, age, life, size, grey in trail:
        if age >= life:
            continue
        t = age/life
        # Analytic drag keeps the trajectory independent of the frame rate.
        travel = -math.expm1(-1.25*age) / 1.25
        seed = int(size*1000)
        phase = seed * 2.4
        curl = size*t*(math.sin(phase + age*7) + .55*math.sin(.6*phase + age*12))
        speed = max(1., math.hypot(vx, vy))
        x += vx*travel + vy/speed*curl
        y += vy*travel - vx/speed*curl
        radius = max(3, round(size*(1.15 + 3.2*t - .8*t*t)))
        tone = 0 if grey < 80 else 1 if grey < 125 else 2 if grey < 153 else 3
        stamp = _stamp(seed % 6, tone, radius)
        alpha = (150, 128, 114, 94)[tone] * (1-t)**1.35 * min(1., .42 + age*24)
        stamp.set_alpha(round(alpha))
        surface.blit(stamp, (round(x)-radius, round(y)-radius))
