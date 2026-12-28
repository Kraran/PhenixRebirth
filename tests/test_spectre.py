import pygame
from copy import copy
from boss import BossSaucer, BossBullet
from test_smoke import run  # noqa: F401
import update_play


def test_rubis_plate_and_breach_follow_scroll_across_both_edges(run):
    b = BossSaucer()
    r = b.rubis
    screen = pygame.Surface((1280, 720))
    assert len(r.live) == 44
    cell = min(b.purple_cells, key=lambda c: (c.base_y, c.base_x))
    r.draw(screen, 0, 0, 0)
    red, green, blue, alpha = r.layer.get_at((15, 7))
    # SDL's SIMD downsampling can truncate an opaque channel to 254.
    assert red > green > blue and alpha >= 254
    assert b.hit_bullet(pygame.Rect(cell.x, cell.y, 1, 1)) == ("cell", cell)
    assert len(r.waves) == 1
    b.update(.1, 640)
    r.draw(screen, b.time, b.offset_x, b.offset_y)
    assert r.layer.get_at((18, 7)).a == 0
    assert r.layer.get_at((18, 22)).a >= 254
    b.pink_scroll = r.width - 15
    b.update(0, 640)
    r.draw(screen, b.time, b.offset_x, b.offset_y)
    assert all(r.layer.get_at((x, 7)).a == 0 for x in (0, 14, 645, 659))
    assert min(r.layer.get_at((x, 7)).a for x in (15, 644)) >= 254
    b.update(.6, 640)
    r.draw(screen, b.time, b.offset_x, b.offset_y)
    assert not r.waves


def test_rubis_surviving_generator_drives_the_wave_from_either_side(run):
    screen = pygame.Surface((1280, 720))
    for first in (0, 1):
        b = BossSaucer()
        r = b.rubis
        for i in (first, 1-first):
            d = r.generators[i]
            assert b.hit_bullet(pygame.Rect(d.x, d.y, 1, 1)) == ("deco", d)
            r.draw(screen, 0, 0, 0)
            if i == first:
                # At time zero the active generator lights the closest cell.
                near, far = ((645, 615) if first == 0 else (15, 45))
                assert r.layer.get_at((near, 7)).g > r.layer.get_at((far, 7)).g
                assert len(r.live) == 44
        assert len(r.live) == 22 and not r.waves
        assert r.layer.get_at((315, 7)).a >= 254
        assert r.layer.get_at((315, 22)).a == 0


def test_ports_launch_alternately_and_rejoin_the_original_dive(run):
    g = run.game
    g.boss_saucer = b = BossSaucer()
    g.dt = 1 / 60
    g.formation.enemies.clear()
    left, right = b._ports
    g.boss_bird_timer = .4
    for _ in range(12):
        update_play.tick_boss_saucer(g)
    assert 0 < left.port.opening < 1 and right.port.opening == 0
    pose = left.port.opening
    b.prepare_port(0, .2, True)
    assert left.port.opening == pose
    for d in (left, right):
        g.boss_bird_timer = 0
        update_play.tick_boss_saucer(g)
        bird = g.formation.enemies[-1]
        assert bird.x == d.x + d.port.offset and bird.y == d.y + 4
        assert d.port.opening == 1
        original = copy(bird)
        original.launch = None
        original.x, original.y = bird.start_x, bird.start_y
        assert bird.get_hitbox().w < original.get_hitbox().w
        for _ in range(130):
            bird.update(g.dt)
            original.update(g.dt)
        assert bird.launch is None
        assert (bird.x, bird.y) == (original.x, original.y)
    b.prepare_port(1, 1, True)
    assert b.prepare_port(.45, 0, False) is None
    assert left.port.opening == right.port.opening == 0
    for d in (left, right):
        assert b.hit_bullet(pygame.Rect(d.x, d.y, 1, 1)) == ("deco", d)
        g.boss_bird_timer = 0
        update_play.tick_boss_saucer(g)
        bird = g.formation.enemies[-1]
        if d is left:
            assert bird.x == right.x + right.port.offset
        else:
            assert bird.y == -30 and bird.launch is None and b.bird_rate == .28


