"""Bake the game's wing rigs and tentacle motion. Run from the repo with numpy and pygame."""
from pathlib import Path
import math
import numpy as np
import pygame

ROOT = Path(__file__).resolve().parents[1] / "assets" / "sprites"
OUT = ROOT / "motion"
STEPS = 20


def load(name):
    pic = pygame.image.load(str(ROOT / (name + ".png")))
    w, h = pic.get_size()
    a = np.frombuffer(pygame.image.tobytes(pic, "RGBA"), np.uint8).reshape(h, w, 4).astype(float)
    a[:, :, :3] *= a[:, :, 3:] / 255
    return a


def save(name, rows):
    a = np.vstack([np.hstack(row) for row in rows])
    h, w = a.shape[:2]
    a[:, :, :3] *= 255 / np.maximum(a[:, :, 3:], .01)
    rgba = a.round().clip(0, 255).astype('uint8')
    rgba[rgba[:, :, 3] == 0] = 0
    pic = pygame.image.frombytes(rgba.tobytes(), (w, h), "RGBA")
    pygame.image.save(pic, str(OUT / (name + ".png")))


def mix(a, b, t):
    return a + (b - a) * t


def sample(a, x, y):
    h, w = a.shape[:2]
    x, y = x.clip(0, w - 1), y.clip(0, h - 1)
    i, j = x.astype(int), y.astype(int)
    k, l = (i + 1).clip(max=w - 1), (j + 1).clip(max=h - 1)
    dx = (x - i)[..., None]
    return mix(mix(a[j, i], a[j, k], dx), mix(a[l, i], a[l, k], dx), (y - j)[..., None])


def stroke(a, b, rig_a, rig_b, t, axis=None):
    """Each control column follows a rib from the leading edge to the trailing edge."""
    if t <= 0 or t >= 1:
        return a if t <= 0 else b
    y, x = np.indices(a.shape[:2])
    r = x if axis is None else abs(x - axis)
    start, end = np.array(rig_a).T, np.array(rig_b).T
    target = mix(start, end, t)
    def warp(rig):
        u, top, base = [np.interp(r, target[0], row) for row in rig]
        high, low = [np.interp(r, target[0], row) for row in target[1:]]
        v = top + (y - high) * (base - top) / (low - high)
        if axis is not None:
            u = axis + np.sign(x - axis) * u
        return sample(a if rig is start else b, u, v)
    return mix(warp(start), warp(end), t)


def ease(i):
    return .5 - .5 * math.cos(math.pi * i / STEPS)


def birds():
    # Keep feet and torso aligned separately from the outer flight feathers.
    for kind in (1, 2):
        rows = []
        for suffix in ("", "_glow"):
            a, b = [load(f"bird{kind}_flap{i}{suffix}") for i in range(2)]
            y, x = np.indices(a.shape[:2])
            r = abs(x - 18.5)
            top = np.interp(r, [0, 5, 7, 12, 16, 18.5], [0, 0, 4, 6, 11, 12])
            bottom = np.interp(r, [0, 5, 7, 12, 16, 18.5], [-1, -1, 1, 3, 6, 8])
            def pose(t):
                # Invert the wing's stretch; legs below the wing have their own travel.
                q = ((y - 6 - top*t) / (15 + (bottom-top)*t)).clip(0, 1)
                distance = mix(top, bottom, q)
                distance = mix(distance, -1, ((y-23)/4).clip(0, 1)*(r < 12))
                return mix(sample(a, x, y-distance*t), sample(b, x, y+distance*(1-t)), t)
            rows.append([pose(ease(i)) for i in range(STEPS+1)])
        save(f"bird{kind}", rows)


