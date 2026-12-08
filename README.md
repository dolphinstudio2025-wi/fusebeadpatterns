# Fuse Bead Pattern Generator

A small Python tool that turns an image into a fuse bead / perler style colour grid you can print on graph paper.

It reads an image, downsamples it to a workable bead grid, snaps every pixel to the nearest brand colour, and saves the result as an image (PNG) or a PDF.

## What it does

- **Image to bead grid** — resizes any image to a bead grid and draws one coloured square per bead.
- **Brand colour matching** — snaps each pixel to the closest colour in a built-in palette:
  - `hama` — 12 named colours
  - `perler` — 12 named colours
- **Image or PDF output** — saves the grid to whatever path you give `--output`. A `.png` (or `.jpg`) path produces an image; a `.pdf` path produces a PDF.

## Quick start

```bash
pip install Pillow
python pattern_generator.py input.png --colors hama --output pattern.png
```

`--colors` picks the palette: `hama` (default) or `perler`.
`--output` / `-o` sets the output file path; the format follows the extension (`.png`, `.jpg`, `.pdf`).

## Colour palettes

Each built-in palette has 12 named colours:

| Brand  | Colours |
|--------|---------|
| Hama   | 12      |
| Perler | 12      |

## Links

- [FuseBeadPatterns — Digital perler bead patterns for makers](https://fusebeadpatterns.com/en/tools/photo-to-pattern/)

## License

MIT — see [LICENSE](LICENSE).