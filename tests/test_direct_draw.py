"""Direct drawing on the screen (SCALED path): same pixels, canvas always restored."""
import random

import pygame
import pytest

from game import Game

FLAGS = pygame.DOUBLEBUF | pygame.HWSURFACE


def _scaled_game(seed=3):
    random.seed(seed)
    g = Game()
    g._intro_done = True
    g.fade_phase = None
    size = g.game_surface.get_size()
    pygame.display.set_mode(size, FLAGS)  # the dummy driver brings the 1st window back to 1024x768
    g.screen = pygame.display.set_mode(size, FLAGS)
    g.display_mode = "fullscreen"
    g._gpu.bind(True)
    g._gpu_backend = "scaled"
    g._present_size = None
    g._invalidate_present_cache()
    g._layout_viewport()
    return g


def _screen(g):
    return pygame.image.tobytes(g.screen, "RGB")


def _frames(direct, n=25):
    g = _scaled_game()
    if not direct:
        g._direct_draw_ok = lambda: False
    used = []
    orig = g._draw_canvas

    def spy():
        used.append(g.game_surface is g.screen)
        return orig()

    g._draw_canvas = spy
    out = []
    for _ in range(n):
        g.draw()
        out.append(_screen(g))
    return out, used


def test_memes_pixels_que_la_copie():
    # one display per process: the two parts are played one after the other
    direct, used_d = _frames(True)
    copie, used_c = _frames(False)
    # 1re image : la mise en page n'est pas encore faite, on passe par la copie (prudence)
    assert used_d[0] is False and all(used_d[1:]), "direct drawing was not used"
    assert not any(used_c)
    for i, (x, y) in enumerate(zip(direct, copie)):
        assert x == y, "frame %d is different" % i


def test_canevas_restaure_et_secousse_sans_direct():
    g = _scaled_game()
    canvas = g.game_surface
    seen = []
    orig = g._draw_canvas

    def spy():
        seen.append(g.game_surface is g.screen)
        return orig()

    g._draw_canvas = spy
    g.draw()
    g.draw()
    assert g.game_surface is canvas and g._direct_restore is None
    g.started = True
    g.shake_amount = 5
    g.draw()
    assert seen == [False, True, False]  # shake: it goes through the canvas and the shifted copy
    assert g.game_surface is canvas


def test_canevas_restaure_meme_si_le_dessin_plante():
    g = _scaled_game()
    canvas = g.game_surface
    g.draw()  # 1re image : mise en page

    def boom():
        raise RuntimeError("boom")

    g._draw_canvas = boom
    with pytest.raises(RuntimeError):
        g.draw()
    assert g._direct_draw_ok()  # it really was a direct drawing that crashed
    assert g.game_surface is canvas and g._direct_restore is None


def test_lignes_de_balayage_pas_reconstruites():
    g = _scaled_game()
    g.scanlines = 2
    g.draw()
    overlay = g._scanline_surf
    assert overlay is not None
    g.draw()
    g.started = True
    g.shake_amount = 5
    g.draw()           # image avec secousse (chemin canevas)
    g.shake_amount = 0
    g.draw()           # retour au dessin direct
    assert g._scanline_surf is overlay


def test_wide_direct_and_copied_playfield_match():
    g = _scaled_game()
    g.screen = pygame.display.set_mode((1707, 720), FLAGS)
    g.bezel_style = "blue"
    g.bezel_motion = False
    g._load_bezel_images()
    g._layout_viewport()
    g._present_size = g.screen.get_size()
    g.started = True
    g.shake_amount = 0
    canvas = g.game_surface
    assert g.bezel_active and g._direct_draw_ok()
    events = []

    def paint():
        events.append("draw")
        g.game_surface.fill((23, 45, 80))
        pygame.draw.circle(g.game_surface, (222, 125, 19), (640, 360), 250)
        return 0, 0

    g._draw_canvas = paint
    g.draw(lambda: events.append("ready"))
    assert events == ["draw", "ready"] and g.game_surface is canvas
    direct = _screen(g)
    g.screen.fill((240, 16, 200))
    g._direct_draw_ok = lambda: False
    g.draw()
    assert _screen(g) == direct
    for shake in ((-12, 6), (7, -13), (0, 2), (-3, 0)):
        expected = pygame.Surface(canvas.get_size(), 0, canvas)
        expected.fill((0, 0, 0))
        expected.blit(canvas, shake)
        g._flip_frame(*shake)
        assert pygame.image.tobytes(g.screen.subsurface(g.view_rect), "RGB") == pygame.image.tobytes(expected, "RGB")


def test_echec_du_flip_direct_recopie_ecran(monkeypatch):
    g = _scaled_game()
    g.draw()
    monkeypatch.setattr(g._gpu, "present_direct", lambda: False)
    g.game_surface.fill((1, 2, 3))   # stale canvas
    g.screen.fill((200, 100, 50))
    g._flip_frame(0, 0, True)
    assert g.game_surface.get_at((5, 5))[:3] == (200, 100, 50)
