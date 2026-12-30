#!/usr/bin/env python3
"""Render the legacy launcher PNGs (API 23-25) matching the adaptive vector icon."""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
BLUE = "#2563EB"
WHITE = "#FFFFFF"

# Design coordinates are the same 108x108 grid as ic_launcher_foreground.xml.
PIN_SEGMENTS = [
    ((42, 27), (42, 35)), ((50, 27), (50, 35)), ((58, 27), (58, 35)), ((66, 27), (66, 35)),
    ((42, 73), (42, 81)), ((50, 73), (50, 81)), ((58, 73), (58, 81)), ((66, 73), (66, 81)),
    ((27, 42), (35, 42)), ((27, 50), (35, 50)), ((27, 58), (35, 58)), ((27, 66), (35, 66)),
    ((73, 42), (81, 42)), ((73, 50), (81, 50)), ((73, 58), (81, 58)), ((73, 66), (81, 66)),
]
CHECK_POINTS = [(44, 54.5), (51, 61.5), (64.5, 46.5)]


def rounded_line(draw: ImageDraw.ImageDraw, points, color: str, width: float) -> None:
    draw.line(points, fill=color, width=round(width), joint="curve")
    radius = width / 2
    for x, y in points:
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=color)


def render(size: int, round_icon: bool) -> Image.Image:
    ss = 8
    canvas = size * ss
    unit = canvas / 108.0
    image = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    if round_icon:
        draw.ellipse((0, 0, canvas - 1, canvas - 1), fill=BLUE)
    else:
        draw.rounded_rectangle((0, 0, canvas - 1, canvas - 1), radius=24 * unit, fill=BLUE)

    for (x1, y1), (x2, y2) in PIN_SEGMENTS:
        rounded_line(draw, [(x1 * unit, y1 * unit), (x2 * unit, y2 * unit)], WHITE, 3.2 * unit)

    draw.rounded_rectangle((35 * unit, 35 * unit, 73 * unit, 73 * unit), radius=6 * unit, fill=WHITE)
    rounded_line(draw, [(x * unit, y * unit) for x, y in CHECK_POINTS], BLUE, 5.2 * unit)

    return image.resize((size, size), Image.Resampling.LANCZOS)


def main() -> None:
    densities = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
    for density, size in densities.items():
        folder = ROOT / "res" / f"mipmap-{density}"
        folder.mkdir(parents=True, exist_ok=True)
        render(size, False).save(folder / "ic_launcher.png", optimize=True)
        render(size, True).save(folder / "ic_launcher_round.png", optimize=True)
        print(f"mipmap-{density}: {size}x{size}")
    branding = ROOT / "branding"
    branding.mkdir(exist_ok=True)
    render(512, False).save(branding / "ic_launcher_512.png", optimize=True)
    print("branding/ic_launcher_512.png: 512x512")


if __name__ == "__main__":
    main()
