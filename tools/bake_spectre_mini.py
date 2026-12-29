"""Bake the Asteroids Spectre hull, ventral cannon and breakup. Run from repo root."""
from pathlib import Path
import os
import random

import numpy as np
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
import pygame as pg
from math import sin,cos,pi,exp
from functools import lru_cache

S=5
W,H=132,68
ink=(4,9,22)
silver=(175,215,253)
ice=(43,214,255)
red=(255,33,49)

white=(253,251,235)
ROOT = Path(__file__).resolve().parents[1] / 'assets' / 'sprites'
OUT = ROOT / 'asteroids'

def mul(c,f):
    return tuple(min(255,max(0,int(u*f))) for u in c)
def mix(c,d,f):
    return tuple(round(x+(y-x)*max(0,min(1,f))) for x,y in zip(c,d))
def pt(x,y):
    return round((x+W/2)*S),round((y+H/2)*S)
def width(w):
    return max(1,round(w*S))
@lru_cache(140)
def glow(r,c):
    a=pg.Surface((2*r,2*r))
    for k in range(r,0,-1):
        pg.draw.circle(a,mul(c,(1-k/r)**2),(r,r),k)
    return a

@lru_cache(32)
def alien(i):
    img = pilot_strip.subsurface((72*i,0,72,72))
    return pg.transform.smoothscale(img,(S*17,S*17))


