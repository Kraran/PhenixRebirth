"""Visuals only. Torpedo and missile motion stays in spacewar and antimatter."""
import math
from functools import lru_cache

import pygame

import combat_fx
from settings import BASE_HEIGHT, BASE_WIDTH, asset_path

LANCE, RUBY, AMBER, FULGUR, OMEGA = range(5)
COLORS = ((39, 181, 255), (255, 15, 66), (255, 75, 14), (255, 34, 123), (159, 60, 255))
DURATION = {"launch": .15, "fade": .24, "planet": .7, "ship": .7, "rock": .7, "shield": .7}


@lru_cache(None)
def _load(name, columns, width, height):
    atlas = pygame.image.load(asset_path("sprites", "spacewar", name + ".png")).convert()
    return tuple(tuple(atlas.subsurface((x*width, (row*6+y)*height, width, height))
                       for y in range(6) for x in range(columns)) for row in range(len(COLORS)))


def warm():
    return _load("torpedoes", 10, 160, 44), _load("detonations", 7, 144, 144)


def _centers(x, y, wrap, margin):
    yield x, y
    if wrap:
        dx = BASE_WIDTH if x < margin else -BASE_WIDTH if x > BASE_WIDTH-margin else 0
        dy = BASE_HEIGHT if y < margin else -BASE_HEIGHT if y > BASE_HEIGHT-margin else 0
        if dx:
            yield x+dx, y
        if dy:
            yield x, y+dy
        if dx and dy:
            yield x+dx, y+dy


def draw_shot(surface, shot, model, tip, scale=1.0):
    """Align the thrust axis with actual velocity, including inherited orbital velocity."""
    angle = math.atan2(shot.vy, shot.vx)
    ux, uy = math.cos(angle), math.sin(angle)
    frame = warm()[0][model][int(shot.age*60) % 60]
    life = getattr(shot, "life", 1.)
    # Keep the nozzle fixed while the plume grows and then shrinks before burnout.
    thrust = min(1., shot.age/.095, max(0., life/.15))
    if thrust < 1:
        frame = frame.copy()
        frame.fill((0, 0, 0), (0, 0, round(84*(1-thrust)), frame.get_height()))
    sprite = pygame.transform.rotozoom(frame, -math.degrees(angle), scale*.5)
    power = min(1., max(0., life/.15))
    if power < 1:
        sprite.fill((round(255*power),)*3, special_flags=pygame.BLEND_RGB_MULT)
    for x, y in _centers(shot.x, shot.y, model == LANCE, 54):
        # The baked frame has 17 px of extra room aft for the exhaust.
        center = round(x-17*ux*scale), round(y-17*uy*scale)
        surface.blit(sprite, sprite.get_rect(center=center), special_flags=pygame.BLEND_RGB_ADD)
        if model == LANCE:
            def point(a, b):
                return round(x+ux*a-uy*b), round(y+uy*a+ux*b)
            pygame.draw.polygon(surface, tuple(round(v*power) for v in tip),
                                (point(7, -2), point(12, -1.5), point(16, 0), point(12, 1.5), point(7, 2)))
            pygame.draw.aaline(surface, tuple(round(v*power) for v in (246, 250, 255)),
                               point(7, -2), point(14, -1))
        if shot.age < .12:
            combat_fx.light(surface, x-12*ux, y-12*uy, 14, COLORS[model], round(1-shot.age/.12, 1))


def _burst(surface, x, y, model, age, scale):
    index = int(age*60)
    if 0 <= index < 42:
        img = warm()[1][model][index]
        if scale != 1:
            img = pygame.transform.rotozoom(img, 0, scale)
        surface.blit(img, img.get_rect(center=(round(x), round(y))), special_flags=pygame.BLEND_RGB_ADD)


class Effects:
    """Short-lived independent flashes, including simultaneous hits across a screen seam."""
    def __init__(self):
        self.events = []

    def add(self, time, shot, target, model=None):
        self.events.append((time, shot.x, shot.y, shot.model if model is None else model, target))

    def update(self, time):
        if self.events:
            self.events[:] = [ev for ev in self.events if time-ev[0] < DURATION[ev[-1]]]

    def draw(self, surface, time):
        for start, x, y, model, target in self.events:
            age = time-start
            if 0 <= age < DURATION[target]:
                for px, py in _centers(x, y, model == LANCE, 72):
                    self._draw(surface, px, py, model, target, age)

    @staticmethod
    def _draw(surface, x, y, model, target, age):
        color = COLORS[model]
        u = age / DURATION[target]
        fade = 1-u
        if target == "launch":
            combat_fx.light(surface, x, y, 23, color, round(fade, 1))
            combat_fx.light(surface, x, y, 9, (252, 248, 255), round(fade, 1))
        elif target == "fade":
            for j in range(7):
                a = j*2.4
                dx, dy = math.cos(a), math.sin(a)
                combat_fx.ember(surface, x+dx*u*18, y+dy*u*18, dx*80, dy*80, 2, color, fade)
        else:
            # Keep the asteroid material and the Spectre destruction visible underneath.
            _burst(surface, x, y, model, age, .60 if target in ("rock", "shield") else 1.)
            if target == "planet":
                combat_fx.wave(surface, (x, y), round(4+32*u), 1, tuple(round(v*fade*.65) for v in color))
            elif target == "shield" and age < .32:
                for j in range(6):
                    a = j*2.4
                    dx, dy = math.cos(a), math.sin(a)
                    combat_fx.ember(surface, x+dx*age*118, y+dy*age*118, dx*150, dy*150,
                                    2, (203, 238, 255), 1-age/.32)
                pts = [(x+3*j, y+math.sin(j*13+int(age*30))*4) for j in range(-5, 6)]
                pygame.draw.aalines(surface, (171, 224, 255), False, pts)


def omega_blast(surface, blast):
    """Double shock front. Its outer edge reaches the actual antimatter radius."""
    t = blast.age
    pos = blast.x, blast.y
    _burst(surface, *pos, OMEGA, t, 1.65)
    for delay, scale in ((0., 1.), (.115, .7)):
        u = (t-delay)/1.08
        if 0 <= u < 1:
            r = max(2, round(blast.reach*scale*(1-(1-u)**3)))
            combat_fx.wave(surface, pos, r, 3, tuple(round(v*(1-u)) for v in (192, 119, 255)))
    for r, color, fade in ((172, COLORS[OMEGA], 1.1), (76, (240, 218, 255), .55)):
        if t < fade:
            combat_fx.light(surface, *pos, r, color, round(1-t/fade, 1))
    for angle, speed in blast.embers:
        dx, dy = math.cos(angle), math.sin(angle)
        d = speed*blast.reach*(1-math.exp(-3*t))
        combat_fx.ember(surface, blast.x+dx*d, blast.y+dy*d, dx*200, dy*200, 3,
                        (221, 175, 255), max(0., 1-t/1.5))
