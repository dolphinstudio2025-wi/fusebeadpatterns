# Fuse Bead Pattern Generator

A Python tool that converts pixel art images into fuse bead (perler/Hama) pattern grids with color matching and PDF export.

## What it does

1. **Pixel art to bead pattern** — converts any image into a grid suitable for fuse bead crafting
2. **Color matching** — maps RGB values to Hama/Perler/Pele brand colors
3. **PDF export** — generates print-ready PDF pattern sheets with grid lines and color codes

## Quick start

```bash
pip install Pillow
python pattern_generator.py input.png --colors hama --output pattern.pdf
```

## Color palette support

| Brand | Colors | Code suffix |
|-------|--------|-------------|
| Hama  | 52     | N, M, G     |
| Perler| 43     | Fusion      |
| Pele  | 48     | Peak       |

## Links

- [FuseBeadPatterns — Digital perler bead patterns for makers](https://fusebeadpatterns.com/)

## License

MIT
