"""Bastion's two defences, level tuning and destruction."""
import pytest

import scramble as sc
import scramble_base as sb
from test_scramble import _arena


@pytest.mark.parametrize("level,speed", enumerate((40, -50, 60, -70, 80), 1))
def test_belt_speed_and_seam(level, speed):
    base = sc.ScrambleFormation("rock", 2, level=level).base
    belt = base.belt
    assert base.back < belt.x < base.panel_x < base.boss.x
    belt.move(1)
    assert belt.offset == pytest.approx(speed % belt.height)
    belt.move(16 / abs(speed))
    first = belt.at(belt.top + 1)
    assert first is belt.at(belt.top + belt.height - 1)
    first[0].alive = False
    belt.move((belt.height + 16) / abs(speed))
    assert belt.at(belt.top + 1) is first and not first[0].alive


@pytest.mark.parametrize("loop,speed", [(1, 40), (2, -50), (3, 60), (4, -70), (5, 80), (8, 80)])
def test_endless_uses_displayed_course(loop, speed):
    base = sc.ScrambleFormation("rock", 2, endless=True, loop=loop).base
    assert base.belt.speed == speed


def test_reversal_slows_and_retraces():
    belt = _arena()[0].base.belt

    def position(t):
        belt.move(t)
        return belt.offset

    assert position(9) < position(9.5) < position(10)
    assert position(10) - position(9.5) == pytest.approx(20)
    assert position(9) == pytest.approx(position(11))
    assert position(19) == pytest.approx(position(21))


def test_both_plates_must_break_and_hole_moves_with_belt():
    f, ship, g = _arena()
    b = f.base
    y = b.boss.y + 8
    for kind in [sb.Brick] * b.columns + [sb.RubyPlate] * 2:
        target, _ = b.shot_target(b.face - 50, b.boss.x, y)
        assert isinstance(target, kind)
        b.hit(g, target, y)
    assert g.score == b.columns + 2
    assert b.shot_target(b.face, b.boss.x, y)[0] is b.boss
    b.tick(g, 0.4, False)
    assert isinstance(b.shot_target(b.face, b.boss.x, y)[0], sb.RubyPlate)
    assert not any(p.alive for p in b.belt.at(y + 32))


def test_belt_collapses_without_scoring_and_cannot_regenerate():
    f, ship, g = _arena()
    b = f.base
    b._kill_boss(g)
    score = g.score
    for _ in range(195):
        b.tick(g, 1 / 60, False)
    assert b.done and not b.standing()
    assert not any(p.alive for row in b.belt.rows for p in row)
    assert g.score == score and not b.impacts
