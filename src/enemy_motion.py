"""Shared pose banks. The animation clock runs in game time, independently of display Hz."""
import math
from functools import lru_cache

import pygame
from settings import asset_path

STEPS = 20


@lru_cache(None)
def rows(name, count, height=1):
    try:
        sheet = pygame.image.load(asset_path("sprites", "motion", name + ".png"))
        if pygame.display.get_surface():
            sheet = sheet.convert_alpha()
    except (OSError, pygame.error):
        return ()
    w, h = sheet.get_width() // count, sheet.get_height() // height
    return tuple(tuple(sheet.subsurface((i*w, j*h, w, h)) for i in range(count)) for j in range(height))


def index(strokes):
    return STEPS - abs(round(strokes * STEPS) % (2 * STEPS) - STEPS)


@lru_cache(None)
def birds(stage, rotate=False):
    bank = rows(f"bird{stage}", STEPS + 1, 2)
    if not bank:
        return ()
    poses = bank[0] + bank[1]
    if rotate:
        return tuple(pygame.transform.rotate(pic, -90) for pic in poses)
    return poses


def bird_index(strokes, glow):
    return index(strokes) + (STEPS + 1 if glow else 0)


@lru_cache(None)
def wings(stage):
    bank = rows(f"garg{stage}", STEPS + 1)
    if not bank:
        return ()
    # The stroke is already in the sprite. Moving its origin would slide the shoulder.
    return tuple((left, pygame.transform.flip(left, True, False), 0) for left in bank[0])


def wing_overlap(wing):
    # The 56 px rig extends 5 px under the torso beyond the 51 px key artwork.
    return 11 if wing.get_width() == 56 else 6


def wing_index(angle):
    return index(angle / math.pi - .5)


def core(keys):
    bank = rows("core", 32)
    if not bank or len(keys) != 4:
        return keys
    poses = list(bank[0])
    poses[::8] = keys
    return poses
