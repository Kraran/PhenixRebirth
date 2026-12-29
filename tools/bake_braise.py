"""Bake Braise at 60 Hz. Only the sprite sheets are needed at run time."""
from pathlib import Path
import math
import random

import numpy as np
import pygame as pg

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'sprites' / 'motion'
W, H = 144, 160
X, Y = np.mgrid[-72:72, -124:36].astype('f')
noise = np.random.default_rng(42).integers(0, 256, (256, 256), dtype='uint8')
WARM = [(0,0,0),(94,12,16),(205,32,9),(255,83,10),(255,164,29),(255,221,92),(255,251,181),(240,254,255)]
COLD = [(0,0,0),(17,12,88),(42,39,201),(13,107,255),(11,196,255),(85,236,255),(185,249,255),(255,255,255)]
# jet position, width, relative height
JETS = {
    'cannon': [(-16,10,.64),(13,13,.83),(-2,14,1.12)],
    'port': [(-18,13,.9),(16,14,.82),(1,8,.35)],
    'dish': [(-10,8,.57),(9,9,.5),(-1,10,.79)],
    'gen': [(-14,9,.66),(12,10,.74),(0,11,1)],
}


def field(x, y):
    i, j = np.floor(x).astype('i'), np.floor(y).astype('i')
    a, b = x-i, y-j
    a *= a*(3-2*a)
    b *= b*(3-2*b)
    def row(k):
        return noise[i%256,k%256]*(1-a) + noise[(i+1)%256,k%256]*a
    return (row(j)*(1-b)+row(j+1)*b)/255-.5


def arc(surface, x, y, t, j, strength):
    r = random.Random(int(t*26)*31+j)
    points = [(x+6*k, y+round(4*math.sin(1.7*k+j+t*12))+r.randrange(-4,5)) for k in range(7)]
    pg.draw.lines(surface, (13, int(95*strength), int(210*strength)), False, points, 3)
    pg.draw.aalines(surface, tuple(int(v*strength) for v in (179,248,255)), False, points)


def bake(kind, seed):
    smoke = kind == 'smoke'
    sheet = pg.Surface((W*16, H*10), pg.SRCALPHA if smoke else 0)
    palette = COLD if kind == 'gen' else WARM
    lut = np.array([np.interp(np.arange(256), np.linspace(0,255,8), c)
                    for c in np.array(palette).T]).T.astype('uint8')
    sparks = []
    r = random.Random(seed)
    for j in range({'cannon': 84, 'dish': 72, 'port': 60, 'gen': 48}.get(kind, 0)):
        first = j < 26
        speed = 103 if first else 34
        sparks.append((0 if first else r.random()**2*1.52, r.uniform(-speed,speed),
                       r.uniform(-207,-43), r.uniform(.28,.92), r.uniform(-16,16), 105 if first else 24))
    for frame in range(152):
        t = frame/60
        tile = sheet.subsurface((frame%16*W, frame//16*H, W, H))
        burst = math.exp(-t*6)
        power = min(1,max(0,(2.25-t)/1.2))**.75
        u = Y+92*t
        n = field(X/13+seed,u/17)
        m = field((X+9*n)/5,u/7+3*t)
        if smoke:
            swirl = field((X+12*n)/24,u/27+seed)
            density = np.clip(.76-((X-Y*.19+19*n)/29)**2-((Y+42)/59)**2+swirl*.91+m*.27,0,1)
            tile.fill((60,65,84,255))
            pg.surfarray.pixels_alpha(tile)[:] = (density*min(1,t*3,(2.52-t)*1.6)*178).astype('uint8')
            continue
        height = 43+(56 if kind == 'cannon' else 31)*burst+4*math.sin(14*t)
        z = -Y/(height*power+1)
        heat = 0
        for k,w,off in JETS[kind]:
            v = z/(off+.13*math.sin(t*12+k))
            q = (X-k*(1-.18*z)+7*z+5*np.sin(z*6-t*9+k)*z+16*n+4*m)/w
            hot = 1.05-np.abs(q)*.66-np.maximum(v,0)*.91+(.18*n+.2*m)*(1+z)-np.maximum(Y+6*n+3*m+.019*X*X,0)/12
            heat = np.maximum(heat, hot)
        heat = np.clip(heat*min(1,2.5*power),0,1)
        halo = np.maximum(0,1-np.hypot(X/64,(Y+6)/42))**2*.52*power
        color = (25,149,255) if kind == 'gen' else (255,79,16)
        pixels = lut[(heat*255).astype('i')]+halo[:,:,None]*color
        pg.surfarray.blit_array(tile, pixels.clip(0,255).astype('uint8'))
        for start,vx,vy,life,dx,gravity in sparks:
            age = t-start
            if not 0 <= age < life:
                continue
            x = 72+dx+vx*age+2*math.sin(age*10+dx)
            y = 124+vy*age+gravity*age**2
            a = (1-age/life)*min(1,(72-abs(x-72))/8,y/10)
            if a <= 0:
                continue
            rgb = (90,218,255) if kind == 'gen' or (kind=='dish' and dx>0) else (255,201,97)
            pg.draw.aaline(tile, tuple(int(c*a**.6) for c in rgb), (x,y), (x-vx*.024,y-(vy+2*gravity*age)*.024))
        duration = {'gen':1.32,'dish':.94,'port':.29,'cannon':.21}[kind]
        if t < duration:
            for j in range(3):
                arc(tile, 35+j*18, 123-j*7+round(8*math.sin(j+t*16)), t, j, (1-t/duration)**.6)
    pg.image.save(sheet, str(OUT / ('braise_'+kind+'.png')))


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True, parents=True)
    for index, name in enumerate(['smoke', *JETS]):
        bake(name, 48+index*17)
