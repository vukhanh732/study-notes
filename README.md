# Study Notes

Archive of handwritten study notes (interview prep, coursework, certs — grows
over time), organized by topic. I write on paper, photograph the pages, and
keep the full-resolution originals here as the source of truth.

A curated, web-optimized version of this content (photo gallery + PDF
downloads) is published on the Notes page of my portfolio site
([source](https://github.com/vukhanh732/security_engineer_portfolio)).

## Structure

```
topics/
  <topic>/
    01.jpg  02.jpg  ...   # full-resolution, rotated upright
pdfs/
  <topic>.pdf              # generated from the images in topics/<topic>/
scripts/
  build_pdf.py              # rotate + combine a topic's images into one PDF
```

## Adding a new topic or more pages to an existing one

1. Drop the raw phone photos into a local `raw/` folder (not committed —
   `topics/` holds the corrected, renamed versions instead).
2. In `scripts/build_pdf.py`, add the topic (or extend it) in `TOPICS`, and
   add an entry to `ROTATION_OVERRIDES` for any file whose EXIF orientation
   tag doesn't already display it upright — check by rendering a thumbnail
   first, phone/EXIF tagging has been inconsistent across shots.
3. Run `python3 scripts/build_pdf.py` from the repo root. It writes:
   - `topics/<topic>/NN.jpg` — full-res upright archive copies
   - `pdfs/<topic>.pdf` — combined PDF
   - `web/<topic>/NN.jpg` — compressed copies (max 1600px, JPEG q80) for the
     portfolio site; copy these into the portfolio repo's
     `images/study_notes/<topic>/` along with `pdfs/<topic>.pdf`.
4. Commit both repos.
