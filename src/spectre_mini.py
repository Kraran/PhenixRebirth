"""Spectre in the asteroid belts, paint missions and Space War. All clocks use game time."""
import math
from functools import lru_cache

import pygame

from settings import asset_path

FPS = 60
BREAK_FRAMES = 72
BREAK_TIME = BREAK_FRAMES / FPS


@lru_cache(None)
def _frames(name, w, h, count, cols):
    sheet = pygame.image.load(asset_path("sprites", "asteroids", "spectre_" + name + ".png")).convert_alpha()
    return tuple(sheet.subsurface((i % cols * w, i // cols * h, w, h)) for i in range(count))


def hull():
    return _frames("hull", 132, 68, 192, 16)


def cannon():
    return _frames("gun", 132, 68, 46, 8)


def breakup():
    return _frames("break", 272, 208, BREAK_FRAMES, 9)


def warm():
    hull()
    cannon()
    breakup()


class Spectre:
    """One clock per saucer, including independently firing twins."""
    def __init__(self, vx):
        self.direction = 1 if vx > 0 else -1
        self.bank = 0.0
        self.recoil = 0.0
        self.charge_time = .54
        self.kick_time = .21

    def advance(self, dt, vertical_speed):
        target = -self.direction * vertical_speed * (6 / 110)
        self.bank += (target - self.bank) * (1 - math.exp(-8.5 * dt))
        self.recoil = max(0., self.recoil - dt)

    def fired(self, interval):
        # Compress both phases at high endless levels without changing fire cadence.
        self.kick_time = min(.21, interval * .28)
        self.charge_time = min(.54, interval * .65)
        self.recoil = self.kick_time

    def gun_index(self, remaining):
        if self.recoil > 0:
            return 33 + min(12, int(13 * (1 - self.recoil / self.kick_time)))
        return round(32 * min(1., max(0., 1 - remaining / self.charge_time)))

    def angle(self, age):
        return self.bank + 1.35 * math.sin(age * 4.3)

    def image(self, age, remaining, scale=1.0):
        frames = hull()
        phase = int(age * FPS + 1e-7) * self.direction
        img = frames[phase % len(frames)].copy()
        img.blit(cannon()[self.gun_index(remaining)], (0, 0))
        return pygame.transform.rotozoom(img, self.angle(age), scale)


class Wreck:
    """A spent saucer leaves the collision list immediately. Its pieces drift and slow."""
    def __init__(self, now, x, y, vx, vy, angle, scale=1.0):
        self.start = now
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.angle, self.scale = angle, scale

    def draw(self, surface, now, wrap=None):
        elapsed = now - self.start
        index = int(elapsed * FPS + 1e-7)
        if not 0 <= index < BREAK_FRAMES:
            return
        drift = (1 - math.exp(-6 * elapsed)) / 6
        center = round(self.x + self.vx * drift), round(self.y + self.vy * drift)
        frame = pygame.transform.rotozoom(breakup()[index], self.angle, self.scale)
        if wrap:
            wrap(surface, frame, *center)
        else:
            surface.blit(frame, frame.get_rect(center=center))
