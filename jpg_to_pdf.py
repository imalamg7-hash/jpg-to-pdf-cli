#!/usr/bin/env python3
"""
jpg_to_pdf.py - Convert one or more JPG/JPEG images into a single PDF.

Usage:
    python jpg_to_pdf.py image1.jpg image2.jpg -o output.pdf
    python jpg_to_pdf.py ./images_folder -o report.pdf
"""

import argparse
from pathlib import Path
import sys
from PIL import Image, ImageOps


VALID_EXTENSIONS = {".jpg", ".jpeg"}


def collect_images(inputs: list[str]) -> list[Path]:
    """Resolve input file and directory paths into a sorted list of JPG files."""
    image_paths: list[Path] = []
    for item in inputs:
        path = Path(item)
        if not path.exists():
            print(f"[WARN] Path not found, skipping: {path}", file=sys.stderr)
            continue

        if path.is_file() and path.suffix.lower() in VALID_EXTENSIONS:
            image_paths.append(path)
        elif path.is_dir():
            found = sorted(
                p for p in path.iterdir()
                if p.is_file() and p.suffix.lower() in VALID_EXTENSIONS
            )
            image_paths.extend(found)
        else:
            print(f"[WARN] Unsupported file type, skipping: {path}", file=sys.stderr)

    return image_paths


def convert_jpg_to_pdf(image_paths: list[Path], output_path: Path, quality: int = 90) -> None:
    """Convert a list of JPG images to a single multi-page PDF."""
    if not image_paths:
        print("[ERROR] No valid JPG/JPEG images found.", file=sys.stderr)
        sys.exit(1)

    pages: list[Image.Image] = []
    for path in image_paths:
        with Image.open(path) as img:
            # Respect EXIF orientation tags (common with phone/drone camera photos)
            img = ImageOps.exif_transpose(img)
            if img.mode != "RGB":
                img = img.convert("RGB")
            pages.append(img.copy())

    output_path.parent.mkdir(parents=True, exist_ok=True)
    first_page, rest_pages = pages[0], pages[1:]
    first_page.save(
        output_path,
        format="PDF",
        save_all=True,
        append_images=rest_pages,
        quality=quality,
    )
    print(f"[OK] Saved {len(pages)} page(s) to {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert JPG/JPEG images or directories of images into a single PDF."
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="Input JPG file(s) or folder(s) containing JPG images.",
    )
    parser.add_argument(
        "-o", "--output",
        default="output.pdf",
        help="Output PDF file path (default: output.pdf).",
    )
    parser.add_argument(
        "-q", "--quality",
        type=int,
        default=90,
        help="PDF image compression quality, 1-100 (default: 90).",
    )

    args = parser.parse_args()
    images = collect_images(args.inputs)
    convert_jpg_to_pdf(images, Path(args.output), quality=max(1, min(100, args.quality)))


if __name__ == "__main__":
    main()
