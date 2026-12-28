"""Lightwork for launch, cinematic playback and directional menu motion."""
from functools import lru_cache
import math
import random

import pygame

import fonts
import menu_art
from menu_art import GOLD, ICE
from settings import BASE_WIDTH, BASE_HEIGHT

CX = BASE_WIDTH // 2
MINT = (86, 255, 215)


def tint(color, k):
    return tuple(round(v*k) for v in color)


@lru_cache(maxsize=4)
def flare(color):
    pic = pygame.Surface((97, 49))
    for r in range(24, 0, -1):
        pygame.draw.circle(pic, tint(color, (1-r/24)**4), (48, 24), r)
    for r in range(48, 0, -1):
        pygame.draw.line(pic, tint(color, (1-r/48)**2), (48-r, 24), (48+r, 24))
    return pic


def shine(s, x, y, color):
    s.blit(flare(color), (x-48, y-24), special_flags=pygame.BLEND_RGB_ADD)


def wings(s, x, y, color, size=1):
    for side in (-1, 1):
        for i in range(3):
            a, b = 11-i*2, 55-i*12
            h = i*6-7
            points = [(a,h), (b,h-6), (b-9,h), (a,h+4)]
            pygame.draw.polygon(s, tint(color, 1-.22*i),
                                [(x+round(side*u*size), y+round(v*size)) for u,v in points])
    for w,h,c in [(8,15,color),(5,10,(10,24,44)),(2,6,(255,255,245))]:
        a,b = round(w*size), round(h*size)
        pygame.draw.polygon(s,c,[(x,y-b),(x+a,y),(x,y+b),(x-a,y)])


@lru_cache(maxsize=1)
def sky():
    rng = random.Random(505)
    s = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
    s.fill((3, 5, 17))
    for _ in range(1250):
        x,y = rng.randrange(BASE_WIDTH), rng.randrange(BASE_HEIGHT)
        pygame.draw.circle(s, tint(rng.choice((ICE, GOLD, (215,225,255))), rng.uniform(.22,1)),
                           (x,y), rng.choice((1,1,1,1,2)))
    s.blit(menu_art.horizon(True), (0, 98))
    s.blit(menu_art.sunrise(), (5, 340), special_flags=pygame.BLEND_RGB_ADD)
    return s


def orbit(s, t, logo):
    s.blit(sky(), (0,0))
    for i in range(76):
        k = (t*.18 + i*.618) % 1
        x = CX + (-1 if i%2 else 1)*(120+i*73%250+80*k)
        y = 375-370*k
        pygame.draw.line(s, tint((255,145,54), math.sin(k*math.pi)), (x,y), (x+1,y-2-i%4), 1+i%2)
    if logo is None:
        wings(s,CX,210,GOLD,2.4)
    else:
        rect = logo.get_rect().fit(pygame.Rect(CX-280, 21, 560, 310))
        pic = logo if rect.size == logo.get_size() else pygame.transform.smoothscale(logo, rect.size)
        s.blit(pic, rect)