def test_generator_load_follows_shield_hits_and_loss_of_partner(run):
    b = BossSaucer()
    left, right = sorted(b._generators, key=lambda d: d.x)
    assert left.generator.core_offset < 0 < right.generator.core_offset
    assert left.get_hitbox().size == right.get_hitbox().size == (83, 40)
    before = left.generator.phase
    b.update(0, 640)
    assert left.generator.phase == before
    b.update(.25, 640)
    assert left.generator.phase == before + 15
    cell = min(b.purple_cells, key=lambda c: abs(c.x - 640))
    assert b.hit_bullet(pygame.Rect(cell.x, cell.y, 1, 1)) == ("cell", cell)
    assert left.generator.surge == right.generator.surge > 0
    b.update(.4, 640)
    assert left.generator.surge == 0
    assert b.hit_bullet(pygame.Rect(left.x, left.y, 1, 1)) == ("deco", left)
    assert not left.generator.powered
    assert right.generator.overload and right.generator.surge > 0
    before = right.generator.phase
    b.update(.25, 640)
    assert right.generator.phase == (before + 24) % 120
    assert b.hit_bullet(pygame.Rect(right.x, right.y, 1, 1)) == ("deco", right)
    assert not right.generator.powered
    assert any(c.alive for c in b.purple_cells)
    assert not any(c.alive for c in b.purple_cells if c.base_y >= right.base_y - 2)
    hull = b._ensure_hull_cache()
    y = int(right.base_y - b.hull_origin[1])
    for x in (*range(14), *range(hull.get_width() - 14, hull.get_width())):
        assert hull.get_at((x, y)).a == 0


def test_generators_power_down_when_both_rows_are_gone(run):
    b = BossSaucer()
    for cell in b.purple_cells:
        cell.alive = False
    b._invalidate_cells()
    for d in b._generators:
        assert d.alive and not d.generator.powered
        assert d.generator.surge == 0


def test_spectre_live_events(run):
    g = run.game
    g.boss_saucer = b = BossSaucer()
    left, right = [d.scanner for d in b.decorations if d.kind == "dish"]
    assert left.pose != right.pose
    g.dt = 1 / 60
    g.boss_bird_timer = 0
    g.formation.enemies.clear()
    update_play.tick_boss_saucer(g)
    assert left.search == right.search > 0
    b.shoot_timer = 0
    b.bullets = [BossBullet(500, 300) for _ in range(5)]
    b.update(g.dt, 640)
    assert left.flash == right.flash == 0
    b.bullets.clear()
    b.shoot_timer = .21
    for _ in range(13):
        b.update(g.dt, 1040)
    assert left.pose > right.pose
    assert left.flash == right.flash > 0
    assert len(b.bullets) == 1
    for d in b.decorations:
        if d.kind == "cannon":
            b.hit_bullet(pygame.Rect(d.x, d.y, 1, 1))
    b.update(g.dt, 640)
    assert not b.can_shoot
    assert left.flash == right.flash == left.search == right.search == 0
    before = left.pose, left.angle
    b.update(0, 0)
    assert (left.pose, left.angle) == before


def test_guns_alternate_only_when_a_bullet_is_created(run):
    b = BossSaucer()
    left, right = b._guns
    dt = 1 / 60
    b.shoot_timer = .20
    b.update(dt, 300)
    assert left.cannon.charge > 0 == right.cannon.charge
    b.shoot_timer = 0
    b.bullets = [BossBullet(500, 300) for _ in range(5)]
    b.update(dt, 300)
    assert left.cannon.charge == right.cannon.charge == 0
    assert left.cannon.elapsed > .3 and right.cannon.elapsed > .3
    b.bullets.clear()
    for selected, other in [(left, right), (right, left)]:
        b.shoot_timer = 0
        b.update(dt, 640)
        assert selected.cannon.elapsed == 0 < other.cannon.elapsed
        b.update(dt, 640)
        assert selected.cannon.elapsed == dt
        b.update(0, 640)
        assert selected.cannon.elapsed == dt
    assert len(b.bullets) == 2
    assert b.hit_bullet(pygame.Rect(left.x, left.y, 1, 1))[1] is left
    for _ in range(2):
        b.shoot_timer = 0
        b.update(dt, 640)
        assert right.cannon.elapsed == 0
    assert len(b.bullets) == 4
    assert b.hit_bullet(pygame.Rect(right.x, right.y, 1, 1))[1] is right
    b.shoot_timer = 0
    b.update(dt, 640)
    assert not b.can_shoot and len(b.bullets) == 4
