"""Bake the shield generator and its unpowered pose at 4x resolution."""
from math import cos, sin, tau
from pathlib import Path
import pygame as pg
from make_spectre_cannon import ink, shadow, steel, edge, white, cyan, teal

K = 4
W, H = 84, 40
FRAMES = 120


def frame(index):
    s = pg.Surface((W*K, H*K), pg.SRCALPHA)
    active = index < FRAMES
    phase = tau * index / FRAMES
    pulse = .5 + .5 * cos(phase * 2)
    light = cyan if active else steel

    def pt(x, y):
        return round(x*K), round((20+y)*K)

    def plate(color, pts):
        pg.draw.polygon(s, color, [pt(*q) for q in pts])

    def line(color, pts, width=1):
        pg.draw.lines(s, color, False, [pt(*q) for q in pts], round(width*K))

    def disc(x, y, radius, color):
        pg.draw.circle(s, color, pt(x,y), round(radius*K))

    def polar(r, a):
        return 21 + r*cos(a), r*sin(a)

    def arc(r, a, length, color, width):
        line(color, [polar(r,a + length*i/28) for i in range(29)], width)

    # Mounting flanges bridge the recess between the two hull plates.
    for sign in (-1, 1):
        plate(shadow, [(x,sign*y) for x,y in
                       [(19,10),(25,20),(68,20),(76,15),(76,10)]])
        line(steel, [(29,sign*19),(66,sign*19),(72,sign*15)],1.5)
        for x in range(43,66,5):
            line(ink, [(x,sign*14),(x-3,sign*18)],2.3)
            line(edge, [(x+1,sign*14),(x-2,sign*18)],.65)
    # Stepped shell, upper bevels and recessed twin power rails.
    plate(ink, [(2,-6),(12,-18),(33,-18),(43,-14),(81,-14),(84,-11),
                (84,11),(81,14),(43,14),(33,18),(12,18),(2,6)])
    for side in (-1,1):
        def rail(col, pts, width=1):
            line(col, [(x, side*y) for x,y in pts], width)
        plate(steel if side < 0 else shadow,
              [(x,side*y) for x,y in [(23,16),(40,16),(46,12),(79,12),(79,6),(26,6)]])
        rail(edge if side < 0 else steel, [(24,17),(39,17),(46,13),(79,13)], 1.5)
        rail(ink, [(37,10),(74,10)], 4)
        rail(edge if side < 0 else steel, [(37,9),(72,9)], 1)
        rail(light, [(36,12),(40,12),(45,8),(68,8)], .85)
        for x in (45,53,61,69):
            rail(shadow, [(x,12),(x+2,9)], 2)
            rail(edge, [(x+1,12),(x+3,9)], .6)
    for x,w in [(72,5),(79,4)]:
        for lo,hi,col in [(-14,14,ink),(-12,11,steel),(-10,-8,edge),(-6,8,shadow)]:
            pg.draw.rect(s,col,(*pt(x,lo),w*K,(hi-lo)*K))
        line(light, [(x+2,-6),(x+2,6)], 1.25)
    for side in (-1,1):
        line(white if active else steel, [(76,side*5),(79,side*5)], 1)
        line((255,118,92) if active else shadow, [(80,side*5),(84,side*5)], 1.5)
    # Alternating chevrons move inward towards the red shield band.
    for i in range(6):
        x = 36 + i*6
        power = (.5+.5*cos(phase*3-i*1.04))**3 if active else 0
        line(steel, [(x,-5),(x+4,0),(x,5)], 2.7)
        line((int(145*power),int(62+193*power),int(98+157*power)),
             [(x,-5),(x+4,0),(x,5)], 1.8)
    # The outer casing stays fixed. Two concentric tracks counter-rotate.
    for r,col in [(20,ink),(18.6,steel),(17.4,edge),(16.4,shadow),
                  (14.2,ink),(10.7,steel),(9.7,ink),(7.2,teal if active else steel),(6,ink)]:
        disc(21,0,r,col)
    arc(18,-2.8,2.4,white,1)
    arc(17.5,.4,2.2,steel,1.4)
    for i in range(8):
        a = i*tau/8
        arc(15.7,a+.12,.54,steel,1.5)
        x,y = polar(17,a)
        disc(x,y,1.25,ink)
        disc(x,y-.27,.59,edge)
    for i in range(3):
        a = phase + i*tau/3
        arc(12.4,a,1.62,teal if active else shadow,2.6)
        arc(12.4,a+.32,1.26,light,1.5)
        arc(12.4,a+1.23,.35,white if active else steel,1.5)
        arc(8.7,-phase+i*tau/3,1.2,light,1.25)
    if active:
        disc(21,0,5.5,teal)
        disc(21,0,4.2 + .75*pulse,cyan)
        disc(21,0,2 + 1.7*pulse,white)
        for a in (phase,-phase+3.14):
            line(white,[polar(3,a),polar(5,a+.33),polar(6.6,a)],.6)
    return pg.transform.smoothscale(s,(W,H))


if __name__ == '__main__':
    atlas = pg.Surface((11*W,11*H),pg.SRCALPHA)
    for index in range(FRAMES+1):
        atlas.blit(frame(index),(W*(index%11),H*(index//11)))
    pg.image.save(atlas,Path('assets/sprites/spectre_generator.png'))
