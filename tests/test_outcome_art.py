import pygame

import i18n
import outcome_art
import story_state as ss
from story import StoryHub
from test_vn_endings import _state, TOTALS
from test_smoke import run  # noqa: F401


def test_salvage_is_separate_from_score_and_capped():
    hub = StoryHub()
    hub.state = ss.create_slot(1, "NOVA", "normal")
    ss.jump_to_act2(hub.state)
    ss.jump_to_act3(hub.state)
    ss.choose_act3_ship(hub.state, "shield")
    hub.state["credits"] = ss.CREDITS_MAX-1200
    hub.apply_result("bonus_wreck_phenix", 700, True)
    assert hub.report.score == 700
    assert hub.report.result["reward"] == 5000
    assert hub.report.after-hub.report.before == 1200
    hub.apply_result("bonus_wreck_phenix", 700, True)
    assert "reward" not in hub.report.result
    assert hub.report.before == hub.report.after == ss.CREDITS_MAX


def test_donation_shows_actual_credit_change_only_once():
    hub = StoryHub()
    hub.state = _state(TOTALS[20])
    hub.state["credits"] = ss.CREDITS_MAX-300
    hub.start_vn_ending()
    assert hub.vn_credit_delta == 300
    hub.start_vn_ending()
    assert hub.vn_credit_delta is None


def test_map_report_gives_way_to_planet_on_navigation(run, monkeypatch):
    from test_phobos_ui import _hub
    g = run.game
    hub = _hub(g)
    hub.apply_result("raid_deimos", 850, False)
    assert hub.report.after < hub.report.before
    calls = []
    real = outcome_art.report

    def spy(*args):
        calls.append(True)
        real(*args)

    monkeypatch.setattr(outcome_art, "report", spy)
    surf = pygame.Surface((1280,720))
    hub.draw(surf,g.font,g.medium_font,g.font)
    hub.nav_v(1)
    hub.draw(surf,g.font,g.medium_font,g.font)
    assert calls == [True]


def test_translated_reports_fit_in_side_panel(run):
    hub = StoryHub()
    hub.state = ss.create_slot(1, "NOVA", "normal")
    hub.apply_result("ch1_sortie", 1100, True, loot="genesis")
    before = i18n.get_lang()
    try:
        for code in i18n.LANG_CODES:
            i18n.set_lang(code)
            canvas = pygame.Surface((1280,720),pygame.SRCALPHA)
            outcome_art.report(canvas,hub.report,0.5,ss.CREDITS_MAX)
            assert pygame.Rect(840,102,348,500).contains(canvas.get_bounding_rect())
    finally:
        i18n.set_lang(before)
