"""Fit the orbital mission list and keep instruments in their own docking bay."""
import random

import pygame

import adventure_art
import i18n
import story
import story_state as ss
from test_smoke import run  # noqa: F401


def test_all_mission_descriptions_fit_beside_the_plot(run):
    hub = run.game.story
    before = i18n.get_lang()
    try:
        for code in i18n.LANG_CODES:
            i18n.set_lang(code)
            for mission in ss.MISSIONS:
                text = story.mission_blurb(mission)
                lines = hub._map_note_lines(text, 650)
                assert " ".join(lines).split() == text.split(), (code, mission["id"])
                assert all(hub._note_font().size(line)[0] <= 650 for line in lines)
    finally:
        i18n.set_lang(before)


def test_paint_and_hangar_scales_stay_inside_the_frame():
    surface = pygame.Surface((640,320), pygame.SRCALPHA)
    for w in (300,440):
        area = pygame.Rect(60,40,w,158)
        surface.fill((0,0,0,0))
        for frame in range(90):
            adventure_art.dock(surface,area,True,frame/30)
        assert area.contains(surface.get_bounding_rect())


def test_chart_preserves_game_random_state(run):
    before = random.getstate()
    adventure_art.plot(run.game.game_surface,ss.mission_by_id("sentinelle_2"),11,31,
                       "Saturne","3", "play", .5)
    assert random.getstate() == before
