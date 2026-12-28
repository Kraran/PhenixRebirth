import pygame

import dialogue_art
import i18n
import story_vn
from test_smoke import run  # noqa: F401
from test_phobos_ui import _hub


def test_light_follows_scroll_without_changing_original():
    source = pygame.Surface((1280,720))
    source.fill((80,80,80))
    canvas = source.copy()
    dialogue_art.light_scene(canvas, source, 405, 980)
    assert canvas.get_at((640,150))[0] > 80
    assert canvas.get_at((640,405))[0] == 80
    assert source.get_at((640,150))[0] == 80


def test_answers_clear_portraits_and_footer(run, monkeypatch):
    game = run.game
    hub = _hub(game)
    rows = []
    real = dialogue_art.choice

    def record(surface, rect, number, active, review):
        rows.append(rect)
        real(surface, rect, number, active, review)

    monkeypatch.setattr(dialogue_art, "choice", record)
    previous = i18n.get_lang()
    try:
        for sid in story_vn.VN_ORDER:
            hub.start_vn(sid)
            name = story_vn.scene(sid)["image"]
            x, y, size = dialogue_art.PORTRAITS[name]
            face = pygame.Rect(0,0,size*0.7,size*0.7)
            face.center = (x+dialogue_art.OFFSETS.get(name,0),y)
            for lang in i18n.LANG_CODES:
                i18n.set_lang(lang)
                hub.vn_t = 999
                hub.vn_page = len(hub.vn_pages())-1
                rows.clear()
                hub.draw(game.game_surface,game.font,game.medium_font,game.font,body=game.read_font)
                assert len(rows) == 4
                assert rows[-1].bottom < 670, (sid,lang,rows)
                assert all(a.bottom < b.top for a,b in zip(rows,rows[1:]))
                assert all(not face.colliderect(r) for r in rows), (sid,lang,face,rows)
    finally:
        i18n.set_lang(previous)
