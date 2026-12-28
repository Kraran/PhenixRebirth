"""Arcade cabinet sides. Compose in left-panel coordinates, facing the game."""
import math
import os
import random
import weakref
from functools import lru_cache

import numpy as np
import pygame

import launch_art
import videoclip
from settings import asset_path

# Accent, lamp core, usable width before the original cabinet edge, focal point.
THEMES = {
    "phoenix": ((255, 115, 32), (255, 223, 125), .731, .88),
    "tesla": ((119, 111, 255), (164, 225, 255), 1., .78),
    "blue": ((23, 153, 255), (131, 244, 255), .905, .8),
    "fire": ((255, 58, 24), (255, 187, 67), 1., .60),
}


def tint(color, factor):
    return tuple(round(v*factor) for v in color)


@lru_cache(maxsize=4)
def _limb(accent, light):
    """A backlit world, with the cloud cover compressed towards the horizon."""
    n = 720
    rng = np.random.default_rng(814)
    x, y = np.ogrid[0:n//2, -n//2:n//2]
    r = np.hypot(x, y)/263
    z = np.sqrt(np.clip(1-r*r, 0, 1))
    u = np.minimum(511, (x*(1+.4*z)).astype(int))
    v = np.clip((360+y*(.72+.28*z)).astype(int), 0, n-1)
    cloud = np.zeros_like(z)
    for cell in (72, 36, 18, 9, 4, 2):
        tile = rng.integers(0, 256, (512//cell, n//cell), dtype='uint8')
        pic = pygame.surfarray.make_surface(np.repeat(tile[...,None], 3, 2))
        pixels = pygame.surfarray.array3d(pygame.transform.smoothscale(pic,(512,n)))
        cloud += (pixels[u,v,0]/255-.48)*(cell/72)**.46
    day = np.clip(.55*x/263-.8*y/263-.85*z,0,1)
    land = np.clip(.28+cloud,0,1)*day
    air = np.exp(-abs(r-1)*15)*(.18+.82*day)
    rim = np.exp(-abs(r-1)*100)*(.26+.74*day)
    rgb = np.zeros((n//2,n,3))
    for i, (a, l) in enumerate(zip(accent,light)):
        rgb[:,:,i] = (5,10,24)[i]+a*(.36*land+.66*air)+l*(.125*day+.84*rim)
    out = pygame.Surface((n//2,n),pygame.SRCALPHA)
    pygame.surfarray.blit_array(out,np.clip(rgb,0,255).astype('uint8'))
    pygame.surfarray.pixels_alpha(out)[:] = np.where(r<=1,255,255*np.exp(-18*(r-1))).astype('uint8')
    return out


def _window(panel, art, theme, right):
    w, h = panel.get_size()
    accent, light, usable, focus = theme
    # Leave space for the whole bird on wider monitors. The original metal
    # upright is replaced by the inner rail shared by all four designs.
    panel.fill((4, 8, 19))
    mask = pygame.Surface((w,h), 0, 32)
    window = pic = None
    if art is not None and h >= 16:
        iw, ih = art.get_size()
        iw = round(iw*usable)
        src = art.subsurface((art.get_width()-iw if right else 0, 0, iw, ih))
        height = round(min(h*1.04, max(h*.56, w*ih/iw*1.09)))
        width = round(height*iw/ih)
        pic = pygame.transform.smoothscale(src, (width, height))
        edge = w - max(4, round(11*min(h/720,w/154)))
        start = max(edge-width, min(0, round(.70*edge-focus*width)))
        # Fade all exposed edges into the same star field, leaving the artwork opaque inside.
        x, y = np.ogrid[:width, :height]
        fade = np.clip(np.minimum(y, height-1-y)/(.17*height), 0, 1)
        if start > 0:
            fade = fade*np.clip(x/min(width*.36, start+width*.10), 0, 1)
        fade = fade*fade*(3-2*fade)
        window = pygame.Rect(start,(h-height)//2,width,height)
        alpha = pygame.Surface(pic.get_size(),pygame.SRCALPHA)
        pygame.surfarray.pixels_alpha(alpha)[:] = (fade*255).astype('uint8')
        panel.blit(alpha,window)
        alpha.fill((255,255,255),special_flags=pygame.BLEND_RGB_ADD)
        mask.blit(alpha,window)
    # Broad falloff across the glass. Compute the light at low resolution.
    x, y = np.ogrid[0:1:100j, 0:1:180j]
    v = np.clip((.97-.52*(2*y-1)**4) * (.99-.46*(2*x-1)**6), 0, 1)
    shade = pygame.surfarray.make_surface(np.repeat((v*255).astype('uint8')[:, :, None], 3, 2))
    shade = pygame.transform.smoothscale(shade,(w,h))
    for layer in (panel,mask):
        layer.blit(shade, (0,0), special_flags=pygame.BLEND_RGB_MULT)
    glow = np.exp(-((y-.51)/.48)**2 - ((x-.17)/.42)**2)
    haze = pygame.surfarray.make_surface((glow[:,:,None]*np.array(accent)*.105).astype('uint8'))
    panel.blit(pygame.transform.smoothscale(haze,(w,h)), (0,0), special_flags=pygame.BLEND_RGB_ADD)
    rng = random.Random(484 if right else 126)
    for _ in range(round(125*w/h+35)):
        px, py = rng.randrange(w), rng.randrange(h)
        if .24*h < py < .74*h and px > w-.52*h:
            continue
        col = tint(rng.choice((light, accent, (163,192,237))), rng.uniform(.22,.85))
        pygame.draw.circle(panel, col, (px,py), max(1, round(h/920)))
        pygame.draw.circle(mask, (0,0,0), (px,py), max(1, round(h/920)))
    # Panoramic cabinet: use the extra space for a planetary limb, not a magnified crop.
    if w/h > .62:
        span = int(min(.82*h,(w-.43*h)*1.52))
        center = (0, int(.69*h))
        for factor, angle in ((.42,-.8),(.46,-1.24),(.64,-1.13)):
            radius = round(span*factor)
            pygame.draw.circle(panel,tint(light,.25),center,radius,max(1,h//960))
            marker = (round(radius*math.cos(angle)),center[1]+round(radius*math.sin(angle)))
            pygame.draw.circle(panel,light,marker,max(1,round(h/360)))
        body = pygame.transform.smoothscale(_limb(accent,light),(span//2,span))
        panel.blit(body,(0,center[1]-span//2))
        pygame.draw.circle(mask, (0,0,0), center, round(span*.365))
    return pic, window, mask


def _metal(s, accent, core):
    w, h = s.get_size()
    scale = h / 720
    u = min(scale, w/154)
    mid = w//2
    unit = max(1, round(scale))
    rail = max(5, round(12*u))
    # Narrow strips of milled metal with a recessed luminous channel.
    for i, col in enumerate(((1,3,8),(32,46,66),(89,110,128),(34,46,62),(15,21,34),
                             (5,8,17),tint(accent,.48),core,accent,tint(accent,.36),(3,6,12),(37,46,58))):
        x0, x1 = round(rail*i/12), round(rail*(i+1)/12)
        if x1>x0:
            s.fill(col,(w-rail+x0,0,x1-x0,h))
    s.fill((11,16,28),(0,0,max(2,rail//3),h))
    for mirror in (False,True):
        def pt(x,y):
            return round(x), h-1-round(y*u) if mirror else round(y*u)
        def poly(color, points):
            pygame.draw.polygon(s,color,[pt(x,y) for x,y in points])
        def line(color, points, width=1):
            pygame.draw.lines(s,color,False,[pt(x,y) for x,y in points],max(1,round(width*u)))
        # Layered cap with bevels, locking tabs and short inset vents.
        span = min(w*.32,106*u)
        profile = [(0,44),(w*.12,44),(w*.12+14*u,30),(mid-span*.62,30),
                   (mid-span*.62+17*u,47),(mid+span*.62-17*u,47),(mid+span*.62,30),
                   (w*.88-14*u,30),(w*.88,44),(w-rail,44)]
        for dy, col in ((6,(2,4,10)),(4,tint(accent,.55)),(3,(46,60,78)),(1,(8,13,22)),(-2,(29,39,55)),(-5,(16,24,38))):
            poly(col,[(0,0)]+[(x,y+dy) for x,y in profile]+[(w-rail,0)])
        line((69,82,97),[(0,4),(w-rail,4)])
        for sign in (-1,1):
            def pos(dx):
                return mid+sign*dx*u
            for i in range(max(0,round((w*.35-span*.62)/u/9)-1)):
                x = span*.62/u + 2+i*9
                poly((4,7,13),[(pos(x),23),(pos(x+5),23),(pos(x+12),10),(pos(x+7),10)])
                line((60,74,87),[(pos(x+5),23),(pos(x+12),10)])
            line(accent,[(mid+sign*span*.54,39),(mid+sign*span*.70,28),(w*(.85 if sign>0 else .15),28)])
        if not mirror:
            launch_art.wings(s,mid,round(25*u),core,min(.78*u,w/200))
        else:
            for j in range(-2,3):
                x = mid+round(j*9*u)
                poly(tint(accent,1-.16*abs(j)),[(x-3*u,19),(x+3*u,19),(x+3*u,31),(x-3*u,31)])
                line(core,[(x-2*u,22),(x+2*u,22)])
        for ix in (int(10*u),w-rail-int(10*u)):
            for r,c in ((4,(58,74,92)),(3,(2,5,11)),(1,(104,125,133))):
                pygame.draw.circle(s,c,pt(ix,14),max(1,round(r*u)))
        # A tapered bracket protects the glass next to the playfield.
        for offset,col in ((3,(3,6,12)),(1,(80,94,110)),(0,(22,32,46)),(-4,(9,15,28))):
            def inner(d):
                return w-rail-(d+offset)*u
            poly(col,[(w-rail,29),(inner(16),29),(inner(16),91),(inner(7),104),(inner(7),175),(w-rail,190)])
        for j in range(4):
            line(tint(core,1-.18*j),[(w-rail-12*u,56+8*j),(w-rail-5*u,61+8*j)],3)
        line(accent,[(w-rail-3*u,108),(w-rail-3*u,164)],2)
        for j in range(3):
            line(tint(core,.76-.18*j),[(rail*.5,64+j*9),(rail*1.25,56+j*9)],2)
    if w > 90*scale:
        for i in range(-8,9):
            y=round(h*.5+i*8*scale)
            pygame.draw.line(s,tint(core,.75 if i%4==0 else .34),(rail//3,y),
                             (round(rail*(1.15 if i%4==0 else .69)),y),unit)


class Panel:
    """Keep the frame and panoramic scenery out of the moving glass."""

    def __init__(self, art, size, style, right, screen):
        theme = THEMES.get(style, THEMES["phoenix"])
        base = pygame.Surface(size, 0, 32)
        pic, self.window, mask = _window(base, art, theme, right)
        trim = pygame.Surface(size, pygame.SRCALPHA)
        _metal(trim, *theme[:2])
        base.blit(trim,(0,0))
        pygame.mask.from_surface(trim).to_surface(mask, setcolor=(0,0,0), unsetcolor=None)
        if right:
            base = pygame.transform.flip(base, True, False)
            mask = pygame.transform.flip(mask, True, False)
            if self.window:
                self.window.right = size[0] - self.window.left
        self.output = base.convert(screen)
        self.still = pic
        if self.window:
            self.area = self.window.clip(base.get_rect())
            self.floor = base.subsurface(self.area).copy()
            self.mask = mask.subsurface(self.area).copy()
            self.paint(pic)

    def paint(self, frame):
        # Replace just the visible crop. The multiply includes the vignette,
        # the fade into space and the silhouette of the cabinet hardware.
        self.output.blit(frame,self.window)
        self.output.blit(self.mask,self.area,special_flags=pygame.BLEND_RGB_MULT)
        self.output.blit(self.floor,self.area,special_flags=pygame.BLEND_RGB_ADD)


class Cabinet:
    """One clock and one decoder for both sides, started on first presentation."""

    def __init__(self, left, right, style, screen, rect):
        w,h = screen.get_size()
        self.left = Panel(left,(rect.left,h),style,False,screen)
        self.right = Panel(right,(w-rect.right,h),style,True,screen)
        self.clip = None
        self.path = asset_path("sprites", f"bezel_{style}.mp4")
        self.enabled = bool(self.left.window and self.right.window and os.path.isfile(self.path))

    def show_still(self):
        if self.clip is not None:
            self.close()
            for panel in (self.left, self.right):
                panel.paint(panel.still)

    def update(self, seconds):
        if not self.enabled:
            return
        if self.clip is None:
            a,b = self.left.window, self.right.window
            width,height = max(a.w,b.w),max(a.h,b.h)
            self.clip = videoclip.ClipPlayer(self.path,(2*width,height))
            self._cleanup = weakref.finalize(self, self.clip.close)
        if self.clip.failed:
            self.show_still()
            self.enabled = False
            return
        if self.clip.pump(seconds):
            image = self.clip.surface
            for side,panel in enumerate((self.left,self.right)):
                # The two margins can differ by one pixel on SDL's logical screen.
                w,h = panel.window.size
                x = image.get_width()-w if side else 0
                panel.paint(image.subsurface((x,0,w,h)))

    def close(self):
        if self.clip is not None:
            self._cleanup()
            self.clip = None


@lru_cache(maxsize=12)
def _reflection(rail, accent, core):
    x, y = np.ogrid[-2*rail:2*rail+1,-4*rail:4*rail+1]
    d = (x/rail)**2 + (y/rail)**2
    halo = np.exp(-1.6*d)*.52
    line = np.exp(-((x/rail)**2*55 + (y/rail)**2*.36))
    rgb = halo[:,:,None]*np.array(accent) + line[:,:,None]*np.array(core)
    return pygame.surfarray.make_surface(rgb.clip(0,255).astype('uint8'))


def lamps(screen, rect, style, seconds):
    """Slow reflections travel inside the two rails, always outside the play area."""
    accent, core = THEMES.get(style, THEMES["phoenix"])[:2]
    h = screen.get_height()
    for edge, sign, width in ((rect.x,-1,rect.x),(rect.right,1,screen.get_width()-rect.right)):
        rail = max(5,round(12*min(h/720,width/154)))
        x = edge+sign*(rail-round(rail*7/12))-(sign<0)
        y = round(h*(.5+.328*math.sin(seconds*.79)))
        glow = _reflection(rail, accent, core)
        dest = glow.get_rect(center=(x,y))
        visible = dest.clip((0 if sign<0 else edge,0,width,h))
        area = visible.move(-dest.x,-dest.y)
        screen.blit(glow,visible,area,special_flags=pygame.BLEND_RGB_ADD)

