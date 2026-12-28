"""Instrumentation for the pilot archives. All coordinates use the 720p canvas."""
from functools import lru_cache
import math

import pygame

import bestiary_art
import menu_ui
import story_state as ss
import story_vn
from adventure_art import GOLD, ICE, MINT, label
from settings import asset_path


def corners(surface, rect, color, size=13):
    for x, dx in ((rect.left, 1), (rect.right - 1, -1)):
        for y, dy in ((rect.top, 1), (rect.bottom - 1, -1)):
            pygame.draw.lines(surface, color, False, [(x + dx*size, y), (x, y), (x, y + dy*size)], 2)


def diamond(surface, x, y, ink, radius=8):
    pygame.draw.polygon(surface, ink, [(x, y-radius), (x+radius, y), (x, y+radius), (x-radius, y)])
    pygame.draw.circle(surface, (6, 18, 30), (x, y), radius//2)
    pygame.draw.circle(surface, ink, (x, y), radius//4)


def slot(surface, r, info, selected):
    empty = info.get("status") == "missing"
    lost = info.get("fallen") or info.get("status") == "damaged"
    ink = (255, 108, 91) if lost else GOLD if selected else ICE
    menu_ui.panel(surface, r.inflate(-12, -12), edge=GOLD if selected else (55, 85, 118),
                  fill=(45, 31, 16) if selected else (6, 17, 34), alpha=225, edge_w=1)
    x, y = r.x + 52, r.centery
    for radius, color, width in ((36, ink, 2), (30, (10, 23, 42), 0)):
        pts = [(x + radius*math.sin(i*math.pi/3), y + radius*math.cos(i*math.pi/3)) for i in range(6)]
        pygame.draw.polygon(surface, color, pts, width)
    pygame.draw.line(surface, ink, (x+45, y-29), (x+45, y+29))
    if empty:
        x = r.right - 62
        for dx, dy in ((12, 0), (0, 12)):
            pygame.draw.line(surface, ink, (x-dx, y-dy), (x+dx, y+dy), 3)
    elif lost:
        for i in range(5):
            x = r.right - 320 + i*12
            pygame.draw.line(surface, ink, (x, y+10), (x+9, y-10), 5)
    else:
        for i in range(3):
            x = r.right - 322 + i*22
            pygame.draw.lines(surface, ink if i < info.get("act", 1) else (67, 74, 92),
                              False, [(x, y-14), (x+12, y), (x, y+14)], 5)


@lru_cache(maxsize=24)
def _slide(pic):
    try:
        return pygame.transform.smoothscale(pygame.image.load(asset_path("story", pic + ".jpg")), (224, 126))
    except (OSError, pygame.error):
        return None


def preview(surface, entry, mode, x, y):
    if entry.get("intro") or entry.get("scene"):
        slides = ss.intro_slides(mode) if entry.get("intro") else ss.scene_slides(entry["scene"], mode)
        pic = slides[0][0] if slides else None
    else:
        vn = story_vn.scene_of_film(entry["film"]) if entry.get("film") else entry.get("vn")
        pic = (story_vn.scene(vn) or {}).get("image") if vn else None
    image = _slide(pic) if pic else None
    r = pygame.Rect(x, y, 224, 126)
    pygame.draw.rect(surface, (4, 12, 24), r.inflate(10, 10))
    if image is not None:
        surface.blit(image, r)
    else:
        pygame.draw.circle(surface, ICE, r.center, 35, 2)
        pygame.draw.polygon(surface, GOLD, [(x+103, y+45), (x+130, y+63), (x+103, y+81)])
    for i in range(12):
        for cy in (y-4, r.bottom+1):
            pygame.draw.rect(surface, (92, 130, 156), (x+9+i*18, cy, 8, 3))
    corners(surface, r.inflate(14, 14), GOLD)


@lru_cache(maxsize=24)
def _icon(kind):
    img = bestiary_art.still(kind)
    return pygame.transform.smoothscale(img, img.get_rect().fit((0, 0, 34, 32)).size)


def row_icon(surface, row, entry, count, focus):
    icon = _icon(entry["id"])
    surface.blit(icon, icon.get_rect(center=(row.x+25, row.centery)))
    limits = ss.BEST_TIERS_BOSS if entry.get("boss") else ss.BEST_TIERS_COMMON
    for i, threshold in enumerate(limits):
        color = (8, 48, 57) if focus else GOLD if i == 4 else MINT
        pygame.draw.rect(surface, color if count >= threshold else (41, 106, 110) if focus else (20, 54, 60),
                         (row.x+50+i*25, row.centery+13, 21, 3))


@lru_cache(maxsize=3)
def _scope(size):
    w, h = size
    img = pygame.Surface(size)
    for y in range(h):
        k = 1 - abs(y-h/2)/(h/2)
        pygame.draw.line(img, (4, 14+int(21*k), 23+int(24*k)), (0, y), (w, y))
    for x in range(w//2 % 30, w, 30):
        pygame.draw.line(img, (12, 53, 65), (x, 0), (x, h))
    for y in range(h//2 % 30, h, 30):
        pygame.draw.line(img, (12, 53, 65), (0, y), (w, y))
    center = w//2, h//2
    for radius in (55, 78, 91):
        pygame.draw.circle(img, (28, 90, 100), center, radius, 1)
    for i in range(60):
        a = i*math.pi/30
        def point(r):
            return center[0]+math.cos(a)*r, center[1]+math.sin(a)*r
        pygame.draw.line(img, (54, 140, 150), point(89), point(80 if i%5 == 0 else 86))
    for x in (20, w-20):
        for i in range(-7, 8):
            y = h//2 + i*10
            pygame.draw.line(img, MINT if not i else (47, 101, 117), (x-4, y), (x+10 if i%3 == 0 else x+4, y))
    pygame.draw.rect(img, (31, 107, 124), img.get_rect(), 1)
    corners(img, img.get_rect(), ICE, 20)
    return img


def scan(surface, frame, time, boss=False):
    surface.blit(_scope(frame.size), frame)
    for i in range(3):
        a = time*0.65 + i*math.tau/3
        pygame.draw.arc(surface, GOLD if boss else MINT, pygame.Rect(0, 0, 158, 158).move(
            frame.centerx-79, frame.centery-79), a, a+0.67, 2)


def next_tier(surface, font, cx, y, count, boss):
    limits = ss.BEST_TIERS_BOSS if boss else ss.BEST_TIERS_COMMON
    goal = next(n for n in limits if n > count)
    label(surface, font, f"{count}  /  {goal}", ICE, cx, y, 350)
    for i in range(30):
        segment = pygame.Rect(cx-180+i*12, y+29, 9, 9)
        pygame.draw.rect(surface, (23, 61, 70), segment)
        segment.w = min(9, max(0, 270*count//goal - 9*i))
        if segment.w:
            pygame.draw.rect(surface, MINT, segment)
