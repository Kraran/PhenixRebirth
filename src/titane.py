"""Titane hull. Each atlas tile is both a visible panel and its collision mask."""
import json
import math
from functools import lru_cache

import pygame as pg
import combat_fx
from settings import asset_path


@lru_cache(maxsize=32)
def solid(size):
    mask = pg.mask.Mask(size)
    mask.fill()
    return mask


@lru_cache(maxsize=1)
def assets():
    with open(asset_path('sprites', 'titane.json'), encoding='utf8') as f:
        spec = json.load(f)
    atlas = pg.image.load(asset_path('sprites', 'titane.png')).convert_alpha()
    tiles = []
    for x, y, w, h, u, v in spec['plates']:
        image = atlas.subsurface((u, v, w, h))
        mask = pg.mask.from_surface(image)
        outline = [(x+i, y+j) for i, j in mask.outline(2)]
        tiles.append((pg.Rect(x, y, w, h), image, mask, outline))
    sheen = pg.Surface((288, 347))
    for k in range(-60, 61):
        a = (1-abs(k)/60)**2
        pg.draw.line(sheen, (int(23*a), int(33*a), int(44*a)), (227+k, 0), (61+k, 346))
    return tiles, spec['tracks'], spec['vents'], (sheen, pg.transform.flip(sheen, True, False))


@lru_cache(maxsize=40)
def puff(i):
    radius = 3 + i//3
    image = pg.Surface((radius*2, radius*2), pg.SRCALPHA)
    for r in range(radius, 0, -1):
        alpha = int(145*(1-i/40)*(1-r/(radius+1)))
        pg.draw.circle(image, (69, 74, 88, alpha), (radius, radius), r)
    return image


def jet(surface, x, y, t, seed, blast=False):
    """Deterministic, local sparks and glowing fragments. No gameplay RNG."""
    size = 2 if blast else 1
    for i in range(12):
        a = i*2.4 + seed
        speed = (48 + (i*37 % 80))*size
        dx, dy = math.cos(a)*speed, math.sin(a)*speed
        pos = (x + dx*t, y + dy*t + 104*t*t)
        col = (255, 190, 86) if i%3 else (133, 238, 255)
        if i%4 == 1:
            pg.draw.polygon(surface, (117, 153, 183), [pos, (pos[0]+3, pos[1]-2), (pos[0]-1, pos[1]+4)])
        pg.draw.line(surface, col, pos, (pos[0]-dx*.035, pos[1]-dy*.035), 1)
    if t < .31:
        combat_fx.blast(surface, (x,y), 28 if blast else 13, False, 1-t/.31)


