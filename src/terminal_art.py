"""Instrumentation for the pilot guide, input panels and arcade cabinet."""
import math

import pygame

import fonts
import menu_art
import menu_ui

ICE = menu_art.ICE
GOLD = menu_ui.SEL_EDGE
STEEL = (48, 96, 130)
DARK = (5, 15, 30)
SHIP_OFFSET = 115


def fit(img, width):
    if img.get_width() <= width:
        return img
    return pygame.transform.smoothscale_by(img, width / img.get_width())


def rail(s, x, y, width, ink=ICE):
    pygame.draw.line(s, STEEL, (x, y), (x+width, y))
    pygame.draw.line(s, ink, (x, y), (x+min(52, width), y), 2)
    for i in range(3):
        dx = x+width-i*7
        pygame.draw.line(s, ink, (dx-3, y+3), (dx, y-3), 2)


def timer(s, rect, value):
    for i in range(32):
        x = rect.x + i*rect.w//32
        w = (i+1)*rect.w//32 - (x-rect.x)-2
        pygame.draw.rect(s, STEEL, (x,rect.y,w,rect.h))
        fill = round(w*min(1, max(0, 32*value-i)))
        if fill:
            pygame.draw.rect(s, GOLD if value > .25 else (255,111,83), (x,rect.y,fill,rect.h))


def action(s, name, x, y, ink):
    def path(points, closed=False):
        pygame.draw.lines(s, ink, closed, [(x+dx,y+dy) for dx,dy in points], 2)
    if name in ("left","right","up","down"):
        dx,dy = {"left":(-1,0),"right":(1,0),"up":(0,-1),"down":(0,1)}[name]
        for offset in (-4,3):
            path([(u*dx-v*dy, u*dy+v*dx) for u,v in ((offset-3,-7),(offset+3,0),(offset-3,7))])
    elif name == "fire":
        pygame.draw.circle(s, ink, (x,y), 7, 2)
        for dx,dy in ((0,1),(1,0)):
            path([(-11*dx,-11*dy),(11*dx,11*dy)])
    elif name == "missile":
        path([(0,-11),(5,-4),(5,5),(0,2),(-5,5),(-5,-4)], True)
        path([(0,5),(0,10)])
    else:
        path([(-12,-8),(-4,-4),(0,0),(4,-4),(12,-8),(7,2),(0,9),(-7,2)], True)


def ship_grid(s, x, y, width, ink, seconds):
    r = pygame.Rect(x+10, y-94, width-20, 188)
    pygame.draw.rect(s, DARK, r, border_radius=10)
    for dx in range(r.x+14,r.right-8,24):
        pygame.draw.line(s, (12,34,53), (dx,r.y+4),(dx,r.bottom-4))
    for dy in range(y-72,y+73,24):
        pygame.draw.line(s, (12,34,53), (r.x+3,dy),(r.right-3,dy))
    for side in (-1,1):
        cx = r.centerx + side*SHIP_OFFSET
        pygame.draw.circle(s, STEEL, (cx,y), 82, 1)
        for i in range(3):
            a = seconds*.55 + i*math.tau/3
            pygame.draw.arc(s, ink, (cx-82,y-82,164,164), a, a+.55, 2)
    for dx in (r.x+10,r.right-10):
        for i in range(-6,7):
            pygame.draw.line(s, ink if i == 0 else STEEL, (dx-3,y+i*12),(dx+3,y+i*12))


def shell(s, body):
    """Paint the curved shell once per controller family."""
    mask = pygame.Surface(s.get_size(), pygame.SRCALPHA)
    pygame.draw.polygon(mask, (255,255,255), body)
    for y in range(50,269):
        v = max(0,1-(y-50)/192)
        pygame.draw.line(s, (10+int(31*v),25+int(41*v),44+int(48*v)), (0,y),(479,y))
    for side in (-1,1):
        def grip(points):
            return [(240+dx*side,y) for dx,y in points]
        pygame.draw.polygon(s, DARK, grip([(169,120),(135,203),(157,269),(211,265),(211,115)]))
        pygame.draw.lines(s, STEEL, False, grip([(171,124),(139,203),(159,266)]), 3)
        for j in range(6):
            pygame.draw.lines(s, STEEL, False, grip([(155+j,208+j*6),(186+j,193+j*6)]), 2)
        pygame.draw.lines(s, ICE, False, grip([(45,57),(86,57),(116,64)]), 3)
    s.blit(mask, (0,0), special_flags=pygame.BLEND_RGBA_MULT)
    pygame.draw.polygon(s, ICE, body, 2)
    for x in range(216,265,8):
        pygame.draw.circle(s, (5,15,28), (x,76), 2)
    pygame.draw.line(s, GOLD, (228,58),(252,58), 3)


def split_label(label):
    title, sep, info = label.rpartition(" (")
    if not sep or not info.endswith(")"):
        return label, "", ""
    machine, comma, year = info[:-1].rpartition(", ")
    if not comma or not year.isdigit():
        return title, info[:-1], ""
    return title, machine, year


def cabinet(s, frame, snap, title, index, total):
    """Glass inset with room for both 400x280 previews and vertical games."""
    cx = frame.centerx
    name = fit(fonts.text(26).render(title, True, GOLD), frame.w-60)
    s.blit(name, name.get_rect(center=(cx,frame.y+38)))
    glass = pygame.Rect(0,0,420,304)
    glass.midtop = (cx, frame.y+71)
    for pad,ink in ((14,STEEL),(10,(8,13,22)),(3,ICE),(0,(1,5,9))):
        pygame.draw.rect(s,ink,glass.inflate(pad,pad),border_radius=10)
    if snap is not None:
        if snap.get_width()>400 or snap.get_height()>280:
            snap = pygame.transform.smoothscale(snap,snap.get_rect().fit((0,0,400,280)).size)
        s.blit(snap,snap.get_rect(center=glass.center))
    else:
        menu_art.glyph(s,"extras",cx,glass.centery,ICE)
    y = frame.bottom-52
    rail(s,frame.x+25,y-31,frame.w-50)
    for dx in (-158,-150,-142,-134,-126,-118):
        pygame.draw.line(s, STEEL,(cx+dx,y-9),(cx+dx-5,y+9),3)
    for i,ink in enumerate((ICE,(118,236,191),GOLD)):
        x = cx+101+i*32
        pygame.draw.circle(s,DARK,(x,y+2),14)
        pygame.draw.circle(s,ink,(x,y),10)
        pygame.draw.circle(s,(240,246,255),(x-3,y-4),3)
    counter = fonts.text(20).render(f"{index+1:02}  /  {total:02}",True,ICE)
    s.blit(counter,counter.get_rect(center=(cx,y)))
