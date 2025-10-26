# SVG to PDF Converter

Python utility that turns square SVG icons into square PDF assets sized for tools like Xcode. It uses CairoSVG under the hood and defaults to 24pt outputs, matching common asset-catalog expectations. Pass a different size if needed.

## Prerequisites

- Python 3.9+
- [`cairosvg`](https://cairosvg.org/) (`pip install cairosvg`)

## Usage

Run the script with one or more SVG paths:

```bash
python svg_to_pdf.py path/to/icon.svg               # defaults to 24 pt
python svg_to_pdf.py icon1.svg icon2.svg            # batch conversion
python svg_to_pdf.py --size 32 another_icon.svg     # override size in PDF points
```

The script writes PDFs next to the source files with the same base name.

## How sizing works

- PDF sizes are specified in points (72 points per inch).
- CairoSVG expects CSS pixels (96 pixels per inch).
- The script converts points to pixels (`css_pixels = round(points * 96 / 72)`) so PDFs render at the expected size.

## Project Structure

```
SVG_to_PDF/
├── README.md
└── svg_to_pdf.py
```

