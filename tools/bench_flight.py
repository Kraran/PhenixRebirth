"""Run python tools/bench_flight.py results.csv [--paced | --display] from the repository root."""
import csv
import random
import sys
import time
import gc
import os
import tempfile
from pathlib import Path

display = "--display" in sys.argv
os.environ["SDL_AUDIODRIVER"] = "dummy"
if not display:
    os.environ["SDL_VIDEODRIVER"] = "dummy"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import settings
_temp = tempfile.TemporaryDirectory()
settings.user_data_dir = lambda: _temp.name

import pygame
from user_settings import save_user_settings
from pacing import FramePacer
import numpy as np
from game import Game
from ship_blast import ShipBlast

clock = time.perf_counter_ns


def measure(path):
    save_user_settings({"fps_cap": 60, "display_mode": "fullscreen", "language": "fr"})
    random.seed(48)
    g = Game()
    g._intro_done = True
    g.fade_phase = None
    g._begin_run()
    g.stage_transition = None
    g.player.y = 620
    g.player.infinite_lives = True
    g.input_grace = 0
    present = g._flip_frame
    def flip(*args, **kwargs):
        nonlocal render_end
        render_end = clock()
        return present(*args, **kwargs)
    g._flip_frame = flip
    print(pygame.display.get_driver(), pygame.display.get_desktop_sizes(), g.screen.get_size(), g._gpu_backend, g.panel_hz, flush=True)
    data = []
    pacer = FramePacer() if display or "--paced" in sys.argv else None
    last = None

    def wait_ready():
        nonlocal waited
        before = clock()
        pacer.wait(60)
        waited = clock() - before

    for stage in range(1, 6):
        g.stage = min(stage, 4)
        g.formation.spawn_stage(g.stage)
        for i in range(330):
            collections = sum(s["collections"] for s in gc.get_stats())
            g.dt = 1/60
            waited = 0
            start = clock()
            if pacer:
                if display and (pygame.event.peek(pygame.QUIT) or pygame.key.get_pressed()[pygame.K_ESCAPE]):
                    return
                g.handle_events()
            if stage == 5 and i in (35, 185):
                for j in range(2):
                    blast = ShipBlast(g.player, rng=random.Random(i+j))
                    blast.x, blast.y = 535+j*210, 360
                    g.explosions.append(blast)
            g.update()
            update_end = render_end = clock()
            g.draw(wait_ready if pacer else None)
            end = clock()
            data.append([stage, i, (update_end-start)/1e6, (render_end-update_end-waited)/1e6,
                         (end-render_end)/1e6, (end-start-waited)/1e6,
                         sum(isinstance(e, ShipBlast) for e in g.explosions),
                         sum(s["collections"] for s in gc.get_stats())-collections,
                         (end-last)/1e6 if last else 0, waited/1e6])
            last = end
        a = np.array(data[-300:])[:,5]
        print(stage, np.round(np.percentile(a, [50,95,99,100]), 2), int(sum(a>1000/60)), flush=True)
    g._close_cabinet()
    with open(path, "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow("stage frame update render present total blasts gc interval wait".split())
        writer.writerows(data)


if __name__ == "__main__":
    try:
        measure(sys.argv[1])
    finally:
        pygame.quit()
