#!/usr/bin/env python3
"""Deterministically combine a source photo with a generated art region."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageOps
except ImportError as exc:  # pragma: no cover - exercised on machines without Pillow
    raise SystemExit("Pillow is required: python3 -m pip install Pillow") from exc


CREAM = (239, 232, 216, 255)


def fit_without_crop(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Resize proportionally and letterbox; never crop source content."""
    contained = ImageOps.contain(image.convert("RGBA"), size, Image.Resampling.LANCZOS)
    result = Image.new("RGBA", size, CREAM)
    x = (size[0] - contained.width) // 2
    y = (size[1] - contained.height) // 2
    result.alpha_composite(contained, (x, y))
    return result


def compose(photo_path: Path, art_path: Path, output_path: Path, layout: str, width: int, height: int) -> None:
    photo = ImageOps.exif_transpose(Image.open(photo_path))
    art = ImageOps.exif_transpose(Image.open(art_path))
    canvas = Image.new("RGBA", (width, height), CREAM)

    if layout == "ink-wash":
        split = round(height * 0.52)
        canvas.alpha_composite(fit_without_crop(photo, (width, split)), (0, 0))
        canvas.alpha_composite(ImageOps.fit(art.convert("RGBA"), (width, height - split)), (0, split))
    else:
        split = round(height * 0.58)
        amplitude = max(10, round(height * 0.018))
        canvas.alpha_composite(ImageOps.fit(art.convert("RGBA"), (width, split + amplitude)), (0, 0))
        photo_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        photo_region = fit_without_crop(photo, (width, height - split + amplitude * 2))
        photo_layer.alpha_composite(photo_region, (0, split - amplitude))

        # A deterministic, off-centre torn edge. Low- and high-frequency waves
        # create an irregular deckle without altering the photograph itself.
        edge = []
        for x in range(width):
            y = split
            y += math.sin(x / 47.0) * amplitude * 0.42
            y += math.sin(x / 11.0 + 1.7) * amplitude * 0.18
            y += -amplitude * 0.65 * math.exp(-((x - width * 0.68) / (width * 0.10)) ** 2)
            edge.append((x, round(y)))
        mask = Image.new("L", (width, height), 0)
        ImageDraw.Draw(mask).polygon(edge + [(width - 1, height), (0, height)], fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(radius=max(0.6, width / 1800)))
        canvas = Image.composite(photo_layer, canvas, mask)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(output_path, format="PNG", optimize=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layout", choices=("ink-wash", "torn-paper"), required=True)
    parser.add_argument("--photo", type=Path, required=True, help="Original photograph")
    parser.add_argument("--art", type=Path, required=True, help="Generated non-photographic region")
    parser.add_argument("--output", type=Path, required=True, help="Output PNG")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.width <= 0 or args.height <= 0:
        raise SystemExit("width and height must be positive")
    for path in (args.photo, args.art):
        if not path.is_file():
            raise SystemExit(f"input not found: {path}")
    compose(args.photo, args.art, args.output, args.layout, args.width, args.height)
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
