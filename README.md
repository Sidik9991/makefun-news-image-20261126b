[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Sidik9991/makefun-news-image-20261126b/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Sidik9991/makefun-news-image-20261126b/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World in One Day — Thursday 26 November 2026 (full-day refresh)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261126)
news-image bounty for 26 November 2026: one 1024×1024 image summing up the
day's world news.

**Refresh edition** (repo `makefun-news-image-20261126b`): the morning edition
was rebuilt after the full day ended everywhere, re-verifying every lead's
date from two sources and adding Thursday-evening developments — the
Thanksgiving nor'easter's actual impacts (900,000+ without power, 2,000+
flights delayed), Zaporizhzhia's 28th loss of offsite power, the Gukesh–
Sindarov Game 3 draw, and Mumbai's 18th 26/11 anniversary.

- **37 dated stories, 10 regions, 15 pictured** (3 large leads + 12 panels),
  22 one-line digest stories, a numbered pin map, a KPI strip of 6 checkable
  numbers, and a DATE CHECK box naming the other-days stories set aside.
- Every pictured card and every digest line prints its source inside the
  image; every lead scene carries a key-number banner legible at 300 px.
- `data.py` holds the story dataset as validated structured data
  (`validate_dataset()`: continuous numbering, per-region counts, total).
- `draw.py` renders the page with Pillow and runs a hard audit gate: any
  overflowing text, overlapping card, clipped label or colliding map pin
  FAILS the build instead of being truncated.
- `main.ts` (Node 22, stdlib only) validates the shipped `entry.png`
  (signature, ≤1 MiB, ≤1024×1024, IEND tail, sha256) and copies it
  byte-for-byte to `MAKEFUN_OUTPUT_DIR`.

## Run

```sh
python3 draw.py            # renders entry.png + preview-300.png
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Sources

Per-story sources and date evidence: `SOURCES.md`.
