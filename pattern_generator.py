#!/usr/bin/env python3
"""Fuse bead pattern generator — converts pixel art to bead grid PDF.

Usage:
    python pattern_generator.py input.png [--colors hama|perler|pele] [--output pattern.pdf]
"""
import argparse
import sys
from PIL import Image, ImageDraw, ImageFont

# Standard bead color palettes (abbreviated)
COLORS = {
    "hama": {
        "White": (255, 255, 255), "Black": (0, 0, 0), "Red": (200, 0, 0),
        "Orange": (255, 128, 0), "Yellow": (255, 255, 0), "Green": (0, 200, 0),
        "Blue": (0, 0, 200), "Purple": (128, 0, 128), "Pink": (255, 128, 192),
        "Brown": (128, 64, 0), "Gray": (128, 128, 128), "Light Gray": (192, 192, 192),
    },
    "perler": {
        "White": (255, 255, 255), "Black": (0, 0, 0), "Red": (192, 0, 0),
        "Orange": (255, 153, 0), "Yellow": (255, 255, 0), "Green": (0, 153, 0),
        "Blue": (0, 0, 192), "Purple": (102, 0, 153), "Pink": (255, 102, 153),
        "Brown": (102, 51, 0), "Gray": (153, 153, 153), "Light Gray": (204, 204, 204),
    },
}

def generate_pattern(input_path, color_brand="hama", output_path=None):
    """Convert an image to a fuse bead pattern grid."""
    img = Image.open(input_path)
    # Resize to reasonable grid
    max_w = 80
    ratio = min(max_w / img.width, 50 / img.height)
    new_w = max(1, int(img.width * ratio))
    new_h = max(1, int(img.height * ratio))
    img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)

    palette = COLORS.get(color_brand, COLORS["hama"])
    # Create bead grid
    bead_size = 12
    grid_w = new_w * bead_size
    grid_h = new_h * bead_size
    grid_img = Image.new("RGB", (grid_w + 20, grid_h + 20), (255, 255, 255))
    draw = ImageDraw.Draw(grid_img)

    for y in range(new_h):
        for x in range(new_w):
            r, g, b = img.getpixel((x, y))[:3]
            # Find closest color in palette
            best = min(palette.items(), key=lambda item: sum((a - b_) ** 2 for a, b_ in zip(item[1], (r, g, b))))
            px = x * bead_size + 10
            py = y * bead_size + 10
            draw.rectangle([px, py, px + bead_size - 1, py + bead_size - 1], fill=best[1])
            draw.rectangle([px, py, px + bead_size - 1, py + bead_size - 1], outline=(200, 200, 200))

    if output_path:
        grid_img.save(output_path)
        print(f"Pattern saved to {output_path}")
    else:
        grid_img.show()

def main():
    parser = argparse.ArgumentParser(description="Generate fuse bead patterns from pixel art")
    parser.add_argument("input", help="Input image file")
    parser.add_argument("--colors", default="hama", choices=list(COLORS.keys()), help="Color brand (hama/perler)")
    parser.add_argument("--output", "-o", help="Output PDF/PNG path")
    args = parser.parse_args()
    generate_pattern(args.input, args.colors, args.output)

if __name__ == "__main__":
    main()
