"""Animated Spectre equipment for the stage 5 saucer."""
import math
from functools import lru_cache

import pygame

from settings import asset_path


@lru_cache(maxsize=1)
def _ruby_plates():
    """Draw the 25 brightness levels once, at 3x for subpixel scrolling."""
    frames = []
    for level in range(25):
        tile = pygame.Surface((90, 45))
        tile.fill((4, 9, 23))
        pygame.draw.polygon(tile, (65, 87, 121), [
            (0, 9), (9, 0), (81, 0), (90, 9), (90, 36), (81, 45), (9, 45), (0, 36)])
        pygame.draw.polygon(tile, (15, 24, 44), [
            (3, 12), (12, 3), (78, 3), (87, 12), (87, 33), (78, 42), (12, 42), (3, 33)])
        pygame.draw.lines(tile, (158, 187, 214), False, [(3, 9), (12, 2), (78, 2), (87, 9)], 2)
        pygame.draw.lines(tile, (84, 117, 166), False, [(6, 33), (15, 40), (75, 40), (84, 33)], 2)
        for x in (12, 63):
            tile.fill((28, 76, 108), (x, 6, 15, 3))
        for x in (3, 84):
            tile.fill((24, 178, 216), (x, 18, 3, 9))
        a = level / 24
        for width, height, color in (
            (24, 8, (81, 15, 34)),
            (23, 6, (150 + int(82*a), 16, 29)),
            (22, 4, (245, 31 + int(67*a), 26)),
            (20, 1.65, (255, 131 + int(118*a), 91 + int(132*a))),
        ):
            x, y = 15 - width/2, 7.5 - height/2
            points = [(x-1, 7.5), (x+1, y), (29-x, y), (31-x, 7.5), (29-x, 15-y), (x+1, 15-y)]
            pygame.draw.polygon(tile, color, [(round(3*u), round(3*v)) for u, v in points])
        tile.fill((85, 120, 146), (36, 36, 18, 2))
        # Only the horizontal axis scrolls. Filter the vertical axis once.
        tile = pygame.transform.smoothscale(tile, (90, 15))
        dim = tile.copy()
        dim.fill((175, 174, 205), special_flags=pygame.BLEND_RGB_MULT)
        frames.append((tile, dim))
    return frames


class RubisShield:
    """One plate per moving armor cell. Empty cells expose the starfield."""
    def __init__(self, window, cells, generators):
        x, y, right, bottom = window
        self.x, self.y = x, y
        self.width = int(right - x)
        self.layer = pygame.Surface((self.width, int(bottom - y)), pygame.SRCALPHA)
        self.strip = pygame.Surface((3*self.width, self.layer.get_height()), pygame.SRCALPHA)
        self.frames = _ruby_plates()
        self.cells = cells
        self.generators = sorted(generators, key=lambda d: d.base_x)
        self.live = set(cells)
        self.waves = []

    def damage(self, now):
        live = {c for c in self.cells if c.alive}
        self.waves.extend((now, c) for c in self.live - live)
        self.live = live

    def draw(self, surface, now, ox, oy):
        if self.waves:
            self.waves = [(t, c) for t, c in self.waves if now - t < .65]
        if not self.live:
            return
        left = bool(self.generators and self.generators[0].alive)
        right = bool(self.generators and self.generators[-1].alive)
        dim = not (left or right)
        strip = self.strip
        strip.fill((0, 0, 0, 0))
        for c in self.cells:
            if not c.alive:
                continue
            x = c.x - ox - self.x
            y = c.base_y - self.y
            if left and right:
                phase = abs(x - self.width/2)*.032 + 5*now
            else:
                phase = 8*now - (x if left else self.width-x)*.032
            intensity = 0 if dim else (.5 + .5*math.cos(phase - y*.09))**5
            boost = 0.
            for start, hit in self.waves:
                age = now - start
                distance = abs(c.x - hit.x)
                boost += math.exp(-((distance - age*370)/21)**2) * (1 - age/.65)
            level = round(24 * min(1., .04 + .9*intensity + boost))
            tile = self.frames[level][dim]
            px, py = round(3*(x - c.w/2)), round(y - c.h/2)
            # A plate can straddle the join between the two ends of the belt.
            for dx in (px, px + strip.get_width() if px < 0 else px - strip.get_width()):
                if -tile.get_width() < dx < strip.get_width():
                    dest = strip.blit(tile, (dx, py))
                    if boost > .005:
                        f = min(1., boost)
                        strip.fill((int(135*f), int(136*f), int(156*f)), dest,
                                   special_flags=pygame.BLEND_RGB_ADD)
        pygame.transform.smoothscale(strip, self.layer.get_size(), self.layer)
        surface.blit(self.layer, (int(self.x + ox), int(self.y + oy)))


@lru_cache(maxsize=1)
def _atlas():
    return pygame.image.load(asset_path("sprites", "spectre.png")).convert_alpha()


