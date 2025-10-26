import argparse
from pathlib import Path

from cairosvg import svg2pdf

# CairoSVG interprets output dimensions in CSS pixels (96 DPI).
# PDFs use points (72 DPI), so a point-size canvas equates to point_size / 72 inch.
# Converting that back to CSS pixels: 96 * (point_size / 72).
DEFAULT_POINT_SIZE = 24
CSS_PIXELS_PER_POINT = 96 / 72


def convert(svg_path: Path, point_size: float) -> Path:
    if not svg_path.is_file():
        raise FileNotFoundError(f"SVG not found: {svg_path}")

    output_path = svg_path.with_suffix(".pdf")
    css_pixel_size = int(round(point_size * CSS_PIXELS_PER_POINT))

    svg2pdf(
        url=str(svg_path),
        write_to=str(output_path),
        output_width=css_pixel_size,
        output_height=css_pixel_size,
    )

    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert SVG files to point-perfect square PDFs for Xcode assets."
    )
    parser.add_argument(
        "svg",
        nargs="+",
        help="Path(s) to SVG file(s) to convert",
    )
    parser.add_argument(
        "--size",
        type=float,
        default=DEFAULT_POINT_SIZE,
        help=f"Square canvas size in PDF points (default: {DEFAULT_POINT_SIZE})",
    )
    args = parser.parse_args()

    for svg in args.svg:
        path = Path(svg)
        try:
            output_path = convert(path, point_size=args.size)
        except Exception as exc:  # pylint: disable=broad-except
            print(f"Failed to convert {path}: {exc}")
        else:
            print(f"Converted {path} -> {output_path}")


if __name__ == "__main__":
    main()
