"""Orbital plot, dock instruments and transmission frames for the Adventure."""
from functools import lru_cache
import math
import random

import pygame

import fonts
import menu_art
import menu_ui
import sky_light
from settings import asset_path

ICE = menu_art.ICE
GOLD = menu_ui.SEL_EDGE
DIM = (80, 122, 159)
MINT = (115, 237, 199)


def console(surface, box):
    """Cool glass inset inside the original Phobos steel and warning strip."""
    r = box.inflate(-12, -16).move(0, 3)
    menu_ui.panel(surface, r, edge=(52,94,134), alpha=195, edge_w=1)


def mark(surface, x, y, state, color):
    if state == "lock":
        pygame.draw.arc(surface,color,(x-5,y-10,11,15),0,math.pi,2)
        pygame.draw.rect(surface,color,(x-8,y-2,17,12),2,3)
        pygame.draw.line(surface,color,(x,y+2),(x,y+5),2)
    elif state == "done":
        pygame.draw.lines(surface,color,False,[(x-8,y),(x-2,y+6),(x+9,y-7)],3)
    else:
        pygame.draw.polygon(surface,color,[(x-5,y-8),(x+7,y),(x-5,y+8)],2)


@lru_cache(maxsize=12)
def body(name):
    try:
        pic = pygame.image.load(asset_path("sprites","planets",name+".png")).convert_alpha()
    except (OSError, pygame.error):
        return None
    if name.startswith("asteroid"):
        pic = pic.subsurface(pic.get_bounding_rect(60))
        return pygame.transform.smoothscale_by(pic,138/max(pic.get_size()))
    return sky_light.world(pic,name,232 if name == "saturn" else 144)


@lru_cache(maxsize=1)
def chart():
    tile = pygame.Surface((346,254),pygame.SRCALPHA)
    rng = random.Random(773)
    for i in range(145):
        x,y = rng.randrange(6,340),rng.randrange(6,248)
        pygame.draw.circle(tile, (184,219,255,rng.randrange(50,210)),(x,y),1+(i%21==0))
    for r in (93,114):
        pygame.draw.circle(tile,(63,135,187,115),(173,127),r,1)
    for i in range(72):
        a = i*math.tau/72
        def pos(r):
            return 173+math.cos(a)*r,127+math.sin(a)*r
        pygame.draw.line(tile,(105,186,225,172),pos(108 if i%6==0 else 111),pos(114),2 if i%6==0 else 1)
    return tile


def label(surface, font, text, ink, x, y, width):
    img = font.render(text,True,ink)
    if img.get_width() > width:
        img = pygame.transform.smoothscale_by(img,width/img.get_width())
    surface.blit(img,img.get_rect(center=(x,y)))


def plot(surface, mission, index, count, title, detail, status, clock):
    """A mission index in orbit. Phobos is the reference view for local sorties."""
    box = pygame.Rect(840,104,348,450)
    menu_ui.panel(surface,box,edge=DIM,alpha=238)
    x,y = box.centerx,box.y+172
    color = {"lock":(169,193,213),"done":MINT}.get(status,GOLD)
    label(surface,fonts.title(20),f"{index+1:02d}   /   {count:02d}",ICE,x,box.top+29,230)
    surface.blit(chart(),chart().get_rect(center=(x,y)))
    planet = mission.get("planet") or "mars"
    if mission.get("asteroids") or mission.get("body") == "rock":
        planet = "asteroid_pallas"
    else:
        planet = {"europa":"jupiter","ice":"saturn","triton":"neptune"}.get(mission.get("body"),planet)
    img = body(planet)
    if img is not None:
        surface.blit(img,img.get_rect(center=(x,y)))
    for i in range(count):
        a = i*math.tau/count-math.pi/2
        p = x+round(101*math.cos(a)),y+round(101*math.sin(a))
        if i == index:
            pygame.draw.circle(surface,color,p,9+int(2*math.sin(clock*4)),2)
            pygame.draw.circle(surface,color,p,4)
        else:
            pygame.draw.circle(surface,DIM,p,2)
    for side in (-1,1):
        a = clock*.45 + side*math.pi/2
        pygame.draw.arc(surface,ICE,(x-117,y-117,234,234),a,a+.47,2)
        for i in range(3):
            px = x+side*(135+i*7)
            pygame.draw.line(surface,DIM,(px,y-6),(px,y+6),2)
    pygame.draw.line(surface,(45,90,133),(x-145,y+135),(x+145,y+135))
    font = fonts.text(22)
    lines = []
    for word in title.split():
        if not lines or font.size(lines[-1]+" "+word)[0] > 305:
            lines.append(word)
        else:
            lines[-1] += " "+word
    if len(lines)>3:
        lines[2:] = [" ".join(lines[2:])]
    for i,line in enumerate(lines):
        label(surface,font,line,(209,232,251),x,box.y+353+(2*i-len(lines)+1)*13,308)
    menu_ui.panel(surface,(x-154,box.bottom-52,308,36),edge=color,edge_w=1)
    label(surface,fonts.text(18),detail,color,x,box.bottom-34,285)


