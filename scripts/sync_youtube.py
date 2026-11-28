"""Refresh public upload metadata and render the static video section."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHANNEL = "https://www.youtube.com/@PsalmSeven-Series/videos"
START = '<section class="videos section-wrap"'
END = '    <section class="about section-wrap"'


def normalize(entries):
    videos = []
    seen = set()
    for entry in entries:
        if not entry:
            continue
        video_id = entry.get("id", "")
        title = entry.get("title", "").strip()
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
            continue
        if not title or title in ("[Private video]", "[Deleted video]"):
            continue
        if entry.get("live_status") in ("is_upcoming", "is_live"):
            continue
        if video_id not in seen:
            videos.append({"id": video_id, "title": title})
            seen.add(video_id)
    if not videos:
        raise ValueError("No public uploads returned; preserving the existing site.")
    return videos


def render(videos):
    latest, *others = videos
    esc = html.escape
    video_id = latest["id"]
    title = esc(latest["title"])
    cards = []
    for video in others:
        vid, name = video["id"], esc(video["title"])
        cards.append(f'''          <a class="episode" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener noreferrer"><div class="episode-image"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy"><span aria-hidden="true">▶</span></div><h3>{name}</h3><span class="episode-action">Watch on YouTube ↗</span></a>''')
    archive = ""
    if others:
        archive = f'''
      <details class="video-archive" open><summary>More episodes</summary>
        <div class="episode-grid" id="episode-grid">
{chr(10).join(cards)}
        </div>
        <div class="video-pagination" hidden><p class="video-count" role="status" aria-live="polite"></p><button class="load-more" type="button" aria-controls="episode-grid">Show more videos</button></div>
      </details>'''
    return f'''<section class="videos section-wrap" id="watch" aria-labelledby="watch-title">
      <h2 id="watch-title">The latest adventure.</h2>
      <iframe class="featured-player" src="https://www.youtube-nocookie.com/embed/{video_id}" title="{title}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
      <div class="video-caption"><div><h3>{title}</h3></div><a class="text-link" href="https://www.youtube.com/watch?v={video_id}" target="_blank" rel="noopener noreferrer">Watch on YouTube ↗</a></div>{archive}
    </section>
'''


def main():
    from yt_dlp import YoutubeDL
    # The channel Videos tab supplies newest-first order and all continuation pages.
    # Flat extraction reads metadata only; it does not download media.
    with YoutubeDL({"extract_flat": True, "skip_download": True,
                    "quiet": True, "ignoreerrors": False,
                    "socket_timeout": 30, "retries": 3}) as client:
        result = client.extract_info(CHANNEL, download=False)
    videos = normalize(result["entries"])
    index = ROOT / "index.html"
    current = index.read_text(encoding="utf-8")
    start, end = current.index(START), current.index(END)
    updated = current[:start] + render(videos) + current[end:]
    data = json.dumps({"channel": CHANNEL, "videos": videos}, indent=2,
                      ensure_ascii=False) + "\n"
    # Complete extraction and validation before touching any site files.
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "youtube.json").write_text(data, encoding="utf-8")
    index.write_text(updated, encoding="utf-8")
    print(f"Synced {len(videos)} videos. Featured: {videos[0]['title']}")


if __name__ == "__main__":
    main()
