"""Short flight notices. All animation uses simulation time, with no random draws."""
import math
from functools import lru_cache

import pygame

import announce
import fonts
from galaga import WAVE_PAUSE
from i18n import t
from settings import BASE_WIDTH, stage_content

BLUE = (85, 211, 255)
RED = (255, 88, 59)
GREEN = (83, 255, 174)
GOLD = (255, 208, 83)
CX = BASE_WIDTH // 2


def _badge(surf, x, y, color):
    if color == RED:
        pygame.draw.lines(surf, color, True, [(x,y-21),(x+22,y+17),(x-22,y+17)],3)
        pygame.draw.line(surf, (255,222,174), (x,y-7),(x,y+4),4)
        pygame.draw.circle(surf, (255,222,174), (x,y+10),2)
    elif color == GREEN:
        pygame.draw.circle(surf, color, (x,y),20,2)
        pygame.draw.lines(surf, GOLD, False, [(x-11,y),(x-3,y+8),(x+12,y-8)],4)
    else:
        for i in range(3):
            dy = y+12-i*11
            pygame.draw.lines(surf, announce.shade(color, .45+i*.27), False,
                              [(x-17,dy+5),(x,dy-5),(x+17,dy+5)],3)


@lru_cache(maxsize=24)
def _frame(width, color):
    panel = pygame.Surface((width,92),pygame.SRCALPHA)
    announce.metal(panel, color)
    _badge(panel, 48, 46, color)
    pygame.draw.line(panel, announce.shade(color,.5),(88,20),(88,72))
    return panel


def notice(game, label, color, y, age, duration, step=0, total=0, *, bounds=(0, BASE_WIDTH)):
    """Keep both the caption and its wings inside the unobstructed part of the arena."""
    if age <= 0 or age >= duration:
        return
    fade = min(1.,age/.16,(duration-age)/.26)
    left, right = bounds
    available = right-left
    limit = min(900, available-300)
    for font in (fonts.title(40), game.medium_font, game.font):
        if font.size(label)[0] <= limit:
            break
    img = game._txt(font, label, announce.mix(color, (255,255,255),.68))
    if img.get_width() > limit:
        img = pygame.transform.smoothscale_by(img, limit/img.get_width())
    w = max(386, img.get_width()+150)
    span = min(172, (available-w)//2)
    layer = pygame.Surface((w+span*2,136),pygame.SRCALPHA)
    layer.blit(_frame(w,color), (span,22))
    layer.blit(img, img.get_rect(center=(span+w//2+34,68)))
    for side in (-1,1):
        x = span if side == -1 else span+w-1
        length = int(span*fade)
        for i in range(3):
            a = x+side*7
            b = x+side*max(8,int(length*(.98-.24*i)))
            dy = 53+i*14
            tip = dy-19+i*7
            ink = GOLD if color == GREEN else color
            k = .80+.19*math.cos(age*7-i*.8)
            pygame.draw.polygon(layer, announce.shade(ink,.46)+(202,),
                                [(a,dy),(b,tip),(b-side*14,tip+9),(a,dy+9)])
            pygame.draw.line(layer, announce.shade(ink,k),(a,dy),(b,tip),2)
        if color == RED:
            for i in range(5):
                a = x+side*(20+i*15)
                pygame.draw.line(layer, (255,143,69),(a,101),(a+side*7,92),3)
    if 1 <= step <= total <= 12:
        for i in range(total):
            x = layer.get_width()//2 + (2*i-total+1)*16
            ink = GOLD if i+1 == step else (color if i+1 < step else (66,92,118))
            pygame.draw.polygon(layer, ink, [(x-12,121),(x+12,121),(x+8,127),(x-16,127)])
    # A glint travels on the top rail without washing out the letters.
    x = span+20+int((w-40)*min(1.,age/.85))
    pygame.draw.line(layer, (255,251,210),(x-13,22),(x+13,22),3)
    layer.set_alpha(round(255*fade))
    game.game_surface.blit(layer, layer.get_rect(center=((right+left)//2,y+int(14*(1-fade)))))


def _warp(surf, age):
    """Stretch stars out from the vanishing point while the ship climbs."""
    force = min(1., max(0.,age)*1.3)
    for i in range(106):
        angle = i*2.39996
        u = (i*.75488 + age*(.48+.035*(i%9)))%1
        dx,dy = math.cos(angle)*840,math.sin(angle)*555
        r = .11+.9*u*u
        tail = r-.16*u*force
        light = force*u*(1-u)*4.0
        ink = announce.shade((115,198,255) if i%7 else (255,191,85), light)
        pygame.draw.aaline(surf, ink, (CX+dx*tail,310+dy*tail),(CX+dx*r,310+dy*r))


def draw(game):
    phase = game.stage_transition
    adv = getattr(game, "adventure", None) or {}
    form = game.formation
    # Extra lives and achievements keep their own central lane.
    lane = 484 if game.cheat_msg_timer > 0 and game.cheat_msg else 430
    waves = adv.get("waves") or []
    n = int(adv.get("wave_i",0)) + 1
    if phase == "fly_up":
        _warp(game.game_surface, game.transition_timer)
        if getattr(game, "_boss_departure", False) or adv.get("escort"):
            return
        final = adv and not adv.get("endless") and n >= len(waves)
        key = "mission_complete" if final else "wave_complete" if waves and not adv.get("endless") else "stage_complete"
        notice(game, t(key), GREEN, 175, game.transition_timer, .96)
        if final and .12 < game.transition_timer < .96:
            age = game.transition_timer
            value = f"{game.score:,}".replace(",", " ")
            score = game._txt(fonts.text(24), f"{t('your_score')}   {value} PTS", GOLD)
            strip = pygame.Surface((score.get_width()+72,46), pygame.SRCALPHA)
            announce.metal(strip, GOLD)
            strip.blit(score, score.get_rect(center=strip.get_rect().center))
            strip.set_alpha(round(255*min(1,(age-.12)/.12,(.96-age)/.26)))
            game.game_surface.blit(strip,strip.get_rect(center=(CX,254)))
    elif adv.get("galaga"):
        if not form.chains and form.wave < form.waves:
            duration = WAVE_PAUSE
            notice(game, t("story_wave_n").format(n=form.wave+1,m=form.waves), BLUE,
                    lane, duration-form.pause, duration, form.wave+1, form.waves)
    elif getattr(game, "_entry_age", None) is not None:
        age = game._entry_age
        if game.boss_saucer is not None:
            notice(game,t("boss_alert"),RED,484,age,1.58)
        elif waves and not adv.get("endless") and (not adv.get("swarm") or adv.get("swarm_kinds")):
            notice(game,t("story_wave_n").format(n=n,m=len(waves)),BLUE,lane,age,1.29,n,len(waves))
        elif not adv or adv.get("endless") or adv.get("invaders"):
            number = game._announced_level()
            notice(game,t("story_level").format(n=f"{number:02d}"),BLUE,lane,age,1.29,stage_content(number),5)
