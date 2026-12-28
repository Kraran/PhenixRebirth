"""Pictures of the Adventure enemies for the Bestiary screen.

Built from the same sprites the game uses (assets/sprites), so what the pilot reads about
is exactly what he fights: birds flap and glow, gargoyles beat their wings.
"""
import math
import os

import pygame
import enemy_motion

from settings import asset_path
from errlog import log_exc

# Same rhythm as the enemies in the game
BIRD_FLAP_RATE = 5.2        # wing beats per second
BIRD_GLOW_PERIOD = 2.0      # the eyes light up every 2 s ...
BIRD_GLOW_LEN = 0.35        # ... for this long
GARG_FLAP_SPEED = 12.0      # radians per second (the game uses 10-14)
CORE_FPS = 8.0              # the alien at the heart of the boss saucer: its own animation speed in the game

_KINDS = {
    "bird1": ("bird", "bird1"),
    "bird2": ("bird", "bird2"),
    "garg3": ("garg", "garg3"),
    "garg4": ("garg", "garg4"),
    "boss": ("core", "boss_core"),          # the alien that commands the saucer (not the saucer itself)
    "station": ("scramble", "station"),     # the missile launcher of the Scramble level (src/scramble_view.py)
    "redboss": ("scramble", "redboss"),     # the red commander of its base (the saucer's alien, in red)
    "guardian": ("guardian", "guardian"),   # a Guardian (src/guardian.py): its four wing beats
    "alpha": ("guardian", "alpha"),         # the Alpha of Gardiens III: the same, bigger
}
GUARDIAN_FIT = {"guardian": (130, 72), "alpha": (180, 100)}    # (the largest picture each one fits in)
GUARDIAN_FPS = 8.0                          # (the wing beats of a Guardian in the game)
_cache = {}


def _load(name):
    img = pygame.image.load(os.path.join(asset_path("sprites"), name + ".png"))
    try:
        return img.convert_alpha()
    except pygame.error:                 # no display yet (tests of the pure logic)
        return img


def _bird_frames(prefix):
    names = ("flap0", "flap1", "flap0_glow", "flap1_glow")
    return [_load(f"{prefix}_{n}") for n in names]


def _gargoyle(body, pose):
    """Body and both wings put together the way the game draws them."""
    wing, right, flap_y = pose
    bw, bh = body.get_size()
    ww, wh = wing.get_size()
    overlap = enemy_motion.wing_overlap(wing)
    width = bw + 2 * (ww - overlap)
    height = max(bh, wh) + 12
    surf = pygame.Surface((width, height), pygame.SRCALPHA)
    cy = height // 2
    body_x = ww - overlap
    surf.blit(wing, (0, cy - wh // 2 + flap_y))
    surf.blit(right, (body_x + bw - overlap, cy - wh // 2 + flap_y))
    surf.blit(body, (body_x, cy - bh // 2))
    return surf


def _core_frames(prefix):
    """The alien's pictures, the ones the game animates (boss_core_00 ... 03; the single picture if none)."""
    frames = []
    for i in range(8):
        if os.path.isfile(os.path.join(asset_path("sprites"), f"{prefix}_{i:02d}.png")):
            frames.append(_load(f"{prefix}_{i:02d}"))
    return frames or [_load(prefix)]


def _frames(kind):
    """All pictures of one enemy, loaded once: {"still": Surface, "bird": [4] or "garg": [down, up]}."""
    hit = _cache.get(kind)
    if hit is not None:
        return hit
    family, prefix = _KINDS[kind]
    try:
        if family == "bird":
            frames = enemy_motion.birds(int(prefix[-1])) or _bird_frames(prefix)
            hit = {"family": family, "frames": frames, "still": frames[0]}
        elif family == "core":
            frames = enemy_motion.core(_core_frames(prefix))
            hit = {"family": family, "frames": frames, "still": frames[0]}
        elif family == "guardian":
            import guardian
            frames = guardian.art()[0][0]
            box = frames[0].get_bounding_rect()
            for f in frames[1:]:
                box.union_ip(f.get_bounding_rect())               # (the four wing beats, cut to what they show)
            most_w, most_h = GUARDIAN_FIT[prefix]
            k = min(most_w / max(1, box.w), most_h / max(1, box.h))
            size = (max(1, round(box.w * k)), max(1, round(box.h * k)))
            frames = [pygame.transform.smoothscale(f.subsurface(box), size) for f in frames]
            hit = {"family": "core", "frames": frames, "still": frames[0], "fps": GUARDIAN_FPS}
        elif family == "scramble":
            import scramble_view
            if prefix == "station":
                frames = [scramble_view.station_portrait()]
            else:
                side = _core_frames("boss_core")[0].get_width()           # (the size of the saucer's commander)
                frames = scramble_view.boss_frames(side)[0] or [_load("boss_core")]
            hit = {"family": "core", "frames": frames, "still": frames[0]}
        else:
            body = _load(prefix + "_body")
            poses = enemy_motion.wings(int(prefix[-1]))
            if not poses:
                pair = [_load(prefix + "_wing_" + name) for name in ("up", "down")]
                poses = [(f, pygame.transform.flip(f, True, False), dy) for f, dy in zip(pair, (-5, 5))]
            frames = [_gargoyle(body, pose) for pose in poses]
            hit = {"family": family, "frames": frames, "still": frames[-1]}
    except Exception:
        log_exc("bestiary_art._frames")
        blank = pygame.Surface((40, 40), pygame.SRCALPHA)
        hit = {"family": family, "frames": [blank], "still": blank}
    _cache[kind] = hit
    return hit


def still(kind):
    """The motionless picture."""
    return _frames(kind)["still"]


def animated(kind, t):
    """The picture at time `t` seconds: wings beating, eyes lighting up."""
    data = _frames(kind)
    frames = data["frames"]
    if data["family"] == "bird" and len(frames) >= 4:
        flap = int(t * BIRD_FLAP_RATE) % 2
        glow = (t % BIRD_GLOW_PERIOD) < BIRD_GLOW_LEN
        if len(frames) > 4:
            return frames[enemy_motion.bird_index(t * BIRD_FLAP_RATE, glow)]
        return frames[flap + (2 if glow else 0)]
    if data["family"] == "garg" and len(frames) >= 2:
        if len(frames) > 2:
            return frames[enemy_motion.wing_index(t * GARG_FLAP_SPEED)]
        return frames[0] if math.sin(t * GARG_FLAP_SPEED) > 0 else frames[1]
    if data["family"] == "core" and frames:
        return frames[int(t * data.get("fps", CORE_FPS) * len(frames) / 4) % len(frames)]
    return data["still"]


def known_kinds():
    return tuple(_KINDS)
