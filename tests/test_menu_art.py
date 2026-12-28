"""Presentation of the two ship cards in the classic menus."""
import fonts
import i18n
import menu_art
import pygame
from game import Game


def test_menu_planet_hides_the_sky():
    for title, top in [(True,274), (False,493)]:
        horizon = menu_art.horizon(title)
        assert horizon.get_at((640,top)).a == 255
        assert horizon.get_at((640,719)).a == 255
        assert horizon.get_at((640,0)).a < 255


def test_logo_animation_has_clear_vertical_margins():
    game = Game()
    assert game.logo_frames
    for frame in game.logo_frames:
        box = frame.get_bounding_rect()
        assert 0 < box.top < box.bottom < frame.get_height()
    game.running = False


def test_ability_labels_fit_between_card_margins():
    game = Game()
    try:
        for key in ("ability_phoenix", "ability_shield"):
            for lang in i18n.LANG_CODES:
                label = i18n.T[key][lang]
                assert fonts.text(20).size(label)[0] <= 366, (lang, label)
    finally:
        game.running = False


def test_coop_color_choices_and_confirmed_hulls(monkeypatch):
    game = Game()
    game.play_mode = "coop"
    game.ship_id = "phoenix"
    game.phoenix_tint = "gold"
    game._open_ship_select(2)
    game.ship_select_index = 1
    game.shield_tint_p2 = "violet"
    cards = []

    def observe(surface, cx, cy, available, tint, active):
        cards.append((available, tint, active))

    monkeypatch.setattr(menu_art, "swatches", observe)
    game._draw_ship_select(game.game_surface)
    assert "gold" not in cards[0][0]
    assert cards[1] == (["red", "green", "violet"], "violet", True)
    cards.clear()
    game.ship_select_locked = True
    game._draw_ship_select(game.game_surface)
    assert [(tint, active) for _, tint, active in cards] == [("gold", True), ("violet", True)]
    game.running = False