def render(t, gun=False, charge=0., recoil=0.):
    s=pg.Surface((W*S,H*S),pg.SRCALPHA)
    def line(c,points,w=.45):
        pg.draw.lines(s,c,False,[pt(*p) for p in points],width(w))
    def poly(c,points,edge=None,w=.42):
        pg.draw.polygon(s,c,[pt(*p) for p in points])
        if edge:line(edge,points+[points[0]],w)
    def oval(c,x,y,rx,ry,w=0):
        pg.draw.ellipse(s,c,(*pt(x-rx,y-ry),width(2*rx),width(2*ry)),width(w) if w else 0)
    def halo(x,y,r,c,a):
        r=width(r)
        stamp=glow(r,c)
        # alpha around the lights is retained when downsampling a sprite
        loc=stamp.get_rect(center=pt(x,y))
        if a>.01:
            dim=stamp.copy()
            dim.fill(mul((255,255,255),a),special_flags=pg.BLEND_RGB_MULT)
            s.blit(dim,loc,special_flags=pg.BLEND_RGB_ADD)
    def lamp(x,y,r,c,f=1):
        oval(ink,x,y,1.35*r,1.35*r)
        oval(mul(c,f),x,y,r,r)
        oval(mix(c,white,.85),x,y,r*.54,r*.54)
        halo(x,y,r*4,c,f*.67)

    hot=charge**1.7
    accent=mix(red,(255,42,38),hot)
    steel=(79,122,165)
    def shell(rings,segments,phase,paint):
        for j,((ra,ya,ca,_),(rb,yb,_,cb)) in enumerate(zip(rings,rings[1:])):
            def vertex(u,r,y):
                return sin(u)*r,y+cos(u)*r*.064
            for i in range(-segments-2,segments+2):
                a=max(-pi/2,(i+phase)*pi/segments)
                b=min(pi/2,(i+1+phase)*pi/segments)
                if a>=b:continue
                mid=(a+b)*.5
                illum=.45+.34*cos(mid+.48)+.17*sin(i*1.6)+.58*exp(-((mid+.64)/.16)**2)+.32*exp(-((mid-1.24)/.16)**2)
                p,q,v,w=vertex(a,ra,ya),vertex(b,ra,ya),vertex(b,rb,yb),vertex(a,rb,yb)
                poly(mul(paint,illum*ca),[p,q,v,w],ink,.37)
                line(mix(mul(paint,illum*ca),silver,.5*cb),[p,q],.36)
                if j==0 and i%2==0:line(mul(paint,1.25),[p,w],.32)

    if gun:
        # Ventral cannon opens and kicks back, aligned with the centre of the hull.
        y=14+charge*3-recoil*2
        poly((31,39,62),[(-12,10),(-5,y+2),(5,y+2),(12,10)],silver)
        for sign in (-1,1):
            line(steel,[(10*sign,10),(6*sign,y)],2)
            line(accent,[(9*sign,10),(6*sign,y)],.7)
        lamp(0,y,2.4+hot*1.6,accent)
        halo(0,y,round(10+12*hot),accent,.44+hot*.56)
        if charge>.04:
            radius=4+10*(1-charge)
            for i in range(3):
                start=i*2*pi/3+t*8
                line(mix(accent,white,charge*.52),[(radius*cos(start+k*.14),y+radius*sin(start+k*.14)) for k in range(9)],.35+.46*charge)
        if recoil:
            halo(0,y,19,(255,239,177),recoil)
            oval(white,0,y,2+recoil*4,2+recoil*4)

    else:
        for sign in (-1,1):
            x=sign*31
            line(ink,[(x,-5),(x,-12)],2.8)
            line(silver,[(x,-5),(x,-12)],1)
            a=sign*(.7+sin(t*4*pi/3.2+sign)*.43)
            def dish(u,v):
                return x+u*cos(a)+v*sin(a),-12+u*sin(a)-v*cos(a)
            poly((32,66,103),[dish(-5,1),dish(-3,-1.7),dish(0,-2.5),dish(3,-1.7),dish(5,1)],silver)
            line(ice,[dish(-5,1),dish(5,1)],.5)
            line(silver,[dish(0,-1),dish(0,4)],.6)
            lamp(*dish(0,4),.84,ice)

        poly((42,78,111),[(-26,-6),(-16,-17),(-10,-20),(10,-20),(16,-17),(26,-6)],silver,.6)
        for side in (-1,1):
            line(ink,[(19*side,-6),(13*side,-17),(10*side,-19)],2)
            line(ice,[(20*side,-6),(14*side,-16)],.6)
        glass=[(-13,-3),(-10,-17),(10,-17),(13,-3)]
        poly((1,21,35),glass,ink,2.4)
        line(ice,glass,.44)
        pilot=alien(int(t*40+.001)%32)
        s.blit(pilot,pilot.get_rect(center=pt(0,-10)))
        line((158,216,255),[(-9,-12),(-8,-16),(0,-16)],.45)

        shell([(22,-8,1.22,1),(37,-6,.87,.7),(46,-3,1.16,.65),(50,-.5,.51,1.2)],16,.5,steel)
        shell([(49,3,.68,.9),(42,6,.46,.67),(26,10,.39,.5),(13,12,.52,.56)],16,.5,steel)

        for i in range(-8,9):
            x=i*5.36
            y=3.1-.001*x*x
            poly(ink,[(x-2.6,y-2.5),(x+2.6,y-2.5),(x+2.6,y+2.6),(x-2.6,y+2.6)],(76,102,134))
            f=.41+.55*max(0,cos(i*.54-t*6*pi/3.2))**4+hot*.48
            line(mul(red,f),[(x-2.1,y),(x+2.1,y)],2.4)
            line(mix(red,white,f*.77),[(x-1.9,y-.36),(x+1.9,y-.36)],.52)
            halo(x,y,5,red,f*.63)

        for sign in (-1,1):
            x=sign*39
            lamp(x,-3.6,1.7,ice)
            line(ice,[(sign*17,10),(sign*31,7.2)],.9)
            for i in range(3):
                x=sign*(21+i*4)
                line(silver,[(x,5.8),(x+sign,7.5)],.5)

    # Preserve the light outside the hull during alpha compositing.

    rgb=pg.surfarray.pixels3d(s)
    alpha=pg.surfarray.pixels_alpha(s)
    for channel in range(3):
        np.maximum(alpha,rgb[:,:,channel],out=alpha)
    del rgb,alpha

    return pg.transform.smoothscale(s,(W,H))

