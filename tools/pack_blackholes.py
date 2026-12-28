"""Compile propositions/trou-noir/disc.cpp, run build/disc.exe 240, then this script."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import numpy as np
import pygame


def pack():
    # Quantize the straight RGB channels more coarsely where the disc is faint.
    values = np.arange(256)
    colors = [np.rint(np.rint(values * n / 255) * 255 / n).astype("uint8") for n in (15, 63)]
    for k, name in enumerate(("amber", "azure", "eclipse")):
        frames = np.memmap(f"build/hole{k}.rgba", mode="r", dtype="uint8", shape=(240, 440, 720, 4))
        tmp = Path(f"build/blackhole_{name}.tmp")
        with ZipFile(tmp, "w") as archive:
            for i in range(180):
                # Overlap the two extra seconds. Both streams always move forward.
                data = frames[i + 60]
                if i >= 120:
                    u = (i - 120) / 60
                    weight = np.float32(u*u*(3 - 2*u))
                    data = (
                        data * (np.float32(1) - weight) + frames[i-120] * weight
                    ).round().astype("uint8")
                pic = pygame.image.frombuffer(data, (720, 440), "RGBA")
                pic = pygame.transform.smoothscale(pic, (576, 352))
                rgba = np.frombuffer(pygame.image.tobytes(pic, "RGBA"), dtype="uint8").reshape(-1, 4).copy()
                rgb = rgba[:, :3]
                rgb[:] = np.where(rgba[:, 3:] < 80, colors[0][rgb], colors[1][rgb])
                rgba[rgba[:, 3] < 2] = 0
                archive.writestr(ZipInfo(f"{i:04d}.rgba"), rgba.tobytes(), ZIP_DEFLATED, compresslevel=3)
        path = Path("assets/sprites/nebulae") / f"blackhole_{name}.zip"
        tmp.replace(path)
        print(path, path.stat().st_size)


if __name__ == "__main__":
    pack()