class Titane:
    def __init__(self, origin, cell_type):
        tiles, self.tracks, self.vents, self.sheen = assets()
        self.plates = []
        for i, (rect, tile, mask, outline) in enumerate(tiles):
            x = origin[0]+rect.x+rect.w/2
            y = origin[1]+rect.y+rect.h/2
            cell = cell_type(x, y, rect.w, rect.h, None, None, tile)
            cell.local = rect
            cell.mask = mask
            cell.outline = outline
            cell.index = i
            cell.release = .04 + abs(rect.centerx-420)*.0015 + (i*19 % 23)*.008
            self.plates.append(cell)
        self.base = pg.Surface((840,347), pg.SRCALPHA)
        self.frame = self.base.copy()
        self.light = pg.Surface(self.base.get_size())
        self.breaches = []
        self.lost = set()
        self.events = []
        self.contacts = []
        self.signature = None

    def damage(self, now):
        for c in self.plates:
            if not c.alive and c not in self.lost:
                self.lost.add(c)
                self.breaches.append(c)
                self.events.append((now, c))
        self.events = self.events[-8:]

    def rebuild(self):
        dead = tuple(c.index for c in self.plates if not c.alive)
        if dead == self.signature:
            return self.base
        self.signature = dead
        self.base.fill((0,0,0,0))
        self.base.blits([(c.tile, c.local) for c in self.plates if c.alive], doreturn=False)
        if dead:
            # RGB-only passes protect alpha. A scorched edge never blocks a shot.
            shade = self.light
            shade.fill((255,255,255))
            for i in dead:
                pts = self.plates[i].outline
                pg.draw.lines(shade, (91,75,71), True, pts, 8)
                pg.draw.lines(shade, (41,32,28), True, pts, 4)
                for k in range(i%5, len(pts), 5):
                    pg.draw.circle(shade,(65,49,46),pts[k],3+(i+k)%5)
            self.base.blit(shade, (0,0), special_flags=pg.BLEND_RGB_MULT)
            shade.fill((0,0,0))
            for i in dead:
                pts = self.plates[i].outline
                for k in range(i%6, len(pts), 7):
                    x,y = pts[k]
                    end = pts[(k+3)%len(pts)]
                    pg.draw.line(shade, (176,65,21), (x,y), end, 3)
                    pg.draw.line(shade, (79,122,151), (x-2,y-2), (x+2,y+2), 2)
                    if k%3:
                        pg.draw.lines(shade, (143,77,31), False,
                                      [(x-4,y+4),(x-2,y+1),(x+3,y-1),(x+4,y-5)])
                        pg.draw.circle(shade,(37,147,192),(x+4,y-5),1)
            self.base.blit(shade, (0,0), special_flags=pg.BLEND_RGB_ADD)
            # Keep arcing contacts on surviving metal, not in mid-air when
            # a second hit removes the next panel.
            self.contacts.clear()
            for c in reversed(self.breaches):
                points = c.outline
                for k in range(0, len(points), 3):
                    x,y = points[(c.index*17+k)%len(points)]
                    if any(self.base.get_at((x+dx,y+dy)).a for dx,dy in ((3,0),(-3,0),(0,3),(0,-3))
                           if 0 <= x+dx < 840 and 0 <= y+dy < 347):
                        self.contacts.append((x,y,c.index))
                        break
                if len(self.contacts) >= 7:
                    break
        return self.base

    def lighting(self, boss, t):
        light = self.light
        light.fill((0,0,0))
        charged = any(d.alive and d.cannon.elapsed < .18 for d in boss._guns)
        severe = len(self.lost) >= 24
        for side in (-1, 1):
            def pos(r,y):
                return (round(420+side*r), round(y))
            powered = any(d.alive and (d.base_x-boss.base_cx)*side>0 for d in boss._generators)
            flicker = severe and math.sin(t*23+side) > .71
            x = int(t*150 % 730)-100
            light.set_clip((0 if side<0 else 420,0,420,347))
            light.blit(self.sheen[side<0], (420+x-227 if side>0 else 420-x-61,0))
            light.set_clip(None)
            for i,(r,y,w,h,slant) in enumerate(self.vents):
                a = .35+.35*math.sin(3*t+i)**2
                if charged:
                    a += .3
                if not powered or flicker:
                    a *= .2
                for k in range(5):
                    f = (k+.5)/5
                    u,v = r+slant*f, y+h*f
                    pg.draw.line(light,(10,int(198*a),int(244*a)),pos(u+2,v),pos(u+w-2,v),2)
                    pg.draw.line(light,(80,103,127),pos(u+2,v-1),pos(u+w-2,v-1))
            for r in range(21,375,49):
                for y in (186,231):
                    a = .5+.5*math.cos(r*.049+t*5)
                    pg.draw.line(light,(int(83+150*a),int(18+50*a),20),pos(r,y),pos(r+8,y))
            if not powered or flicker:
                continue
            port = any(d.alive and (d.base_x-boss.base_cx)*side>0 and d.port.opening for d in boss._ports)
            for n,track in enumerate(self.tracks):
                speed = 104 if n<2 else 148
                lengths = [math.dist(a,b) for a,b in zip(track,track[1:])]
                u = (t*speed+n*23)%(sum(lengths)+54)-18
                for (r,y),(q,z),length in zip(track,track[1:],lengths):
                    a,b = max(0,u-22),min(length,u)
                    if b>a:
                        points = [pos(r+(q-r)*s/length,y+(z-y)*s/length) for s in (a,b)]
                        pg.draw.line(light, (172,166,110), *points, 2)
                    if (port and n==2) or (charged and n==1):
                        pg.draw.line(light, (88,135,174), pos(r,y), pos(q,z), 3)
                    u -= length
        return light

    def draw(self, surface, boss, ox, oy):
        t = boss.time
        if boss.boss.dying:
            self.breakup(surface, boss.boss.death_timer, ox, oy)
            return
        self.frame.fill((0,0,0,0))
        self.frame.blit(self.rebuild(), (0,0))
        self.frame.blit(self.lighting(boss,t), (0,0), special_flags=pg.BLEND_RGB_ADD)
        surface.blit(self.frame,(ox,oy))
        self.events = [(start,c) for start,c in self.events if t-start<.39]
        for start,c in self.events:
            jet(surface, ox+c.local.centerx, oy+c.local.centery, t-start, c.index)
        for x,y,index in self.contacts:
            x,y = x+ox,y+oy
            phase = t*1.35+index*.37
            # Exposed copper and two short severed conductors.
            for sign in (-1,1):
                tip = (x+sign*5, y+5+round(1.5*math.sin(phase*3)))
                wire = [(x,y-2),(x+sign*3,y+1),tip]
                pg.draw.lines(surface,(12,18,30),False,wire,3)
                pg.draw.lines(surface,(179,85,40) if sign>0 else (52,143,177),False,wire)
                pg.draw.circle(surface,(255,160,79),tip,1)
            if len(self.lost)>=12:
                for k in range(5):
                    age = (phase+.2*k)%1
                    img = puff(int(40*age))
                    surface.blit(img,img.get_rect(center=(x+int(9*math.sin(phase*3+k)*age),y-int(38*age))))
            if phase%1 < .17:
                path = [(x+i*3,y+int(5*math.sin(i*17+t*84))) for i in range(6)]
                pg.draw.lines(surface,(23,128,231),False,path,3)
                pg.draw.lines(surface,(198,249,255),False,path)

    def breakup(self, surface, timer, ox, oy):
        for c in self.plates:
            if not c.alive:
                continue
            rect = c.local.move(ox,oy)
            age = timer - c.release
            if age <= 0:
                surface.blit(c.tile, rect)
            elif age < .62:
                x,y = rect.center
                if c.index%5 == 0 and age < .36:
                    jet(surface,x,y,age,c.index,True)
                vx = (c.local.centerx-420)*.52 + 68*math.sin(c.index)
                vy = (c.local.centery-166)*.9 - 60
                image = pg.transform.rotozoom(c.tile, age*(c.index%9-4)*65, 1-age/.65)
                image.set_alpha(int(255*(1-age/.62)))
                dest = (round(x+vx*age), round(y+vy*age+210*age*age))
                surface.blit(image,image.get_rect(center=dest))

    def detach(self, surface, d, x, y, age):
        if age >= .46:
            return
        if age < .32:
            jet(surface, x, y, age, x % 9, True)
        side = 1 if d.base_x > 640 else -1
        scale = 1 - age/.46
        image = pg.Surface((144,144),pg.SRCALPHA)
        d.mechanism.draw(image,72,72)
        image = pg.transform.rotozoom(image, -side*age*210, scale)
        image.set_alpha(int(255*scale))
        dest = round(x+side*age*163), round(y-80*age+410*age*age)
        surface.blit(image,image.get_rect(center=dest))
