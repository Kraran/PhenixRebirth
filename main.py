#!/usr/bin/env python3
"""Phenix Rebirth — entry point."""
import sys
import os

if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    _root = sys._MEIPASS
else:
    _root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_root, "src"))
sys.path.insert(0, _root)

os.environ.setdefault("SDL_HINT_RENDER_SCALE_QUALITY", "linear")
os.environ.setdefault("SDL_RENDER_VSYNC", "0")
os.environ.setdefault("SDL_HINT_RENDER_VSYNC", "0")

LOG = os.path.join(_root, "boot.log")

def _log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(msg + "\n")
    except Exception:
        pass
    print(msg, flush=True)


if __name__ == "__main__":
    try:
        with open(LOG, "w", encoding="utf-8") as f:
            f.write("boot start\n")
        _log("python " + sys.version.replace("\n", " "))
        smoke = "--smoke-test" in sys.argv
        if smoke:
            import tempfile
            os.environ["SDL_VIDEODRIVER"] = os.environ["SDL_AUDIODRIVER"] = "dummy"
            import settings
            scratch = tempfile.TemporaryDirectory(prefix="phenix_smoke_")
            settings.user_data_dir = lambda: scratch.name
        _log("import pygame...")
        import pygame
        _log("pygame " + pygame.version.ver)
        try:
            import intro
            intro.prewarm()            # ffmpeg starts on the intro while the game loads
        except Exception as e:
            _log("intro prewarm: %r" % (e,))
        _log("import Game...")
        from game import Game
        _log("Game imported")
        game = Game()
        if smoke:
            import time
            clip = intro.open_clip()
            if clip is None:
                raise RuntimeError("Missing intro video")
            try:
                deadline = time.monotonic() + 8
                while not clip.ready and not clip.failed and time.monotonic() < deadline:
                    time.sleep(.02)
                if not clip.ready:
                    raise RuntimeError("FFmpeg could not decode intro")
            finally:
                clip.close()
            game._intro_done = True
            game.dt = 1 / 60
            game.draw()
            game._begin_run()
            game.stage_transition = None
            game.update()
            game.draw()
            game.stage = 5
            game._setup_stage(5)
            game.stage_transition = None
            game.update()
            game.draw()
            if not game.boss_saucer or not game.boss_saucer.titane:
                raise RuntimeError("Missing Titane hull")
            _log("Smoke test OK: intro, menu, gameplay, Titane")
            pygame.quit()
            sys.exit(0)
        _log("Game() ok, run()")
        game.run()
        _log("run() returned")
        sys.exit(0)
    except SystemExit:
        raise
    except Exception:
        import traceback
        tb = traceback.format_exc()
        _log(tb)
        try:
            sys.stdout.flush()
            sys.stderr.flush()
        except Exception:
            pass
        if os.name == "nt" and "--smoke-test" not in sys.argv:
            try:
                input("\n[ERREUR] voir boot.log — Entree pour fermer...")
            except Exception:
                pass
        sys.exit(1)
