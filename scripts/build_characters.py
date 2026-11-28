"""Render character data to static HTML; rerun after updating bios or voice credits."""
import html
import json
from pathlib import Path
from build_metadata import render_head

ROOT = Path(__file__).resolve().parents[1]


def main():
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    data = json.loads((ROOT / "data/characters.json").read_text(encoding="utf-8"))
    esc = html.escape
    head = render_head("characters")
    shared = home[home.index("<body>") + len("<body>"):home.index("  <main>")]
    shared = shared.replace('class="skip-link" href="#about"', 'class="skip-link" href="#characters"').replace(
        "Skip to the story", "Skip to the characters")
    shared = shared.replace('href="#top" aria-label="Psalm Seven home"',
                            'href="index.html" aria-label="Psalm Seven home"')
    for section in ("watch", "about", "crew", "faq"):
        shared = shared.replace(f'href="#{section}"', f'href="index.html#{section}"')
    shared = shared.replace('href="characters.html"', 'href="characters.html" aria-current="page"')
    footer = home[home.index('  <footer'):home.index("</body>")]
    jumps = " ".join(f'<a href="#{c["id"]}">{esc(c["id"].capitalize())}</a>'
                     for c in data["crew"])
    profiles = []
    for i, c in enumerate(data["crew"], 1):
        actor = esc(c["voiceActor"]) if c["voiceActor"] else ""
        if actor and c.get("voiceActorUrl"):
            actor = f'<a href="{esc(c["voiceActorUrl"], quote=True)}" target="_blank" rel="noopener noreferrer">{actor} <span aria-hidden="true">↗</span></a>'
        credit = (f'<p class="voice-credit"><span>Voiced by</span> {actor}</p>'
                  if c["voiceActor"] else "")
        profiles.append(f'''
      <article class="character-profile" id="{c["id"]}" aria-labelledby="{c["id"]}-name">
        <div class="character-portrait"><img src="{c["image"]}" alt="{esc(c["name"])} full-body character artwork" loading="lazy"></div>
        <div class="character-bio">
          <h2 id="{c["id"]}-name">{esc(c["name"])}</h2><p>{esc(c["bio"])}</p>{credit}
        </div>
      </article>''')
    gallery = []
    for c in data["supporting"]:
        credit = f'<p class="voice-credit">Voiced by {esc(c["voiceActor"])}</p>' if c["voiceActor"] else ""
        gallery.append(f'<figure><img src="{c["image"]}" alt="{esc(c["name"])} full-body character artwork" loading="lazy"><figcaption><h3>{esc(c["name"])}</h3>{credit}</figcaption></figure>')
    page = head + '<body class="characters-page">' + shared + f'''
  <main id="characters">
    <section class="crew" id="crew" aria-labelledby="crew-title">
      <div class="crew-heading section-wrap">

        <div><h2 id="crew-title">Every voyage needs a crew.</h2></div>
      </div>
      <img class="crew-art" src="assets/characters/psalm-seven-crew-no-background.png" alt="The seven members of the pirate crew standing together" fetchpriority="high">
    </section>
    <section class="character-intro section-wrap">
      <a class="text-link" href="index.html">← Back to the series</a>

      <h1>Meet the characters.</h1>
      <p>Seven pirates. Seven stories. A journey of faith that brings them together.</p>
      <nav class="character-jumps" aria-label="Jump to a crew member">{jumps}</nav>
    </section>
    <section class="character-profiles section-wrap" aria-label="The seven main characters">
{''.join(profiles)}
    </section>
    <section class="supporting-characters section-wrap" aria-labelledby="more-characters-title">
      <h2 id="more-characters-title">More faces from the series.</h2>
      <div class="character-gallery">{''.join(gallery)}</div>
    </section>
  </main>
''' + footer + "</body>\n</html>\n"
    (ROOT / "characters.html").write_text(page, encoding="utf-8")
    print(f"Rendered {len(profiles)} profiles and {len(gallery)} additional characters.")


if __name__ == "__main__":
    main()
