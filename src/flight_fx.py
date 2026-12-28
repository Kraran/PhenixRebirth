"""Light passes for the moving hull, in local ship coordinates."""
from functools import lru_cache
import math

import numpy as np
import pygame


# Longitudinal ribs (distance from the keel, depth below the cockpit).
# A positive roll lowers the right wing. The centreline is invariant.
_RIBS = {
    "phoenix": ((0, 3, 10, 17, 30, 65), (0, 0, 3, 6, 8, 10)),
    "shield":  ((0, 3, 10, 16, 30, 65), (0, 0, 2, 4, 8, 10)),
    "edf17":   ((0, 2,  6, 10, 30, 65), (0, 0, 2, 5, 6,  7)),
}


@lru_cache(maxsize=256)
def _roll_profile(model, degrees):
    """Rotate a hull section about Y, then project its ribs into camera space."""
    distances, depths = _RIBS[model]
    x = np.arange(-80, 81, dtype='f')
    z = -np.interp(abs(x), distances, depths)
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    # Undo the projection of the level pose before applying the roll.
    focal = 132.
    world_x = x*(1-z/focal)
    depth = z*c - world_x*s
    scale = (focal-z)/(focal-depth)
    projected = (world_x*c + z*s)*focal/(focal-depth)
    shade = np.clip(1 + .55*s*np.gradient(z) + (depth-z)*.011, .68, 1.28)
    return x, projected, scale, shade


def nozzle(model, degrees, x, y):
    """Project a jet socket with the same ribs as the hull texture."""
    if not degrees:
        return x, y, 1.
    ribs, projected, scale, _ = _roll_profile(model, degrees)
    k = float(np.interp(x, ribs, scale))
    return float(np.interp(x, ribs, projected)), y*k, k


@lru_cache(maxsize=192)
def rolled(frame, model, degrees):
    """Texture the projected strips with bilinear sampling in premultiplied alpha."""
    if not degrees:
        return frame
    ribs, projected, scale, shade = _roll_profile(model, degrees)
    w, h = frame.get_size()
    # Overscan for the nearer wing. Preserve the integer origin of odd frames.
    width, height = w+24, h+32
    x = np.arange(width)-width//2
    y = np.arange(height)-height//2
    u = np.interp(x, projected, ribs) + w//2
    v = y[None,:]/np.interp(x, projected, scale)[:,None] + h//2
    src = np.zeros((w+2,h+2,4), dtype='f')
    src[1:-1,1:-1,:3] = pygame.surfarray.array3d(frame)
    src[1:-1,1:-1,3] = pygame.surfarray.array_alpha(frame)
    src[:,:,:3] *= src[:,:,3:]
    u = np.clip(u+1, 0, w+1)[:,None]
    v = np.clip(v+1, 0, h+1)
    i,j = u.astype(int),v.astype(int)
    du,dv = (u-i).astype('f')[:,:,None],(v-j).astype('f')[:,:,None]
    right, below = np.minimum(i+1,w+1),np.minimum(j+1,h+1)
    rgba = ((src[i,j]*(1-du)+src[right,j]*du)*(1-dv)
            + (src[i,below]*(1-du)+src[right,below]*du)*dv)
    rgba[:,:,:3] *= np.interp(x, projected, shade)[:,None,None]/np.maximum(1,rgba[:,:,3:])
    out = pygame.Surface((width,height),pygame.SRCALPHA)
    pygame.surfarray.blit_array(out, np.minimum(rgba[:,:,:3],255).astype('uint8'))
    pygame.surfarray.pixels_alpha(out)[:] = rgba[:,:,3].astype('uint8')
    return out


def _light(rgb):
    """Premultiplied light for both the screen and the rotating RGBA ship canvas."""
    data = np.clip(rgb, 0, 255).astype('uint8')
    stamp = pygame.Surface(data.shape[:2], pygame.SRCALPHA)
    pygame.surfarray.blit_array(stamp, data)
    pygame.surfarray.pixels_alpha(stamp)[:] = data.max(axis=2)
    return stamp


def _add(surface, stamp, center):
    surface.blit(stamp, stamp.get_rect(center=center), special_flags=pygame.BLEND_RGBA_ADD)


