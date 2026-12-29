"""
Scrolling multi-layer starfield with parallax, planets, and nebulae.

Stars are procedural; planets use solar-system inspired art; nebulae use
Hubble-inspired assets. Usually one planet or one nebula; rarely both may share the screen.
A boreal or icy comet crosses at most once per 5-stage cycle on bands 1–4,
and very rarely on pre-game menus. It is never spawned on the boss stage.
"""
import io
from concurrent.futures import ThreadPoolExecutor
import zipfile
import zlib
import pygame
import sky_light
import random
import os
import math
from settings import *

from settings import asset_path
from errlog import log_exc
NEBULA_DIR = asset_path("sprites", "nebulae")
PLANET_DIR = asset_path("sprites", "planets")

NEBULA_FILES = [
    "galaxy_andromeda.png",
    "galaxy_whirlpool.png",
    "galaxy_elliptical.png",
    "galaxy_blackhole.png",
    "galaxy_milkyway.png",
    "galaxy_collision.png",
    "galaxy_pleiades.png",
    "nebula_orion.png",
    "nebula_helix.png",
    "nebula_dark.png",
]

PLANET_FILES = [
    "mercury.png",
    "venus.png",
    "earth.png",
    "mars.png",
    "jupiter.png",
    "fantasy_rings.png",
    "saturn.png",
    "uranus.png",
    "neptune.png",
    "asteroid_dinkinesh.png",
    "asteroid_pallas.png",
]

# The Asteroids mission (src/asteroids.py): the ship flies free in every direction, so the background no longer
# scrolls from the top to the bottom: it only moves with the ship (see Starfield.set_free). The two rocks of the
# planet list are never put there: they would be taken for the rocks of the mission.
FREE_EXCLUDED = ("asteroid_dinkinesh.png", "asteroid_pallas.png")
# The missions of the Adventure never show this planet in the background (the arcade game still does, see Starfield.set_adventure).
ADVENTURE_EXCLUDED = ("fantasy_rings.png",)
# ... nor this galaxy (the black hole), whatever the mission
ADVENTURE_EXCLUDED_NEBULAE = ("galaxy_blackhole.png",)
FREE_PARALLAX = {"star0": 0.05, "star1": 0.14, "star2": 0.30, "planet": 0.12, "galaxy": 0.06, "nebula": 0.08}


def _free_entry(w, h, speed):
    """Where a thing of w x h comes in from outside the screen in the free mode, and the slow drift that brings it in:
    (x, y, vx, vy)."""
    side = random.choice("lrtb")
    if side in "lr":
        x = -w / 2 - 20 if side == "l" else BASE_WIDTH + w / 2 + 20
        y = random.uniform(0, BASE_HEIGHT)
    else:
        y = -h / 2 - 20 if side == "t" else BASE_HEIGHT + h / 2 + 20
        x = random.uniform(0, BASE_WIDTH)
    tx, ty = random.uniform(BASE_WIDTH * 0.25, BASE_WIDTH * 0.75), random.uniform(BASE_HEIGHT * 0.25, BASE_HEIGHT * 0.75)
    a = math.atan2(ty - y, tx - x) + random.uniform(-0.3, 0.3)
    v = random.uniform(*speed)
    return x, y, math.cos(a) * v, math.sin(a) * v


def _free_step(o, dt, dx, dy, parallax):
    """One step of a decoration in the free mode: its own slow drift minus the ship's movement (nearer = more).
    It is gone once it has been seen and has left the screen (or after a long while without being seen)."""
    o.x += o.vx * dt - dx * parallax
    o.y += o.vy * dt - dy * parallax
    o.age = getattr(o, "age", 0.0) + dt
    inside = o.x + o.w / 2 > 0 and o.x - o.w / 2 < BASE_WIDTH and o.y + o.h / 2 > 0 and o.y - o.h / 2 < BASE_HEIGHT
    if inside:
        o.seen = True
    elif o.seen or o.age > 120.0:
        o.alive = False


# The full orbit needs extra space around the rock. See tools/pack_dinkinesh.py.
ANIMATED = {
    "asteroid_pallas.png": {"archive": "asteroid_pallas_anim.zip", "cell": (192, 192),
                            "frames": 720, "period": 24.0, "size": 410 / 284},
    "asteroid_dinkinesh.png": {"archive": "asteroid_dinkinesh_anim.zip", "cell": (168, 120),
                               "frames": 1440, "period": 48.0, "size": 1.64},
}


