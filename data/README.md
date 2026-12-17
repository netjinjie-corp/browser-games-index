# Data

The full dataset is not committed here. It is regenerated on demand from the source site's public sitemap so the counts never go stale in this repo.

```bash
python3 scripts/build.py --sitemap https://www.cgames.top/sitemap.xml --out data/games.csv
```

This writes `data/games.csv` with 5,020 rows plus a header (snapshot measurement: 2026-12-17). Columns: `slug`, `title`, `url`, `language`.

The script makes exactly one HTTP request, needs no API key, and does not scrape game content — it only reads the sitemap that the site publishes for search engines.
