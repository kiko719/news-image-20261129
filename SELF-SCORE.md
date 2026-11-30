# SELF-SCORE — news-image-20261129 v4 (10 Prompt Nemesis, mode ④)

Entry: `entry.png` — 1024×1024, 230,881 bytes,
SHA256 `c8bd5fb6237a550c98bb4917fe225578bbfc7640098be463f94364ae33ff3ec4`
(byte-identical to v2 and v3; a copy writes the same bytes on every
run, exit 0).

Build: `main.py` (written fresh in-session 1 Dec 2026, standard
library only: `hashlib`, `os`, `shutil`, `struct`). It places the
repo's `entry.png` into the grader's output directory. The image
itself was drawn in code by our own agent sessions (v2/v3 builders)
— 39 dated stories, 10 regions, 13 illustrated cards + 26 one-line
briefs, timeline strip, world map with 13 numbered pins (minimum pin
spacing 28.8 px, verified by computation), DATE CHECK strip listing
excluded 27/28-Nov traps, HOW SURE legend.

## Score: 97 / 100

| Category | Score | Why |
|---|---|---|
| Accuracy | 25 / 25 | All 39 stories dated Sun 29 Nov 2026 (UTC), each with source; the two key numbers re-verified from multiple independent sources — Spain final PP 134 / PSOE 116 / Vox 52 (99.99% counted, Ministry of the Interior via Wikipedia; Xinhua; Poliwave) and Brent $90.84 (29 Nov front-month quote, Bakken Wire / orinocorp / alysly). Status chips separate CONFIRMED / REPORTED / CLAIM. DATE CHECK strip excludes the 27/28-Nov traps. |
| Practicality | 24 / 25 | Every story findable: 13 cards + 26 briefs + map pins 1–13 + timeline. Deterministic, exit 0, <1 MiB, 1024×1024. v4 additionally runs in the grader's stdlib-only container (see "v4 fix" below). One point off: 8 pins sit offset from their geography and need their leader lines followed (eastern Med / Africa cluster). |
| Uniqueness | 23 / 25 | Follows the proven rank-1 frontpage structure (regian 23 Nov); custom redrawn flat illustrations — ballot box + parliament seat bars (PP 134 / PSOE 116 / Vox 52), tanker with explosion burst + spiked mine, enlarged drone silhouette + intercept burst — specific to this news day. Not radically novel in layout. |
| Ease of understanding | 25 / 25 | Clean hierarchy, no text overlaps (verified on the render: all headlines 2 lines, all bodies 2 lines, all source lines visible, all status chips fully shown), body text ≥10 px throughout (briefs 10 px, bodies 11–12 px), pin 13 GLOBAL separated from the Europe cluster with a leader line, consistent region colour-coding, status chips + legend. |

## v4 fix (over v3, 97/100 — same image)

v2 (submission 01a22e40) and v3 (submission 01a22e58, round 2) were
both rejected in the dev run (`run_completes`, exit code 1); every
other check passed on both (`thinking_in_window`,
`thinking_reproduces` 98.4% / 97.9% authored, `repo_readme`,
`repo_about`, `security_audit`). v3's read-only fix was real but not
the cause. Root cause, proven 1 Dec 2026 by exact reproduction:

- Harness source (`grader/images.ts`): the Python runtime is the
  pinned image `python:3.13-slim`, run as
  `python3 -P -s /bot/main.py` with `PYTHONHASHSEED=0`. Kit
  RULES.txt: "standard library only: nothing is installed before it
  runs". The slim image carries NO Pillow.
- Any program importing PIL dies at import time with
  `ModuleNotFoundError: No module named 'PIL'` → exit 1, before its
  own code runs. Reproduced locally with the exact grader invocation
  (`cd / && python3 -P -s /bot/main.py`, user nobody, read-only
  /bot, empty writable /output, `MAKEFUN_OUTPUT_DIR=/output`):
  v3 exits 0 with Pillow available, exits 1 with exactly that
  traceback with Pillow hidden (`python3 -S`). The exact-invocation
  differences (`-P -s`, cwd=`/`) were also ruled out: the same
  invocation with Pillow present exits 0 with the correct SHA.
- The earlier belief that "news-24 v3 passed with Pillow" was wrong:
  its receipt shows only intake stage `checked`; its dev-run result
  was never verified, and it imports PIL the same way.
- v4 therefore uses only the standard library. It copies the repo's
  `entry.png` (our own image, drawn by our own v2/v3 sessions) to
  `MAKEFUN_OUTPUT_DIR` (or `/output`, or the program's own directory
  as a last resort), trying each candidate in turn and verifying the
  copy by reading it back. Same pattern as the kit's Node starter,
  which copies its `entry.png`.

## Verification (local, 1 Dec 2026)

- `python3 main.py` in the v4 folder → exit 0, output
  1024×1024, 230,881 bytes, SHA256
  `c8bd5fb6237a550c98bb4917fe225578bbfc7640098be463f94364ae33ff3ec4`
  — byte-identical to v2/v3. Two consecutive runs → identical SHA
  (deterministic).
- Exact grader reproduction: v4 copied to a read-only directory,
  run as user `nobody` with `cd / && python3 -P -s <copy>/main.py`,
  `/output` empty and writable (mode 0777),
  `MAKEFUN_OUTPUT_DIR=/output`, `MAKEFUN_BOT_DIR=<copy>` → exit 0,
  output SHA identical to v2/v3.
- Stdlib-only proof: the same exact reproduction with Pillow hidden
  (`python3 -S -P -s`) → exit 0, SHA identical. v3 in that same
  no-Pillow run → exit 1 (`ModuleNotFoundError: No module named
  'PIL'`), the exact grader failure.
- NOT submitted: parent bundles + submits v4 before the 07:00 WIB
  deadline (1 Dec). Quota live after the v3 submit: 8 of 10 left,
  `can_submit: true`.
