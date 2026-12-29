"""Hull fires. The initial fragments fly free, the flame follows surviving metal."""
from functools import lru_cache

import numpy as np
import pygame

from settings import asset_path

FPS = 60
COUNT = 152
W, H = 144, 160
# Mounting point below the centre of each Spectre mechanism.
MOUNTS = {'dish': 34, 'cannon': 22, 'port': 35, 'gen': 8}


@lru_cache(None)
def sheet(kind):
    try:
        image = pygame.image.load(asset_path('sprites', 'motion', 'braise_' + kind + '.png'))
    except (OSError, pygame.error):
        return None
    if image.get_size() != (16*W, 10*H):
        return None
    return image.convert_alpha() if kind == 'smoke' else image.convert()


def warm():
    for kind in ('smoke', *MOUNTS):
        sheet(kind)


def impact(game, boss, target, effect):
    # Keep the original burst, lifetime and random stream for game replays.
    burst = game._boom(target.x, target.y, kind=effect)
    game.explosions.append(burst)
    if not getattr(boss, 'titane', None) or target.kind not in MOUNTS or sheet(target.kind) is None:
        return
    burst.tongues.clear()
    burst.rings.clear()
    burst.particles[:] = burst.particles[::3]
    x = round(target.base_x - boss.hull_origin[0])
    y = round(target.base_y - boss.hull_origin[1]) + MOUNTS[target.kind]
    boss.fires.append(Fire(target.kind, x, y, boss.time))


class Fire:
    def __init__(self, kind, x, y, start):
        self.kind = kind
        self.mount = x, y
        self.start = start
        self.signature = None
        self.anchor = None

    def _attach(self, hull):
        # Re-evaluate only after a plate disappears, including an antimatter blast.
        self.signature = hull.signature
        search = pygame.Rect(0, 0, 101, 111)
        search.center = self.mount
        search = search.clip(hull.base.get_rect())
        self.anchor = None
        if not search:
            return
        alpha = pygame.surfarray.pixels_alpha(hull.base.subsurface(search))
        xs, ys = np.nonzero(alpha > 128)
        if xs.size:
            xs += search.x
            ys += search.y
            x, y = self.mount
            i = np.argmin((xs-x)**2 + (ys-y)**2)
            self.anchor = int(xs[i]), int(ys[i])

    def draw(self, surface, hull, ox, oy, now):
        frame = int((now-self.start)*FPS + 1e-7)
        if not 0 <= frame < COUNT:
            return
        if hull.signature != self.signature:
            self._attach(hull)
        if self.anchor is None:
            return
        x, y = self.anchor
        dest = ox+x-W//2, oy+y-124
        area = (frame%16*W, frame//16*H, W, H)
        smoke = sheet('smoke')
        if smoke is not None:
            surface.blit(smoke, dest, area)
        surface.blit(sheet(self.kind), dest, area, special_flags=pygame.BLEND_RGB_ADD)
