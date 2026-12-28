"""Lighted instruments shared by the station and arcade menus."""
from functools import lru_cache
import math

import pygame

import menu_art
from menu_art import ICE
from menu_ui import SEL_EDGE as GOLD

STEEL = (54, 100, 133)
GLASS = (7, 21, 37)


def badge(s, name, x, y, selected=False, disabled=False):
    """Small etched pictograms, one per destination."""
    ink = (116, 128, 147) if disabled else GOLD if selected else ICE
    def path(points, closed=False):
        pygame.draw.lines(s, ink, closed, [(x+a, y+b) for a, b in points], 2)
    for r, color, width in ((28, GLASS, 0), (28, ink, 2), (23, STEEL, 1)):
        pts = [(x+round(r*math.sin(i*math.pi/3)), y+round(r*math.cos(i*math.pi/3))) for i in range(6)]
        pygame.draw.polygon(s, color, pts, width)
    if name == "jukebox":
        for i, h in enumerate((4, 10, 7, 13, 5)):
            pygame.draw.rect(s, ink, (x-13+i*6, y-h, 3, 2*h))
    elif name == "achievements":
        path([(-9,-10), (9,-10), (7,0), (0,5), (-7,0)], True)
        path([(-8,-8), (-14,-8), (-11,-2), (-6,0)])
        path([(8,-8), (14,-8), (11,-2), (6,0)])
        path([(0,5), (0,10)])
        path([(-7,11), (7,11)])
    elif name == "highscores":
        for i, h in enumerate((14, 23, 9)):
            pygame.draw.rect(s, ink, (x-12+i*9, y+10-h, 6, h), 2)
    elif name == "addon":
        path([(-12,10), (-11,4), (11,4), (12,10)], True)
        path([(-5,3), (-5,-5)])
        pygame.draw.circle(s, ink, (x-5,y-9), 4)
        path([(4,0),(9,0)])
    else:
        menu_art.glyph(s, "extras" if name == "credits" else name, x, y, ink)


def option_diagram(s, key, top):
    """Place a small schematic below the help only when it has room."""
    w, h = s.get_size()
    if key == "ingame_music" or h-top < 94:
        return
    x, y = w//2, (top+h)//2-3
    for side in (-1, 1):
        for i in range(25):
            dx = x+side*(70+i*6)
            a = 9 if i%5 == 0 else 3
            pygame.draw.line(s, STEEL, (dx, y-a), (dx, y+a))
        pygame.draw.circle(s, GOLD, (x+side*57, y), 3)
    def path(pts, closed=False):
        pygame.draw.lines(s, ICE, closed, [(x+a, y+b) for a,b in pts], 3)
    if key in ("music", "audio_mix", "sfx"):
        path([(-31,-9), (-20,-9), (-4,-23), (-4,23), (-20,9), (-31,9)], True)
        for r in (13, 24, 35):
            pygame.draw.arc(s, ICE, (x-r,y-r,2*r,2*r), -0.75, 0.75, 3)
    elif key in ("display", "bezel", "bezel_motion", "scanlines", "fps", "vsync", "hz"):
        pygame.draw.rect(s, ICE, (x-36,y-25,72,43), 3, border_radius=5)
        for i in range(-16, 13, 6):
            pygame.draw.line(s, STEEL, (x-28,y+i), (x+28,y+i))
        path([(0,18),(0,26)])
        path([(-16,26),(16,26)])
    elif key.startswith("gp_"):
        path([(0,-32),(12,-4),(34,16),(34,27),(8,17),(0,23),(-8,17),(-34,27),(-34,16),(-12,-4)], True)
        path([(0,-13),(5,5),(-5,5)], True)
    elif key == "language":
        pygame.draw.circle(s, ICE, (x,y), 28, 2)
        pygame.draw.ellipse(s, ICE, (x-13,y-28,26,56), 2)
        path([(-26,0),(26,0)])
    elif key in ("gpu", "reset_hs"):
        for i in range(-16,17,8):
            path([(-31,i),(31,i)])
            path([(i,-31),(i,31)])
        pygame.draw.rect(s, GLASS, (x-23,y-23,46,46))
        pygame.draw.rect(s, ICE, (x-23,y-23,46,46), 2)
        menu_art.glyph(s, "quit" if key == "reset_hs" else "options", x, y, GOLD)
    else:
        path([(-28,-20),(28,-20),(36,-10),(43,18),(37,24),(26,24),(14,10),(-14,10),
              (-26,24),(-37,24),(-43,18),(-36,-10)], True)
        path([(-29,-4),(-13,-4)])
        path([(-21,-12),(-21,4)])
        for dx,dy in ((17,0),(26,-8)):
            pygame.draw.circle(s, GOLD, (x+dx,y+dy), 4)


@lru_cache(maxsize=1)
def _disc():
    s = pygame.Surface((220, 220), pygame.SRCALPHA)
    center = (110,110)
    pygame.draw.circle(s, (3, 11, 23), center, 105)
    for r in range(38,105,3):
        pygame.draw.circle(s, (19, 47, 70), center, r, 1)
        for angle in (0.65, 3.79):
            pygame.draw.arc(s, (42, 97, 122), (110-r,110-r,2*r,2*r), angle, angle+0.46)
    for r, ink, width in ((105,STEEL,2),(100,ICE,1),(36,GOLD,2),(32,(87,46,18),0),(9,GOLD,2),(5,GLASS,0)):
        pygame.draw.circle(s, ink, center, r, width)
    return s


def turntable(s, inner, pos, bands):
    x, y = inner.centerx, inner.centery-22
    s.blit(_disc(), (x-110,y-110))
    for side in (-1,1):
        a = pos*1.7 + side*math.pi/2
        pygame.draw.circle(s, GOLD, (x+round(math.cos(a)*24), y+round(math.sin(a)*24)), 4)
        pygame.draw.arc(s, ICE, (x-110,y-110,220,220), -a, -a+0.46, 3)
        for i in range(27):
            dx = x+side*(130+i*7)
            k = bands[i*len(bands)//27] if len(bands) else 0
            amplitude = 2+int(k*66)
            pygame.draw.line(s, ICE if k else STEEL, (dx,y-amplitude), (dx,y+amplitude), 3)


def credits_stage(game, progress):
    s = game.game_surface
    s.blit(menu_art.horizon(False), (0,0))
    glow = menu_art.sunrise()
    s.blit(glow, glow.get_rect(center=(193,568)), special_flags=pygame.BLEND_RGB_ADD)
    for side in (-1,1):
        x = 640+side*545
        for i in range(57):
            y = 75+i*10
            pygame.draw.line(s, STEEL, (x,y), (x+side*(15 if i%4 == 0 else 5),y))
        y = 75+round(560*progress)
        pygame.draw.polygon(s, GOLD, [(x-6,y),(x,y-6),(x+6,y),(x,y+6)])
        menu_art.glyph(s, "extras", x, 43, ICE)
