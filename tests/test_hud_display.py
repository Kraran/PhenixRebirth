"""HUD rendering at the edges, including high counts and the two-player layouts."""
from types import SimpleNamespace

import pygame
import pytest

import hud_display
import hud_gauge
from game import Game
from text_cache import TextCache


@pytest.fixture
def hud():
    pygame.font.init()
    ship = SimpleNamespace(phenix_gauge=2.75, is_phenix=False, phenix_cooldown=0,
                           palette="gold", engine_time=1., can_activate_phenix=lambda: False)
    return SimpleNamespace(game_surface=pygame.Surface((1280,720)), text_cache=TextCache(),
                           player=ship, life_icon=pygame.Surface((17,22), pygame.SRCALPHA),
                           life_flash_timer=0., bosses_defeated=0, format_score=Game.format_score,
                           _palette_score_color=lambda pal,bright=True: (255,190,40))


@pytest.mark.parametrize("right", [True, False])
def test_gauge_leaves_the_playfield_clear_and_draws_fractional_charge(hud, right):
    gx = 1248 if right else 18
    hud_gauge.draw_phenix_gauge(hud, gx=gx)
    pixels = pygame.surfarray.array3d(hud.game_surface)
    assert not pixels[140:1140].any()
    assert not pixels[0].any() and not pixels[-1].any()
    assert pixels[gx+7, 112+7*13, 0] < 60
    assert pixels[gx+7, 112+7*13+6, 0] > 170
    assert hud.player.phenix_gauge == 2.75


@pytest.mark.parametrize("two", [True, False])
def test_long_titles_and_scores_stay_separate(hud, two):
    hud.bosses_defeated = 9
    hud._draw_boss_flag = lambda *a, **k: None
    hud_display.stage(hud, "Extra long mission title " * 4, two)
    before = pygame.surfarray.array3d(hud.game_surface).any(axis=2)
    hud.game_surface.fill((0,0,0))
    for player in ((1,2) if two else (None,)):
        hud_display._score(hud, 123456789012, "gold", player)
    after = pygame.surfarray.array3d(hud.game_surface).any(axis=2)
    assert before.any() and after.any() and not (before & after).any()


def test_large_life_count_stays_under_the_score(hud):
    hud.player.lives = 99
    hud.player.infinite_lives = False
    hud_display.lives(hud)
    pixels = pygame.surfarray.array3d(hud.game_surface)
    assert not pixels[:540].any() and not pixels[740:].any()
    assert pixels[540:740,46:74].any()

