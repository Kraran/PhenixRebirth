"""From repo root in an x64 Developer Command Prompt:
cl /nologo /O2 /fp:fast /EHsc /std:c++17 /Fo:build\\belt.obj /Fe:build\\belt.exe tools\\belt_mesh.cpp
python tools/bake_belts.py
"""
from pathlib import Path
import subprocess
import pygame

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'sprites' / 'asteroids'


def bake(family, shape):
    cell, width, count = 132, 320, 240
    sheet = pygame.Surface((cell*16, cell*15), pygame.SRCALPHA)
    with subprocess.Popen([str(ROOT/'build'/'belt.exe'), str(width), str(count), '96',
                           str(family), str(shape)], stdout=subprocess.PIPE) as proc:
        for i in range(count):
            frame = pygame.image.frombuffer(proc.stdout.read(width*width*4), (width, width), 'RGBA')
            dest = sheet.subsurface((i%16*cell, i//16*cell, cell, cell))
            # smoothscale writes raw channels. Blit to convert RGBA to the sheet's native masks.
            dest.blit(pygame.transform.smoothscale(frame, dest.get_size()), (0, 0))
        if proc.wait():
            raise RuntimeError('belt mesh renderer failed')
    path = OUT / f'belt_{family}_{shape}.png'
    pygame.image.save(sheet, str(path))
    print(path, flush=True)


if __name__ == '__main__':
    for material in range(3):
        for model in range(3):
            bake(material, model)