def dock(surface, r, selected, clock):
    x,y = r.centerx,r.y+69
    color = GOLD if selected else DIM
    reach = min(195,r.width//2-14)
    pygame.draw.circle(surface,(18,43,65),(x,y),60,1)
    for side in (-1,1):
        a = side*math.pi/2+(clock*.58 if selected else 0)
        pygame.draw.arc(surface,color,(x-61,y-61,122,122),a,a+.85,2)
        for j in range(1+(reach-96)//10):
            px=x+side*(96+j*10)
            h=10 if j%3==0 else 4
            pygame.draw.line(surface,color if j==0 else DIM,(px,y-h),(px,y+h),2)
        for j in range(3):
            px = x+side*(reach-23+j*9)
            pygame.draw.line(surface,color,(px,y-45),(px-side*5,y-38),2)
        pygame.draw.line(surface,DIM,(x+side*94,y+44),(x+side*reach,y+44))
        if selected:
            px = x+side*(96+int(clock*45)%(reach-100))
            pygame.draw.line(surface,ICE,(px-4,y+44),(px+4,y+44),3)


def upgrade(surface, sid, x, y, color):
    kind = sid.split("_")[0]
    if kind == "lives":
        pygame.draw.line(surface,color,(x-9,y),(x+9,y),4)
        pygame.draw.line(surface,color,(x,y-9),(x,y+9),4)
    elif kind == "speed":
        for dx in (-6,2):
            pygame.draw.lines(surface,color,False,[(x+dx-3,y-8),(x+dx+4,y),(x+dx-3,y+8)],3)
    elif kind == "wall":
        for j in (-1,0,1):
            pygame.draw.rect(surface,color,(x-10,y+j*7-3,21,7),1)
            pygame.draw.line(surface,color,(x+4*j,y+j*7-3),(x+4*j,y+j*7+3))
    elif kind == "dome":
        pygame.draw.polygon(surface,color,[(x,y-11),(x+9,y-7),(x+7,y+5),(x,y+11),(x-7,y+5),(x-9,y-7)],2)
    elif kind == "paint":
        for j,c in enumerate(((250,95,71),MINT,(207,122,255))):
            pygame.draw.line(surface,c,(x-10+j*7,y+7),(x-5+j*7,y-7),4)
    else:
        menu_art.glyph(surface,"extras",x,y,color)


def briefing(surface, clock, fraction, title, top):
    """Instrument rails stay outside the scrolling text, including its fade strips."""
    if title and top > 58:
        ink = fonts.title(24)
        width = min(830,ink.size(title)[0]+82)
        panel = pygame.Surface((width,48),pygame.SRCALPHA)
        menu_ui.panel(panel,panel.get_rect(),edge=ICE,alpha=219)
        label(panel,ink,title,GOLD,width//2,24,width-56)
        panel.set_alpha(min(255,round((top-58)*6)))
        surface.blit(panel, (640-width//2,9))
    for x,side in ((176,-1),(1104,1)):
        pygame.draw.line(surface,(42,81,120),(x,58),(x,630),2)
        for y,dy in ((58,1),(630,-1)):
            pygame.draw.lines(surface,ICE,False,[(x,y+42*dy),(x,y),(x+side*12,y-12*dy),(x+side*69,y-12*dy)],2)
        for i in range(21):
            y=94+25*i
            pygame.draw.line(surface,DIM,(x+side*6,y),(x+side*(17 if i%5==0 else 10),y))
    y=94+round(500*max(0,min(1,fraction)))
    pygame.draw.line(surface,GOLD,(1104,94),(1104,y),3)
    pygame.draw.polygon(surface,GOLD,[(1106,y),(1124,y-6),(1124,y+6)])
    for i in range(15):
        h = round(3+10*abs(math.sin(i*.72+clock*3)*math.cos(clock+i*.25)))
        pygame.draw.line(surface,ICE,(56+i*5,78-h),(56+i*5,78+h),2)
