"""Bake the eight-leaf launch iris. Run from the repository root."""
from math import cos, sin, tau
from pathlib import Path
import pygame as pg
from make_spectre_cannon import ink, shadow, steel, edge, white, cyan, teal

K = 4
W, H = 96, 64


def frame(opening):
    s = pg.Surface((W*K,H*K), pg.SRCALPHA)

    def xy(x,y):
        return round((51+x)*K), round((36+y)*K)

    def polar(a,r):
        return .90*r*cos(a), r*sin(a)

    def poly(col, pts):
        pg.draw.polygon(s,col,[xy(*p) for p in pts])

    def line(col, pts, w=1):
        pg.draw.lines(s,col,False,[xy(*p) for p in pts],round(w*K))

    def arc(col, r, a, length, w):
        line(col,[polar(a+length*i/30,r) for i in range(31)], w)

    def disk(col,r,x=0,y=0):
        pg.draw.ellipse(s,col,(*xy(x-.9*r,y-r),round(1.8*r*K),round(2*r*K)))

    # Receding barrel follows the angle of the roof panels.
    poly(ink,[(-15,-18),(9,-31),(26,-31),(40,-24),(44,-10),
              (40,5),(21,19),(5,24)])
    for x,y,r in [(21,-9,21),(15,-7,22),(8,-4,23)]:
        disk(ink,r,x,y)
        disk(steel,r-1.6,x,y)
        disk(shadow,r-3,x+1,y+2)
    poly(steel,[(-13,-19),(8,-30),(24,-30),(37,-23),(17,-13)])
    poly(edge,[(-10,-20),(8,-29),(22,-29),(1,-19)])
    line(white,[(-8,-20),(9,-29),(19,-29)],.85)
    poly(steel,[(19,-12),(38,-21),(42,-10),(21,1)])
    line(edge,[(19,-12),(38,-21),(41,-16)],1.2)
    line(ink,[(19,-7),(41,-17)],2.8)
    line(cyan,[(20,-7),(40,-16)],1.1)
    for x in (24,28,32,36):
        y = 12-.51*x
        line(steel,[(x,y),(x-1,y+6)],1.9)
        line(edge,[(x,y),(x,y+3)],.55)
    for col,r in [(ink,25),(steel,23.5),(edge,22.4),(shadow,21.5),
                  (ink,19),(teal,17.7),(ink,16.5)]:
        disk(col,r)
    arc(white,22.5,3.55,1.9,1)
    arc(steel,22.6,.38,1.9,1.4)
    for i in range(8):
        a = tau*i/8
        arc(steel,20.5,a+.095,.59,1.8)
        arc(cyan,20.5,a+.11,.18+opening*.37,1.2)
        x,y = polar(a,21.7)
        disk(ink,1.55,x,y)
        disk(edge,.8,x,y-.3)
    # Interior rings and runway lights are uncovered by the leaves.
    for r in (6,10,14):
        arc(shadow,r,0,tau,1)
        for i in range(4):
            arc(teal if r<14 else cyan,r,i*tau/4+.48,.53,1.15)
    for i in range(8):
        a = i*tau/8 + opening*.63
        r = 2.5+13.9*opening
        skew = .87*(1-opening)
        p0,p1 = polar(a+skew,r),polar(a+skew+tau/8,r)
        rim = [polar(a+tau*j/64,16.8) for j in range(9)]
        poly(steel if i%2 else (44,63,97), [p0,*rim,p1])
        poly(shadow,[p0,rim[0],rim[2]])
        line(ink,[p0,rim[0]],1.15)
        line(edge,[p0,rim[1]],.55)
        line(cyan if opening>.05 else edge,[p0,p1],1)
    arc(cyan,17.4,0,tau,.75)
    if opening < .08:
        disk(cyan,2.1)
        disk(white,1.15)
    return pg.transform.smoothscale(s,(W,H))


if __name__ == '__main__':
    atlas = pg.Surface((W*7,H*7),pg.SRCALPHA)
    for i in range(49):
        atlas.blit(frame(i/48),(W*(i%7),H*(i//7)))
    pg.image.save(atlas,Path('assets/sprites/spectre_port.png'))
