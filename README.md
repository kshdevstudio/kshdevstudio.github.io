# KSH Dev Studio website

Static site for GitHub Pages: developer home, plus one folder per app (privacy policy, support, data deletion). Korean pages mirror the English ones under `/ko/`.

Edit `tools/content_en.py` / `tools/content_ko.py` (and `tools/style.css`), then rebuild from the repo root:

    python3 tools/build.py . path/to/app-icon-1024.png

To add an app, add its pages to `pages` in `tools/build.py` and its text to both content files.
