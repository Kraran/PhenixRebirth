"""Lossless disk cache for expensive, deterministic artwork, below the in-memory caches.

Keys include input pixels or asset stamps. Bump the recipe number when changing
a generator. Files contain only checked, length-limited pixel buffers, never Python objects.
"""
import hashlib
import os
from pathlib import Path
import struct
import tempfile
import zlib

import pygame
import loading
import settings

_HEADER = struct.Struct("<HHII")
_MAX_FRAME = 16 * 1024 * 1024
_MAX_TOTAL = 128 * 1024 * 1024


def directory():
    return Path(settings.user_data_dir()) / ".art-cache"


def stamp(path):
    try:
        info = os.stat(path)
        return info.st_size, info.st_mtime_ns
    except OSError:
        return None


def _read(stream, count, alpha):
    frames = []
    remaining = _MAX_TOTAL
    for _ in range(count):
        w, h, length, check = _HEADER.unpack(stream.read(_HEADER.size))
        size = w * h * (4 if alpha else 3)
        if not (0 < size <= min(_MAX_FRAME, remaining) and 0 < length <= size):
            return None
        remaining -= size
        data = stream.read(length)
        if len(data) != length:
            return None
        if length < size:
            decoder = zlib.decompressobj()
            data = decoder.decompress(data, size + 1)
            if not decoder.eof or decoder.unused_data:
                return None
        if len(data) != size or zlib.crc32(data) != check:
            return None
        pic = pygame.image.frombytes(data, (w, h), "RGBA" if alpha else "RGB")
        frames.append(pic.convert_alpha() if alpha else pic.convert())
        if count > 1:
            loading.report()
    return frames if not stream.read(1) else None


def _save(path, frames, alpha):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
            tmp = out.name
            total = 0
            for pic in frames:
                raw = pygame.image.tobytes(pic, "RGBA" if alpha else "RGB")
                total += len(raw)
                if len(raw) > _MAX_FRAME or total > _MAX_TOTAL:
                    return
                # The dense animated logo and noisy terrain cost more to deflate than to read raw.
                data = zlib.compress(raw, 1) if alpha and len(frames) < 60 else raw
                if len(data) >= len(raw):
                    data = raw
                out.write(_HEADER.pack(*pic.get_size(), len(data), zlib.crc32(raw)))
                out.write(data)
                if len(frames) > 1:
                    loading.report()
        os.replace(tmp, path)
        tmp = None
    finally:
        if tmp is not None:
            Path(tmp).unlink(missing_ok=True)


def sequence(key, count, make, *, alpha=True):
    """Return fresh surfaces. A read-only folder or a broken entry is always a cache miss."""
    if not count or not pygame.display.get_surface():
        return make()
    token = repr((1, pygame.version.ver, key, count, alpha)).encode()
    path = directory() / (hashlib.blake2b(token, digest_size=16).hexdigest() + ".art")
    try:
        with path.open("rb") as stream:
            frames = _read(stream, count, alpha)
        if frames is not None:
            return frames
    except (OSError, struct.error, zlib.error, pygame.error, ValueError):
        pass
    frames = make()
    if len(frames) == count and all(isinstance(pic, pygame.Surface) for pic in frames):
        try:
            _save(path, frames, alpha)
        except (OSError, struct.error, pygame.error, ValueError):
            pass
    return frames


def picture(key, make, *, alpha=True):
    return sequence(key, 1, lambda: [make()], alpha=alpha)[0]
