# Skolfie website

The website at https://skolfie.com/. Every push to `main` that touches
`website/` is published to GitHub Pages by `.github/workflows/pages.yml`.
Notes on pages, links and brand are in [`website/README.md`](website/README.md).

Check changes locally:

    pip install pytest ruff
    ruff check . && pytest -q

After editing `website/styles.css`, `main.js` or `config.js`:

    python tools/integrity.py
