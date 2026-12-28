"""Flight notices remain cosmetic and fit the space left by the Raid wall."""
import random
from types import SimpleNamespace

import pygame

import i18n
import stage_fx
from test_smoke import run  # noqa: F401


def test_raid_and_flight_notices_fit_and_preserve_random_state(run):
    game = run.game
    game.game_surface = pygame.Surface((1280,720), pygame.SRCALPHA)
    state = random.getstate()
    for label in i18n.T["scramble_arena"].values():
        game.game_surface.fill((0,0,0,0))
        stage_fx.notice(game,label,stage_fx.RED,210,.5,3,bounds=(92,886))
        rect = game.game_surface.get_bounding_rect()
        assert 92 <= rect.left < rect.right <= 886
    for key in ("boss_alert","boss_defeated","mission_complete","wave_complete","stage_complete"):
        for lang in i18n.LANG_CODES:
            label = i18n.T[key][lang]
            assert stage_fx.fonts.title(40).size(label)[0] < 900
    stage_fx._warp(game.game_surface,.5)
    assert random.getstate() == state


def test_notices_follow_mission_waves_and_actual_saucer(monkeypatch):
    seen = []
    monkeypatch.setattr(stage_fx, "notice", lambda game,label,*args: seen.append(label))
    monkeypatch.setattr(stage_fx, "_warp", lambda *args: None)
    g = SimpleNamespace(formation=None, adventure=dict(waves=[4,5],wave_i=0),
                        stage_transition="arrive", _entry_age=.3, boss_saucer=None,
                        cheat_msg_timer=0, game_surface=None, transition_timer=.5)
    stage_fx.draw(g)
    g.stage_transition = "fly_up"
    stage_fx.draw(g)
    g.stage_transition = "arrive"
    g.boss_saucer = object()
    g.adventure["wave_i"] = 1
    g.cheat_msg_timer, g.cheat_msg = 1., "1UP"
    stage_fx.draw(g)
    g.stage_transition = "fly_up"
    g._boss_departure = True
    stage_fx.draw(g)
    assert seen == [i18n.t("story_wave_n").format(n=1,m=2), i18n.t("wave_complete"), i18n.t("boss_alert")]


def test_pause_freezes_arrival_and_flight_resumes_without_waiting(run):
    g = run.game
    g._begin_run()
    run.frames(30)
    assert g.stage_transition is None and 0 < g._entry_age < 1
    g._toggle_pause()
    age = g._entry_age
    run.frames(5)
    assert g.paused and g._entry_age == age
    g._toggle_pause()
    run.frames(75)
    assert g._entry_age is None
