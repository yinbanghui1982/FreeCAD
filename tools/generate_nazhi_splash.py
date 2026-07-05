"""Generate splash screen images for 纳智工软."""
from __future__ import annotations

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 568, 368
OUT_DIR = Path(__file__).resolve().parents[1] / "src" / "Gui" / "Icons"


def get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                pass
    return ImageFont.load_default()


def lerp(a: int, b: int, t: float) -> int:
    return int(a + (b - a) * t)


def draw_background(draw: ImageDraw.ImageDraw, w: int, h: int, scale: int) -> None:
    for y in range(h):
        t = y / max(h - 1, 1)
        c1 = (18, 52, 86)
        c2 = (235, 242, 248)
        color = (
            lerp(c1[0], c2[0], t**0.85),
            lerp(c1[1], c2[1], t**0.85),
            lerp(c1[2], c2[2], t**0.85),
        )
        draw.line([(0, y), (w, y)], fill=color)

    grid = (180, 198, 214)
    step = 24 * scale
    line_w = max(1, scale)
    for x in range(0, w, int(step)):
        draw.line([(x, 0), (x, h)], fill=grid, width=line_w)
    for y in range(0, h, int(step)):
        draw.line([(0, y), (w, y)], fill=grid, width=line_w)


def draw_logo_block(draw: ImageDraw.ImageDraw, scale: int) -> None:
    x, y = 28 * scale, 24 * scale
    size = 42 * scale
    cx, cy = x + size // 2, y + size // 2
    radius = size // 2 - 2 * scale
    draw.ellipse(
        [cx - radius, cy - radius, cx + radius, cy + radius],
        fill=(0, 102, 204),
        outline=(255, 255, 255),
        width=max(2, 2 * scale),
    )
    inner = radius * 0.55
    draw.ellipse([cx - inner, cy - inner, cx + inner, cy + inner], fill=(245, 248, 252))
    for i in range(8):
        ang = i * math.pi / 4
        x1 = cx + math.cos(ang) * (radius - 3 * scale)
        y1 = cy + math.sin(ang) * (radius - 3 * scale)
        x2 = cx + math.cos(ang) * (radius + 5 * scale)
        y2 = cy + math.sin(ang) * (radius + 5 * scale)
        draw.line([(x1, y1), (x2, y2)], fill=(0, 82, 164), width=max(2, 2 * scale))

    title_font = get_font(28 * scale, True)
    sub_font = get_font(13 * scale)
    draw.text((x + size + 14 * scale, y + 2 * scale), "纳智工软", fill=(255, 255, 255), font=title_font)
    draw.text(
        (x + size + 14 * scale, y + 34 * scale),
        "测试 · 建模 · 仿真 · 一体",
        fill=(186, 220, 255),
        font=sub_font,
    )


def draw_3d_model(draw: ImageDraw.ImageDraw, scale: int) -> None:
    ox, oy = 70 * scale, 170 * scale
    pts = [(0, 40), (60, 10), (120, 35), (120, 95), (60, 125), (0, 95)]
    base = [(ox + px, oy + py) for px, py in pts]
    top = [(ox + px, oy + py - 35 * scale) for px, py in pts]
    draw.polygon(base, outline=(0, 120, 215), fill=(120, 185, 240))
    for i in range(len(base)):
        j = (i + 1) % len(base)
        draw.polygon([base[i], base[j], top[j], top[i]], outline=(0, 90, 170), fill=(90, 160, 225))
    draw.polygon(top, outline=(0, 140, 230), fill=(170, 210, 245))
    for i in range(0, len(base), 2):
        draw.line([base[i], top[i]], fill=(255, 255, 255), width=max(1, scale))
    draw.text((ox, oy + 138 * scale), "建模仿真", fill=(20, 60, 100), font=get_font(14 * scale, True))


def draw_waveform(draw: ImageDraw.ImageDraw, scale: int) -> None:
    ox, oy = 360 * scale, 150 * scale
    w, h = 150 * scale, 90 * scale
    draw.rounded_rectangle(
        [ox, oy, ox + w, oy + h],
        radius=8 * scale,
        fill=(255, 255, 255),
        outline=(0, 102, 204),
        width=max(2, 2 * scale),
    )
    prev = None
    for i in range(w - 16 * scale):
        x = ox + 8 * scale + i
        t = i / 20.0
        y = oy + h // 2 + math.sin(t) * 18 * scale + math.sin(t * 2.7) * 8 * scale
        if prev:
            draw.line([prev, (x, y)], fill=(0, 153, 76), width=max(2, 2 * scale))
        prev = (x, y)

    bx = ox + 10 * scale
    by = oy + h + 12 * scale
    for i in range(12):
        bh = (8 + (i * 3) % 22) * scale
        draw.rectangle(
            [
                bx + i * 11 * scale,
                by + 30 * scale - bh,
                bx + i * 11 * scale + 8 * scale,
                by + 30 * scale,
            ],
            fill=(255, 127, 39),
        )
    draw.text((ox, oy + h + 48 * scale), "振动噪声测试", fill=(20, 60, 100), font=get_font(14 * scale, True))


def draw_integration(draw: ImageDraw.ImageDraw, scale: int) -> None:
    cx, cy = 284 * scale, 205 * scale
    r = 34 * scale
    draw.ellipse(
        [cx - r, cy - r, cx + r, cy + r],
        fill=(255, 255, 255),
        outline=(0, 102, 204),
        width=max(3, 3 * scale),
    )
    arr = 14 * scale
    draw.line([(cx - arr, cy), (cx + arr, cy)], fill=(0, 102, 204), width=max(3, 3 * scale))
    draw.polygon(
        [(cx + arr, cy), (cx + arr - 7 * scale, cy - 7 * scale), (cx + arr - 7 * scale, cy + 7 * scale)],
        fill=(0, 102, 204),
    )
    font = get_font(13 * scale, True)
    text = "一体"
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    draw.text((cx - tw // 2, cy + r + 6 * scale), text, fill=(0, 102, 204), font=font)


def draw_footer(draw: ImageDraw.ImageDraw, w: int, h: int, scale: int) -> None:
    draw.text(
        (28 * scale, h - 28 * scale),
        "Industrial Testing & Simulation Platform",
        fill=(40, 80, 120),
        font=get_font(11 * scale),
    )


def render(path: Path, scale: int) -> None:
    w, h = W * scale, H * scale
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    draw_background(draw, w, h, scale)
    draw_logo_block(draw, scale)
    draw_3d_model(draw, scale)
    draw_waveform(draw, scale)
    draw_integration(draw, scale)
    draw_footer(draw, w, h, scale)
    img.save(path, "PNG")
    print(f"saved {path} ({w}x{h})")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    render(OUT_DIR / "nazhigongruan_splash.png", 1)
    render(OUT_DIR / "nazhigongruan_splash_2x.png", 2)


if __name__ == "__main__":
    main()
