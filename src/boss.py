"""
Stage 5 boss: Phoenix-style mothership saucer.

- Destructible armor cells (1 pt) and top decorations (50 pts)
- Central core alien (200 / 300 pts on Veteran) once a firing lane is open
- Slow horizontal drift + continuous descent (contact is fatal)
- Up to 5 saucer bullets on screen; spawns stage-1/2 birds via Game

Rubis shield cells scroll horizontally to complicate core shots.
"""
import pygame
import enemy_motion
import math
import os
import random
from settings import *
from settings import asset_path
from errlog import log_exc
import combat_fx
import braise
from titane import Titane, solid
from spectre import RubisShield, Spectre, SpectreCannon, SpectreGenerator, SpectrePort

class ArmorCell:
    def __init__(self, x, y, w, h, color, color_dark, tile=None):
        self.base_x = float(x)
        self.base_y = float(y)
        self.x = float(x)
        self.y = float(y)
        self.w = w
        self.h = h
        self.alive = True
        self.color = color
        self.color_dark = color_dark
        self.tile = tile
        self.mask = None

    def get_hitbox(self):
        if not self.alive:
            return pygame.Rect(0, 0, 0, 0)
        return pygame.Rect(int(self.x - self.w / 2), int(self.y - self.h / 2), self.w, self.h)

    def intersects(self, rect):
        bounds = self.get_hitbox()
        if not bounds.colliderect(rect):
            return False
        if self.mask is None:
            return True
        clip = bounds.clip(rect)
        return self.mask.overlap(solid(clip.size), (clip.x-bounds.x, clip.y-bounds.y)) is not None

    def supports_equipment(self, zone):
        return (self.alive and not getattr(self, "is_purple", False)
                and (self.mask is None or zone.collidepoint(self.x, self.y))
                and self.intersects(zone))

    def draw(self, surface):
        if not self.alive:
            return
        r = self.get_hitbox()
        if self.tile is not None:
            surface.blit(self.tile, r.topleft)
            return
        pygame.draw.rect(surface, self.color, r)
        pygame.draw.rect(surface, self.color_dark, r, 1)
        pygame.draw.circle(surface, self.color_dark, (r.centerx, r.centery), 2)



