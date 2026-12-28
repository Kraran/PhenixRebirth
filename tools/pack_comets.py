"""Compile propositions/comete/comet.cpp, run build/comet.exe with and without 'game', then this script."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import numpy as np


def pack():
    raw = Path("build/comet-game.rgba")
    if raw.stat().st_size != 120 * 2 * 270 * 480 * 4:
        raise ValueError("Incomplete comet render")
    frames = np.memmap(raw, mode="r", dtype="uint8", shape=(120, 2, 270, 480, 4))
    preview = np.memmap("build/comet.rgba", mode="r", dtype="uint8", shape=(120, 3, 270, 480, 4))
    for name, sequence in (("solar", frames[:, 0]), ("ice", frames[:, 1]), ("boreal", preview[:, 0])):
        path = Path("assets/sprites/comet") / (name + ".zip")
        temp = Path("build") / (name + "-comet.tmp")
        with ZipFile(temp, "w") as archive:
            for i, source in enumerate(sequence):
                frame = source.copy()
                frame[frame[:, :, 3] == 0] = 0
                archive.writestr(ZipInfo(f"{i:04d}.rgba"), frame.tobytes(), ZIP_DEFLATED, compresslevel=3)
        temp.replace(path)
        print(path, path.stat().st_size)


if __name__ == "__main__":
    pack()
