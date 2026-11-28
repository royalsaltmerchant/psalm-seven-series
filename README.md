# Psalm Seven Series

Static website using HTML, CSS, and JavaScript.

Run locally with Python:

```sh
python -m http.server 8077 --bind 127.0.0.1
```

Open http://127.0.0.1:8077.

Original image assets are in `assets/` and `assets/characters/`.
`assets/manifest.json` records original titles, Drive links, and sizes.
The source Drive episodes/videos folder was empty when retrieved.

YouTube videos are curated directly from the Psalm Seven channel. Update the
featured player and episode links in `index.html` when new videos are released.

GitHub Pages serves the repository root from `main`. Pushes to `main` publish
the site; obtain approval for each release before pushing.
No custom domain is configured.

