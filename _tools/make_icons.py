"""Draw the app icons with the standard library only. Run from the repo root:

    python _tools/make_icons.py

Writes icon-192.png and icon-512.png next to index.html.
The picture is a 3x3 corner of the game in its biscuit look: iced sugar cookies on parchment.
"""
import struct
import zlib
from pathlib import Path

BG, PARCHMENT = (0xF6, 0xEF, 0xE4), (0xF3, 0xE6, 0xCD)
BODY, EDGE = (0xDB, 0xA5, 0x60), (0xA8, 0x68, 0x2C)
PINK, BLUE, GREEN = (0xEE, 0x6F, 0x8E), (0x6F, 0x86, 0xE0), (0x7F, 0xC2, 0x7A)  # icing
GRID = [[PINK, PINK, None], [BLUE, None, GREEN], [BLUE, BLUE, GREEN]]  # None = empty cell


def rounded(u, v, half, radius):
    """Is the point (u, v) inside a rounded square centred on (.5, .5)?"""
    dx, dy = max(abs(u - 0.5) - (half - radius), 0), max(abs(v - 0.5) - (half - radius), 0)
    return dx * dx + dy * dy <= radius * radius


def biscuit(u, v, icing):
    """Colour at (u, v) inside one cell, both 0 to 1."""
    if not rounded(u, v, 0.45, 0.12):
        return PARCHMENT
    if not rounded(u, v, 0.40, 0.09):
        return EDGE
    if rounded(u, v, 0.32, 0.10):
        return icing
    return BODY


def icon(size):
    px = [[BG] * size for _ in range(size)]
    # The picture fills the middle 58%: inside the 80% safe zone Android keeps when it masks an icon.
    start, span = size * 0.21, size * 0.58
    cell = span / 3
    for y in range(round(start), round(start + span)):
        for x in range(round(start), round(start + span)):
            r, c = min(2, int((y - start) / cell)), min(2, int((x - start) / cell))
            icing = GRID[r][c]
            if icing is None:
                px[y][x] = PARCHMENT
                continue
            # Average 3x3 points inside the pixel, so curved edges come out smooth.
            total = [0, 0, 0]
            for sy in (1 / 6, 1 / 2, 5 / 6):
                for sx in (1 / 6, 1 / 2, 5 / 6):
                    color = biscuit((x + sx - start) / cell - c, (y + sy - start) / cell - r, icing)
                    total = [t + v for t, v in zip(total, color)]
            px[y][x] = tuple(t // 9 for t in total)
    raw = b"".join(b"\x00" + bytes(v for p in row for v in p) for row in px)

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)  # 8-bit RGB
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


root = Path(__file__).resolve().parent.parent
for size in (192, 512):
    (root / f"icon-{size}.png").write_bytes(icon(size))
    print(f"icon-{size}.png")