class SaucerDecoration:
    """Destructible top decorations: dish, cannon, turret — 50 pts."""
    KINDS = ("dish", "cannon", "turret", "radar", "port", "gen")

    def __init__(self, x, y, kind="dish", image=None, w=None, h=None, mirror=False):
        self.base_x = float(x)
        self.base_y = float(y)
        self.x = float(x)
        self.y = float(y)
        self.kind = kind
        self.alive = True
        self.image = image
        if image is not None:
            self.w = image.get_width()
            self.h = image.get_height()
        else:
            self.w = 28 if w is None else w
            self.h = 24 if h is None else h
        self.scanner = Spectre(mirror) if kind == "dish" and image is not None else None
        self.cannon = SpectreCannon(mirror) if kind == "cannon" and image is not None else None
        self.generator = SpectreGenerator(mirror) if kind == "gen" else None
        # Preserve the old timing draws from the shared RNG for recorded replays.
        self.anim_i = 0.0
        self.anim_phase = "idle"
        self.anim_target = 0
        self.anim_wait = random.uniform(3.0, 8.0)
        self.anim_fps = 5.2
        random.uniform(0, 6.0)  # former glow phase
        self.port = SpectrePort(mirror) if kind == "port" and image is not None else None
        self.mechanism = self.scanner or self.cannon or self.generator or self.port

    def get_hitbox(self):
        if not self.alive:
            return pygame.Rect(0, 0, 0, 0)
        return pygame.Rect(int(self.x - self.w / 2), int(self.y - self.h / 2), self.w, self.h)

    def tick(self, dt):
        if not self.alive or self.kind != "dish":
            return
        if self.anim_phase == "idle":
            self.anim_wait -= dt
            if self.anim_wait <= 0:
                last = 9
                pct = random.uniform(0.30, 1.00)
                self.anim_target = max(1, int(round(pct * last)))
                self.anim_phase = "fwd"
        elif self.anim_phase == "fwd":
            self.anim_i += self.anim_fps * dt
            if self.anim_i >= self.anim_target:
                self.anim_i = float(self.anim_target)
                self.anim_phase = "back"
        elif self.anim_phase == "back":
            self.anim_i -= self.anim_fps * dt
            if self.anim_i <= 0:
                self.anim_i = 0.0
                self.anim_phase = "idle"
                self.anim_wait = random.uniform(8.0, 16.0)

    def draw(self, surface):
        if not self.alive:
            return
        if self.mechanism:
            self.mechanism.draw(surface, int(self.x), int(self.y))
            return
        if self.image is not None:
            surface.blit(
                self.image,
                (int(self.x - self.w / 2), int(self.y - self.h / 2)),
            )
            return
        cx, cy = int(self.x), int(self.y)
        if self.kind == "dish":
            # Parabolic antenna
            pygame.draw.circle(surface, (180, 180, 200), (cx, cy), 12, 2)
            pygame.draw.arc(surface, (220, 220, 240), (cx - 14, cy - 10, 28, 20), 0.2, 2.9, 2)
            pygame.draw.line(surface, (140, 140, 160), (cx, cy + 4), (cx, cy + 14), 2)
            pygame.draw.circle(surface, (255, 200, 80), (cx, cy - 2), 3)
        elif self.kind == "cannon":
            # Twin barrel cannon pointing down-ish / up
            pygame.draw.rect(surface, (90, 90, 110), (cx - 10, cy - 4, 20, 12))
            pygame.draw.rect(surface, (60, 60, 80), (cx - 12, cy - 2, 6, 10))
            pygame.draw.rect(surface, (60, 60, 80), (cx + 6, cy - 2, 6, 10))
            pygame.draw.circle(surface, (200, 60, 60), (cx - 9, cy - 4), 2)
            pygame.draw.circle(surface, (200, 60, 60), (cx + 9, cy - 4), 2)
        elif self.kind == "turret":
            pygame.draw.circle(surface, (100, 110, 90), (cx, cy + 2), 10)
            pygame.draw.rect(surface, (70, 80, 60), (cx - 3, cy - 12, 6, 14))
            pygame.draw.circle(surface, (255, 80, 40), (cx, cy - 12), 3)
        else:  # radar
            pygame.draw.line(surface, (160, 200, 255), (cx, cy + 8), (cx, cy - 10), 2)
            pygame.draw.circle(surface, (100, 180, 255), (cx, cy - 10), 6, 1)
            pygame.draw.line(surface, (200, 230, 255), (cx, cy - 10), (cx + 8, cy - 14), 1)
            pygame.draw.circle(surface, (255, 255, 100), (cx + 8, cy - 14), 2)


class BossBullet:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.alive = True
        self.speed = 280.0

    def update(self, dt):
        self.y += self.speed * dt
        if self.y > BASE_HEIGHT + 20:
            self.alive = False

    def get_hitbox(self):
        return pygame.Rect(int(self.x) - 3, int(self.y), 7, 14)

    def draw(self, surface):
        if not self.alive:
            return
        combat_fx.hostile(surface, self.x, self.y, boss=True)


MOUTH_BLACK = 8          # an opaque pixel this dark is the inside of the alien's mouth (boss_core_*.png): never see-through, kept black when it flashes