def console(s, rect, label, title, p, t, color):
    p = max(0., min(1., p))
    x, y, w, h = rect
    top = y - (132 if title else 76)
    bottom = y+76
    left, right = x-54, x+w+54
    pts = [(left+22,top),(right-22,top),(right,top+22),(right,bottom-22),
           (right-22,bottom),(left+22,bottom),(left,bottom-22),(left,top+22)]
    pygame.draw.polygon(s, (4,13,31), pts)
    for row in range(top+20,bottom-19,4):
        pygame.draw.line(s,(7,21,41),(left+2,row),(right-2,row))
    pygame.draw.lines(s,(55,105,149),True,pts,2)
    for side in (-1,1):
        for edge,dy in [(top,1),(bottom,-1)]:
            pygame.draw.lines(s,color,False,[(CX+side*d,edge+dy*k) for d,k in [(248,0),(302,0),(334,32)]],2)
        for i in range(3):
            dx = CX+side*(301+i*7)
            pygame.draw.line(s,tint(color,.9-.22*i),(dx,y),(dx-5*side,y+h),3)
    wings(s,CX,top,GOLD)
    if title:
        text = fonts.title(30).render(title,True,GOLD)
        if text.get_width()>598:
            text = pygame.transform.smoothscale(text,text.get_rect().fit((0,0,598,46)).size)
        s.blit(text,text.get_rect(center=(CX,top+44)))
    head = fonts.title(21).render(label,True,(197,226,255))
    menu_art.rule(s,y-31,head.get_width(),color)
    s.blit(head,head.get_rect(center=(CX,y-31)))
    pygame.draw.rect(s,(48,79,106),rect.inflate(12,12),1,4)
    end = round(w*p)
    for i in range(40):
        xx = x+14*i
        pygame.draw.rect(s,(24,48,70),(xx,y,12,h))
        width = min(12,end-i*14)
        if width>0:
            k = .74+.26*math.cos(i*.32-t*5)
            pygame.draw.rect(s,tint(color,k),(xx,y,width,h))
            pygame.draw.rect(s,(245,255,255),(xx,y+2,width,2))
            pygame.draw.rect(s,tint(color,.45),(xx,y+h-4,width,4))
    if end:
        shine(s,x+end-1,y+h//2,color)
    pct = fonts.title(23).render(f"{round(p*100)} %",True,color)
    s.blit(pct,pct.get_rect(center=(CX,y+46)))


def cinema(s, progress, skip):
    """Keep the original video unobstructed except for the outer corners."""
    w,h = s.get_size()
    color = tuple(round(a+(b-a)*progress) for a,b in zip(ICE,GOLD))
    for side in (-1,1):
        for y,dy in [(10,1),(h-11,-1)]:
            pts = [(w//2+side*(w//2-u),y+dy*v) for u,v in [(11,56),(11,18),(29,0),(155,0)]]
            pygame.draw.lines(s,(4,12,22),False,pts,4)
            pygame.draw.aalines(s,color,False,pts)
    wings(s,w//2,13,color,.74)
    y = h-11
    x = 155+round((w-310)*progress)
    pygame.draw.line(s,(34,52,72),(155,y),(w-155,y),2)
    pygame.draw.line(s,color,(155,y),(x,y),2)
    shine(s,x,y,color)
    if skip:
        label = fonts.text(16).render(skip,True,(226,242,255))
        r = label.get_rect(bottomright=(w-50,h-29))
        pygame.draw.rect(s,(5,14,30),r.inflate(48,12).move(-11,0),border_radius=6)
        for dx in (13,21):
            pygame.draw.lines(s,color,False,[(r.x-dx,r.centery-5),(r.x-dx+5,r.centery),(r.x-dx,r.centery+5)],2)
        s.blit(label,r)


@lru_cache(maxsize=32)
def streak(color, direction, length):
    line = pygame.Surface((length, 3))
    for i in range(length):
        x = i if direction > 0 else length-1-i
        k = (1-i/length)**2
        pygame.draw.line(line, tint(color, .18*k), (x,0), (x,2))
        line.set_at((x,1), tint(color,k))
    return line


def sweep(s, direction, phase, limit):
    """Short streaks travelling with the page, leaving the help band clear."""
    if not 0 < phase < 1:
        return
    w = s.get_width()
    for i in range(34):
        y = 25+(i*137)%(limit-50)
        a = phase*1.6-.3+.28*math.sin(5*i)
        x = round(w*(1-a if direction>0 else a))
        color = GOLD if i%4==0 else ICE
        length = 48+22*(i%8)
        s.blit(streak(color, direction, length), (x if direction>0 else x-length, y-1),
               special_flags=pygame.BLEND_RGB_ADD)
        if i%3==0:
            shine(s,x,y,color)
