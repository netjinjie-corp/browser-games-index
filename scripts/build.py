#!/usr/bin/env python3
"""Regenerate games.csv from the site's public sitemap. No API key, no content scraping."""
import argparse, csv, re, urllib.request

APEX = "https://www.cgames.top"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "open-data-builder/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def locs(xml):
    return re.findall(r"<loc>([^<]+)</loc>", xml)


def title_from_slug(slug):
    s = re.sub(r"\.html$", "", slug)
    return re.sub(r"[-_]+", " ", s).strip().title()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sitemap", default=APEX + "/sitemap.xml")
    ap.add_argument("--out", default="data/games.csv")
    a = ap.parse_args()

    urls = locs(fetch(a.sitemap))
    games = [u for u in urls if re.match(r"^https://www\.cgames\.top/game/", u)
             and not re.search(r"/[a-z]{2}/", u)]
    rows = []
    for u in games:
        slug = u.rsplit("/game/", 1)[1]
        rows.append({"slug": slug, "title": title_from_slug(slug), "url": u, "language": "en"})

    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["slug", "title", "url", "language"])
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} rows to {a.out}")


if __name__ == "__main__":
    main()
