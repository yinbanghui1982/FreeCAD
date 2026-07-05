"""Generate 纳智工软 application icon assets."""
from __future__ import annotations

import math
import struct
import zlib
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
ICON_DIR = ROOT / "src" / "Gui" / "Icons"
MAIN_DIR = ROOT / "src" / "Main"
SOUNDTEST_DIR = ROOT / "src" / "Mod" / "SoundTest"


def draw_icon(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    pad = max(1, size // 24)
    radius = size // 2 - pad

    for y in range(size):
        t = y / max(size - 1, 1)
        r = int(11 + (0 - 11) * t + 79 * (1 - t))
        g = int(79 + (102 - 79) * (1 - t))
        b = int(138 + (204 - 138) * (1 - t))
        draw.line([(0, y), (size, y)], fill=(r, g, b, 255))

    cx = cy = size // 2
    draw.rounded_rectangle([pad, pad, size - pad, size - pad], radius=size // 5, fill=None)
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], outline=(255, 255, 255, 240), width=max(1, size // 22))

    tooth = max(1, size // 16)
    for i in range(8):
        ang = i * math.pi / 4
        x1 = cx + math.cos(ang) * (radius - tooth)
        y1 = cy + math.sin(ang) * (radius - tooth)
        x2 = cx + math.cos(ang) * (radius + tooth * 1.2)
        y2 = cy + math.sin(ang) * (radius + tooth * 1.2)
        draw.line([(x1, y1), (x2, y2)], fill=(255, 255, 255, 230), width=max(1, size // 20))

    n_font_size = max(8, size // 3)
    # stylized N using polygons for crisp small sizes
    left = cx - size // 5
    top = cy - size // 5
    w = size // 2.5
    h = size // 2.5
    t = max(2, size // 10)
    draw.rectangle([left, top, left + t, top + h], fill=(255, 255, 255, 245))
    draw.polygon([(left, top), (left + w, top + h), (left + w - t, top + h), (left, top + t)], fill=(255, 255, 255, 245))
    draw.rectangle([left + w - t, top, left + w, top + h], fill=(255, 255, 255, 245))

    wave_y = cy + size // 4
    prev = None
    for i in range(size // 3):
        x = cx - size // 6 + i
        y = wave_y + math.sin(i / 4.0) * (size // 18)
        if prev:
            draw.line([prev, (x, y)], fill=(102, 204, 153, 230), width=max(1, size // 24))
        prev = (x, y)

    bar_x = cx + size // 8
    bar_base = cy + size // 3
    for i in range(3):
        bh = (size // 10) + i * (size // 18)
        draw.rectangle(
            [bar_x + i * (size // 14), bar_base - bh, bar_x + i * (size // 14) + size // 18, bar_base],
            fill=(255, 153, 51, 230),
        )

    return img


def write_ico(path: Path, sizes: list[int]) -> None:
    images = [draw_icon(s) for s in sizes]
    header = struct.pack("<HHH", 0, 1, len(images))
    offset = 6 + 16 * len(images)
    entries = bytearray()
    data = bytearray()

    for img, size in zip(images, sizes):
        png_bytes = _png_bytes(img)
        entries.extend(struct.pack("<BBBBHHII", size if size < 256 else 0, size if size < 256 else 0, 0, 0, 1, 32, len(png_bytes), offset))
        data.extend(png_bytes)
        offset += len(png_bytes)

    path.write_bytes(header + entries + data)


def _png_bytes(img: Image.Image) -> bytes:
    import io

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def main() -> None:
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    MAIN_DIR.mkdir(parents=True, exist_ok=True)

    png_path = ICON_DIR / "nazhigongruan.png"
    draw_icon(256).save(png_path, "PNG")

    ico_path = MAIN_DIR / "icon.ico"
    write_ico(ico_path, [16, 24, 32, 48, 64, 128, 256])
    print(f"saved {png_path}")
    print(f"saved {ico_path}")

    if SOUNDTEST_DIR.exists():
        write_ico(SOUNDTEST_DIR / "icon.ico", [16, 24, 32, 48, 64, 128, 256])
        print(f"saved {SOUNDTEST_DIR / 'icon.ico'}")


if __name__ == "__main__":
    main()
