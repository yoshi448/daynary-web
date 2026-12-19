"""Refresh the shared parts of the static pages. No build runs on GitHub Pages."""
import argparse
from html import escape, unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
BASE = "/daynary-web/"
SITE = "https://yoshi448.github.io" + BASE
STORE = "https://apps.apple.com/app/id6807365304"
DOCS = ("privacy/", "terms/", "support/")
REQUIRED_GUIDES = {
    "daily-activity-log", "time-tracking-without-timer", "life-log-without-diary",
    "where-time-goes", "daily-routine", "sleep-and-activities",
}


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="{BASE}assets/symbols.svg#{name}"/></svg>'


def render(path, source):
    # Page authors edit title, description and main in the HTML itself.
    title = re.search(r"<title>(.*?)</title>", source)[1]
    desc = re.search(r'<meta name="description" content="([^"]+)">', source)[1]
    main = re.search(r'<main\b.*?</main>', source, re.S)[0]
    en = path.startswith("en/")
    lang, locale = ("en", "en_US") if en else ("ja", "ja_JP")
    ja_path = path.removeprefix("en/")
    shared = path in DOCS
    en_path = path if shared else "en/" + ja_path
    home = BASE + ("en/" if en else "")
    switch = BASE + (ja_path if en else en_path) + ("#english" if shared else "")
    other, label = ("ja", "日本語") if en else ("en", "English")
    links = zip(("how", "guides", "plans", "faq"),
                ("How it works", "Guides", "Plans", "FAQ") if en else
                ("使い方", "用途別ガイド", "プラン", "よくある質問"))
    sections = [f'<a href="{home}#{k}">{v}</a>' for k, v in links]
    english_docs = ("Privacy Policy", "Terms of Use", "Support")
    docs = english_docs if en else ("プライバシーポリシー", "利用規約", "サポート")
    documents = [f'<a href="{BASE}{url}{"#english" if en else ""}">{name}</a>'
                 for url, name in zip(DOCS, docs)]
    section_links = "\n        ".join(sections)
    menu_links = "\n          ".join(sections + documents)
    if shared:
        # Keep readers at the English section when moving between bilingual pages.
        links = [f'<a href="{BASE}{url}#english">{name}</a>'
                 for url, name in zip(DOCS, english_docs) if url != path]
        main, count = re.subn(r'(<nav class="document-links"[^>]*>).*?</nav>',
                              r'\1' + " ".join(links) + "</nav>", main, flags=re.S)
        if count != 1:
            raise SystemExit(f"{path} needs one English document-links nav")
        documents.append(f'<a href="{BASE}en/" lang="en">Daynary in English</a>')
    footer_links = "\n        ".join(documents)
    brand = f'<a class="brand" href="{home}"><img src="{BASE}assets/icon.png" width="40" height="40" alt="">Daynary</a>'
    schema = ""
    if not ja_path:
        app = {
            "@context": "https://schema.org", "@type": "SoftwareApplication",
            "@id": SITE + "#app", "name": "Daynary", "url": SITE + path,
            "description": unescape(desc), "applicationCategory": "LifestyleApplication",
            "operatingSystem": ["iOS 18.0+", "iPadOS 18.0+"], "inLanguage": ["ja", "en"],
            "image": SITE + "assets/icon.png", "screenshot": SITE + f"assets/{lang}-day.webp",
            "downloadUrl": STORE, "offers": {"@type": "Offer", "price": 0, "url": STORE}
        }
        schema = '\n  <script type="application/ld+json">\n' + json.dumps(app, ensure_ascii=False, indent=2).replace("<", r"\u003c") + '\n  </script>'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#faf7f1">
  <link rel="canonical" href="{SITE}{path}">
  <link rel="alternate" hreflang="ja" href="{SITE}{ja_path}">
  <link rel="alternate" hreflang="en" href="{SITE}{en_path}">
  <link rel="alternate" hreflang="x-default" href="{SITE}{ja_path}">
  <meta property="og:type" content="{"article" if ja_path else "website"}">
  <meta property="og:site_name" content="Daynary">
  <meta property="og:locale" content="{locale}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{SITE}{path}">
  <meta property="og:image" content="{SITE}assets/share-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{"A day on the Daynary timeline" if en else "Daynaryで一日の行動を記録したタイムライン"}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="{BASE}assets/icon.png">
  <link rel="stylesheet" href="{BASE}assets/styles.css">{schema}
