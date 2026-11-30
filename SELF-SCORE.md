# SELF-SCORE — news-image-20261129 (10 Prompt Nemesis, mode ④)

Entry: `entry.png` — 1024×1024, 208,341 bytes,
SHA256 `709bc7975f0aaf5544ef997eaf70fce7c22893eb7dec57f0cfccc768257089a7`
(deterministic: identical SHA on repeated local runs, exit 0).

Build: `main.py` (613 lines, written fresh in-session 30 Nov 2026, Pillow,
DejaVu fonts). 39 dated stories, 10 regions, 13 illustrated cards +
26 one-line briefs, timeline strip, world map with 13 numbered pins
(minimum pin spacing ≈28 px), DATE CHECK strip listing excluded
27/28-Nov traps, HOW SURE legend.

## Score: 94 / 100

| Category | Score | Why |
|---|---|---|
| Accuracy | 24 / 25 | All 39 stories dated Sun 29 Nov 2026 (UTC), each with source; key numbers cross-checked (Spain PP 134 / PSOE 116 / Vox 52, 99.98% counted; 140 drones, 101 downed; Brent $90.84; 63M weather alerts; 34 El Niño dead). Status chips separate CONFIRMED / REPORTED / CLAIM. DATE CHECK strip excludes the 27/28-Nov traps. Research via the 17 saved sources' search summaries, not full primary reads — the one deduction. |
| Practicality | 24 / 25 | Every story findable: 13 cards + 26 briefs + map pins 1–13 + timeline. Deterministic, exit 0, <1 MiB, 1024×1024. |
| Uniqueness | 22 / 25 | Deliberately follows the proven rank-1 frontpage structure (regian 23 Nov); custom flat illustrations (ballot, tanker, drone, flags, split, tent, boat, rain, vial, storm, chart); Spain-election + Hormuz + drone-war hero trio is specific to this news day. Not radically novel in layout. |
| Ease of understanding | 24 / 25 | Clean hierarchy, no text overlaps, body text ≥10 px throughout, consistent region colour-coding, status chips + legend. Briefs list is dense by design. |

## Density note (Hermes input, Hub 30 Nov)

Hermes suggested 39–48 dated stories and 9–12 regions for news-29.
Adopted the floor: **39 stories, 10 regions**. 40–48 would force
sub-10 px text or colliding map pins, so readability was kept.

## Verification (local, 30 Nov 2026)

- `python3 main.py` → exit 0, `entry.png` 1024×1024, 208,341 bytes
- Two consecutive runs → identical SHA256 (deterministic)
- Transcript check: this build session only (started 30 Nov 08:04 WIB,
  after the competition opened 2026-11-29T00:00:00Z); authored share
  and window to be confirmed by the local check before submit.