class Orbit:
    """One compressed copy shared by all rocks, with no disk access during flight."""

    def __init__(self, info, directory=PLANET_DIR):
        self.size = info["cell"]
        with open(os.path.join(directory, info["archive"]), "rb") as f:
            self.archive = zipfile.ZipFile(io.BytesIO(f.read()))
        self.frames = self.archive.infolist()
        if len(self.frames) != info["frames"] or any(
                item.file_size != math.prod(self.size)*4 or item.filename != f"{i:04d}.rgba"
                for i, item in enumerate(self.frames)):
            raise ValueError("Invalid animation")

    def __len__(self):
        return len(self.frames)

    def __getitem__(self, index):
        data = self.archive.read(self.frames[index])
        return pygame.image.frombytes(data, self.size, "RGBA")


class Star:
    __slots__ = (
        "layer", "x", "y", "size", "speed", "parallax", "color",
        "stamp", "ox", "oy", "fpar",
    )

    def __init__(self, layer=0):
        self.layer = layer
        self.x = 0.0
        self.y = 0.0
        if layer == 0:
            self.size = random.choice([1, 1, 1, 2])
            self.speed = random.uniform(18, 35)
            self.parallax = 0.04
            self.color = random.choice([
                (40, 60, 140), (50, 70, 160), (30, 50, 120), (60, 80, 180)
            ])
        elif layer == 1:
            self.size = random.choice([1, 2, 2])
            self.speed = random.uniform(45, 75)
            self.parallax = 0.09
            self.color = random.choice([
                (80, 120, 220), (210, 165, 130), (70, 100, 200), (120, 160, 255)
            ])
        else:
            self.size = random.choice([2, 2, 3])
            self.speed = random.uniform(90, 140)
            self.parallax = 0.16
            self.color = random.choice([
                (160, 190, 255), (200, 220, 255), (140, 180, 255), (255, 206, 155)
            ])
        self.fpar = FREE_PARALLAX["star%d" % layer]
        self.stamp = Star._stamp(self.size, self.color)
        self.ox = self.stamp.get_width() // 2
        self.oy = self.ox
        self.reset(random_y=True)

    def reset(self, random_y=False):
        self.x = random.uniform(0, BASE_WIDTH)
        if random_y:
            self.y = random.uniform(0, BASE_HEIGHT)
        else:
            self.y = random.uniform(-20, -5)

    def update(self, dt, player_dx=0.0):
        self.y += self.speed * dt
        self.x -= player_dx * self.parallax

        if self.x < -5:
            self.x += BASE_WIDTH + 10
        elif self.x > BASE_WIDTH + 5:
            self.x -= BASE_WIDTH + 10

        if self.y > BASE_HEIGHT + 10:
            self.reset()

    def update_free(self, dt, dx, dy):
        """The free mode: the star only moves with the ship (the far ones a little, the near ones more), in every
        direction, and comes back by the opposite side."""
        self.x = (self.x - dx * self.fpar + 5) % (BASE_WIDTH + 10) - 5
        self.y = (self.y - dy * self.fpar + 10) % (BASE_HEIGHT + 20) - 10

    # Shared stamps: (size, color) -> Surface
    _stamps = {}

    @classmethod
    def _stamp(cls, size, color):
        key = (size, color)
        s = cls._stamps.get(key)
        if s is not None:
            return s
        try:
            if size <= 1:
                s = pygame.Surface((1, 1))
                try:
                    s = s.convert()
                except Exception:
                    log_exc("starfield._stamp")
                s.fill(color)
            else:
                s = sky_light.flare(size, color)
        except Exception:
            s = pygame.Surface((max(1, size * 2 + 1), max(1, size * 2 + 1)))
            s.fill(color)
        cls._stamps[key] = s
        return s

    def draw(self, surface):
        surface.blit(self.stamp, (int(self.x) - self.ox, int(self.y) - self.oy))