</head>
<body>
  <a class="skip" href="#main">{"Skip to content" if en else "本文へ移動"}</a>
  <header class="site-header">
    <div class="wrap topbar">
      {brand}
      <nav class="sections" aria-label="{"Main" if en else "サイト内"}">
        {section_links}
      </nav>
      <a class="language" href="{switch}" lang="{other}" hreflang="{other}">{icon("globe")}{label}</a>
      <details class="menu">
        <summary aria-label="{"Menu" if en else "メニュー"}">{icon("menu")}</summary>
        <nav aria-label="{"Menu" if en else "メニュー"}">
          {menu_links}
        </nav>
      </details>
    </div>
  </header>

  {main}

  <footer class="site-footer">
    <div class="wrap">
      {brand}
      <nav aria-label="{"Footer" if en else "フッター"}">
        {footer_links}
        <a href="mailto:daynary.app@gmail.com">daynary.app@gmail.com</a>
      </nav>
      <small>© 2026 Daynary</small>
    </div>
  </footer>
</body>
</html>
'''


class References(HTMLParser):
    """Read the checked-in HTML, including the hand-edited main content."""

    def __init__(self, page):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(page.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if attrs.get("property") == "og:image":
            self.links.append((self.getpos()[0], attrs.get("content"), tag))
        for key in ("href", "src"):
            if key in attrs:
                self.links.append((self.getpos()[0], attrs[key], tag))


def check_links(pages):
    docs = {page: References(page) for page in pages}
    ids = {page: doc.ids for page, doc in docs.items()}
    # Compare exact paths even on case-insensitive macOS volumes.
    files = set(docs) | {p for p in (ROOT / "assets").rglob("*") if p.is_file()}
    files.update([ROOT / "sitemap.xml", ROOT / "robots.txt"])
    host = urlsplit(SITE).netloc
    errors = []
    for page, doc in docs.items():
        source = page.relative_to(ROOT).as_posix()
        destinations = set()
        for line, href, tag in doc.links:
            if not href:
                errors.append(f"{source}:{line}: empty link")
                continue
            url = urlsplit(urljoin(SITE + source, href))
            if url.netloc != host:
                continue  # Only check local URLs. No network requests.
            path = unquote(url.path)
            target = ROOT / path.removeprefix(BASE)
            if path.endswith("/") or target / "index.html" in docs:
                target = target / "index.html"
            if not path.startswith(BASE) or target not in files or not target.is_file():
                errors.append(f"{source}:{line}: missing target {href}")
                continue
            if tag == "a":
                destinations.add(target)
            if url.fragment:
                if target.suffix == ".svg" and target not in ids:
                    ids[target] = {node.get("id") for node in ElementTree.parse(target).iter()}
                if unquote(url.fragment) not in ids.get(target, set()):
                    errors.append(f"{source}:{line}: missing anchor {href}")
        if source in ("index.html", "en/index.html"):
            for slug in sorted(REQUIRED_GUIDES):
                if page.parent / "guides" / slug / "index.html" not in destinations:
                    errors.append(f"{source}: missing link to guide {slug}")
    if errors:
        raise SystemExit("\n".join(errors))


def sync(check):
    ja = sorted(ROOT.glob("guides/*/index.html"))
    en = sorted(ROOT.glob("en/guides/*/index.html"))
    if [ROOT / "en" / page.relative_to(ROOT) for page in ja] != en:
        raise SystemExit("Guides must have matching Japanese and English slugs.")
    missing = REQUIRED_GUIDES - {page.parent.name for page in ja}
    if missing:
        raise SystemExit("Missing required guides: " + ", ".join(sorted(missing)))
    pages = [ROOT / "index.html", ROOT / "en/index.html", *ja, *en,
             *(ROOT / path / "index.html" for path in DOCS)]
    if check:
        check_links([*pages, ROOT / "404.html"])
    output, urls = {}, []
    for file in pages:
        path = file.relative_to(ROOT).as_posix().removesuffix("index.html")
        output[file] = render(path, file.read_text(encoding="utf-8"))
        urls.append(f"  <url><loc>{escape(SITE + path)}</loc></url>")
    output[ROOT / "sitemap.xml"] = "\n".join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">', *urls, "</urlset>", ""])
    changed = False
    for file, data in output.items():
        if not file.exists() or file.read_text(encoding="utf-8") != data:
            print(file.relative_to(ROOT))
            changed = True
            if not check:
                file.write_text(data, encoding="utf-8")
    return check and changed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check links and generated files without writing.")
    sys.exit(sync(parser.parse_args().check))
