"""Draw the app icons with the standard library only. Run from the repo root:

    python _tools/make_icons.py

Writes icon-192.png and icon-512.png next to index.html.
"""
import struct
import zlib
from pathlib import Path

BG, WELL = (0xF6, 0xEF, 0xE4), (0xE3, 0xD7, 0xC3)
ORANGE, BLUE, GREEN = (0xE4, 0x57, 0x2E), (0x2E, 0x86, 0xAB), (0x3F, 0xA3, 0x4D)
GRID = [[ORANGE, ORANGE, WELL], [BLUE, WELL, GREEN], [BLUE, BLUE, GREEN]]  # WELL = empty cell


def icon(size):
    px = [[BG] * size for _ in range(size)]
    # The picture fills the middle 56%: inside the 80% safe zone Android keeps when it masks an icon.
    cell, start = size * 0.56 / 3, size * 0.22
    gap = max(1, round(cell * 0.06))
    for r, row in enumerate(GRID):
        for c, color in enumerate(row):
            x0, x1 = round(start + c * cell) + gap, round(start + (c + 1) * cell) - gap
            y0, y1 = round(start + r * cell) + gap, round(start + (r + 1) * cell) - gap
            shade = tuple(v * 82 // 100 for v in color)  # darker strip along the bottom of a block
            for y in range(y0, y1):
                bottom = color is not WELL and y >= y1 - (y1 - y0) // 8
                px[y][x0:x1] = [shade if bottom else color] * (x1 - x0)
    raw = b"".join(b"\x00" + bytes(v for p in row for v in p) for row in px)

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)  # 8-bit RGB
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


root = Path(__file__).resolve().parent.parent
for size in (192, 512):
    (root / f"icon-{size}.png").write_bytes(icon(size))
    print(f"icon-{size}.png")
