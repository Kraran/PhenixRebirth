"""Mission reports, ending constellations and the final flight."""
from dataclasses import dataclass
from functools import lru_cache
import math

import pygame

from adventure_art import ICE, GOLD, MINT, DIM, label
import fonts
import menu_ui
from i18n import t
from terminal_art import fit, rail
from story_vn import group

RED = (255, 115, 99)
DUSK = (9, 20, 38)
WHITE = (220, 235, 250)


@dataclass(frozen=True)
class Report:
    title: str
    score: int
    before: int
    after: int
    result: dict
    toast: str


def _star(s, x, y, radius, color):
    pts = []
    for i in range(10):
        a = i*math.pi/5
        r = radius if i%2 == 0 else radius*.44
        pts.append((x+math.sin(a)*r, y-math.cos(a)*r))
    pygame.draw.polygon(s,color,pts)


def insignia(s, x, y, ink, clock, success):
    for side in (-1, 1):
        for i in range(3):
            a = x+side*53
            b = x+side*(135-i*22)
            dy = y-14+i*13
            wing = [(a,dy),(b,dy-16),(b-side*14,dy-3),(a,dy+7)]
            pygame.draw.polygon(s,tuple(c//3 for c in ink),wing)
            pygame.draw.line(s, ink, wing[0], wing[1], 2)
    for r, color in ((49, DIM),(42, ink),(37, DIM)):
        pygame.draw.circle(s, color, (x,y), r, 2)
    for i in range(3):
        a = i*math.tau/3+clock*.7
        pygame.draw.arc(s,ink,(x-50,y-50,100,100),a,a+.8,3)
    if success:
        _star(s,x,y,28,GOLD)
        _star(s,x,y,17,(142,85,32))
        _star(s,x,y,12,(255,233,158))
    else:
        pygame.draw.polygon(s, ink, [(x,y-26),(x-25,y+18),(x+25,y+18)],3)
        pygame.draw.line(s, ink, (x,y-9),(x,y+3),4)
        pygame.draw.circle(s, ink, (x,y+10), 3)


def report(s, data, clock, limit):
    res = data.result
    ink = GOLD if res.get("no_item") else MINT if res["cleared"] else RED
    b = menu_ui.panel(s,(840,102,348,500),edge=ink,alpha=247)
    x = b.centerx
    key = "mission_complete" if res["cleared"] else "report_failed"
    if res.get("no_item") or "best" in res:
        key = "story_ast_new_best" if res.get("best") else "your_score"
    label(s,fonts.title(22),t(key).upper(),ink,x,134,310)
    rail(s,x-147,159,294,ink)
    insignia(s,x,226,ink,clock,res["cleared"])
    name = t(data.title)
    words = name.split()
    f = fonts.text(22)
    if len(words)>1 and f.size(name)[0]>300:
        split = min(range(1,len(words)), key=lambda i: abs(len(" ".join(words[:i]))-len(name)/2))
        label(s,f," ".join(words[:split]),WHITE,x,305,308)
        label(s,f," ".join(words[split:]),WHITE,x,332,308)
    else:
        label(s,f,name,WHITE,x,317,308)
    delta = data.after-data.before
    rows = [("your_score",group(data.score),ICE)]
    if res.get("reward"):
        rows.append(("report_salvage","+"+group(res["reward"]),GOLD))
    rows.append(("report_change",("+" if delta>0 else "")+group(delta), RED if delta<0 else MINT))
    for i,(key,value,color) in enumerate(rows):
        y = 377+i*39
        pygame.draw.rect(s,(14,34,55),(x-152,y-17,304,34),border_radius=5)
        lab = fit(fonts.body(20).render(t(key),True,WHITE),145)
        num = fit(fonts.text(22).render(value,True,color),130)
        s.blit(lab,lab.get_rect(midleft=(x-141,y)))
        s.blit(num,num.get_rect(midright=(x+141,y)))
    if len(rows) == 2:
        if res.get("loot"):
            import loot
            pic = loot.icon(res["loot"], 30, 40)
            if pic is not None:
                s.blit(pic,pic.get_rect(center=(x-125,455)))
            label(s,fonts.text(19),t("item_%s_name" % res["loot"]),GOLD,x+19,455,242)
        elif res.get("part"):
            label(s,fonts.body(19),t("story_part_"+res["part"]),GOLD,x,455,303)
        else:
            label(s,fonts.text(18),group(data.before)+"  →  "+group(data.after),WHITE,x,455,302)
    rail(s,x-147,485,294,GOLD)
    label(s,fonts.body(19),t("report_balance"),WHITE,x,505,300)
    label(s,fonts.title(28),group(data.after)+" PTS",GOLD,x,537,300)
    for i in range(24):
        r = pygame.Rect(x-143+i*12,566,10,8)
        pygame.draw.rect(s,(35,57,79),r)
        r.w = min(10,max(0,240*data.after//limit-10*i))
        if r.w:
            pygame.draw.rect(s,GOLD,r)


# Each route is a distinct drawing, independent of the hidden point total.
ROUTES = {
    "fachery": (RED, [[(-102,-19),(-55,9),(-28,-28),(1,-7),(-20,25)],
                      [(21,-28),(5,6),(44,31),(104,-14)]]),
    "distance": (ICE, [[(-116,24),(-78,-8),(-48,3),(-16,-28)],
                       [(18,25),(53,-6),(82,5),(117,-25)]]),
    "amitie": (MINT, [[(-87,0),(-54,-33),(-23,-24),(23,24),(54,33),(87,0),
                       (54,-33),(23,-24),(-23,24),(-54,33),(-87,0)]]),
    "romance": ((255,145,180), [[(0,45),(-49,6),(-55,-19),(-34,-37),(-15,-32),(0,-15),
                               (15,-32),(34,-37),(55,-19),(49,6),(0,45)]]),
}


@lru_cache(maxsize=6)
def _glow(ink):
    tile = pygame.Surface((131,131))
    for i in range(65,0,-1):
        pygame.draw.circle(tile,tuple(round(c*.45*(1-i/65)**3) for c in ink),(65,65),i)
    return tile


def constellation(s, cx, cy, ending, clock):
    ink, paths = ROUTES[ending]
    for side in (-1,1):
        for i in range(3):
            x = cx+side*(145+24*i)
            pygame.draw.line(s,DIM,(x,cy),(x+side*20,cy))
            pygame.draw.circle(s,ink,(x,cy),3-i//2)
    for path in paths:
        pts = [(cx+x,cy+y) for x,y in path]
        pygame.draw.aalines(s,ink,False,pts)
        for i,(x,y) in enumerate(pts):
            s.blit(_glow(ink),(x-65,y-65),special_flags=pygame.BLEND_RGB_ADD)
            r = 4+round(2*math.sin(clock*2+i))
            pygame.draw.line(s,ink,(x-r,y),(x+r,y))
            pygame.draw.line(s,ink,(x,y-r),(x,y+r))
            pygame.draw.circle(s,WHITE,(x,y),2)


def ending(s, box, eid, clock, gift, sale):
    ink = ROUTES[eid][0]
    x = box.centerx
    pygame.draw.line(s, ink, (box.left+24,box.top+2),(box.right-24,box.top+2),3)
    for side in (-1,1):
        px = x + side*(box.w//2-17)
        pygame.draw.line(s, ink, (px,box.bottom-3),(px-side*68,box.bottom-3),2)
    if gift is not None:
        cards = [("report_change","+"+group(gift)+" PTS",GOLD)]
        if sale:
            cards.append(("story_workshop",f"−{sale} %",MINT))
        for i,(key,amount,color) in enumerate(cards):
            cx = x+(2*i-len(cards)+1)*132
            menu_ui.panel(s,(cx-125,box.bottom+16,250,86),edge=color,fill=DUSK)
            label(s,fonts.text(17),t(key),WHITE,cx,box.bottom+39,218)
            label(s,fonts.title(23),amount,color,cx,box.bottom+74,222)
    if box.bottom + (220 if gift is not None else 114) < 673:
        constellation(s,x,box.bottom+(167 if gift is not None else 68),eid,clock)


def finale(s, title, top, progress, clock, last):
    """The two sides stay outside the original scrolling text."""
    ink = GOLD if last else ICE
    for side in (-1,1):
        x = 640+side*534
        pygame.draw.line(s,DIM,(x,152),(x,556),1)
        for i in range(5):
            y = 152+i*101
            color = ink if progress*4 >= i else DIM
            pygame.draw.circle(s,DUSK,(x,y),11)
            pygame.draw.circle(s,color,(x,y),11,1)
            _star(s,x,y,8,color)
        y = 152+round(404*max(0,min(1,progress)))
        s.blit(_glow(ink),(x-65,y-65),special_flags=pygame.BLEND_RGB_ADD)
        pygame.draw.circle(s,WHITE,(x,y),3)
    if top>70:
        panel = pygame.Surface((860,90),pygame.SRCALPHA)
        menu_ui.panel(panel,(0,0,860,78),edge=ink,alpha=234)
        label(panel,fonts.title(26),title,ink,430,38,721)
        for x in (37,823):
            _star(panel,x,38,14+2*math.sin(clock*2),ink)
        panel.set_alpha(min(255,round((top-70)*4)))
        s.blit(panel,(210,14))
