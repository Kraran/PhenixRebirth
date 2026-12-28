"""Bake the articulated gun at 4x resolution. Run from the repository root."""
from math import cos, sin, radians, tau
from pathlib import Path
import pygame as pg

K = 4
ink = (5, 10, 26)
shadow = (18, 30, 55)
steel = (56, 83, 129)
edge = (139, 175, 216)
white = (223, 248, 255)
cyan = (22, 227, 255)
teal = (3, 104, 151)


def frame(step, kick):
    s = pg.Surface((96*K, 64*K), pg.SRCALPHA)
    a = radians(-5 + step * .5)
    c, h = cos(a), sin(a)

    def xy(x, y):
        return round((64+x)*K), round((24+y)*K)

    def gun(x, y):
        return xy(-c*x+h*y, h*x+c*y)

    def plate(col, pts, space=xy):
        pg.draw.polygon(s, col, [space(x,y) for x,y in pts])

    def line(col, pts, w=1, space=xy):
        pg.draw.lines(s, col, False, [space(x,y) for x,y in pts], round(w*K))

    def disc(col, x, y, r):
        pg.draw.circle(s, col, xy(x,y), round(r*K))

    # Fixed turntable and hydraulic support.
    for y, w, height, color in [(13,22,10,ink),(15,19,6,steel),(16,19,2,edge),
                                (9,15,7,ink),(10,13,4,steel),(12,12,2,teal)]:
        pg.draw.rect(s, color, (*xy(-w,y), 2*w*K, height*K), K)
    for x in range(-15,16,5):
        line(ink, [(x,16),(x-2,20)], 1.6)
    line(cyan, [(-6,18),(6,18)], .85)
    plate(ink, [(-17,-8),(-9,-15),(9,-15),(18,-8),(20,6),(12,14),(-12,14),(-18,6)])
    plate(steel, [(-15,-7),(-8,-13),(8,-13),(16,-7),(18,4),(12,11),(-11,11)])
    plate(edge, [(-15,-7),(-8,-13),(8,-13),(15,-7),(6,-9),(-8,-8)])
    line(white, [(-12,-10),(-8,-13),(5,-13)], .8)
    line(ink, [(9,-11),(13,-5),(14,7)], 2)
    for x in (11,14,17):
        line(shadow, [(x,-3),(x+1,4)], 1.5)

    # Stepped, foreshortened barrel. Each sleeve has curved highlights and
    # a visible elliptical front rim, and slides with the same piston.
    def sleeve(back, front, r, luminous=False):
        def rim(x, radius):
            return [(x+radius*.38*cos(i*tau/32), radius*sin(i*tau/32)) for i in range(32)]
        plate(ink, [(back,-r),(front,-r),(front,r),(back,r)], gun)
        colors = (teal,cyan,white,cyan,teal) if luminous else (steel,edge,white,steel,shadow)
        for t, b, color in zip((-.85,-.68,-.46,-.32,.08),(-.68,-.46,-.32,.08,.70),colors):
            plate(color, [(back,t*r),(front,t*r),(front,b*r),(back,b*r)], gun)
        plate(ink, rim(front,r), gun)
        plate(teal if luminous else steel, rim(front,r*.83), gun)
        plate(ink, rim(front,r*.62), gun)

    d = kick*.5
    sleeve(1,21,10)
    sleeve(16,19,10.4,True)
    sleeve(17,52-d,5)
    for x in (27,33,39):
        sleeve(x-d-3,x-d,6.6,True)
    sleeve(41-d,45-d,6.5)
    sleeve(45-d,48-d,7,True)
    sleeve(48-d,54-d,7.2)
    for radius, color in [(5.9,edge),(5.1,ink),(3.8,cyan),(2.3,teal)]:
        plate(color, [(54-d+radius*.38*cos(i*tau/32),radius*sin(i*tau/32))
                      for i in range(32)], gun)
    # Armoured cheek and concentric bearing cover the moving breech.
    plate(ink,[(-15,-7),(-7,-11),(6,-9),(13,-2),(10,9),(3,13),(-10,11),(-15,6)])
    plate(steel,[(-13,-6),(-6,-9),(5,-7),(11,-1),(8,8),(2,11),(-9,9),(-13,5)])
    plate(shadow,[(-13,1),(10,-1),(8,8),(2,11),(-9,9),(-13,5)])
    line(edge,[(-13,-6),(-6,-9),(5,-7),(10,-2)],1.2)
    for r,col in [(9,ink),(8,edge),(7,steel),(6,ink),(4.8,cyan),(3.6,teal),(2.5,ink),(1,white)]:
        disc(col,0,1,r)
    for i in range(6):
        t = a+i*tau/6
        disc(ink,7*cos(t),1+7*sin(t),.95)
    line(cyan,[(-11,1),(-10,6),(-7,8)],1)
    return pg.transform.smoothscale(s,(96,64))


if __name__ == '__main__':
    atlas = pg.Surface((48*96,16*64),pg.SRCALPHA)
    for row in range(16):
        for col in range(48):
            atlas.blit(frame(col,row),(96*col,64*row))
    pg.image.save(atlas,Path('assets/sprites/spectre_cannon.png'))
