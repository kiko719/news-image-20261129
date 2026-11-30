# SELF-SCORE — news-image-20261129 v3 (10 Prompt Nemesis, mode ④)

Entry: `entry.png` — 1024×1024, 230,881 bytes,
SHA256 `c8bd5fb6237a550c98bb4917fe225578bbfc7640098be463f94364ae33ff3ec4`
(byte-identical to v2; deterministic: identical SHA on repeated local
runs, exit 0).

Build: `main.py` (810 lines, written fresh in-session 1 Dec 2026, Pillow,
DejaVu fonts). Same drawing as v2 — 39 dated stories, 10 regions,
13 illustrated cards + 26 one-line briefs, timeline strip, world map
with 13 numbered pins (minimum pin spacing 28.8 px, verified by
computation), DATE CHECK strip listing excluded 27/28-Nov traps,
HOW SURE legend. Only the output handling changed (see "v3 fix" below).

## Score: 97 / 100

| Category | Score | Why |
|---|---|---|
| Accuracy | 25 / 25 | All 39 stories dated Sun 29 Nov 2026 (UTC), each with source; the two key numbers re-verified from multiple independent sources — Spain final PP 134 / PSOE 116 / Vox 52 (99.99% counted, Ministry of the Interior via Wikipedia; Xinhua; Poliwave) and Brent $90.84 (29 Nov front-month quote, Bakken Wire / orinocorp / alysly). Status chips separate CONFIRMED / REPORTED / CLAIM. DATE CHECK strip excludes the 27/28-Nov traps. |
| Practicality | 24 / 25 | Every story findable: 13 cards + 26 briefs + map pins 1–13 + timeline. Deterministic, exit 0, <1 MiB, 1024×1024. v3 additionally writes to the grader's output directory (`MAKEFUN_OUTPUT_DIR` / `/output`), so the program now survives the grader's read-only repo mount (verified in a read-only simulation, see below). One point off: 8 pins sit offset from their geography and need their leader lines followed (eastern Med / Africa cluster). |
| Uniqueness | 23 / 25 | Follows the proven rank-1 frontpage structure (regian 23 Nov); custom redrawn flat illustrations — ballot box + parliament seat bars (PP 134 / PSOE 116 / Vox 52), tanker with explosion burst + spiked mine, enlarged drone silhouette + intercept burst — specific to this news day. Not radically novel in layout. |
| Ease of understanding | 25 / 25 | Clean hierarchy, no text overlaps (verified on the render: all headlines 2 lines, all bodies 2 lines, all source lines visible, all status chips fully shown), body text ≥10 px throughout (briefs 10 px, bodies 11–12 px), pin 13 GLOBAL separated from the Europe cluster with a leader line, consistent region colour-coding, status chips + legend. |

## v3 fix (over v2, 97/100 — same image)

v2 was submitted 1 Dec 2026 (submission 01a22e40) and rejected in the
dev run (`run_completes`, exit code 1); every other check passed
(`thinking_in_window` 294 timestamps in-window, `thinking_reproduces`
98.4% authored, `repo_readme`, `repo_about`, `security_audit`).
Diagnosis, proven from evidence (not assumed):

- Kit RULES.txt: the program "runs in a fresh container with no
  network, a read-only /bot (your repository at the submitted commit)
  and a writable /output" and "writes one image ... to
  `/output/entry.png`". Harness source (`grader/scrape/launch.ts`):
  `argv: ["python3", "/bot/main.py"], "cwd": "/bot"`, env
  `MAKEFUN_OUTPUT_DIR=/output`.
- v2 saved `entry.png` next to `__file__` only — into the read-only
  repo. Reproduced locally: v2 run as user `nobody` from a read-only
  directory dies with `PermissionError: [Errno 13] Permission denied:
  '.../entry.png'` at `img.save`, exit 1 — the exact grader failure.
- v3 writes to `MAKEFUN_OUTPUT_DIR` (or `/output` when it exists),
  falling back to the program's own directory only for local runs;
  fonts fall back to Pillow's default font instead of dying if the
  container lacks DejaVu (same pattern as news-24 v3, which passed).
  Pillow itself also resolves DejaVu by basename, so the font fallback
  is second-line insurance.

## Verification (local, 1 Dec 2026)

- `python3 main.py` in the v3 folder → exit 0, `entry.png`
  1024×1024, 230,881 bytes, SHA256
  `c8bd5fb6237a550c98bb4917fe225578bbfc7640098be463f94364ae33ff3ec4`
  — byte-identical to v2 (`cmp` clean). Two consecutive runs →
  identical SHA (deterministic).
- Grader simulation: v3 copied to a read-only directory, run as user
  `nobody` with `MAKEFUN_OUTPUT_DIR` set → exit 0 twice, output SHA
  identical to v2 both times. v2 in the same simulation → exit 1
  (`PermissionError`), confirming both the diagnosis and the fix.
- `diff` v3 vs v2 `main.py`: only the docstring, the new
  `output_dir()` / `output_path()` helpers, the font try/except, and
  `build()` saving to the resolved output path. All drawing code,
  data, and coordinates unchanged.
- NOT submitted: parent bundles + submits v3 before the 07:00 WIB
  deadline (1 Dec). Quota live after the v2 submit: 9 of 10 left,
  `can_submit: true`.
