"""Shared metadata for the current GitHub Pages address."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://psalmsevenseries.com/"
PAGES = {
    "home": ("Psalm Seven | A Christian Animated Adventure",
             "Follow seven pirates on a journey of faith and redemption in Psalm Seven, a Christian animated series by Monique Ranieri. Watch episodes and meet the crew.", ""),
    "characters": ("Characters & Voice Cast | Psalm Seven",
                   "Meet the characters of Psalm Seven, explore their stories and full-body artwork, and discover the voice cast behind Monique Ranieri’s animated series.", "characters.html"),
}


def render_head(page):
    title, description, path = PAGES[page]
    esc = html.escape
    url = BASE + path
    image = BASE + "assets/psalm-seven-banner.jpg"
    schema = {
        "@context": "https://schema.org",
        "@type": "WebPage" if page == "home" else "CollectionPage",
        "@id": url + "#webpage", "url": url, "name": title,
        "description": description, "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "name": "Psalm Seven", "url": BASE},
        "about": {"@type": "TVSeries", "name": "Psalm Seven",
                  "url": BASE, "image": image,
                  "creator": {"@type": "Person", "name": "Monique Ranieri",
                              "url": "https://moniqueranieri.com/"},
                  "sameAs": ["https://www.youtube.com/@PsalmSeven-Series",
                             "https://www.tiktok.com/@psalmsevenseries",
                             "https://www.instagram.com/psalmsevenseries/"]},
    }
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="Monique Ranieri">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#083e60">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Psalm Seven">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:secure_url" content="{image}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="2732">
  <meta property="og:image:height" content="1107">
  <meta property="og:image:alt" content="The seven pirates of Psalm Seven aboard their ship under blue skies">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{image}">
  <meta name="twitter:image:alt" content="The seven pirates of Psalm Seven aboard their ship under blue skies">
  <link rel="icon" href="favicon.ico?v=3" sizes="16x16 32x32 48x48 64x64 128x128 256x256">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/icons/favicon-32.png?v=3">
  <link rel="apple-touch-icon" sizes="180x180" href="assets/icons/apple-touch-icon.png?v=3">
  <link rel="manifest" href="site.webmanifest">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
  <script src="script.js" defer></script>
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
'''


if __name__ == "__main__":
    path = ROOT / "index.html"
    current = path.read_text(encoding="utf-8")
    path.write_text(render_head("home") + current[current.index("<body>"):], encoding="utf-8")


