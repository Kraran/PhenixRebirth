"""Banking keeps the nose, aim and exhaust sockets attached to the hull."""
import pygame
import pytest

import engine_flame
import flight_fx
import wingman
from player import Player


@pytest.fixture(scope="module")
def pilot():
    pygame.init()
    pygame.display.set_mode((320,240))
    return Player(160,120)


def test_smooth_reversal_stop_and_frame_rate(pilot):
    samples = []
    for fps in (30,60,120):
        pilot.bank_angle = pilot._bank_rate = 0.
        pilot.x = 640.
        for _ in range(fps//5):
            pilot.update(1/fps,None,ai_move=1)
        samples.append(pilot.bank_angle)
        assert 0 < pilot.bank_angle < pilot.BANK_DEGREES
        pilot.update(1/fps,None,ai_move=-1)
        assert pilot.bank_angle > 0
        for _ in range(fps//4):
            pilot.update(1/fps,None,ai_move=-1)
        assert pilot.bank_angle < 0
        for _ in range(fps//2):
            pilot.update(1/fps,None,ai_move=0)
        assert pilot.roll == 0.
    assert max(samples)-min(samples) < 1e-5


@pytest.mark.parametrize("kind,tint", [("phoenix","gold"),("phoenix","blue"),("phoenix","argent"),
                                        ("shield","red"),("shield","green"),("shield","violet"),
                                        ("edf17","gold"),("phenix","blue")])
def test_roll_preserves_keel_and_all_jet_roots(pilot,kind,tint):
    ship = Player(160.9,120.8,kind,tint)
    if kind == "edf17":
        wingman.dress_edf17(ship)
    if kind == "phenix":
        ship.phenix_timer = 5.
    frame = ship.phenix_frames[0] if kind == "phenix" else ship.image
    bounds = ship.get_hitbox()
    for angle in (-19,-8,0,8,19):
        ship.bank_angle = angle
        hull = flight_fx.rolled(frame,ship.bank_model,ship.roll)
        cx,cy = hull.get_rect().center
        x,y = frame.get_rect().center
        assert hull.get_bounding_rect().width > 0
        for row in range(frame.get_height()):
            assert hull.get_at((cx,cy-y+row)).a == frame.get_at((x,row)).a
        for nx,ny in ship._engine_plan()[1]:
            u,v,_ = flight_fx.nozzle(ship.bank_model,ship.roll,nx,ny)
            assert hull.get_at((round(cx+u),round(cy+v)-3)).a > 90
        assert ship.get_hitbox() == bounds


def test_sacha_smoke_and_jets_share_projection(pilot,monkeypatch):
    game = type("Game", (), {"player":pilot})()
    w = wingman.Wingman(game)
    s = w.ship
    s.x,s.y = 152.9,120.7
    s.bank_angle = -16.
    s.invulnerable = 0.
    calls = []
    monkeypatch.setattr(engine_flame,"draw",lambda surf,kind,pal,x,y,*a,**kw: calls.append((x,y)))
    for picture in w.pictures:
        s.image = picture
        calls.clear()
        s.draw(pygame.Surface((320,240)))
        assert len(calls) == 2 and calls == w._nozzles()
