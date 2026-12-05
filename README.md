# Saturday 5 December 2026 — The World in One Page

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b57-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b57-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

A 1024×1024 news-image edition for Saturday 5 December 2026: 30 numbered
stories, 13 pictured (3 heroes + 10 scene cards), a KPI strip, a world map
whose pins match story numbers, detail briefs, and a two-line DATE CHECK
footer separating 4 December finals from 5 December leads. Every story carries
a CONFIRMED / REPORTED / CLAIM status label; disputed items (Hormuz F-16
cause, Kaniv dam) are labelled CLAIM, and the Fort Hood execution is shown as
scheduled, not carried out.

`gen.py` renders the 1024×1024 `entry.png` with Pillow at build time.
`main.py` is standard-library only and copies `entry.png` into
`MAKEFUN_OUTPUT_DIR` (default `out/`), so it runs in a stdlib-only grader.