class BossCore:
    """Cthulhu-esque alien core in the saucer center — 200 / 300 pts."""
    _image = None
    _image_white = None
    _frames = None
    _frames_white = None
    ANIM_FPS = 8.0

    @classmethod
    def _whiten(cls, src):
        white = pygame.Surface(src.get_size(), pygame.SRCALPHA)
        alpha = pygame.surfarray.array_alpha(src)
        alpha[alpha <= 20] = 0
        mouth = (alpha == 255) & (pygame.surfarray.array3d(src).max(axis=2) <= MOUTH_BLACK)
        pygame.surfarray.pixels_alpha(white)[:] = alpha
        pygame.surfarray.pixels3d(white)[(alpha > 0) & ~mouth] = 255
        return white

    @classmethod
    def _load_images(cls):
        if cls._frames:
            return
        frames = []
        for i in range(8):
            path = asset_path("sprites", f"boss_core_{i:02d}.png")
            try:
                if not os.path.isfile(path):
                    continue
                frames.append(pygame.image.load(path).convert_alpha())
            except Exception:
                log_exc("boss._load_images")
        if not frames:
            path = asset_path("sprites", "boss_core.png")
            try:
                frames = [pygame.image.load(path).convert_alpha()]
            except Exception as e:
                print("boss_core load failed:", e)
                cls._image = None
                cls._frames = []
                return
        frames = enemy_motion.core(frames)
        cls._frames = frames
        cls._image = frames[0]
        cls._frames_white = [cls._whiten(f) for f in frames]
        cls._image_white = cls._frames_white[0] if cls._frames_white else None

    def __init__(self, x, y, fit=None):
        BossCore._load_images()
        self.base_x = float(x)
        self.base_y = float(y)
        self.x = float(x)
        self.y = float(y)
        self.alive = True
        self.dying = False
        self.death_timer = 0.0
        self.DEATH_DURATION = 1.2
        self.time = 0.0
        self.hit_flash = 0.0
        self._draw_frames = None
        src = None
        if BossCore._frames:
            src = BossCore._frames[0]
        elif BossCore._image is not None:
            src = BossCore._image
        if src is not None:
            self.w = src.get_width()
            self.h = src.get_height()
        else:
            self.w, self.h = 28, 32
        if fit and self.w > 0 and self.h > 0:
            tw, th = fit
            scale = min(tw / self.w, th / self.h)
            if scale > 0:
                self.w = max(16, int(self.w * scale))
                self.h = max(16, int(self.h * scale))
                srcs = BossCore._frames or ([BossCore._image] if BossCore._image else [])
                self._draw_frames = [
                    pygame.transform.smoothscale(f, (self.w, self.h)) for f in srcs
                ]
                if BossCore._frames_white:
                    self._draw_frames_white = [
                        pygame.transform.smoothscale(f, (self.w, self.h))
                        for f in BossCore._frames_white
                    ]
                else:
                    self._draw_frames_white = []

    def update(self, dt):
        self.time += dt
        if self.hit_flash > 0:
            self.hit_flash = max(0.0, self.hit_flash - dt)
        if self.dying:
            self.death_timer += dt
            if self.death_timer >= self.DEATH_DURATION:
                self.alive = False

    def kill(self):
        if self.dying or not self.alive:
            return
        self.dying = True
        self.death_timer = 0.0

    def get_hitbox(self):
        if not self.alive or self.dying:
            return pygame.Rect(0, 0, 0, 0)
        hw = max(28, int(self.w * 0.88))
        hh = max(28, int(self.h * 0.88))
        return pygame.Rect(int(self.x - hw // 2), int(self.y - hh // 2), hw, hh)

    def draw(self, surface):
        if not self.alive:
            return
        bob = self.y + math.sin(self.time * 3.0) * 2

        if self.dying:
            alpha_t = 1.0 - self.death_timer / self.DEATH_DURATION
            for i in range(5, 0, -1):
                r = int(22 + self.death_timer * 90 * i / 5)
                c = int(255 * alpha_t * (0.4 + 0.1 * i))
                pygame.draw.circle(surface, (c, c // 3, c // 2), (int(self.x), int(bob)), r, 2)
            return

        flash = self.hit_flash > 0 and int(self.hit_flash * 20) % 2 == 0
        frames = self._draw_frames or BossCore._frames or (
            [BossCore._image] if BossCore._image else []
        )
        img = None
        if frames:
            idx = int(self.time * BossCore.ANIM_FPS * len(frames) / 4) % len(frames)
            img = frames[idx]
            whites = getattr(self, "_draw_frames_white", None) or BossCore._frames_white
            if flash and whites:
                img = whites[idx % len(whites)]
        if img is None:
            # Fallback procedural
            cx, cy = int(self.x), int(bob)
            col = (255, 255, 255) if flash else (40, 90, 70)
            pygame.draw.ellipse(surface, col, (cx - 14, cy - 16, 28, 32))
            return
        surface.blit(img, (int(self.x - img.get_width() // 2), int(bob - img.get_height() // 2)))


class BossSaucer:
    """
    Phoenix-style mothership:
    - ~3/4 screen width, thick oval hull
    - slowly descends
    - destructible armor cells
    - shoots up to 5 bullets on screen
    - boss core in the center
    """
    def __init__(self):
        self.cells = []
        self.decorations = []
        self.boss = None
        self.bullets = []
        self.time = 0.0
        self.offset_x = 0.0
        self.offset_y = 0.0
        self.direction = 1
        self.speed = 32.0
        self.descend_speed = 2.8  # slow downward drift
        self.alive = True
        self.shoot_timer = 1.0
        self.pink_scroll = 0.0
        self._flick_t = 0.0
        self._flick_dur = random.uniform(1.2, 2.0)
        self.can_shoot = True
        self.bird_rate = 1.0
        self._pair_done = set()
        self._build()
        self.fires = []
        self._guns = [d for d in self.decorations if d.cannon]
        self._generators = [d for d in self.decorations if d.generator]
        self.rubis = (RubisShield(self.band_window, self.purple_cells, self._generators)
                      if self.use_art else None)
        self._shield_count = len(self.purple_cells)
        self._next_gun = 0
        self._ports = [d for d in self.decorations if d.port]
        self._next_port = 0

    def _build(self):
        self.use_art = False
        self.titane = None
        if self._build_art():
            return
        self._build_legacy()

    def _build_legacy(self):
        cx = BASE_WIDTH // 2
        top_y = 70

        c_yellow = (230, 200, 50)
        c_yellow_d = (180, 140, 20)
        c_purple = (160, 60, 180)
        c_purple_d = (100, 30, 120)
        c_green = (140, 200, 60)
        c_green_d = (80, 140, 30)
        c_lime = (180, 230, 80)
        c_lime_d = (120, 170, 40)

        cell_w, cell_h = 26, 14

        # Yellow hull saucer silhouette: narrow bottom → wide middle →
        # slightly undercut under purple so side flanks stay open.
        hull_rows = [
            # y_off, half_count
            (0, 6, c_yellow, c_yellow_d),     # bottom tip
            (-14, 10, c_yellow, c_yellow_d),
            (-28, 13, c_yellow, c_yellow_d),
            (-42, 15, c_yellow, c_yellow_d),  # widest (saucer disk)
            (-56, 14, c_yellow, c_yellow_d),
            (-70, 11, c_yellow, c_yellow_d),  # under purple, sides open (purple is 14)
        ]
        for y_off, half, col, cold in hull_rows:
            for i in range(-half, half + 1):
                x = cx + i * (cell_w - 2)
                y = top_y + 120 + y_off
                self.cells.append(ArmorCell(x, y, cell_w - 2, cell_h - 2, col, cold))

        # Purple band (wider than upper yellow → exposed side flanks)
        for row in (0, -14):
            for i in range(-14, 15):
                x = cx + i * (cell_w - 2)
                y = top_y + 48 + row
                self.cells.append(ArmorCell(x, y, cell_w - 2, cell_h - 2, c_purple, c_purple_d))

        # Green upper dome (oval stepped)
        green_rows = [
            (32, 11, c_green, c_green_d),
            (18, 10, c_green, c_green_d),
            (4, 8, c_lime, c_lime_d),
            (-10, 6, c_lime, c_lime_d),
            (-24, 4, c_lime, c_lime_d),
            (-38, 2, c_lime, c_lime_d),
        ]
        for y_off, half, col, cold in green_rows:
            for i in range(-half, half + 1):
                x = cx + i * (cell_w - 2)
                y = top_y + y_off
                self.cells.append(ArmorCell(x, y, cell_w - 2, cell_h - 2, col, cold))

        # Two shorter bottom lines protecting the center (under the hull)
        bottom_y = top_y + 120 + 8  # just below main yellow hull bottom
        for row_i, half in enumerate((7, 5)):  # shorter than full width
            for i in range(-half, half + 1):
                x = cx + i * (cell_w - 2)
                y = bottom_y + row_i * 14
                cell = ArmorCell(x, y, cell_w - 2, cell_h - 2, c_yellow, c_yellow_d)
                cell.protect_center = True
                self.cells.append(cell)

        # Tag purple band cells for scrolling
        self.purple_cells = []
        for c in self.cells:
            if c.color == c_purple:
                c.is_purple = True
                c.scroll_base_x = c.base_x
                self.purple_cells.append(c)

        # Decorations flush on top of uppermost bricks — no gap
        # Use actual placed cells; skip center (boss); spread across width
        deco_dx_kinds = [
            (-380, "dish"),
            (-320, "radar"),
            (-265, "cannon"),
            (-200, "turret"),
            (-145, "dish"),
            (-85, "radar"),
            (60, "cannon"),
            (110, "dish"),
            (165, "radar"),
            (220, "turret"),
            (280, "cannon"),
            (340, "dish"),
            (400, "radar"),
        ]
        deco_h = 24
        for dx, kind in deco_dx_kinds:
            target_x = cx + dx
            # Topmost cell near this x (within half a cell width)
            candidates = [c for c in self.cells if abs(c.base_x - target_x) <= (cell_w - 2)]
            if not candidates:
                candidates = sorted(self.cells, key=lambda c: abs(c.base_x - target_x))[:5]
            top = min(candidates, key=lambda c: c.base_y - c.h / 2)
            brick_top = top.base_y - top.h / 2
            y = brick_top - deco_h / 2  # flush: deco bottom == brick top
            self.decorations.append(SaucerDecoration(top.base_x, y, kind))

        self.boss = BossCore(cx, top_y + 18)
        self.base_cx = cx
        self.top_y = top_y
        self.cell_w = cell_w - 2

        # No armor cells over the core hitbox (leave a clear window on the monster)
        core_r = self.boss.get_hitbox().inflate(10, 14)
        kept = []
        for c in self.cells:
            cr = pygame.Rect(
                int(c.base_x - c.w / 2), int(c.base_y - c.h / 2), c.w, c.h
            )
            if cr.colliderect(core_r):
                continue
            kept.append(c)
        self.cells = kept
        # Rebuild purple scroll list after filtering
        self.purple_cells = []
        for c in self.cells:
            if c.color == c_purple:
                c.is_purple = True
                c.scroll_base_x = c.base_x
                self.purple_cells.append(c)

    def _build_art(self):
        """Titane plates and the independently scrolling two-row Rubis shield."""
        if not os.path.isfile(asset_path("sprites", "titane.png")):
            return False
        cx = BASE_WIDTH // 2
        origin_x, origin_y = cx - 420, 18
        self.hull_origin = origin_x, origin_y
        self.titane = Titane(self.hull_origin, ArmorCell)
        self.cells = list(self.titane.plates)
        self._beacon_cell = max(self.cells, key=lambda c: c.base_y)
        self._beacon_cell.is_beacon = True
        # The Spectre equipment anchors are specified on a 1112 x 460 plan.
        sx, sy = 840/1112, 347/460
        hangar = pygame.Rect(origin_x + 345, origin_y + 33, 148, 111)
        cell_w, cell_h = 30, 15
        band_x0, band_y0 = origin_x + 90, origin_y + 195
        band_x1, band_y1 = band_x0 + 22*cell_w, band_y0 + 2*cell_h
        self.purple_cells = []
        for row in range(2):
            for col in range(22):
                x = band_x0 + (col+.5)*cell_w
                y = band_y0 + (row+.5)*cell_h
                cell = ArmorCell(x, y, cell_w, cell_h, (200,40,40), (80,10,10))
                cell.is_purple = True
                cell.scroll_base_x = x
                self.purple_cells.append(cell)
        self.cells.extend(self.purple_cells)

        self.decorations = []
        deco_boxes = [
            (28, 148, 155, 230, "port_l"),
            (125, 88, 235, 168, "cannon_l"),
            (168, 8, 295, 128, "dish_l"),
            (818, 8, 948, 128, "dish_r"),
            (868, 88, 990, 170, "cannon_r"),
            (955, 145, 1090, 235, "port_r"),
        ]
        for x0, y0, x1, y1, name in deco_boxes:
            if name.startswith("dish"):
                kind = "dish"
            elif name.startswith("cannon"):
                kind = "cannon"
            elif name.startswith("port"):
                kind = "port"
            else:
                kind = "turret"
            img = None
            p = asset_path("sprites", f"saucer_deco_{name}.png")
            if os.path.isfile(p):
                try:
                    img = pygame.image.load(p).convert_alpha()
                    dw = max(8, int(img.get_width() * sx))
                    dh = max(8, int(img.get_height() * sy))
                    img = pygame.transform.smoothscale(img, (dw, dh))
                except Exception:
                    img = None
            gx = origin_x + ((x0 + x1) / 2) * sx
            gy = origin_y + ((y0 + y1) / 2) * sy
            self.decorations.append(
                SaucerDecoration(gx, gy, kind, image=img, mirror=name.endswith("_r"))
            )

        band_h = max(12.0, band_y1 - band_y0)
        band_cy = (band_y0 + band_y1) / 2.0
        for name, at_right in (("gen_r", True), ("gen_l", False)):
            p = asset_path("sprites", f"saucer_deco_{name}.png")
            if not os.path.isfile(p):
                continue
            try:
                img = pygame.image.load(p).convert_alpha()
            except Exception:
                continue
            target_h = int(band_h * 1.35)
            target_w = int(img.get_width() * target_h / max(1, img.get_height()))
            target_w = max(24, min(130, target_w))
            img = pygame.transform.smoothscale(img, (target_w, target_h))
            if at_right:
                gx = band_x1 + target_w / 2.0 - 6
            else:
                gx = band_x0 - target_w / 2.0 + 6
            self.decorations.append(
                SaucerDecoration(gx, band_cy, "gen", image=img, mirror=at_right)
            )

        self.boss = BossCore(
            hangar.centerx,
            hangar.centery,
            fit=(int(hangar.w * 0.92), int(hangar.h * 0.92)),
        )
        self.base_cx = cx
        self.top_y = origin_y
        self.cell_w = cell_w
        self.hangar_rect = hangar
        self.band_window = (band_x0, band_y0, band_x1, band_y1)
        self.use_art = True
        return True

    def push_back(self):
        """Back up to its starting height: its armor touched the bottom but the ship was not lost (infinite lives, the
        LIVE cheat); it must not go on sinking below the screen."""
        self.offset_y = 0.0
        self._sync_positions()

    def _sync_positions(self):
        if self.titane:
            # Use the same integer origin as the renderer, even for negative drift.
            x0, y0 = self.hull_origin
            dx, dy = int(x0+self.offset_x)-x0, int(y0+self.offset_y)-y0
            for plate in self.titane.plates:
                plate.x, plate.y = plate.base_x+dx, plate.base_y+dy
            for cell in self.purple_cells:
                cell.y = cell.base_y + self.offset_y
        else:
            for c in self.cells:
                c.x = c.base_x + self.offset_x
                c.y = c.base_y + self.offset_y
        for d in self.decorations:
            d.x = d.base_x + self.offset_x
            d.y = d.base_y + self.offset_y
        self.boss.x = self.boss.base_x + self.offset_x
        self.boss.y = self.boss.base_y + self.offset_y

    def update(self, dt, player_x=0.0):
        self.time += dt
        if self.fires:
            self.fires[:] = [f for f in self.fires if self.time-f.start < braise.COUNT / braise.FPS]
        # Horizontal drift
        self.offset_x += self.direction * self.speed * dt
        if self.offset_x > 50:
            self.direction = -1
        elif self.offset_x < -50:
            self.direction = 1

        # Slow descent
        self.offset_y += self.descend_speed * dt

        # Keep the old flicker RNG schedule for replays. Rubis uses game time.
        self.pink_scroll += 28.0 * dt
        self._flick_t += dt
        if self._flick_t >= self._flick_dur:
            self._flick_t = 0.0
            self._flick_dur = random.uniform(1.2, 2.0)

        self._sync_positions()
        for d in self.decorations:
            d.tick(dt)
        # Rotating shield: living AND dead band bricks travel together
        if self.purple_cells:
            if getattr(self, "use_art", False) and getattr(self, "band_window", None):
                min_x = self.band_window[0]
                span = max(self.cell_w, self.band_window[2] - self.band_window[0])
            else:
                xs = [c.scroll_base_x for c in self.purple_cells]
                min_x, max_x = min(xs), max(xs)
                span = max_x - min_x + self.cell_w
            for c in self.purple_cells:
                local = (c.scroll_base_x - min_x + self.pink_scroll) % span
                c.x = min_x + local + self.offset_x
                c.y = c.base_y + self.offset_y

        self.boss.update(dt)

        # Bullets
        for b in self.bullets[:]:
            b.update(dt)
            if not b.alive:
                self.bullets.remove(b)

        # Shoot up to 5 on screen
        fired = False
        self.shoot_timer -= dt
        if self.can_shoot and self.shoot_timer <= 0 and self.boss.alive and not self.boss.dying:
            alive_shots = sum(1 for b in self.bullets if b.alive)
            if alive_shots < 5:
                fired = True
                # (an old random aim along the band, no longer used: still drawn, so that the random stream, and the
                # replays, stay the same)
                random.uniform(-180, 180)
                # Fire from the bottom of the living cells, near the player
                candidates = [c for c in self.cells if c.alive and c.y > self.boss.y + 40]
                if candidates:
                    # Prefer near player x
                    candidates.sort(key=lambda c: abs(c.x - player_x))
                    src = candidates[random.randint(0, min(4, len(candidates) - 1))]
                    self.bullets.append(BossBullet(src.x, src.y + src.h / 2))
                else:
                    self.bullets.append(BossBullet(self.boss.x, self.boss.y + 40))
            self.shoot_timer = random.uniform(0.35, 0.75)

        for deco in self.decorations:
            if deco.scanner and deco.alive:
                deco.scanner.update(dt, self, player_x, fired)
            if deco.generator and deco.alive:
                deco.generator.update(dt)
        if self._guns:
            if not self._guns[self._next_gun].alive:
                self._next_gun = (self._next_gun + 1) % len(self._guns)
            for i, gun in enumerate(self._guns):
                if gun.alive:
                    gun.cannon.update(dt, self, player_x, i == self._next_gun, fired)
            if fired:
                self._next_gun = (self._next_gun + 1) % len(self._guns)

        if not self.boss.alive:
            self.alive = False

    def prepare_port(self, dt, countdown, room):
        """Alternate only on real launches. Route around a destroyed hatch."""
        if not self._ports:
            return None
        if not self._ports[self._next_port].alive:
            self._next_port = (self._next_port + 1) % len(self._ports)
        chosen = self._ports[self._next_port]
        ready = room and chosen.alive and countdown <= .42
        for d in self._ports:
            if d.alive:
                d.port.update(dt, ready and d is chosen)
        if ready and countdown <= 0:
            chosen.port.launch()
            self._next_port = (self._next_port + 1) % len(self._ports)
            return chosen
        return None

    def touches_floor(self, screen_h):
        """True if any living armor brick reaches the bottom of the playfield."""
        limit = float(screen_h) - 1.0
        for c in self.cells:
            if not c.alive:
                continue
            if c.y + c.h / 2.0 >= limit:
                return True
        return False

    def get_hull_hitbox(self):
        """Approximate bounding box of living armor for player collision."""
        living = [c for c in self.cells if c.alive]
        if not living:
            if self.boss.alive:
                return self.boss.get_hitbox()
            return pygame.Rect(0, 0, 0, 0)
        min_x = min(c.x - c.w / 2 for c in living)
        max_x = max(c.x + c.w / 2 for c in living)
        min_y = min(c.y - c.h / 2 for c in living)
        max_y = max(c.y + c.h / 2 for c in living)
        return pygame.Rect(int(min_x), int(min_y), int(max_x - min_x), int(max_y - min_y))


    def _pair_dead(self, kind):
        items = [d for d in self.decorations if d.kind == kind]
        return len(items) >= 2 and all(not d.alive for d in items)

    def _apply_pair_effects(self):
        """Both decos of a type down → that saucer system drops out or weakens."""
        done = self._pair_done
        if "gen" not in done and self._pair_dead("gen"):
            done.add("gen")
            bw = getattr(self, "band_window", None)
            mid = (bw[1] + bw[3]) / 2.0 if bw else (
                min(c.base_y for c in self.purple_cells) +
                max(c.base_y for c in self.purple_cells)
            ) / 2.0 if self.purple_cells else 0
            for c in self.purple_cells:
                if c.base_y >= mid - 2:
                    c.alive = False
                    if self.rubis:
                        self.rubis.live.discard(c)  # Power loss is not a projectile hit.
        if "port" not in done and self._pair_dead("port"):
            done.add("port")
            self.bird_rate = 0.28
            self.flag_ports_pair = True
        if "cannon" not in done and self._pair_dead("cannon"):
            done.add("cannon")
            self.can_shoot = False
        if "dish" not in done and self._pair_dead("dish"):
            done.add("dish")
            self.descend_speed *= 0.5

    def _invalidate_cells(self):
        # Both ordinary hits and antimatter blasts invalidate the shield here.
        if self._generators:
            remaining = sum(c.alive for c in self.purple_cells)
            solo = sum(d.alive for d in self._generators) == 1
            for d in self._generators:
                d.generator.set_load(d.alive and remaining > 0, solo, remaining < self._shield_count)
            self._shield_count = remaining
        self._hit_order = None
        if self.rubis:
            self.rubis.damage(self.time)
        if self.titane:
            self.titane.damage(self.time)

    def _living_hit_order(self):
        order = getattr(self, "_hit_order", None)
        if order is None:
            order = [c for c in self.cells if c.alive]
            order.sort(key=lambda c: -c.y)
            self._hit_order = order
        return order

    def hit_bullet(self, bullet_rect):
        for deco in self.decorations:
            if deco.alive and bullet_rect.colliderect(deco.get_hitbox()):
                zone = deco.get_hitbox().inflate(
                    max(16, deco.w // 3), max(12, deco.h // 3)
                )
                deco.alive = False
                for cell in self.cells:
                    if cell.supports_equipment(zone):
                        cell.alive = False
                self._apply_pair_effects()
                self._invalidate_cells()
                return ("deco", deco)

        for cell in self._living_hit_order():
            if cell.alive and cell.intersects(bullet_rect):
                cell.alive = False
                self._invalidate_cells()
                return ("cell", cell)

        if self.boss.alive and not self.boss.dying:
            if bullet_rect.colliderect(self.boss.get_hitbox()):
                return ("boss", self.boss)
        return None

    def living_cells(self):
        return sum(1 for c in self.cells if c.alive)

    def draw(self, surface):
        self.draw_body(surface)
        self.draw_shots(surface)

    def draw_body(self, surface):
        """The saucer itself (hull, armor cells, core): the banners of the run are laid over it (draw_frame.draw_play)."""
        if self.titane:
            self._draw_art(surface)
        else:
            for cell in self.cells:
                cell.draw(surface)
            for d in self.decorations:
                d.draw(surface)
        self.boss.draw(surface)

    def draw_shots(self, surface):
        """Its shots: they stay over the banners, like every enemy."""
        for b in self.bullets:
            b.draw(surface)

    def _ensure_hull_cache(self):
        return self.titane.rebuild()

    def _draw_keel_beacon(self, surface):
        """Tiny blinking red nav light under the saucer."""
        if not self.alive:
            return
        t = pygame.time.get_ticks() * 0.001
        on = (t % 1.15) < 0.62
        pulse = (0.55 + 0.45 * math.sin(t * 14.0)) if on else 0.0
        if pulse <= 0.02:
            return
        cell = getattr(self, "_beacon_cell", None)
        if cell is None or not cell.alive:
            return
        hx = int(cell.x)
        hy = int(cell.y)
        frames = getattr(BossSaucer, "_beacon_frames", None)
        if not frames:
            frames = []
            for i in range(9):
                pu = i / 8.0
                g = pygame.Surface((28, 28), pygame.SRCALPHA)
                pygame.draw.circle(g, (160, 10, 8, int(80 * pu)), (14, 14), 8)
                pygame.draw.circle(g, (255, 40, 20, int(140 * pu)), (14, 14), 4)
                pygame.draw.circle(g, (255, 200, 160, int(200 * pu)), (14, 14), 2)
                frames.append(g)
            BossSaucer._beacon_frames = frames
        idx = max(0, min(8, int(round(pulse * 8))))
        surface.blit(frames[idx], (hx - 14, hy - 14), special_flags=pygame.BLEND_ADD)

    def _draw_art(self, surface):
        ox = int(self.hull_origin[0] + self.offset_x)
        oy = int(self.hull_origin[1] + self.offset_y)
        self.titane.draw(surface, self, ox, oy)
        if self.rubis:
            previous = surface.get_clip()
            if self.boss.dying:
                # The belt retracts toward its generators as the hull splits.
                gap = max(0, min(330, round((self.boss.death_timer-.14)*700)))
                for x in (ox+90, ox+420+gap):
                    surface.set_clip(previous.clip((x,oy+195,330-gap,30)))
                    self.rubis.draw(surface, self.time, self.offset_x, self.offset_y)
                surface.set_clip(previous)
            else:
                self.rubis.draw(surface, self.time, self.offset_x, self.offset_y)
        if not self.boss.dying:
            self._draw_keel_beacon(surface)
            for fire in self.fires:
                fire.draw(surface, self.titane, ox, oy, self.time)
        for d in self.decorations:
            if d.alive:
                mechanism = d.mechanism
                if mechanism:
                    # Same integer translation as the hull, even at subpixel speeds.
                    x = ox + round(d.base_x - self.hull_origin[0])
                    y = oy + round(d.base_y - self.hull_origin[1])
                    age = self.boss.death_timer - (.1 + abs(d.base_x-self.base_cx)*.0015)
                    if self.boss.dying and age > 0:
                        self.titane.detach(surface, d, x, y, age)
                    else:
                        mechanism.draw(surface, x, y)
                else:
                    d.draw(surface)
