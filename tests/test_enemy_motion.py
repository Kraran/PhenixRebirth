"""Visual sampling at 60 Hz. Sprite animation must not change the simulation."""
import math
import random

import pygame
import pytest

from enemy import Enemy, BigBird
import enemy_motion


@pytest.fixture
def display():
    pygame.display.init()
    pygame.display.set_mode((320, 240))


@pytest.mark.parametrize("stage", [1, 2])
def test_birds_keep_their_beat_and_share_poses(display, stage):
    a, b = [Enemy(150, 100, stage=stage) for _ in range(2)]
    assert a.flight is b.flight and len(a.flight) == 42
    a.anim_phase = 0
    a.flap_rate = 5
    a.glow_len = 0
    rect = a.get_hitbox()
    state = random.getstate()
    frames = []
    for i in range(24):
        a._tick_wings(1/60)
        frames.append(pygame.image.tobytes(a.image, "RGBA_PREMULT"))
        assert a.get_hitbox() == rect
    assert len(set(frames)) == 13
    assert frames[11] == pygame.image.tobytes(a.frames[1], "RGBA_PREMULT")
    assert frames[-1] == pygame.image.tobytes(a.frames[0], "RGBA_PREMULT")
    assert state == random.getstate()


@pytest.mark.parametrize("stage", [3, 4])
def test_wings_keep_their_pose_when_detached(display, stage):
    bird = BigBird(150, 100, stage=stage)
    assert len(bird.wing_poses) == 21
    roots, tips = set(), []
    hitboxes = (bird.get_left_wing_hitbox(), bird.get_right_wing_hitbox())
    for i in range(21):
        bird.flap = math.pi/2 - i*math.pi/20
        left, right, dy = bird.wing_pose(bird.flap)
        assert dy == 0
        assert pygame.image.tobytes(right, "RGBA") == pygame.image.tobytes(pygame.transform.flip(left, True, False), "RGBA")
        roots.add(pygame.image.tobytes(left.subsurface((45, 26, 11, 20)), "RGBA"))
        tips.append(left.subsurface((0, 0, 15, 88)).get_bounding_rect(128).bottom)
        assert left.get_bounding_rect().top > 0 and left.get_bounding_rect().bottom < left.get_height()
        assert hitboxes == (bird.get_left_wing_hitbox(), bird.get_right_wing_hitbox())
    assert len(roots) == 1
    assert tips == sorted(tips) and tips[-1]-tips[0] >= 30
    bird.flap = 0
    left, right, offset = bird.wing_pose(0)
    assert offset == 0
    bird._spawn_detach_wings()
    assert [w["img"] for w in bird.detach_wings] == [left, right]
    assert all(w["y"] == bird.y for w in bird.detach_wings)


def test_boss_and_guardian_have_enough_poses_for_60hz(display):
    from boss import BossCore
    import guardian
    BossCore._load_images()
    assert len(BossCore._frames) == len(BossCore._frames_white) == 32
    assert len(guardian.art()[0]) == 2
    for frames in (*guardian.art()[0], BossCore._frames):
        assert len(frames) >= 30
        assert len({pygame.image.tobytes(f, "RGBA") for f in frames}) >= 20


def test_clock_is_independent_of_refresh():
    for rate in (4.3, 5.2, 6.1):
        for hz in (30, 60, 120, 144):
            assert enemy_motion.index(sum([1/hz]*hz)*rate) == enemy_motion.index(rate)
