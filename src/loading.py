"""The loading bar: at the start of the game and at the launch of a mission of the Adventure.

Everything stays on the main thread. A loading is a list of steps, each with the share of the bar it fills (from what each one
costs, measured); the heavy loops of the game call `report()` now and then (fire_death.frames, the textures of the Lander, the
sounds...): while a loading is on, that redraws the bar (at most ~30 times a second) and keeps the window alive (the events are
pumped), else it costs nothing. Inside a step the bar moves on towards the end of the step, more and more slowly, so it never
stops while the work goes on and never jumps past it.

A mission that is ready at once shows nothing: the bar only appears after `delay` seconds.
"""
import math
import threading
import time

import pygame

from errlog import log_exc
from settings import BASE_HEIGHT, BASE_WIDTH

FRAME = 1.0 / 30.0             # the bar is redrawn at most this often
BAR_W, BAR_H = 560, 16

_active = None


def report():
    """Called from a heavy loop: the bar moves on (when a loading is on screen). From another thread (the warm-ups of the
    Lander and of Scramble): nothing, only the main thread draws."""
    if _active is not None and threading.current_thread() is threading.main_thread():
        _active.tick()


def active():
    return _active


class Loading:
    """`with Loading(game, style, title) as ld: ld.step(share, fn, expect)...` - see the module."""

    def __init__(self, game, style="arcade", title=None, delay=0.0, lang=None):
        self.game = game
        self.style = style                      # "arcade" (the start of the game) or "adventure" (a mission)
        self.title = title
        self.delay = float(delay)
        self.lang = lang
        self.start = time.perf_counter()
        self.done = 0.0                         # share of the bar of the steps finished
        self.span = (0.0, 0.0)                  # the step running: from, to
        self.step_t0 = self.start
        self.expect = 1.0
        self.shown = 0.0                        # what the bar shows (never goes back)
        self.last = 0.0
        self.drawn = 0
        self._drawing = False

    def __enter__(self):
        global _active
        self._outer = _active
        _active = self
        return self

    def __exit__(self, *exc):
        global _active
        if exc[0] is None and self.drawn:
            self.span = (1.0, 1.0)
            self.done = 1.0
            self.tick(force=True)               # (the full bar, a last time)
        _active = self._outer
        if self.drawn:
            self._drop_inputs()
        return False

    def step(self, share, fn, expect=1.0):
        """Run `fn` while the bar goes from where it is to `share` further; `expect`: about how long it takes (seconds)."""
        a = self.done
        b = min(1.0, a + max(0.0, share))
        self.span = (a, b)
        self.step_t0 = time.perf_counter()
        self.expect = max(0.05, float(expect))
        self.tick(force=True)
        try:
            return fn()
        finally:
            self.done = b
            self.span = (b, b)
            self.tick()

    def progress(self):
        a, b = self.span
        k = 1.0 - math.exp(-(time.perf_counter() - self.step_t0) / self.expect)      # 0 -> 1, slower and slower
        self.shown = max(self.shown, min(b, a + (b - a) * 0.92 * k), self.done)
        return self.shown

    def tick(self, force=False):
        now = time.perf_counter()
        if self._drawing or now - self.start < self.delay:
            return
        if not force and now - self.last < FRAME:
            return
        self.last = now
        self._drawing = True
        try:
            pygame.event.pump()                 # (the window stays alive)
            self.draw(self.progress())
            self.game._flip_frame(0, 0)
            self.drawn += 1
        except Exception:
            log_exc("loading.tick")
        finally:
            # A slow present (especially with vsync) must leave time for actual loading.
            self.last = max(self.last, time.perf_counter() - FRAME / 2)
            self._drawing = False

    def _drop_inputs(self):
        """The keys and buttons pressed while it loaded are not played afterwards (closing the window is kept)."""
        try:
            pygame.event.clear((pygame.KEYDOWN, pygame.KEYUP, pygame.JOYBUTTONDOWN, pygame.JOYBUTTONUP,
                                pygame.JOYHATMOTION, pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP))
        except Exception:
            log_exc("loading._drop_inputs")

    # --- the picture
    def _label(self):
        import i18n
        if self.lang and i18n.get_lang() != self.lang:
            i18n.set_lang(self.lang)
        return i18n.t("loading")

    def draw(self, p):
        surface = self.game.game_surface
        if self.style == "adventure":
            draw_adventure(surface, self.title, self._label(), p, time.perf_counter() - self.start)
        else:
            frames = getattr(self.game, "logo_frames", None) or []
            t = time.perf_counter() - self.start
            logo = frames[int(t * 12) % len(frames)] if frames else None          # (the animated logo, once it is loaded)
            draw_arcade(surface, logo, self._label(), p, t)


def _bar_rect():
    return pygame.Rect((BASE_WIDTH - BAR_W) // 2, BASE_HEIGHT // 2 + 70, BAR_W, BAR_H)


def draw_arcade(surface, logo, label, p, t):
    import launch_art
    launch_art.orbit(surface, t, logo)
    launch_art.console(surface, _bar_rect(), label, None, p, t, launch_art.GOLD)


def draw_adventure(surface, title, label, p, t):
    import launch_art
    import phobos_ui
    bg = phobos_ui.backdrop("hangar")
    if bg is not None:
        surface.blit(bg, (0, 0))
    else:
        surface.fill((10, 12, 16))
    launch_art.console(surface, _bar_rect(), label, title, p, t, launch_art.MINT)
