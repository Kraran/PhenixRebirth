"""Disk cache safety and exact pixel preservation across launches."""
import pygame
import pytest

import art_cache
import loading
import sounds
from test_smoke import run  # noqa: F401


@pytest.fixture
def store(tmp_path, monkeypatch):
    pygame.display.init()
    if not pygame.display.get_surface():
        pygame.display.set_mode((64, 64))
    monkeypatch.setattr(art_cache, "directory", lambda: tmp_path)
    return tmp_path


@pytest.mark.parametrize("alpha", [False, True])
def test_round_trip_and_corruption(store, alpha):
    made = []

    def make():
        made.append(True)
        frames = []
        for i in range(3):
            s = pygame.Surface((13 + i, 9), pygame.SRCALPHA if alpha else 0)
            s.fill((120, 27, 44, 0))
            s.set_at((i, 1), (255, 0, 99, 128))
            frames.append(s)
        return frames

    def read():
        return [(s.get_size(), pygame.image.tobytes(s, "RGBA" if alpha else "RGB"))
                for s in art_cache.sequence(("test", 1), 3, make, alpha=alpha)]

    original = read()
    assert read() == original and len(made) == 1
    entry, = store.glob("*.art")
    damaged = bytearray(entry.read_bytes())
    damaged[-1] ^= 1
    entry.write_bytes(damaged)
    assert read() == original and len(made) == 2
    assert read() == original and len(made) == 2
    entry.write_bytes(b"truncated")
    assert read() == original and len(made) == 3


def test_write_failure_is_optional(store, monkeypatch):
    def fail(*args):
        raise PermissionError
    monkeypatch.setattr(art_cache.os, "replace", fail)
    pic = pygame.Surface((32, 32))
    assert art_cache.picture("readonly", lambda: pic) is pic
    assert not list(store.iterdir())


def test_durations_only_probe_changed_files(store):
    audio = sounds.SoundManager.__new__(sounds.SoundManager)
    track = store / "track.ogg"
    track.write_bytes(b"a")
    audio._music_paths = {"track": str(track)}
    audio._music_durations = {}
    seen = []
    audio._probe_duration = lambda path: seen.append(path) or 42.5
    audio._load_durations()
    audio._music_durations.clear()
    audio._load_durations()
    assert audio.music_duration("track") == 42.5 and len(seen) == 1
    track.write_bytes(b"new")
    audio._load_durations()
    assert len(seen) == 2


def test_loading_does_not_redraw_recursively(store):
    class Window:
        def _flip_frame(self, *args):
            pass
    with loading.Loading(Window()) as bar:
        bar.draw = lambda p: bar.tick(force=True)
        bar.tick(force=True)
        assert bar.drawn == 1


def test_terrain_only_builds_requested_layers(monkeypatch):
    import lander_view
    requested = []
    monkeypatch.setattr(lander_view, "_texture", lambda style, size, seed: requested.append(size) or size)
    tiles = lander_view._TerrainTiles("rock")
    assert tiles[1] == tiles[1] == 768 and requested == [768]
    assert list(tiles) == [1024, 768] and requested == [768, 1024]


def test_cached_preview_skips_course_and_combat_prep(store, monkeypatch):
    import lander_view
    import scramble_view
    for view in (lander_view, scramble_view):
        monkeypatch.setattr(view, "_PREVIEWS", {})
        monkeypatch.setattr(view, "_make_preview", lambda style: pygame.Surface(view.PREVIEW_SIZE))
        view.preview("rock")
        view._PREVIEWS.clear()
        monkeypatch.setattr(view, "_make_preview", lambda style: pytest.fail("unnecessary preview rebuild"))
        assert view.preview("rock").get_size() == view.PREVIEW_SIZE


def test_soft_restart_keeps_read_only_art(run):
    game = run.game
    frames, ships = game.logo_frames, game.preview_ships
    game.__init__(soft=True)
    assert game.logo_frames is frames and game.preview_ships is ships
    assert game.logo_index == 0 and game.ship_anim_t == 0
