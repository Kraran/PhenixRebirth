"""Panel geometry, impacts and the death sequence on the stage 5 renderer."""
import pygame
from boss import BossSaucer
from test_smoke import run  # noqa: F401


def test_each_visible_pixel_has_one_owner_even_during_drift(run):
    boss = BossSaucer()
    boss.offset_x = -16.4
    boss.offset_y = 33.85
    boss._sync_positions()
    combined = pygame.mask.Mask((840,347))
    for c in boss.titane.plates:
        assert not combined.overlap(c.mask,c.local.topleft)
        combined.draw(c.mask,c.local.topleft)
        assert c.get_hitbox() == c.local.move(203,51)
        assert c.mask.count() > 0
    assert len(boss.purple_cells) == 44
    assert len(boss.titane.plates) == 151
    rendered = pygame.mask.from_surface(boss._ensure_hull_cache())
    assert combined.overlap_area(rendered,(0,0)) == combined.count() == rendered.count()


def test_sloping_seam_and_firing_lane(run):
    boss = BossSaucer()
    # Find neighboring plates whose bounding rectangles overlap.
    plates = [c for c in boss.titane.plates if c.local.y > 240]
    a,b = next((a,b) for a in plates for b in plates if a is not b
               and a.intersects(b.get_hitbox()) and b.intersects(a.get_hitbox()))
    clip = a.get_hitbox().clip(b.get_hitbox())
    pixel = next(pygame.Rect(x,y,1,1) for x in range(clip.left,clip.right)
                 for y in range(clip.top,clip.bottom) if a.intersects(pygame.Rect(x,y,1,1)))
    assert not b.intersects(pixel)
    assert boss.hit_bullet(pixel) == ('cell',a)
    assert boss.hit_bullet(pixel) is None and b.alive
    assert boss._ensure_hull_cache().get_at((pixel.x-220,pixel.y-18)).a == 0
    for _ in range(30):
        result = boss.hit_bullet(pygame.Rect(645,100,2,300))
        assert result
        if result[0]=='boss':
            break
    assert result[0]=='boss'


def test_dislocation_does_not_change_score_targets_or_clip(run):
    boss = BossSaucer()
    surface = pygame.Surface((1280,720))
    surface.set_clip((75,15,1110,630))
    clip = surface.get_clip()
    count = boss.living_cells()
    boss.boss.kill()
    for _ in range(11):
        boss.update(.1,640)
        surface.fill((0,0,0))
        boss.draw_body(surface)
        assert surface.get_clip() == clip
    assert boss.living_cells()==count
    boss.update(.2,640)
    assert not boss.alive