def save(name, poses, cols):
    w,h = poses[0].get_size()
    sheet=pg.Surface((w*cols,h*((len(poses)+cols-1)//cols)),pg.SRCALPHA)
    for i,pose in enumerate(poses):
        sheet.blit(pose, (i%cols*w,i//cols*h))
    pg.image.save(sheet,str(OUT / ('spectre_'+name+'.png')))


def breakup(body):
    # Slice the real hull along plate seams. Rubis segments detach first.
    rng=random.Random(437)
    parts=[]
    def add(x,y,w,h,delay,vx,vy,spin,life):
        img=body.subsurface((W//2+x,H//2+y,w,h)).copy()
        parts.append((img,x+w/2,y+h/2,delay,vx,vy,spin,life))
    for j in range(-8,9):
        x=round(j*5.36-2.68)
        add(x,-1,round(j*5.36+2.68)-x,7,abs(j)*.009,j*9+rng.uniform(-22,22),
            rng.choice((-1,1))*rng.uniform(40,100),rng.uniform(-620,620),.67)
    for j in range(-4,4):
        for y,h,sign in [(-23,22,-1),(6,15,1)]:
            v=j+.5
            add(j*13,y,13,h,.15-.019*abs(v),v*36+rng.uniform(-13,13),
                sign*rng.uniform(46,125),rng.uniform(-490,490),rng.uniform(.68,1.04))
    smoke=pg.image.load(str(ROOT/'motion'/'braise_smoke.png')).convert_alpha()
    flames=pg.image.load(str(ROOT/'motion'/'braise_cannon.png')).convert()
    for i in range(72):
        t=i/60
        s=pg.Surface((272,208),pg.SRCALPHA)
        for img,x,y,delay,vx,vy,spin,life in parts:
            age=max(0,t-delay)
            if age>=life:continue
            travel=(1-exp(-1.65*age))/1.65
            piece=pg.transform.rotozoom(img,spin*travel,max(.13,1-(age/life)**3))
            piece.set_alpha(round(255*min(1,(life-age)*3.6)))
            center=(round(136+x+vx*travel),round(104+y+vy*travel+age*age*15))
            s.blit(piece,piece.get_rect(center=center))
        for x,y,delay,scale in [(108,109,4,.65),(165,107,6,.68),(136,120,8,.95)]:
            if i<delay:continue
            k=round((i-delay)*151/(71-delay))
            rect=(144*(k%16),160*(k//16),144,160)
            size=(round(144*scale),round(160*scale))
            pos=x-size[0]//2,y-round(124*scale)
            # Keep zero-alpha smoke texels black before recovering emissive alpha.
            vapor=pg.transform.smoothscale(smoke.subsurface(rect),size).premul_alpha()
            s.blit(vapor,pos,special_flags=pg.BLEND_PREMULTIPLIED)
            s.blit(pg.transform.smoothscale(flames.subsurface(rect),size),pos,special_flags=pg.BLEND_RGB_ADD)
        for j in range(-8,9):
            level=max(0,1-abs(i-abs(j)*.65-2)/4)
            if level:
                stamp=glow(14,mul(red,level))
                s.blit(stamp,(122+j*5,93),special_flags=pg.BLEND_RGB_ADD)
        power=max(0,1-abs(i-10)/8)
        if power:
            s.blit(glow(60,mul((255,193,111),power)),(76,44),special_flags=pg.BLEND_RGB_ADD)
        alpha=pg.surfarray.pixels_alpha(s)
        np.maximum(alpha,pg.surfarray.array3d(s).max(axis=2),out=alpha)
        del alpha
        yield s


if __name__ == '__main__':
    pg.display.set_mode((2,2))
    pilot_strip=pg.image.load(str(ROOT/'motion'/'core.png')).convert_alpha()
    hull=[render(i/60) for i in range(192)]
    gun=[render(i/60,True,i/32) for i in range(33)]
    gun.extend(render(0,True,0,(1-i/13)**2) for i in range(13))
    save('hull',hull,16)
    save('gun',gun,8)
    body=hull[0].copy()
    body.blit(gun[0],(0,0))
    save('break',list(breakup(body)),9)
