# SELF-SCORE — news-image-20261129 v2 (10 Prompt Nemesis, mode ④)

Entry: `entry.png` — 1024×1024, 230,881 bytes,
SHA256 `c8bd5fb6237a550c98bb4917fe225578bbfc7640098be463f94364ae33ff3ec4`
(deterministic: identical SHA on repeated local runs, exit 0).

Build: `main.py` (771 lines, written fresh in-session 30 Nov 2026, Pillow,
DejaVu fonts — never read or copied from v1's main.py). 39 dated stories,
10 regions, 13 illustrated cards + 26 one-line briefs, timeline strip,
world map with 13 numbered pins (minimum pin spacing 28.8 px, verified by
computation), DATE CHECK strip listing excluded 27/28-Nov traps,
HOW SURE legend.

## Score: 97 / 100

| Category | Score | Why |
|---|---|---|
| Accuracy | 25 / 25 | All 39 stories dated Sun 29 Nov 2026 (UTC), each with source; the two key numbers re-verified from multiple independent sources this session — Spain final PP 134 / PSOE 116 / Vox 52 (99.99% counted, Ministry of the Interior via Wikipedia; Xinhua; Poliwave) and Brent $90.84 (29 Nov front-month quote, Bakken Wire / orinocorp / alysly). Status chips separate CONFIRMED / REPORTED / CLAIM. DATE CHECK strip excludes the 27/28-Nov traps. Fixes v1's one deduction (key numbers only from search summaries). |
| Practicality | 24 / 25 | Every story findable: 13 cards + 26 briefs + map pins 1–13 + timeline. Deterministic, exit 0, <1 MiB, 1024×1024. One point off: 8 pins sit offset from their geography and need their leader lines followed (eastern Med / Africa cluster). |
| Uniqueness | 23 / 25 | Follows the proven rank-1 frontpage structure (regian 23 Nov); custom redrawn flat illustrations — ballot box + parliament seat bars (PP 134 / PSOE 116 / Vox 52), tanker with explosion burst + spiked mine, enlarged drone silhouette + intercept burst — specific to this news day. Not radically novel in layout. |
| Ease of understanding | 25 / 25 | Clean hierarchy, no text overlaps (verified on the render: all headlines 2 lines, all bodies 2 lines, all source lines visible, all status chips fully shown), body text ≥10 px throughout (briefs 10 px, bodies 11–12 px), pin 13 GLOBAL separated from the Europe cluster with a leader line, consistent region colour-coding, status chips + legend. Fixes v1's two deductions (pin 13 in the cluster, abstract hero art). |

## v2 polish over v1 (94/100)

- Hero illustrations redrawn to read instantly: card 1 ballot box +
  parliament bars with seat numbers; card 2 tanker with explosion burst
  + spiked mine (label moved into the sea band, white on blue); card 3
  drone silhouette enlarged ~2x + intercept burst.
- Pin 13 (GLOBAL) moved out of the Europe cluster to the Atlantic with a
  leader line to London; all 13 pins keep ≥28 px spacing (min 28.8 px,
  pins 2–6, computed, not estimated).
- Card 4 headline shortened to 2 lines ("PAKISTAN SENDS TROOPS TO
  SAUDI"); all small-card bodies shortened to ≤50 chars so they stay
  2 lines; long briefs shortened so no source suffix is cut at the
  right edge.
- Key numbers re-verified (see Accuracy) before building.

## Verification (local, 30 Nov 2026)

- `python3 main.py` → exit 0, `entry.png` 1024×1024, 230,881 bytes
- Two consecutive runs → identical SHA256 (deterministic)
- Live competition check 30 Nov ~09:35 WIB: `news-image-20261129`,
  acceptingSubmissions true, fee $0, deadline 2026-12-01T00:00:00Z
  (Tue 1 Dec 07:00 WIB), submissionCount 11,248, prize $100 (1st $20)
- Repo: same `kiko719/news-image-20261129` (About website + `makefun`
  topic verified set, license MIT, created 30 Nov after competition
  opened); v2 pushed as a new commit (see parent report)
- Transcript readiness: this build session
  (`99ecce40-5e66-42ab-b977-d90b881a911b`) started 30 Nov 09:31 WIB /
  02:31 UTC, after the competition opened 2026-11-29T00:00:00Z;
  `main.py` authored fresh in-session, never copied; authored share
  to be confirmed by the CLI gate at submit — the submit bundle must
  include ALL writing sessions.
- NOT submitted: submit path pending nemesis's choice (bundle from the
  repo folder vs loose transcript from /tmp); no `makefun bundle --repo`
  was run against any folder.
