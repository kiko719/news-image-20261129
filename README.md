# news-image-20261129 — The World in One Day (v3)

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kiko719/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kiko719/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129)
— "Sum up 29 November's world news in one image".

## What it is

A deterministic 1024×1024 frontpage built with Pillow from
`main.py` (no network, no photos — every scene and the map are drawn
in code):

- **39 dated stories, 10 regions** — all from Sunday 29 November 2026 (UTC)
- **13 illustrated cards** (Spain election, 3rd Hormuz tanker, Ukraine
  drone war, Pakistan troops to Saudi, Taiwan local wins, Netanyahu–
  Eisenkot talks fail, Gaza truce frays, Crete migrant rescue, El Niño
  floods, Sudan drone strikes, Uganda mRNA Ebola trial, US storms,
  markets rally) + **26 one-line briefs**
- Timeline strip (UTC), world map with 13 numbered pins, DATE CHECK
  strip listing the 27/28-November traps that were excluded, HOW SURE
  legend (CONFIRMED / OFFICIAL / REPORTED / CLAIM)

## v3 fix (over v2, 97/100 — same image, byte-identical)

v2 was submitted 1 Dec 2026 and rejected in the dev run
(`run_completes`, exit code 1); every other check passed
(`thinking_in_window`, `thinking_reproduces` 98.4% authored,
`repo_readme`, `repo_about`, `security_audit`). Cause, proven from
the kit's RULES.txt and the harness source: the grader runs the
program with cwd=`/bot` (the repo, materialized read-only) and a
writable `/output` advertised as `MAKEFUN_OUTPUT_DIR=/output` — but
v2 saved `entry.png` next to `__file__`, i.e. into the read-only
repo, so `img.save` raised `PermissionError` and the program died.
v3 writes to `MAKEFUN_OUTPUT_DIR` (or `/output` when it exists),
falling back to the program's own directory only for local runs;
fonts fall back to Pillow's default font instead of dying if the
container lacks DejaVu. The drawing is unchanged, so `entry.png` is
byte-identical to v2's (SHA256 in `SELF-SCORE.md`).

## v2 polish (over v1, 94/100)

- Hero illustrations redrawn to read instantly: ballot box + parliament
  seat bars (PP 134 / PSOE 116 / Vox 52) on card 1; tanker with
  explosion burst + mine on card 2; enlarged drone silhouette +
  intercept burst on card 3.
- Pin 13 (GLOBAL) moved out of the Europe cluster with a leader line;
  all 13 map pins keep ≥28 px spacing (verified on the render).
- Key numbers re-verified from multiple independent sources before
  building: Spain final PP 134 / PSOE 116 / Vox 52 (99.99% counted,
  Ministry of the Interior via Wikipedia); Brent $90.84 (29 Nov
  front-month quote, multiple market briefings).

## Build

```sh
python3 main.py   # writes entry.png (1024x1024), exit 0
```

Deterministic: repeated runs produce identical bytes
(SHA256 in `SELF-SCORE.md`).

## Sources

Reuters, AP, BBC, Al Jazeera, NPR, CNN, DW, France 24, SCMP, NHK,
ABC, Politico, Foreign Policy, The Guardian, Channel News Asia, Sky,
go.com, ICC, WHO, UKMTO, market data. Full research notes:
`../bounty-news/news29-research.md` (in the builder's workspace).

## License

MIT — see `LICENSE`.