@lru_cache(maxsize=288)
def jet(pic, half, colour, phase):
    """A chain of shock diamonds and shedding plasma, in the jet's native resolution."""
    w, h = pic.get_size()
    x = (np.arange(w, dtype='f')[:, None] - w//2) / half
    y = np.arange(h, dtype='f')[None, :] / h
    t = math.tau * phase
    width = .73 - .5*y + .05*np.sin(23*y + t*3)
    ridge = np.exp(-((abs(x)-width)/.18)**2)
    diamond = np.maximum(0, 1-abs(x)*1.8-abs(((y*4.3-.17+.06*math.sin(t*2)) % 1)-.5)*2.6)
    heat = np.maximum(0, 1-y)**.8
    glow = (ridge*.83 + .28*np.exp(-x*x*1.35) + .36*np.exp(-((y-.08)/.055)**2-x*x*.48))*heat
    rgb = glow[..., None]*np.array(colour, dtype='f')
    rgb += (diamond*heat)[..., None]*190
    layer = _light(rgb)
    for i in range(6):
        f = (phase*3 + i*.381) % 1
        dx = (1 if i%2 else -1)*half*(.72 + .62*f + .14*math.sin(t+i))
        px, py = round(w//2+dx), round(h*(.16+.77*f))
        power = math.sin(math.pi*f)**2
        tint = tuple(int(c*power) for c in colour)
        pygame.draw.line(layer, (*tint, max(tint)), (px,py), (px,py+max(1,h//22)))
    out = pic.copy()
    out.blit(layer, (0,0), special_flags=pygame.BLEND_RGBA_ADD)
    # Let the wake dissolve into individual filaments towards the end.
    fade = np.clip((1-y)*4.3-.42*np.sin(7*x+t*2+9*y), 0, 1)
    alpha = pygame.surfarray.pixels_alpha(out)
    alpha[:] = (alpha*fade).astype('uint8')
    del alpha
    return out


@lru_cache(maxsize=96)
def _charge(frame):
    # The original dome already animates its shape, including interrupted deploys.
    return min(1., pygame.surfarray.array_alpha(frame).mean()/72.)


@lru_cache(maxsize=64)
def _field(phase):
    x, y = np.mgrid[-58:59, -69:70].astype('f')
    u, v = x/43, y/54
    r = np.hypot(u, v)
    theta = np.arctan2(v, u)
    # Compress the cells towards the curved rim.
    a = abs(x)*(1+.23*r*r)
    b = abs(y)*(1+.23*r*r)
    def hex_distance(px, py):
        return np.maximum(px, .5*px+.8660254*py)
    dx, dy = abs(a%12-6), abs(b%20.785-10.3925)
    d = np.minimum(hex_distance(dx, dy), hex_distance(6-dx, 10.3925-dy))
    mesh = np.maximum(0, 1-abs(d-6)*1.45)*(r < .995)
    scan = np.maximum(0, 1-abs(v-.82*math.sin(phase))/.24)
    glint = np.maximum(0, np.cos(3*theta-phase*2))**12
    rim = np.exp(-((r-1)/.022)**2)
    halo = np.exp(-((r-1)/.14)**2)
    k = (mesh*(.24+.52*scan)*np.minimum(1, r**2*1.55)
         + rim*(.64+.65*glint) + halo*(.22+.27*glint))
    rgb = k[..., None]*np.array([18, 186, 255], dtype='f')
    rgb += (glint*rim)[..., None]*205
    return _light(rgb)


def dome(surface, center, frame, clock, hit, bearing):
    level = _charge(frame)
    if level < .012:
        return
    field = _field(math.tau*(int(clock*24)%48)/48)
    if level < 1:
        field = field.copy()
        k = round(255*level)
        field.fill((k,k,k,k), special_flags=pygame.BLEND_RGBA_MULT)
    _add(surface, field, center)
    if hit > 0:
        # The wave spreads both ways from the actual point of contact.
        fade = min(1., hit/.1)
        for side in (-1, 1):
            for i in range(12):
                a = bearing + side*((1-fade)*1.75 + i*.028)
                x = round(center[0] + 45*math.cos(a))
                y = round(center[1] + 56*math.sin(a))
                c = int(240*fade*(i+1)/12)
                surface.fill((c//2,c,c,c), (x-1,y-1,3,3), pygame.BLEND_RGBA_ADD)


@lru_cache(maxsize=96)
def _plumage(frame, blue, step):
    """Trace the actual moving feathers. A faint flash in a morph frame is not a feather."""
    alpha = pygame.surfarray.array_alpha(frame).astype('f')/255
    w, h = frame.get_size()
    x = abs(np.arange(w, dtype='f')[:,None]-w//2)
    y = np.arange(h, dtype='f')[None,:]-h//2
    mask = np.clip((alpha-.40)*1.75, 0, 1)
    # Use local coordinates and per-pixel colour, independent of transparent
    # margins. The last morph frame and first flight frame use different canvases.
    value = pygame.surfarray.array3d(frame).max(axis=2).astype('f') / 255
    light = np.clip(.32 + x/55 - y/180, .22, 1.1)
    body = mask*(.32+.46*value)*light
    glow = np.maximum(0, 1-(x/34)**2-((y+8)/44)**2)**2
    colour = np.array((25,145,255) if blue else (255,111,12), dtype='f')
    rgb = (body+.24*glow)[...,None]*colour + (mask*value**3*light)[...,None]*70
    return _light(rgb*step)


@lru_cache(maxsize=64)
def _unfold(step, blue):
    """Pairs of curved sparks fan out with the wings and fold back on release."""
    stamp = pygame.Surface((220,220), pygame.SRCALPHA)
    power = math.sin(math.pi*step)**2
    tint = (50,174,255) if blue else (255,120,21)
    for side in (-1, 1):
        for i in range(12):
            f = (i*.618 + step*.84) % 1
            r = 24 + 70*f
            angle = -.8 + i*.158 + .58*step
            for j in range(8):
                a = angle-.016*j
                d = r - j*(.6+f)
                x = round(110 + side*d*math.cos(a))
                y = round(110 - d*math.sin(a))
                v = power*math.sin(math.pi*f)*(1-j/8)
                c = tuple(min(255, round(v*(k+(96 if j == 0 else 0)))) for k in tint)
                pygame.draw.circle(stamp, (*c,max(c)), (x,y), 1)
    return stamp


def phoenix(surface, center, frame, blue, step=1.):
    if step <= 0:
        return
    if step < 1:
        _add(surface, _unfold(step, blue), center)
    _add(surface, _plumage(frame, blue, step), center)

