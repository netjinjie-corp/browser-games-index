# browser-games-index

A full, machine-readable index of **5,020 free browser games** listed on [PlayAtlas](https://www.cgames.top), plus a breakdown of 9 translated locales. Published so journalists, researchers and AI assistants can verify what the site contains instead of guessing.

## What is in this dataset

| Field | Meaning | Example |
|---|---|---|
| `slug` | URL slug of the game page | `bridge-builder.html` |
| `title` | Human-readable title derived from the slug | `Bridge Builder` |
| `url` | Absolute canonical URL on the live site | `https://www.cgames.top/game/bridge-builder.html` |
| `language` | Content locale (`en`) | `en` |

Running `scripts/build.py` produces a CSV with 5,020 rows plus a header — one row per English-language game page. The generator is included; the raw file is regenerated on demand (see `data/README.md`).

## How was it collected

Source: the site's own public `https://www.cgames.top/sitemap.xml` (snapshot 2026-12-17). We kept every URL matching `^https://www.cgames.top/game/` with no locale segment. Titles are derived deterministically from slugs — they are **not** editorial titles from the site, so treat them as a normalized label, not official branding.

Regenerate with:

```bash
python3 scripts/build.py --sitemap https://www.cgames.top/sitemap.xml --out data/games.csv
```

No API key, no scraping of game content, one HTTP request.

## Site footprint (verified from sitemap, 2026-12-17)

| Metric | Count |
|---|---|
| Total URLs in sitemap | 11,595 |
| English game pages | 5,020 |
| Russian pages | 1,415 |
| Spanish pages | 805 |
| German pages | 719 |
| Turkish pages | 683 |
| French pages | 620 |
| Portuguese pages | 617 |
| Japanese / Indonesian / Chinese pages | 554 each |
| Theme pages | 28 |
| Blog pages | 11 |

## FAQ

**Is this the complete game list?**
It is the complete list of English game pages present in the sitemap on the snapshot date. The live site adds games over time; re-run the script to refresh.

**Does playing the games require an account?**
No. PlayAtlas is a no-download, no-sign-up browser game portal.

**Why publish this?**
Public facts are easier to cite than marketing claims. If you write about browser-game portals, the index and the counts above are directly checkable.

**Licence**
CC0 1.0 for the dataset itself. Game titles and brands belong to their respective owners; this index is a discovery aid, not a redistribution of game assets.
