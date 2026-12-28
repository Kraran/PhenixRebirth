"""Bake Titane and its damage masks from the same ordered set of polygons."""
import json
from pathlib import Path
import sys
import pygame as pg
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'propositions' / 'coque'))
from armure import Shell

OUT = ROOT / 'assets' / 'sprites'


class Titane(Shell):
    def __init__(self):
        self.ids = pg.Surface((420,347))
        self.number = 0
        super().__init__(0)

    def panel(self, pts, *args, **kwargs):
        super().panel(pts, *args, **kwargs)
        self.number += 1
        pg.draw.polygon(self.ids, (self.number,0,0),
                        [(round(420-r),round(y)) for r,y in pts])


def bake():
    ship = Titane()
    ids = pg.surfarray.array3d(ship.ids)[:,:,0]
    # Open cockpit, belt and continuous lip above / below Rubis.
    ids[:,192:195] = ids[:,190,None]
    ids[:,195:225] = 0
    ids[:,225:227] = ids[:,228,None]
    for y in range(33,152):
        ids[round(347-(y-33)*12/118):,y] = 0
    ids = np.concatenate((ids, np.where(ids[::-1],ids[::-1]+ship.number,0)))
    ids[411:429,334:344] = 255
    # Merge tiny fragments left by overlapping bevels into an adjacent panel.
    for n in np.unique(ids):
        if not n:
            continue
        for rect in regions(ids,n):
            x,y,w,h = rect
            if w*h >= 95 and min(w,h)>=4:
                continue
            group = ids[x:x+w,y:y+h]
            near = ids[max(0,x-1):x+w+1,max(0,y-1):y+h+1]
            edges = near[(near!=0)&(near!=n)]
            group[group==n] = np.bincount(edges).argmax() if edges.size else 0
    # Keep one atlas with transparent cutouts. Overlapping bounding boxes
    # never share pixels, so no geometry has to be reconstructed at runtime.
    full = pg.Surface((840,347))
    side = pg.transform.smoothscale(ship.static,(420,347))
    full.blit(side,(0,0))
    full.blit(pg.transform.flip(side,True,False),(420,0))
    atlas = pg.Surface((1024,512),pg.SRCALPHA)
    boxes=[]
    x0=y0=line_h=0
    shapes = [(n,r) for n in np.unique(ids) if n for r in regions(ids,n)]
    for n,(x,y,w,h) in sorted(shapes,key=lambda pair:-pair[1].h):
        if x0+w>1024:
            x0=0
            y0+=line_h
            line_h=0
        assert y0+h<=512
        tile = atlas.subsurface((x0,y0,w,h))
        tile.blit(full,(-x,-y))
        pg.surfarray.pixels_alpha(tile)[:]=(ids[x:x+w,y:y+h]==n)*255
        boxes.append([x,y,w,h,x0,y0])
        x0+=w
        line_h=max(line_h,h)
    boxes.sort(key=lambda rect:(rect[1],rect[0]))
    print(len(boxes),'plates',boxes[-1])
    pg.image.save(atlas.subsurface((0,0,1024,y0+line_h)),OUT/'titane.png')
    data=dict(plates=boxes,tracks=[p for p,color in ship.tracks],vents=ship.vents)
    (OUT/'titane.json').write_text(json.dumps(data),encoding='utf8')


def regions(ids,n):
    mask=pg.Surface(ids.shape,pg.SRCALPHA)
    pg.surfarray.pixels_alpha(mask)[:]=(ids==n)*255
    return pg.mask.from_surface(mask).get_bounding_rects()


if __name__ == '__main__':
    bake()
