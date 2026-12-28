"""Shared sky lighting. Generate surfaces only at load/spawn time."""
from functools import lru_cache

import numpy as np
import pygame


@lru_cache(maxsize=2)
def dust(width, height):
    """Periodic turbulence along a diagonal galactic plane, in both scroll axes."""
    rng = np.random.default_rng(9217)
    w, h = width // 3, height // 3
    x, y = np.arange(w, dtype='f')[:, None] / w, np.arange(h, dtype='f')[None, :] / h
    noise = np.zeros((w, h), dtype='f')
    for k in (1, 2, 4, 8, 16, 32, 64):
        grid = rng.standard_normal((6*k, 4*k), dtype='f')
        u, v = x * (6*k), y * (4*k)
        i, j = u.astype(int), v.astype(int)
        a, b = u % 1, v % 1
        grid = np.pad(grid, ((0, 1), (0, 1)), mode='wrap')
        noise += ((1-a)*((1-b)*grid[i,j] + b*grid[i,j+1])
                  + a*((1-b)*grid[i+1,j] + b*grid[i+1,j+1])) / k**0.54
    lane = np.sin(np.pi * (x+y-0.18 + noise*0.058))
    veil = np.exp(-lane**2 * 6) * np.clip(0.52 + noise*0.29, 0, 1.65)
    veil *= 1 - 0.74*np.exp(-lane**2 * 180)
    violet = (0.5 + 0.5*np.cos(2*np.pi*x + noise*0.55))
    tile = pygame.Surface((w, h))
    rgb = np.stack((veil*(5+19*violet), veil*(13-7*violet), veil*35), axis=2)
    pygame.surfarray.blit_array(tile, rgb.astype('uint8'))
    tile = pygame.transform.smoothscale(tile, (width, height))
    for _ in range(width*height//420):
        px, py = int(rng.integers(width)), int(rng.integers(height))
        strength = veil[px*w//width, py*h//height]
        if rng.random() < 0.27 + strength:
            v = int(rng.uniform(14, 58) * (1 + strength))
            tile.set_at((px, py), (v*2//3, v*4//5, min(190, v*3//2)))
    return tile


@lru_cache(maxsize=2)
def opaque_dust(width, height, background):
    """Fold the constant sky clear colour into the scrolling light tile."""
    tile = dust(width, height).copy()
    tile.fill(background, special_flags=pygame.BLEND_RGB_ADD)
    return tile


@lru_cache(maxsize=96)
def flare(size, color, phase=1):
    """A pale core and a four-point diffraction pattern on the nearest lights."""
    r = 4 if size == 2 else 10
    x, y = np.mgrid[-r:r+1, -r:r+1].astype('f')
    d = np.hypot(x, y)
    light = .34*np.exp(-d*3.6/r) + .64*np.exp(-d*d*.98)
    if size >= 3:
        light += .38*((x == 0) | (y == 0))*np.maximum(0, 1-d/(5+phase))**2
    stamp = pygame.Surface((2*r+1, 2*r+1), pygame.SRCALPHA)
    stamp.fill(color)
    stamp.set_at((r, r), tuple(min(255, c+42) for c in color))
    pygame.surfarray.pixels_alpha(stamp)[:] = np.minimum(255, light*(180+phase*34)).astype('uint8')
    return stamp


RIMS = dict(earth=(60,191,255), neptune=(77,136,255), uranus=(88,245,248),
            mars=(255,119,63), venus=(255,188,93), mercury=(200,177,154),
            saturn=(255,207,129), jupiter=(255,177,107))


def sunlight(pic, name, rx, ry):
    """Grazing sunlight from the upper left. Keep rings and opacity intact."""
    w, h = pic.get_size()
    x = (np.arange(w, dtype='f')[:, None] - (w-1)/2) / rx
    y = (np.arange(h, dtype='f')[None, :] - (h-1)/2) / ry
    r = np.hypot(x, y)
    facing = -.78*x - .62*y
    sun = np.clip(.55 + facing*1.35 + .35*np.sqrt(np.maximum(0, 1-r*r)), 0, 1)
    strength = np.where(r < 1.015, .18 + .88*sun, .9)
    rim = np.exp(-((r-.966)/.044)**2) * (.13 + .75*sun)
    pixels = pygame.surfarray.pixels3d(pic)
    rgb = pixels.astype('f')
    grey = rgb.mean(axis=2, keepdims=True)
    shaded = (grey + (rgb-grey)*1.32)*strength[..., None]
    shaded += rim[..., None]*np.array(RIMS.get(name, (156,135,255)), dtype='f')
    pixels[:] = np.clip(shaded, 0, 255).astype('uint8')


@lru_cache(maxsize=1)
def _ring_texture(base):
    """Reject tiny highlights in the baked sky before they blend into the rings."""
    pic = base.copy()
    rgb = pygame.surfarray.pixels3d(pic)
    light = rgb.max(axis=2)
    # A 3x3 opening removes specks even where they touch an arc. Use it
    # only as a brightness ceiling so the ring stripes keep their detail.
    def neighbours(a):
        return [np.roll(a, (dx, dy), axis=(0,1))
                for dx in (-1,0,1) for dy in (-1,0,1)]
    floor = np.minimum.reduce(neighbours(light))
    opened = np.maximum.reduce(neighbours(floor))
    rgb[:] = np.minimum(rgb, (opened.astype('f')*1.6+3)[:,:,None])
    del rgb
    return pic


def double_rings(base, span):
    """The tilted rings extend far outside the globe, into the sprite's soft matte."""
    pad = span//4
    h = round(span*base.get_height()/base.get_width())
    pic = pygame.transform.smoothscale(_ring_texture(base), (span, h))
    x,y = np.ogrid[:span,:h]
    radius = np.hypot((x/span-.5)*3.52, (y/h-.5)*3.39)
    # The source contains a black slit across the right arc. Follow both
    # bands between the intact ends in the original 430 x 414 coordinates.
    u = (x+.5)*430/span
    v = (y+.5)*414/h
    t = np.clip((v-148)/36,0,1)
    offset = u - (368 - 30*t + 11*t*(1-t))
    bands = (np.exp(-(offset/7.6)**2) + .93*np.exp(-((offset-20)/8.5)**2)
             + .29*np.exp(-((offset-32)/7)**2))
    blend = np.clip(np.minimum((v-148)/9,(185-v)/9),0,1)*np.clip((offset+19)/8,0,1)
    pixels = pygame.surfarray.pixels3d(pic)
    for channel, peak in enumerate((139,160,187)):
        pixels[:,:,channel] = pixels[:,:,channel]*(1-blend) + peak*bands*blend
    del pixels
    # Keep the night side solid. Outside the globe discard the dark sky
    # baked into the matte, retaining even the faint ends of both rings.
    light = pygame.surfarray.array3d(pic).max(axis=2)
    globe = np.clip((1-radius)*span*.25+.5,0,1)
    rings = np.clip((light.astype('f')-32)/40,0,1)
    border = np.minimum(np.minimum(x,span-1-x),np.minimum(y,h-1-y))
    opacity = np.maximum(globe,rings*np.clip(border/3,0,1))
    pygame.surfarray.pixels_alpha(pic)[:] = (255*opacity).astype('uint8')
    # Only the globe and its two continuous rings belong to this layer.
    # Isolated stars in the source would otherwise travel with the planet.
    body = pygame.mask.from_surface(pic, 24).connected_component((span//2,h//2))
    body.to_surface(surface=pic, setcolor=None, unsetcolor=(0,0,0,0))
    out = pygame.Surface((span+2*pad,h+2*pad),pygame.SRCALPHA)
    out.blit(pic,(pad,pad))
    return out


def world(base, name, span):
    """Fit the visible silhouette, including rings, then add a fading atmosphere."""
    if name == 'fantasy_rings':
        return double_rings(base, span)
    box = base.get_bounding_rect(80)
    h = round(span*box.h/box.w)
    pic = pygame.transform.smoothscale(base.subsurface(box), (span, h))
    pad = span//4
    rx, ry = (h*.5, h*.49) if name == 'saturn' else (span*.5, h*.5)
    sunlight(pic, name, rx, ry)
    out = pygame.Surface((span+2*pad, h+2*pad), pygame.SRCALPHA)
    x, y = np.ogrid[:out.get_width(), :out.get_height()]
    x, y = (x-pad-(span-1)/2)/rx, (y-pad-(h-1)/2)/ry
    edge = np.maximum(0, np.hypot(x, y)-1)
    out.fill(RIMS.get(name, (156,135,255)))
    pygame.surfarray.pixels_alpha(out)[:] = (np.clip(72-30*x-24*y, 0, 125)
                                             * np.maximum(0, 1-edge*2.15)**4).astype('uint8')
    out.blit(pic, (pad, pad))
    return out


def cloud_light(pic):
    """Boost faint filaments, but compress bright cores behind the action."""
    pixels = pygame.surfarray.pixels3d(pic)
    rgb = pixels.astype('f') / 255
    grey = rgb.mean(axis=2, keepdims=True)
    light = (grey + (rgb-grey)*1.48) * (1.31-.46*grey)
    light += grey * np.array([.07, .015, .14], dtype='f')
    pixels[:] = np.clip(light*255, 0, 225).astype('uint8')

