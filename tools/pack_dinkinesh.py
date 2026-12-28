r"""Pack the approved 720-square RGBA render into independently readable cells.

Run from the root after building propositions/dinkinesh/preview.cpp:
build\dink.exe 1152 1440 144 | bin\ffmpeg.exe -y -f rawvideo -pix_fmt rgba -s 1152x1152 -r 30 -i - -vf scale=720:720:flags=area -pix_fmt rgba -f rawvideo build\dink.rgba
python tools/pack_dinkinesh.py
"""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from PIL import Image


def pack(name="dinkinesh"):
    # Render commands for Pallas are in propositions/pallas/preview.cpp.
    source, count, width, pad = {
        "dinkinesh": ("dink", 1440, 168, 24),
        "pallas": ("pallas", 720, 192, 0),
    }[name]
    target = Path(f"assets/sprites/planets/asteroid_{name}_anim.zip")
    temp = Path(f"build/{name}.tmp")
    with open(f"build/{source}.rgba", "rb") as stream, ZipFile(temp, "w") as archive:
        for i in range(count):
            image = Image.frombytes("RGBA", (720, 720), stream.read(720*720*4))
            # Keep the same centre and vertical envelope as the previous sprite.
            frame = image.resize((width, width), Image.Resampling.LANCZOS)
            x0, y0, x1, y1 = frame.getbbox()
            if not (0 < x0 < x1 < width and pad < y0 < y1 < width-pad):
                raise ValueError(f"Clipped orbit at frame {i}")
            data = frame.crop((0, pad, width, width-pad)).tobytes()
            archive.writestr(ZipInfo(f"{i:04d}.rgba"), data, ZIP_DEFLATED, compresslevel=3)
        if stream.read(1):
            raise ValueError("Unexpected extra frames")
    temp.replace(target)
    print(target, target.stat().st_size)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("name", nargs="?", default="dinkinesh", choices=("dinkinesh", "pallas"))
    pack(parser.parse_args().name)