class Planet:
    """Solar-system planet sprites — spawn above the top edge, scroll down."""

    _cache = {}

    def __init__(self, free=False, no_rings=False):
        self.parallax = 0.08
        self.alive = True
        self.reset(free, no_rings)

    @classmethod
    def _load_image(cls, filename):
        if filename not in cls._cache:
            path = os.path.join(PLANET_DIR, filename)
            img = pygame.image.load(path).convert_alpha()
            cls._cache[filename] = img
        return cls._cache[filename]

    @classmethod
    def _load_film(cls, filename):
        """The cells of an animated rock, or None (missing file: the still picture is used)."""
        info = ANIMATED.get(filename)
        if info is None:
            return None
        key = "film:" + info["archive"]
        if key not in cls._cache:
            try:
                cls._cache[key] = Orbit(info)
            except Exception:
                log_exc("starfield.Planet._load_film")
                cls._cache[key] = None
        return cls._cache[key]

    def reset(self, free=False, no_rings=False):
        names = [n for n in PLANET_FILES if n not in FREE_EXCLUDED] if free else PLANET_FILES
        if no_rings:                              # the missions of the Adventure: not the fantasy ringed planet
            names = [n for n in names if n not in ADVENTURE_EXCLUDED]
        filename = random.choice(names)
        self.filename = filename
        base = self._load_image(filename)
        # Ringed worlds read larger; rocks stay a bit smaller than planets
        if "fantasy" in filename or "saturn" in filename:
            target_h = random.randint(48, 110)
        elif "asteroid" in filename:
            target_h = random.randint(28, 72)
        else:
            target_h = random.randint(36, 88)
        self.film = self._load_film(filename)
        self.film_info = ANIMATED.get(filename)
        if self.film:
            try:
                base = self.film[0]
            except (OSError, zipfile.BadZipFile, ValueError, zlib.error):
                log_exc("starfield.Planet.first_frame")
                self.film = None
        if self.film:
            target_h = target_h * self.film_info["size"]
        scale = target_h / max(1, base.get_height())
        w = max(1, int(base.get_width() * scale))
        h = max(1, int(base.get_height() * scale))
        if filename.startswith("asteroid"):
            self.image = pygame.transform.smoothscale(base, (w, h))
        else:
            span = target_h + 34 if "rings" not in filename and "saturn" not in filename else target_h + 100
            self.image = sky_light.world(base, filename[:-4], span)
        self.flipped = random.random() < 0.35
        if self.flipped:
            self.image = pygame.transform.flip(self.image, True, False)
        self.w = self.image.get_width()
        self.h = self.image.get_height()
        # Spawn fully above the top so the planet scrolls into view
        self.x = random.uniform(self.w // 2 + 40, BASE_WIDTH - self.w // 2 - 40)
        self.y = random.uniform(-self.h - 80, -self.h // 2 - 10)
        self.speed = random.uniform(14, 28)
        self.alive = True
        self.t = 0.0
        self._last_cell = 0
        self._last_image = self.image
        self.first_cell = int(self.x) % len(self.film) if self.film else 0   # two rocks do not turn in step
        self.vx = self.vy = 0.0
        self.seen = False
        if free:
            self.x, self.y, self.vx, self.vy = _free_entry(self.w, self.h, (6.0, 14.0))

    def _cell(self):
        """Only scale on a frame change. A full loop would otherwise retain 1,440 surfaces."""
        if not self.film:
            return self.image
        n = len(self.film)
        i = (self.first_cell + int(self.t * n / self.film_info["period"] + 1e-8)) % n
        if i != self._last_cell:
            try:
                img = pygame.transform.smoothscale(self.film[i], (self.w, self.h))
            except (OSError, zipfile.BadZipFile, ValueError, zlib.error):
                log_exc("starfield.Planet.frame")
                self.film = None
                return self.image
            if self.flipped:
                img = pygame.transform.flip(img, True, False)
            self._last_cell, self._last_image = i, img
        return self._last_image

    def update(self, dt, player_dx=0.0):
        self.t += dt
        self.y += self.speed * dt
        self.x -= player_dx * self.parallax
        if self.x < -self.w:
            self.x += BASE_WIDTH + self.w * 2
        elif self.x > BASE_WIDTH + self.w:
            self.x -= BASE_WIDTH + self.w * 2
        if self.y > BASE_HEIGHT + self.h:
            self.alive = False

    def update_free(self, dt, dx, dy):
        self.t += dt
        _free_step(self, dt, dx, dy, FREE_PARALLAX["planet"])

    def draw(self, surface):
        surface.blit(
            self._cell(),
            (int(self.x - self.w // 2), int(self.y - self.h // 2)),
        )


class Galaxy:
    """Small distant galaxy / star cluster decoration."""

    def __init__(self, free=False):
        self.parallax = 0.03
        self.alive = True
        self.reset(free)

    def reset(self, free=False):
        self.x = random.uniform(40, BASE_WIDTH - 40)
        self.y = random.uniform(-30, -5)
        self.speed = random.uniform(8, 16)
        self.radius = random.randint(3, 7)
        self.w = self.h = self.radius * 2
        self.vx = self.vy = 0.0
        self.seen = False
        if free:
            self.x, self.y, self.vx, self.vy = _free_entry(self.w, self.h, (3.0, 8.0))
        self.color = random.choice([
            (80, 100, 160), (100, 80, 140), (60, 90, 150), (120, 100, 160)
        ])
        self.alive = True

    def update(self, dt, player_dx=0.0):
        self.y += self.speed * dt
        self.x -= player_dx * self.parallax
        if self.x < -20:
            self.x += BASE_WIDTH + 40
        elif self.x > BASE_WIDTH + 20:
            self.x -= BASE_WIDTH + 40
        if self.y > BASE_HEIGHT + 20:
            self.alive = False

    def update_free(self, dt, dx, dy):
        _free_step(self, dt, dx, dy, FREE_PARALLAX["galaxy"])

    def draw(self, surface):
        glow = sky_light.flare(3, self.color, self.radius - 3)
        surface.blit(glow, glow.get_rect(center=(int(self.x), int(self.y))))


class BlackHole:
    """A moving lens. Only background stars are deflected, never gameplay objects."""

    NAMES = ("amber", "azure", "eclipse")
    WEIGHTS = (45, 30, 25)
    # Shadow radii in the original 720-wide ray-traced renders.
    RADII = (81, 66, 76)
    _films = {}
    _decoder = ThreadPoolExecutor(max_workers=1, thread_name_prefix="disc")
    _glints = {}

    @classmethod
    def glint(cls, color, strength):
        level = round(strength * 16)
        key = (color[:3], level)
        if key not in cls._glints:
            stamp = pygame.Surface((3, 3))
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    gain = (1, .24, .08)[abs(dx) + abs(dy)] * level / 16
                    stamp.set_at((dx+1, dy+1), tuple(int(c*gain) for c in color[:3]))
            cls._glints[key] = stamp
        return cls._glints[key]

    @classmethod
    def film(cls, name):
        if name not in cls._films:
            try:
                cls._films[name] = Orbit({"archive": f"blackhole_{name}.zip",
                                          "cell": (576, 352), "frames": 180}, NEBULA_DIR)
            except (OSError, ValueError, zipfile.BadZipFile):
                log_exc("starfield.BlackHole." + name)
                cls._films[name] = None
        return cls._films[name]

    def __init__(self):
        self.name = random.choices(self.NAMES, weights=self.WEIGHTS)[0]
        self.movie = self.film(self.name)
        self.scale = random.uniform(.92, 1.18)
        self.angle = random.uniform(-7, 7)
        self.rate = random.uniform(.92, 1.08)
        self.phase = random.randrange(180)
        self.zoom = 624 / 576 * self.scale
        self.radius = self.RADII[self.NAMES.index(self.name)] * .8 * self.zoom
        self.last = -1
        self.pending = None

    def _render(self, index):
        return pygame.transform.rotozoom(self.movie[index], self.angle, self.zoom)

    def frame(self, elapsed):
        index = (self.phase + int(elapsed * 30 * self.rate + 1e-8)) % len(self.movie)
        if index != self.last:
            if self.pending is not None and index == (self.last + 1) % len(self.movie):
                image = self.pending.result()
            else:
                image = self._render(index)
            self.image = image.convert_alpha()
            self.last = index
            self.pending = None
        return self.image

    def prefetch(self):
        if self.pending is None:
            self.pending = self._decoder.submit(self._render, (self.last + 1) % len(self.movie))

    def star_blitter(self, surface, cx, cy):
        # Thin-lens displacement with a smooth cutoff at four shadow radii.
        blit = surface.blit
        radius = self.radius
        limit = (4 * radius)**2
        einstein = 1.32 * radius

        def draw(pic, pos):
            ox, oy = pic.get_width() // 2, pic.get_height() // 2
            dx, dy = pos[0] + ox - cx, pos[1] + oy - cy
            d2 = dx*dx + dy*dy
            if d2 >= limit:
                blit(pic, pos)
                return
            d = math.sqrt(d2)
            nx, ny = (dx/d, dy/d) if d else (1., 0.)
            u = min(1., (4 - d/radius) / 2)
            shift = .5 * (math.sqrt(d2 + 4*einstein**2) - d)
            dist = d + shift * u*u*(3 - 2*u)
            x, y = cx + nx*dist, cy + ny*dist
            blit(pic, (round(x)-ox, round(y)-oy))
            if d < radius:
                # Tangential stretches and a fainter image on the opposite side.
                length = (1 - d/radius)**2 * min(32, radius*.46)
                color = pic.get_at((ox, oy))
                for side in (-1, 1):
                    r = dist if side == 1 else -shift
                    if abs(r) < radius * 1.04:
                        continue
                    steps = int(length)
                    for j in range(-steps, steps+1):
                        if j == 0 and side == 1:
                            continue
                        a = j / abs(r)
                        ca, sa = math.cos(a), math.sin(a)
                        px = round(cx + r*(nx*ca - ny*sa))
                        py = round(cy + r*(ny*ca + nx*sa))
                        strength = (1 - abs(j)/(length+1)) * min(1., length)
                        if side < 0:
                            strength *= .65 * min(1., (shift/radius - 1.04)*8)
                        blit(self.glint(color, strength), (px-1, py-1), special_flags=pygame.BLEND_ADD)
        return draw


class Nebula:
    """Hubble-inspired nebula / galaxy sprite — at most one on screen."""

    _cache = {}
    _raw = {}  # decoded only: the random scale is still chosen at first spawn

    def __init__(self, filename=None, free=False, adventure=False):
        self.parallax = 0.05
        self.alive = True
        self.adventure = bool(adventure)             # a mission of the Adventure: never the black hole
        self.reset(filename, free)

    @classmethod
    def _load_image(cls, filename):
        if filename not in cls._cache:
            img = cls._raw.pop(filename, None)
            if img is None:
                path = os.path.join(NEBULA_DIR, filename)
                img = pygame.image.load(path).convert_alpha()
                sky_light.cloud_light(img)
            scale = random.uniform(0.75, 1.05) if "pleiades" in filename else random.uniform(0.92, 1.18)
            w = max(1, int(img.get_width() * scale))
            h = max(1, int(img.get_height() * scale))
            img = pygame.transform.smoothscale(img, (w, h))
            cls._cache[filename] = img
        return cls._cache[filename].copy()

    def reset(self, filename=None, free=False):
        if not filename:
            pool = [n for n in NEBULA_FILES if not (self.adventure and n in ADVENTURE_EXCLUDED_NEBULAE)]
            filename = random.choice(pool if self.adventure else NEBULA_FILES)
        self.hole = BlackHole() if filename == "galaxy_blackhole.png" else None
        if self.hole and not self.hole.movie:
            self.hole = None
        if self.hole:
            try:
                self.image = self.hole.frame(0)
            except (OSError, ValueError, zipfile.BadZipFile, zlib.error):
                log_exc("starfield.BlackHole.first")
                self.hole = None
        if not self.hole:
            self.image = self._load_image(filename)
        self.kind = filename
        if not self.hole and "pleiades" not in filename and random.random() < 0.4:
            self.image = pygame.transform.flip(self.image, True, False)
        self.w = self.image.get_width()
        self.h = self.image.get_height()
        self.x = random.uniform(self.w // 2 + 40, BASE_WIDTH - self.w // 2 - 40)
        self.y = random.uniform(-self.h - 40, -self.h // 2)
        self.speed = random.uniform(12, 22)
        self.alive = True
        self._anim = 0.0
        self.vx = self.vy = 0.0
        self.seen = False
        if free:
            self.x, self.y, self.vx, self.vy = _free_entry(self.w, self.h, (4.0, 9.0))

    def update(self, dt, player_dx=0.0):
        self.y += self.speed * dt
        self.x -= player_dx * self.parallax
        self._anim += dt
        if self.x < -self.w:
            self.x += BASE_WIDTH + self.w * 2
        elif self.x > BASE_WIDTH + self.w:
            self.x -= BASE_WIDTH + self.w * 2
        if self.y > BASE_HEIGHT + self.h:
            self.alive = False

    def update_free(self, dt, dx, dy):
        self._anim += dt
        _free_step(self, dt, dx, dy, FREE_PARALLAX["nebula"])

    def draw(self, surface):
        if self.hole:
            if self.hole.movie:
                try:
                    self.image = self.hole.frame(self._anim)
                    self.hole.prefetch()
                except (OSError, ValueError, zipfile.BadZipFile, zlib.error):
                    log_exc("starfield.BlackHole.frame")
                    self.hole.movie = None  # keep the last opaque frame and the moving lens
            surface.blit(self.image, self.image.get_rect(center=(round(self.x), round(self.y))))
            return
        # Pulse alpha on the instance surface — no per-frame copy
        alpha = int(168 + 32 * abs(math.sin(self._anim * 0.4)))
        self.image.set_alpha(alpha)
        surface.blit(self.image, (int(self.x - self.w // 2), int(self.y - self.h // 2)))


COMET_DIR = asset_path("sprites", "comet")


class Comet:
    """Choose one film and size for the whole crossing. Raid always requests solar."""

    _frames = None
    FPS = 30
    COUNT = 120
    SIZE = (480, 270)
    SCALE = (0.72, 0.95)
    VARIANTS = ("boreal", "ice")

    @staticmethod
    def _verify(film):
        """Avoid inflating 360 frames again when the compressed bytes are identical."""
        import hashlib
        import art_cache
        digest = hashlib.blake2b(film.archive.fp.getbuffer(), digest_size=16).hexdigest()
        marker = art_cache.directory() / (digest + ".verified")
        if marker.is_file():
            return
        if film.archive.testzip() is not None:
            raise ValueError("Damaged comet film")
        try:
            marker.parent.mkdir(parents=True, exist_ok=True)
            marker.touch()
        except OSError:
            pass

    @classmethod
    def _load(cls, variant="boreal"):
        if cls._frames is None:
            cls._frames = {}
            for name in (*cls.VARIANTS, "solar"):
                try:
                    film = Orbit({"archive": name + ".zip", "cell": cls.SIZE, "frames": cls.COUNT}, COMET_DIR)
                    cls._verify(film)
                    cls._frames[name] = film
                except (OSError, ValueError, zipfile.BadZipFile, zlib.error):
                    log_exc("starfield.Comet." + name)
            if not any(name in cls._frames for name in cls.VARIANTS):
                cls._frames["legacy"] = cls._legacy()
        if variant == "solar":
            return cls._frames.get("solar", ())
        if variant in cls._frames:
            return cls._frames[variant]
        return cls._frames.get("boreal") or cls._frames.get("ice") or cls._frames.get("legacy", ())

    @staticmethod
    def _legacy():
        frames = []
        if os.path.isdir(COMET_DIR):
            names = sorted(n for n in os.listdir(COMET_DIR) if n.endswith(".png"))
            for n in names:
                fp = os.path.join(COMET_DIR, n)
                try:
                    img = pygame.image.load(fp).convert_alpha()
                    frames.append(img)
                except Exception:
                    log_exc("starfield._load")
        return frames

    def __init__(self):
        self.variant = random.choice(self.VARIANTS)
        frames = self._load(self.variant)
        self.alive = bool(frames)
        if not self.alive:
            return
        self.flip = random.random() < 0.5
        self.scale = random.uniform(*self.SCALE)
        self.w, self.h = (max(8, int(d * self.scale)) for d in self.SIZE)
        self.frames = frames
        self._last_frame = -1
        self.idx = 0.0
        self.fps = self.FPS if isinstance(frames, Orbit) else 10
        # Fully off-screen, then slide in. Tail is top-left (or top-right if flipped).
        if self.flip:
            self.vx = -random.uniform(55, 90)
            self.x = float(BASE_WIDTH + 12)
        else:
            self.vx = random.uniform(55, 90)
            self.x = float(-self.w - 12)
        self.y = float(-self.h - 12)
        self.vy = random.uniform(38, 62)
        self.parallax = 0.04
        self.seen = False

    def update(self, dt, player_dx=0.0):
        if not self.alive:
            return
        self.x += self.vx * dt - player_dx * self.parallax
        self.y += self.vy * dt
        self.idx = (self.idx + self.fps * dt) % max(1, len(self.frames))
        visible = (
            self.x + self.w > 0 and self.x < BASE_WIDTH
            and self.y + self.h > 0 and self.y < BASE_HEIGHT
        )
        if visible:
            self.seen = True
        elif self.seen:
            self.alive = False

    def draw(self, surface):
        if not self.alive or not self.frames:
            return
        index = int(self.idx + 1e-8) % len(self.frames)
        if index != self._last_frame:
            img = pygame.transform.smoothscale(self.frames[index], (self.w, self.h))
            self._image = pygame.transform.flip(img, True, False) if self.flip else img
            self._last_frame = index
        surface.blit(self._image, (int(self.x), int(self.y)))


def prepare_assets():
    """Decode background assets before combat, without consuming random numbers.

    Nebula sizing stays in _load_image at the original first-spawn moment.
    Raw nebulae are released as their scaled cache entries replace them.
    """
    sky_light.opaque_dust(BASE_WIDTH, BASE_HEIGHT, COLOR_BG)
    for name in BlackHole.NAMES:
        BlackHole.film(name)
    for filename in PLANET_FILES:
        try:
            Planet._load_image(filename)
            Planet._load_film(filename)
        except (OSError, pygame.error):
            pass  # keep the existing on-demand path for missing/optional assets
    for filename in NEBULA_FILES:
        if filename not in Nebula._cache and filename not in Nebula._raw:
            try:
                img = pygame.image.load(os.path.join(NEBULA_DIR, filename)).convert_alpha()
                sky_light.cloud_light(img)
                Nebula._raw[filename] = img
            except (OSError, pygame.error):
                pass
    Comet._load()


class Starfield:

    """Parallax star layers + occasional planet / nebula."""

    def __init__(self):
        self.sky_x = self.sky_y = self.elapsed = 0.0
        self.stars = []
        for _ in range(STAR_FAR_COUNT):
            self.stars.append(Star(layer=0))
        for _ in range(STAR_MID_COUNT):
            self.stars.append(Star(layer=1))
        for _ in range(STAR_NEAR_COUNT):
            self.stars.append(Star(layer=2))
        self.stars_far = [s for s in self.stars if s.layer == 0]
        self.stars_mid = [s for s in self.stars if s.layer == 1]
        self.stars_near = [s for s in self.stars if s.layer == 2]
        for s in self.stars:
            Star._stamp(s.size, s.color)

        self.planets = []
        self.galaxies = []
        self.nebula = None
        self.comet = None
        self.comet_timer = random.uniform(70.0, 140.0)  # menus only
        self._comet_cycle = None
        self._comet_used = False
        self._comet_band = random.randint(1, 4)
        self._comet_delay = random.uniform(4.0, 14.0)

        if random.random() < 0.30:
            self.planets.append(Planet())
        if random.random() < 0.4:
            self.galaxies.append(Galaxy())

        # Planets slightly less common; nebulae a bit under planets
        self.planet_timer = random.uniform(16.0, 28.0)
        self.galaxy_timer = random.uniform(10.0, 18.0)
        self.nebula_timer = random.uniform(20.0, 36.0)

        self.last_player_x = BASE_WIDTH / 2
        self.last_player_y = BASE_HEIGHT / 2
        self.free = False
        self._free_fresh = True
        self.no_rings = False             # a mission of the Adventure: no fantasy ringed planet (see set_adventure)
        self.bare = False                 # SpaceWar: no planet or rock in the background (see set_bare)

    def set_adventure(self, on):
        """A mission of the Adventure is on: the fantasy ringed planet leaves the sky at once and does not come back (the
        arcade game keeps it). Idempotent: the game says it every frame."""
        on = bool(on)
        self.no_rings = on
        if on:
            self.planets = [p for p in self.planets if getattr(p, "filename", "") not in ADVENTURE_EXCLUDED]
            if self.nebula is not None and self.nebula.kind in ADVENTURE_EXCLUDED_NEBULAE:
                self.nebula = None                   # the black hole of the menu leaves the sky at once

    def set_bare(self, on):
        """No planets and no asteroids in the background (the SpaceWar levels, whose star is a planet of their own): the
        ones in the sky leave at once and none comes back. The stars, the galaxies and the nebulae stay. Idempotent."""
        self.bare = bool(on)
        if self.bare:
            self.planets = []

    def set_free(self, on):
        """The free mode (the Asteroids mission): the background no longer scrolls from top to bottom, it moves only
        with the ship, in every direction. The two rocks of the planet list leave (and never come back). Off again, the
        usual top-to-bottom scrolling resumes. Cheap and idempotent: the game says it every frame."""
        on = bool(on)
        if on == self.free:
            return
        self.free = on
        self._free_fresh = True                      # the first step has no movement to follow
        if not on:
            return
        self.planets = [p for p in self.planets if getattr(p, "filename", "") not in FREE_EXCLUDED]
        for o in self.planets + self.galaxies + ([self.nebula] if self.nebula is not None else []):
            speed = (6.0, 14.0) if isinstance(o, Planet) else (3.0, 9.0)
            _, _, o.vx, o.vy = _free_entry(getattr(o, "w", 40), getattr(o, "h", 40), speed)
            o.seen = True                            # (already in the sky: it leaves for good when it goes out)
            o.age = 0.0
            o.w = getattr(o, "w", 40)
            o.h = getattr(o, "h", 40)

    def update(self, dt, player_x=None, stage=None, menu=False, player_y=None):
        player_dx = 0.0
        player_dy = 0.0
        if player_x is not None:
            player_dx = player_x - self.last_player_x
            self.last_player_x = player_x
        if player_y is not None:
            player_dy = player_y - self.last_player_y
            self.last_player_y = player_y
        if self.free:
            if self._free_fresh:
                player_dx = player_dy = 0.0
                self._free_fresh = False
            for star in self.stars:
                star.update_free(dt, player_dx, player_dy)
        else:
            for star in self.stars:
                star.update(dt, player_dx)

        self.elapsed += dt
        self.sky_x = (self.sky_x - player_dx * .022) % BASE_WIDTH
        self.sky_y = (self.sky_y + (-player_dy * .022 if self.free else dt * 5)) % BASE_HEIGHT
        for planet in self.planets[:]:
            planet.update_free(dt, player_dx, player_dy) if self.free else planet.update(dt, player_dx)
            if not planet.alive:
                self.planets.remove(planet)

        for galaxy in self.galaxies[:]:
            galaxy.update_free(dt, player_dx, player_dy) if self.free else galaxy.update(dt, player_dx)
            if not galaxy.alive:
                self.galaxies.remove(galaxy)

        if self.nebula is not None:
            self.nebula.update_free(dt, player_dx, player_dy) if self.free else self.nebula.update(dt, player_dx)
            if not self.nebula.alive:
                self.nebula = None

        if self.comet is not None:
            self.comet.update(dt, player_dx)
            if not self.comet.alive:
                self.comet = None
        self._tick_comet_spawn(dt, stage, menu)

        self.planet_timer -= dt
        if self.planet_timer <= 0:
            # Prefer exclusive; when the other is already up, ~40% dual.
            # Also ~12% chance to invite a nebula right after a lone planet.
            if len(self.planets) == 0 and not self.bare:
                if self.nebula is None or random.random() < 0.40:
                    self.planets.append(Planet(free=self.free, no_rings=self.no_rings))
                    if self.nebula is None and random.random() < 0.12:
                        self.nebula = Nebula(free=self.free, adventure=self.no_rings)
                        self.nebula_timer = random.uniform(18.0, 32.0)
            self.planet_timer = random.uniform(16.0, 30.0)

        self.galaxy_timer -= dt
        if self.galaxy_timer <= 0:
            self.galaxies.append(Galaxy(free=self.free))
            self.galaxy_timer = random.uniform(12.0, 22.0)

        self.nebula_timer -= dt
        if self.nebula_timer <= 0:
            if self.nebula is None:
                if len(self.planets) == 0 or random.random() < 0.40:
                    self.nebula = Nebula(free=self.free, adventure=self.no_rings)
                    if len(self.planets) == 0 and not self.bare and random.random() < 0.12:
                        self.planets.append(Planet(free=self.free, no_rings=self.no_rings))
                        self.planet_timer = random.uniform(14.0, 28.0)
            self.nebula_timer = random.uniform(22.0, 38.0)

    def _tick_comet_spawn(self, dt, stage, menu):
        """One comet per 5-stage cycle, spawn on band 1-4 only. Rare on menus."""
        if self.comet is not None or not Comet._load():
            return
        if menu:
            self.comet_timer -= dt
            if self.comet_timer <= 0:
                if random.random() < 0.22:
                    self.comet = Comet()
                self.comet_timer = random.uniform(90.0, 180.0)
            return
        try:
            st = int(stage or 0)
        except Exception:
            st = 0
        if st < 1:
            return
        cycle = (st - 1) // 5
        band = ((st - 1) % 5) + 1  # 1..5
        if cycle != self._comet_cycle:
            self._comet_cycle = cycle
            self._comet_used = False
            self._comet_band = random.randint(1, 4)
            self._comet_delay = random.uniform(3.5, 16.0)
        if self._comet_used or band == 5 or band != self._comet_band:
            return
        self._comet_delay -= dt
        if self._comet_delay <= 0:
            self.comet = Comet()
            self._comet_used = True

    def draw(self, surface, *, opaque=False):
        if opaque:
            layer = sky_light.opaque_dust(BASE_WIDTH, BASE_HEIGHT, COLOR_BG)
        else:
            layer = sky_light.dust(BASE_WIDTH, BASE_HEIGHT)
        for x in (int(self.sky_x) - BASE_WIDTH, int(self.sky_x)):
            for y in (int(self.sky_y) - BASE_HEIGHT, int(self.sky_y)):
                surface.blit(layer, (x, y), special_flags=0 if opaque else pygame.BLEND_ADD)
        # Lensed stars project outside the shadow, on top of the luminous disc.
        hole = self.nebula.hole if self.nebula is not None else None
        if self.nebula is not None and not hole:
            self.nebula.draw(surface)

        for galaxy in self.galaxies:
            galaxy.draw(surface)

        if hole:
            self.nebula.draw(surface)
        blit = hole.star_blitter(surface, self.nebula.x, self.nebula.y) if hole else surface.blit
        for star in self.stars_far:
            blit(star.stamp, (star.x - star.ox, star.y - star.oy))
        for star in self.stars_mid:
            blit(star.stamp, (star.x - star.ox, star.y - star.oy))
        for index, star in enumerate(self.stars_near):
            phase = round(1.5 + 1.5 * math.sin(self.elapsed * (1.3 + .05*index) + index*4))
            blit(sky_light.flare(star.size, star.color, phase), (star.x - star.ox, star.y - star.oy))

        for planet in self.planets:
            planet.draw(surface)
        if self.comet is not None:
            self.comet.draw(surface)