@lru_cache(maxsize=256)
def _pose(index, right):
    # Baked by propositions/paraboles/preview.py atlas. Project the feed and
    # rim with the exact angles of this frame, including the mirrored mount.
    frame = _atlas().subsurface((112 * (index % 16), 112 * (index // 16), 112, 112))
    if right:
        frame = pygame.transform.flip(frame, True, False)
    yaw = .47 + .91 * index / 127
    elevation = .60 + .19 * index / 127
    sign = -1 if right else 1
    nx = -math.cos(elevation) * math.cos(yaw) * sign
    ny = -math.sin(elevation)
    cx = 55 if right else 56
    tip = (round(cx + 48 * nx), round(56 + 48 * ny))
    return (frame, tip, cx, nx, ny, sign * math.sin(yaw),
            ny * math.cos(yaw) * sign, math.cos(elevation))


class Spectre:
    def __init__(self, right):
        self.right = right
        self.phase = 1.88 if right else 0.
        self.angle = 2 * self.phase
        self.pose = (1 - math.cos(self.phase)) * .5
        self.flash = self.search = 0.
        self.light = pygame.Surface((112, 112))
        _atlas()

    def update(self, dt, saucer, player_x, fired):
        armed = saucer.can_shoot and saucer.boss.alive and not saucer.boss.dying
        self.search = max(0., self.search - dt) if armed else 0.
        self.flash = .18 if fired else max(0., self.flash - dt) if armed else 0.
        speed = 1.65 if self.search else 1.0 if armed else .42
        self.phase += dt * speed * (1.45 if self.right else 1.57)
        self.angle += dt * speed * math.pi
        target = .5 - .5 * math.cos(self.phase)
        # Ease into the player's bearing before a shot. A full bullet pool
        # inhibits acquisition, just as it inhibits actual firing.
        tracking = armed and len(saucer.bullets) < 5 and saucer.shoot_timer < .22
        if tracking:
            bearing = (player_x - saucer.boss.x) / 700
            target = min(1., max(0., .62 + (-bearing if self.right else bearing)))
        rate = 12 if tracking else 3 if self.flash else 5
        self.pose += (target - self.pose) * (1 - math.exp(-rate * dt))

    def draw(self, surface, x, y):
        frame, tip, cx, nx, ny, ux, vx, vy = _pose(round(self.pose * 127), self.right)
        pos = (x - 56, y - 56)
        surface.blit(frame, pos)
        light = self.light
        light.fill((0, 0, 0))
        start = (round(cx + 5 * nx), round(56 + 5 * ny))
        last = None
        for i in range(9):
            a = self.angle - .08 * (8 - i)
            u, v = 35 * math.cos(a), 35 * math.sin(a)
            end = (round(cx + 12 * nx + ux * u + vx * v), round(56 + 12 * ny + vy * v))
            if last:
                pygame.draw.polygon(light, (0, i * 12, i * 14), (start, last, end))
            last = end
        pygame.draw.aaline(light, (105, 235, 255), start, last)
        if self.flash:
            strength = self.flash / .18
            for r in range(15, 2, -2):
                k = int(240 * strength * (1 - r / 16) ** 2)
                pygame.draw.circle(light, (k // 2, k, k), tip, r)
            pygame.draw.circle(light, (0, int(190 * strength), int(225 * strength)),
                               tip, round(6 + 9 * (1 - strength)), 1)
        surface.blit(light, pos, special_flags=pygame.BLEND_RGB_ADD)


@lru_cache(maxsize=1)
def _gun_atlas():
    return pygame.image.load(asset_path("sprites", "spectre_cannon.png")).convert_alpha()


@lru_cache(maxsize=96)
def _gun_frame(step, kick, right):
    frame = _gun_atlas().subsurface((96 * step, 64 * kick, 96, 64))
    return pygame.transform.flip(frame, True, False) if right else frame


@lru_cache(maxsize=32)
def _glow(level):
    light = pygame.Surface((41, 41))
    for r in range(20, 0, -1):
        k = round(255 * (level / 31) * (1 - r / 21) ** 2)
        pygame.draw.circle(light, (k // 2, k, k), (20, 20), r)
    return light


class SpectreCannon:
    """Keep the original shot path. One live breech cycles per actual shot."""
    def __init__(self, right):
        self.right = right
        self.step = 10.
        self.charge = 0.
        self.elapsed = 1.
        _gun_atlas()

    def update(self, dt, saucer, player_x, selected, fired):
        armed = saucer.can_shoot and saucer.boss.alive and not saucer.boss.dying
        ready = armed and selected and len(saucer.bullets) < 5
        self.charge = max(0., 1 - saucer.shoot_timer / .28) if ready else 0.
        self.elapsed = 0. if fired and selected else self.elapsed + dt
        side = 1 if self.right else -1
        sweep = 9 + 8 * math.sin(saucer.time * 2.4 + side)
        bearing = (player_x - saucer.boss.x) * side
        aim = min(47, max(17, 34 + bearing * .045))
        target = sweep + (aim - sweep) * self.charge if armed else 10
        # Hold the bearing during the quick rearward stroke.
        if self.elapsed > .065:
            self.step += (target - self.step) * (1 - math.exp(-dt * (6 + 13 * self.charge)))

    def draw(self, surface, x, y):
        t = self.elapsed
        stroke = math.sin(min(1., t / .055) * math.pi / 2)
        release = min(1., max(0., (t - .055) / .245))
        kick = round(15 * stroke * (1 - release) ** 2)
        step = round(self.step)
        side = 1 if self.right else -1
        px, py = x - side * 15, y - 9
        surface.blit(_gun_frame(step, kick, self.right), (px - (31 if self.right else 64), py - 24))
        angle = math.radians(-5 + step * .5)
        dx, dy = side * math.cos(angle), math.sin(angle)
        flash = max(0., 1 - t / .14)
        # Charge travels along the three coils. The flash never detaches
        # from the muzzle, even during the first frames of recoil.
        for i, distance in enumerate((0, 27, 33, 39, 54)):
            power = max(flash, min(1., max(0., self.charge * 5 - i)))
            if power:
                r = distance - .5 * kick if distance else 0
                cx, cy = round(px + dx*r), round(py + dy*r)
                level = round(power * (31 if i == 4 else 13))
                surface.blit(_glow(level), (cx-20, cy-20), special_flags=pygame.BLEND_RGB_ADD)
                if i == 4 and flash:
                    pygame.draw.circle(surface, (215, 255, 255), (cx, cy), round(4 * flash))
                    pygame.draw.aaline(surface, (133, 248, 255), (cx, cy),
                                       (cx + dx * 15 * flash, cy + dy * 15 * flash))


@lru_cache(maxsize=1)
def _generator_frames():
    atlas = pygame.image.load(asset_path("sprites", "spectre_generator.png")).convert_alpha()
    frames = tuple(atlas.subsurface((84*(i % 11), 40*(i // 11), 84, 40)) for i in range(121))
    return frames, tuple(pygame.transform.flip(f, True, False) for f in frames)


class SpectreGenerator:
    """120 powered poses plus a dark standby pose, mirrored toward the belt."""
    def __init__(self, right):
        self.frames = _generator_frames()[right]
        self.core_offset = 20 if right else -21
        self.phase = 17. if right else 0.
        self.powered = True
        self.overload = False
        self.surge = 0.

    def set_load(self, powered, solo, hit):
        if not powered:
            self.surge = 0.
        elif hit or (solo and not self.overload):
            self.surge = .32
        self.overload = solo and powered
        self.powered = powered

    def update(self, dt):
        if self.powered:
            self.phase = (self.phase + dt * (96 if self.overload else 60)) % 120
            self.surge = max(0., self.surge - dt)

    def draw(self, surface, x, y):
        index = int(self.phase) if self.powered else 120
        surface.blit(self.frames[index], (x-42, y-20))
        if not self.powered:
            return
        pulse = .5 + .5 * math.cos(self.phase * math.tau / 60)
        level = (9 + 12*pulse if self.overload else 3 + 6*pulse) + 22*self.surge/.32
        surface.blit(_glow(min(31, round(level))), (x+self.core_offset-20, y-20),
                     special_flags=pygame.BLEND_RGB_ADD)


@lru_cache(maxsize=1)
def _port_frames():
    sheet = pygame.image.load(asset_path("sprites", "spectre_port.png")).convert_alpha()
    frames = tuple(sheet.subsurface((96*(i % 7), 64*(i // 7), 96, 64)) for i in range(49))
    return frames, tuple(pygame.transform.flip(f, True, False) for f in frames)


@lru_cache(maxsize=12)
def _launch_ring(level):
    ring = pygame.Surface((56, 56))
    f = level / 11
    color = (round(94*f), round(248*f), round(255*f))
    pygame.draw.circle(ring, color, (28, 28), round(27 - 10*f), 1)
    return ring


class SpectrePort:
    """Iris travel follows the reinforcement clock, including pauses."""
    def __init__(self, right):
        self.frames = _port_frames()[right]
        self.offset = -4 if right else 3
        self.phase = math.pi if right else 0.
        self.opening = 0.
        self.hold = 0.

    def update(self, dt, preparing):
        self.phase += dt * (10 if preparing else 2.8)
        closing_time = max(0., dt - self.hold)
        self.hold = max(0., self.hold - dt)
        if preparing:
            self.opening = min(1., self.opening + dt / .36)
        else:
            self.opening = max(0., self.opening - closing_time / .42)

    def launch(self):
        self.opening = 1.
        self.hold = .24

    def draw(self, surface, x, y):
        t = self.opening
        index = round(48 * t*t*(3 - 2*t))
        surface.blit(self.frames[index], (x-48, y-32))
        cx, cy = x+self.offset, y+4
        pulse = .5 + .5 * math.sin(self.phase)
        flash = max(0., (self.hold - .08) / .16)
        level = min(31, round((4+6*pulse)*(1-t) + 26*flash))
        surface.blit(_glow(level), (cx-20, cy-20), special_flags=pygame.BLEND_RGB_ADD)
        if flash > 0:
            surface.blit(_launch_ring(round(11*flash)), (cx-28,cy-28),
                         special_flags=pygame.BLEND_RGB_ADD)
