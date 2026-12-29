"""Space War's central planets. Only the active world's animation is kept warm."""
import math
from functools import lru_cache

import pygame

import combat_fx
from settings import asset_path

PERIOD = {"jupiter": 30, "saturn": 40, "uranus": 37, "neptune": 22}
IMPACT_TIME = 1.05
TINT = {"jupiter": (255, 166, 94), "saturn": (255, 207, 84),
        "uranus": (52, 255, 213), "neptune": (87, 165, 255)}


def _load(name):
    return pygame.image.load(asset_path("sprites", "spacewar", name + ".png"))


class _Loop:
    """Interpolate RGB light on a fixed silhouette, including across the loop boundary."""
    def __init__(self, name, columns):
        sheet = _load(name).convert()
        w, h = sheet.get_width() // columns, sheet.get_height() // columns
        self.frames = [sheet.subsurface((x*w, y*h, w, h))
                       for y in range(columns) for x in range(columns)]
        self.buffer = pygame.Surface((w, h), 0, sheet)
        self.last = None

    def draw(self, surface, center, phase):
        pos = phase % 1 * len(self.frames)
        i = int(pos)
        alpha = round((pos-i)*255)
        if self.last != (i, alpha):
            self.buffer.blit(self.frames[i], (0, 0))
            other = self.frames[(i+1) % len(self.frames)]
            other.set_alpha(alpha)
            self.buffer.blit(other, (0, 0))
            other.set_alpha(None)
            self.last = i, alpha
        surface.blit(self.buffer, self.buffer.get_rect(center=center), special_flags=pygame.BLEND_RGB_ADD)


class Giant:
    def __init__(self, key):
        self.key = key
        self.sky = _load(key + "_sky").convert_alpha()
        self.clouds = _Loop(key + "_clouds", 20)
        self.rings = _Loop("rings", 6) if key == "saturn" else None
        self.radius = self.clouds.buffer.get_width() // 2 - 1
        self.mask = pygame.Surface(self.clouds.buffer.get_size())
        pygame.draw.circle(self.mask, "white", self.mask.get_rect().center, self.radius)
        self.effect = self.mask.copy()

    def draw(self, surface, center, time, impact):
        surface.blit(self.sky, self.sky.get_rect(center=center))
        self.clouds.draw(surface, center, time / PERIOD[self.key])
        if self.rings:
            self.rings.draw(surface, center, time / 4.5)
        if self.key in ("jupiter", "neptune"):
            self._weather(surface, center, time)
        if impact:
            start, angle = impact
            age = (time - start) / IMPACT_TIME
            if 0 <= age < 1:
                self._impact(surface, center, angle, age)

    def _weather(self, surface, center, time):
        # A double flash travels with a cloud. No draws from the pilots' RNG.
        cycle = 8.7 if self.key == "jupiter" else 5.9
        turn, local = divmod(time, cycle)
        for offset, x, y in ((1.15, .41, -.32), (3.4, -.52, .2), (5.16, .15, .44)):
            drift = math.sin(turn * offset * 2.71)
            dt = local - offset - .24 * drift
            if -.24 < dt < .39:
                power = math.exp(-(dt/.088)**2) + .6*math.exp(-((dt-.18)/.06)**2)
                px = center[0] + (x + .2*dt + .14*drift) * self.radius
                py = center[1] + y * self.radius
                for r in (self.radius//4, self.radius//9):
                    combat_fx.light(surface, px, py, r, (110, 163, 243), round(power*16)/16)

    def _impact(self, surface, center, angle, age):
        # Local coordinates point outwards from the contact. No extra damaging particles.
        normal = pygame.Vector2(math.cos(angle), math.sin(angle))
        tangent = pygame.Vector2(-normal.y, normal.x)
        point = pygame.Vector2(center) + normal * (self.radius - 1)
        power = (1-age)**1.35
        tint = TINT[self.key]
        color = tuple(round(v*power) for v in tint)
        combat_fx.light(surface, *point, 36, tint, round(power*12)/12)
        if self.key == "uranus":
            for i in range(24):
                velocity = normal.rotate(76*math.sin(13*i)) * (30 + (i*37)%86)
                pos = point + velocity * (age*(1.55-age))
                combat_fx.ember(surface, *pos, *velocity, 1.5+i%3, tint, power)
            return
        if self.key == "saturn":
            combat_fx.wave(surface, point, round(7+78*age**.7), 2, color)
            combat_fx.wave(surface, point, round(4+46*age), 1, tuple(v//2 for v in color))
            return

        # Confine the pressure front and forked lightning to the visible atmosphere.
        fx = self.effect
        fx.fill("black")
        origin = pygame.Vector2(fx.get_rect().center) + normal * (self.radius-2)
        if self.key == "jupiter":
            size = round(6+84*age**.75)
            for lag in (0, 12, 24):
                if size > lag+3:
                    combat_fx.wave(fx, origin, size-lag, 3, tuple(int(v*(1-lag/36)) for v in color))
        else:
            pulse = .65 + .35*math.cos(38*age)
            for k in range(-2, 3):
                path = [origin]
                for i in range(1, 13):
                    step = i * (1.2 + 3*min(1, age*5))
                    jitter = math.sin(42*i + 8*k + int(age*14)) * 3
                    path.append(origin - normal*step + tangent*(k*.62*step+jitter))
                pygame.draw.lines(fx, tuple(round(v*.38*pulse) for v in color), False, path, 3)
                pygame.draw.aalines(fx, tuple(round(v*pulse) for v in color), False, path)
        fx.blit(self.mask, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        surface.blit(fx, fx.get_rect(center=center), special_flags=pygame.BLEND_RGB_ADD)


@lru_cache(maxsize=1)
def warm(key):
    return Giant(key)
