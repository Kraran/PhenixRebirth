"""Bake the cabinet loops from the game artwork after compiling bezel_motion.cpp."""
from pathlib import Path
import subprocess as sp
import sys
import pygame
from bezel_art import THEMES

folder = Path("assets/sprites")
for k, name in enumerate(("phoenix", "blue", "fire", "tesla")):
    if sys.argv[1:] and name not in sys.argv[1:]:
        continue
    prefix = "bezel_" if k == 0 else f"bezel_{name}_"
    images = [pygame.image.load(str(folder / (prefix+side+".png"))) for side in ("left","right")]
    h = 960
    w = 2*round(images[0].get_width()*THEMES[name][2]*h/images[0].get_height()/2)
    pair = pygame.Surface((2*w,h))
    for side, img in enumerate(images):
        crop = round(img.get_width()*THEMES[name][2])
        art = img.subsurface((side*(img.get_width()-crop),0,crop,img.get_height()))
        pair.blit(pygame.transform.smoothscale(art,(w,h)),(side*w,0))
    path = folder / f"bezel_{name}.mp4"
    with sp.Popen(["build/bezel_motion.exe",str(k),str(w),str(h)], stdin=sp.PIPE,stdout=sp.PIPE) as render:
        render.stdin.write(pygame.image.tobytes(pair,"RGB"))
        render.stdin.close()
        sp.run(["bin/ffmpeg.exe","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24",
                "-s",f"{2*w}x{h}","-r","24","-i","-","-c:v","libx264","-preset","veryfast",
                "-threads","3","-crf","14","-pix_fmt","yuv420p","-movflags","+faststart",path],
               stdin=render.stdout,check=True)
        if render.wait():
            raise RuntimeError(name)
    print(path, path.stat().st_size,flush=True)