def gargoyles():
    """Articulate the outer ribs while the shoulder stays under the body's curved spur."""
    for kind in (3, 4):
        wing = np.pad(load(f"garg{kind}_wing_up"), ((2, 2), (2, 2), (0, 0)))
        y, x = np.indices((88, 56), dtype=float)
        y -= 12  # transparent travel above and below the original 64 px cell
        poses = []
        for i in range(STEPS + 1):
            t = ease(i)
            swing = 2*t - 1
            # The wing's inner spar (x=40) meets the body at x=45, y=14.
            # Foreshortening pulls the tips inward at the extrema of the stroke.
            reach = 44 - 4*swing*swing
            span = np.maximum(0, (45-x)/reach)
            # Keep the hooked wrist complete above the fixed socket.
            u = np.where(x < 45, 40*(1-span), x-5)
            hook = ((14-y)/13).clip(0, 1) * (1-span).clip(0, 1)
            bend = span**1.25
            lead = 20*swing*bend - 7*(1-t)*np.sin(math.pi*span)
            chord = 1 - (.06 + .21*t)*span
            v = 24 + (y-24-lead)/chord - swing*hook*3
            poses.append(sample(wing, u+2, v+2))
        save(f"garg{kind}", [poses])


def guardian():
    rigs = [
        [(0,40,104),(16,44,99),(22,22,76),(32,30,74),(45,43,76),(54,60,74),(85,60,74)],
        [(0,40,104),(16,44,99),(23,44,78),(38,49,86),(55,55,78),(70,75,83),(85,75,83)],
        [(0,40,104),(16,44,99),(22,55,80),(32,61,97),(46,72,100),(58,93,115),(85,93,115)]]
    sheet = load("guardian/sentinelle")
    rows = []
    for row in range(2):
        keys = np.hsplit(sheet[row*160:row*160+160], 4)
        poses = []
        for j in range(4):
            k = (j+1) % 4
            for i in range(10):
                t = math.sin(i*math.pi/20) if j % 2 else 1-math.cos(i*math.pi/20)
                pose = stroke(keys[j], keys[k], rigs[min(j,4-j)], rigs[min(k,4-k)], t, 78+3*row).copy()
                # Anchor the face between the two shoulders, including the charging eyes.
                pose[40:97, 65:94] = keys[1][40:97, 65:94]
                poses.append(pose)
        rows.append(poses)
    save("guardian", rows)


def flow(a, b):
    # Local patch tracking on the short, looping tentacles. Prefer small motions in flat areas.
    y, x = np.indices(a.shape[:2])
    cost = np.full(y.shape, np.inf)
    field = np.zeros((*y.shape, 2))
    def box(v):
        s = np.pad(v, ((4,3),(4,3))).cumsum(0).cumsum(1)
        return (s[7:,7:]+s[:-7,:-7]-s[7:,:-7]-s[:-7,7:])/49
    for dy in range(-5,6):
        for dx in range(-5,6):
            err = box(((a-np.roll(b, (-dy,-dx), (0,1)))**2).sum(2)) + 15*(dx*dx+dy*dy)
            field[err < cost] = dx, dy
            cost = np.minimum(cost,err)
    return [box(f) for f in field.transpose(2,0,1)]


def core():
    keys = [load(f"boss_core_{i:02d}") for i in range(4)]
    y, x = np.indices(keys[0].shape[:2])
    poses = []
    for a,b in zip(keys,keys[1:]+keys[:1]):
        u,v = flow(a,b)
        p,q = flow(b,a)
        for t in np.arange(8)/8:
            pose = mix(sample(a,x-u*t,y-v*t),sample(b,x-p*(1-t),y-q*(1-t)),t)
            if t:
                # Restore opacity inside the silhouette without hardening the tentacle edges.
                alpha = pose[:, :, 3]
                inside = np.lib.stride_tricks.sliding_window_view(alpha >= 127.5, (5, 5)).all(axis=(2, 3))
                body = pose[2:-2, 2:-2]
                body[inside] *= 255 / body[inside, 3:4]
                pose[(alpha >= 254.5) & (pose[:, :, :3].max(axis=2) <= 8), :3] = 0
            poses.append(pose)
    save("core", [poses])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    birds()
    gargoyles()
    guardian()
    core()
