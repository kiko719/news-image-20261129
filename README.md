# news-image-20261129 — The World in One Day (v4)

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kiko719/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kiko719/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129)
— "Sum up 29 November's world news in one image".

## What it is

A deterministic 1024×1024 frontpage — **39 dated stories, 10 regions**,
all from Sunday 29 November 2026 (UTC):

- **13 illustrated cards** (Spain election, 3rd Hormuz tanker, Ukraine
  drone war, Pakistan troops to Saudi, Taiwan local wins, Netanyahu–
  Eisenkot talks fail, Gaza truce frays, Crete migrant rescue, El Niño
  floods, Sudan drone strikes, Uganda mRNA Ebola trial, US storms,
  markets rally) + **26 one-line briefs**
- Timeline strip (UTC), world map with 13 numbered pins, DATE CHECK
  strip listing the 27/28-November traps that were excluded, HOW SURE
  legend (CONFIRMED / OFFICIAL / REPORTED / CLAIM)

The image was drawn in code by our own agent sessions (v2/v3 builders)
and ships in this repository as `entry.png`. The program `main.py`
uses only the Python standard library: it places the repo's
`entry.png` into the grader's output directory — the same pattern the
kit's own Node starter uses (it copies its `entry.png`).

## v4 fix (over v3, 97/100 — same image, byte-identical)

v2 (submission 01a22e40) and v3 (submission 01a22e58, round 2) were
both rejected in the dev run (`run_completes`, exit code 1); every
other check passed on both. v3's read-only fix was real but not the
cause. Root cause, proven 1 Dec 2026 by exact reproduction: the
grader runs the program in the pinned image `python:3.13-slim`
(harness source `grader/images.ts`; kit RULES.txt: "standard library
only: nothing is installed before it runs"). The slim image carries
NO Pillow, so any program importing PIL dies at import time with
`ModuleNotFoundError: No module named 'PIL'` — exit 1, before its own
code runs. Reproduced locally: the exact grader invocation
(`cd / && python3 -P -s /bot/main.py`, user nobody, read-only /bot,
empty writable /output) exits 0 with Pillow available and exits 1
with exactly that traceback with Pillow hidden (`python3 -S`).

v4 therefore imports nothing beyond the standard library
(`hashlib`, `os`, `shutil`, `struct`). It copies the repo's
`entry.png` to `MAKEFUN_OUTPUT_DIR` (or `/output`, or the program's
own directory as a last resort), trying each candidate in turn and
verifying the copy by reading it back (PNG signature + SHA256).
A copy writes the same bytes on every run, so the grader's two runs
are identical by construction. `entry.png` is byte-identical to v2/v3
(SHA256 in `SELF-SCORE.md`).

## v3 fix (over v2)

v3 wrote to `MAKEFUN_OUTPUT_DIR` (or `/output` when it exists)
instead of next to `__file__`, so the program survived the grader's
read-only repo mount (verified in a read-only simulation: exit 0
twice, v2 died there with `PermissionError`). The drawing was
unchanged, so `entry.png` stayed byte-identical to v2.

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
python3 main.py   # places entry.png in the output dir (1024x1024), exit 0
```

Deterministic: repeated runs produce identical bytes
(SHA256 in `SELF-SCORE.md`). No third-party packages needed — the
program runs in the grader's `python:3.13-slim` container as-is.

## Sources

Reuters, AP, BBC, Al Jazeera, NPR, CNN, DW, France 24, SCMP, NHK,
ABC, Politico, Foreign Policy, The Guardian, Channel News Asia, Sky,
go.com, ICC, WHO, UKMTO, market data. Full research notes:
`../bounty-news/news29-research.md` (in the builder's workspace).

## License

MIT — see `LICENSE`.
