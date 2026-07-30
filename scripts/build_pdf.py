#!/usr/bin/env python3
"""Rotate raw study-note photos, archive them full-res per topic, build a
combined PDF per topic, and emit web-optimized copies for the portfolio site.

Usage:
    python3 build_pdf.py

Edit TOPICS and ROTATION_OVERRIDES below when adding new photos:
  - TOPICS maps a topic slug to the ordered list of raw filenames that make
    up that topic's notes.
  - ROTATION_OVERRIDES lists raw filenames whose EXIF orientation tag does
    not already correct them, mapped to the extra clockwise rotation (in
    degrees) needed after exif_transpose. Phone/EXIF tagging has been
    inconsistent across shots, so this can't be inferred automatically —
    check by rendering a thumbnail before trusting a new default.
"""
from pathlib import Path
from PIL import Image, ImageOps

RAW_DIR = Path("raw")
ARCHIVE_DIR = Path("topics")
PDF_DIR = Path("pdfs")
WEB_DIR = Path("web")

WEB_MAX_DIM = 1600
WEB_JPEG_QUALITY = 80

TOPICS = {
    "networking": [
        "20260730_221225.jpg",
        "20260730_221234.jpg",
        "20260731_005657.jpg",
    ],
}

# Extra clockwise rotation (degrees) needed after exif_transpose.
ROTATION_OVERRIDES = {
    "20260730_221225.jpg": 90,
    "20260730_221234.jpg": 90,
}

ROTATE_FN = {90: Image.ROTATE_270, 180: Image.ROTATE_180, 270: Image.ROTATE_90}


def load_upright(path: Path) -> Image.Image:
    im = Image.open(path)
    im = ImageOps.exif_transpose(im)
    extra = ROTATION_OVERRIDES.get(path.name)
    if extra:
        im = im.transpose(ROTATE_FN[extra])
    return im.convert("RGB")


def main():
    ARCHIVE_DIR.mkdir(exist_ok=True)
    PDF_DIR.mkdir(exist_ok=True)
    WEB_DIR.mkdir(exist_ok=True)

    for topic, filenames in TOPICS.items():
        topic_archive_dir = ARCHIVE_DIR / topic
        topic_archive_dir.mkdir(exist_ok=True)
        topic_web_dir = WEB_DIR / topic
        topic_web_dir.mkdir(exist_ok=True)

        full_res_images = []
        for i, filename in enumerate(filenames, start=1):
            src = RAW_DIR / filename
            im = load_upright(src)

            archive_path = topic_archive_dir / f"{i:02d}.jpg"
            im.save(archive_path, "JPEG", quality=95)
            full_res_images.append(im)

            web_im = im.copy()
            web_im.thumbnail((WEB_MAX_DIM, WEB_MAX_DIM))
            web_path = topic_web_dir / f"{i:02d}.jpg"
            web_im.save(web_path, "JPEG", quality=WEB_JPEG_QUALITY, optimize=True)
            print(f"{filename} -> {archive_path} , {web_path}")

        pdf_path = PDF_DIR / f"{topic}.pdf"
        first, rest = full_res_images[0], full_res_images[1:]
        first.save(pdf_path, "PDF", save_all=True, append_images=rest)
        print(f"{topic}: wrote {pdf_path}")


if __name__ == "__main__":
    main()
