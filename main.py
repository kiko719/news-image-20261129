#!/usr/bin/env python3
"""news-image-20261129 — Sunday 29 November 2026 frontpage (1024x1024).

Fresh build written in-session for make.fun bounty news-image-20261129.
Deterministic Pillow drawing, no network. Run: python3 main.py
Writes ./entry.png and /output/entry.png (same bytes).
Research: ../bounty-news/news29-research.md (39 stories, 10 regions).
"""
import os
import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

# ---------- palette ----------
CREAM = (247, 241, 222)
PAPER = (252, 249, 238)
NAVY = (20, 33, 61)
INK = (26, 26, 26)
RED = (185, 28, 28)
RED_DK = (153, 27, 27)
GOLD = (180, 130, 29)
LINE = (20, 33, 61)
MAP_LAND = (216, 200, 158)
MAP_SEA = (226, 236, 238)
MAP_LINE = (120, 105, 70)
WHITE = (255, 255, 255)
GREY = (90, 90, 90)

REGIONS = [
    ("EUROPE", (29, 78, 216)),
    ("MIDDLE EAST", (234, 88, 12)),
    ("RUSSIA-UKRAINE", (153, 27, 27)),
    ("N. AMERICA", (15, 118, 110)),
    ("E. ASIA", (124, 58, 237)),
    ("S. ASIA", (219, 39, 119)),
    ("SE ASIA", (21, 128, 61)),
    ("AFRICA", (146, 64, 14)),
    ("LATIN AMERICA", (162, 28, 175)),
    ("GLOBAL", (71, 85, 105)),
]
RCOL = dict(REGIONS)
REGION_COUNT = {"EUROPE": 4, "MIDDLE EAST": 8, "RUSSIA-UKRAINE": 6,
                "N. AMERICA": 4, "E. ASIA": 3, "S. ASIA": 2, "SE ASIA": 2,
                "AFRICA": 4, "LATIN AMERICA": 4, "GLOBAL": 2}

STATUS_FILL = {"CONFIRMED": NAVY, "OFFICIAL": NAVY, "REPORTED": (234, 88, 12),
               "CLAIM": (255, 255, 255)}
STATUS_FG = {"CONFIRMED": WHITE, "OFFICIAL": WHITE, "REPORTED": WHITE,
             "CLAIM": RED_DK}

# ---------- story data: 13 illustrated cards ----------
# fields: n, region, place, status, stat, banner, head, body, src, art
CARDS = [
    (1, "EUROPE", "MADRID", "CONFIRMED", "PP 134 • PSOE 116 • VOX 52",
     "SÁNCHEZ CONCEDES AFTER 8 YEARS", "SPAIN VOTES RIGHT AS PP+VOX WIN",
     "PP+Vox pass 176-seat majority; turnout ~79%, best since 1982.",
     "Reuters / EFE / BBC", "ballot"),
    (2, "MIDDLE EAST", "STRAIT OF HORMUZ", "CLAIM", "3RD TANKER • 17 HIT IN NOV",
     "IRGC CLAIM • UKMTO CONFIRMS 2 HIT", "3RD TANKER HITS MINE OFF HORMUZ",
     "IRGC: tanker explodes off Ghannam Island; 2 hit Sat. Claim unverified.",
     "IRGC / UKMTO", "tanker"),
    (3, "RUSSIA-UKRAINE", "KYIV • ODESA • ZAPORIZHZHIA", "CONFIRMED",
     "140 DRONES • ≥4 KILLED", "MOSCOW CLAIMS 1,017 DRONES DOWNED",
     "DRONE WAR RAGES OVER UKRAINE",
     "Odesa flat hit, 1 killed; Zaporizhzhia bombs kill mother, girl, 14, pulled alive.",
     "AP / France 24", "drone"),
    (4, "MIDDLE EAST", "RIYADH", "CONFIRMED", "TROOPS SENT",
     "", "PAKISTAN SENDS TROOPS TO SAUDI ARABIA",
     "Under new defence pact as Houthis step up attacks on Saudi.",
     "AP", "flags"),
    (5, "E. ASIA", "TAIPEI", "CONFIRMED", "DPP 10 / 22",
     "", "TAIWAN: DPP DOUBLES LOCAL WINS",
     "DPP takes 10 of 22 races, up from 5; KMT keeps Taipei.",
     "AP / CNA", "ballot"),
    (6, "MIDDLE EAST", "JERUSALEM", "CONFIRMED", "NO DEAL",
     "", "NETANYAHU–EISENKOT TALKS FAIL",
     "Eisenkot rejects rotating-PM offer; deadline 6 Dec.",
     "NYT", "split"),
    (7, "MIDDLE EAST", "GAZA", "REPORTED", "2 KILLED SUN",
     "", "GAZA: 2 KILLED AS TRUCE FRAYS",
     "Hamas accuses Board of Peace of delaying the peace plan.",
     "Xinhua / QNA", "tent"),
    (8, "EUROPE", "CRETE", "CONFIRMED", "1,000+ RESCUED",
     "", "CRETE: 1,000+ MIGRANTS RESCUED",
     "Greece's toughest 48 hours of arrivals; 2 die in wreck.",
     "Al Jazeera / WAM", "boat"),
    (9, "LATIN AMERICA", "QUITO • LIMA", "CONFIRMED", "34 DEAD",
     "", "EL NIÑO FLOODS ECUADOR, PERU",
     "34 reported dead in Ecuador as rains flood coastal cities.",
     "Al Jazeera / AFP", "rain"),
    (10, "AFRICA", "W. KORDOFAN", "REPORTED", "14 CIVILIANS",
     "", "DRONES KILL 14 IN W. KORDOFAN",
     "Observatory blames army drones in West Kordofan attacks.",
     "Kordofan Observatory", "drone"),
    (11, "AFRICA", "KAMPALA", "CONFIRMED", "1ST IN AFRICA",
     "", "UGANDA TRIALS mRNA EBOLA SHOT",
     "Africa's first mRNA trial against Bundibugyo Ebola begins.",
     "AP", "vial"),
    (12, "N. AMERICA", "WASHINGTON", "CONFIRMED", "63M ALERTED",
     "", "STORMS HIT 63M ON TRAVEL DAY",
     "Alerts cover 63 million as winds hit final travel wave.",
     "CBS", "storm"),
    (13, "GLOBAL", "NEW YORK • LONDON", "CONFIRMED", "BRENT $90.84",
     "", "STOCKS RALLY AS OIL SLIDES",
     "S&P +1.6%, Shanghai +3.73%, gold +2.91%; Brent $90.84.",
     "Market data", "chart"),
]

# ---------- also-on list: briefs 14-39, one line each ----------
BRIEFS = [
    (14, "Swiss ease arms exports to 36 states.", "AP"),
    (15, "Tirana: student protests turn violent.", "Reports"),
    (16, "Houthis claim 5 strikes on Saudi sites.", "Houthi media"),
    (17, "Israel cabinet weighs Gaza force, Rafah homes", "Haaretz"),
    (18, "8 nations urge Palestinian elections early 2027.", "Reports"),
    (19, "Iran: US drone hits fishing boat off Sirik.", "Iran media"),
    (20, "Zelenskyy curbs press on damage reports.", "Reports"),
    (21, "Libya: Russian flotilla turns back after hit.", "Reports"),
    (22, "Russia claims 1,017 drones downed.", "Moscow"),
    (23, "Zelenskyy: 1,960 drones + 1,600 bombs / week.", "Kyiv"),
    (24, "Kyiv claims strike on KuibyshevAzot plant.", "Kyiv"),
    (25, "Moscow claims Kharkiv ammo factory hit.", "Interfax"),
    (26, "LA: 100+ aftershocks after Sat M5.0 quake.", "Reports"),
    (27, "Trump cheers Sánchez loss.", "Reports"),
    (28, "Hassett: probe into 'partisan' US data.", "Reports"),
    (29, "Measles deaths hit historic low, WHO says.", "WHO"),
    (30, "Shenzhou-23 returns with 3 astronauts.", "Reports"),
    (31, "Manila: China did illegal research in EEZ.", "Manila"),
    (32, "Balochistan: gunmen kill 11 coal miners.", "Reports"),
    (33, "Bangladesh: clashes kill 2 after Hasina plan.", "Reports"),
    (34, "Duterte ICC trial opens Mon; 500+ victims.", "ICC"),
    (35, "Myanmar: weekend airstrike toll rises to 50.", "Reports"),
    (36, "Congo Ebola: 6,025 dead, 12,254 cases.", "Reports"),
    (37, "Albanese in Mexico after Costa Rica bars entry.", "Reports"),
    (38, "Tribunal rejects Argentina bid on Falklands oil.", "Reports"),
    (39, "Copa final: Palmeiras vs Estudiantes.", "Reports"),
]

TIMELINE = [
    ("03:54", "IRGC mine claim"),
    ("07:30", "Kyiv: 101 downed"),
    ("10:18", "Gaza strikes"),
    ("15:04", "AP: 4 killed"),
    ("21:38", "3rd tanker hit"),
]

DATE_CHECK = ("EXCLUDED: France recession — data out Fri 27 Nov (INSEE) • Duterte trial "
              "opens Mon 30 Nov (ICC) • Taiwan vote was Sat 28 Nov • LA quake Sat 28 Nov • "
              "MSF Gaza strike Fri 27 Nov • 2 Hormuz tankers hit Sat 28 Nov • Russia 1,246 "
              "drones = night of 28 Nov • EU summit / Bill 21 / Cloud One = 27 Nov")

# ---------- fonts ----------
def font(path, size):
    return ImageFont.truetype(path, size)

def tw(draw, text, fnt, max_w):
    """Wrap text to fit max_w pixels; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap and truncate with ellipsis to max_lines."""
    lines = tw(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "…", font=fnt) > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "…"
    return lines

def center_text(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w

def chip(draw, x, y, text, fnt, fill, fg, pad=6, h=18):
    w = draw.textlength(text, font=fnt) + pad * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=fill)
    draw.text((x + pad, y + (h - fnt.size) / 2 - 1), text, font=fnt, fill=fg)
    return w

# ---------- flat illustrations (simple geometric shapes, no photos) ----------
def draw_ballot(d, x, y, w, h, c1, c2):
    # ballot box + ballot slip + check mark
    d.rectangle([x + w * 0.18, y + h * 0.45, x + w * 0.82, y + h * 0.92], fill=c1)
    d.rectangle([x + w * 0.10, y + h * 0.38, x + w * 0.90, y + h * 0.48], fill=NAVY)
    d.polygon([(x + w * 0.38, y + h * 0.05), (x + w * 0.62, y + h * 0.05),
               (x + w * 0.58, y + h * 0.42), (x + w * 0.42, y + h * 0.42)], fill=WHITE)
    d.line([(x + w * 0.30, y + h * 0.72), (x + w * 0.45, y + h * 0.85),
            (x + w * 0.72, y + h * 0.58)], fill=WHITE, width=5)

def draw_tanker(d, x, y, w, h, c1, c2):
    # sea, tanker hull, explosion star
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(38, 80, 110))
    d.polygon([(x + w * 0.06, y + h * 0.55), (x + w * 0.94, y + h * 0.55),
               (x + w * 0.86, y + h * 0.78), (x + w * 0.14, y + h * 0.78)], fill=(60, 60, 66))
    d.rectangle([x + w * 0.58, y + h * 0.30, x + w * 0.80, y + h * 0.55], fill=(60, 60, 66))
    d.rectangle([x + w * 0.62, y + h * 0.18, x + w * 0.68, y + h * 0.30], fill=(60, 60, 66))
    cx, cy, r = x + w * 0.24, y + h * 0.30, h * 0.26
    pts = []
    for i in range(12):
        ang = math.pi * i / 6 - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=RED)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 200, 60))

def draw_drone(d, x, y, w, h, c1, c2):
    # quadcopter silhouette + city skyline
    for bx, by in [(x + w * 0.10, y + h * 0.55), (x + w * 0.20, y + h * 0.55),
                   (x + w * 0.75, y + h * 0.55), (x + w * 0.85, y + h * 0.55)]:
        d.rectangle([bx - 2, by - 2, bx + 2, by + 2], fill=NAVY)
    d.line([(x + w * 0.15, y + h * 0.55), (x + w * 0.85, y + h * 0.55)], fill=NAVY, width=3)
    d.rectangle([x + w * 0.38, y + h * 0.50, x + w * 0.62, y + h * 0.66], fill=NAVY)
    d.line([(x + w * 0.50, y + h * 0.66), (x + w * 0.50, y + h * 0.80)], fill=NAVY, width=2)
    for bx, bh in [(0.05, 0.30), (0.22, 0.45), (0.40, 0.25), (0.60, 0.40), (0.78, 0.32)]:
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + 0.13), y + h], fill=(120, 120, 120))
    d.polygon([(x + w * 0.68, y + h * 0.10), (x + w * 0.76, y + h * 0.22),
               (x + w * 0.60, y + h * 0.22)], fill=RED)

def draw_flags(d, x, y, w, h, c1, c2):
    # two flags on poles
    d.line([(x + w * 0.30, y + h * 0.15), (x + w * 0.30, y + h * 0.90)], fill=NAVY, width=3)
    d.line([(x + w * 0.70, y + h * 0.15), (x + w * 0.70, y + h * 0.90)], fill=NAVY, width=3)
    d.polygon([(x + w * 0.30, y + h * 0.15), (x + w * 0.52, y + h * 0.25),
               (x + w * 0.30, y + h * 0.38)], fill=c1)
    d.polygon([(x + w * 0.70, y + h * 0.15), (x + w * 0.48, y + h * 0.25),
               (x + w * 0.70, y + h * 0.38)], fill=c2)
    d.rectangle([x + w * 0.44, y + h * 0.55, x + w * 0.56, y + h * 0.62], fill=GOLD)

def draw_split(d, x, y, w, h, c1, c2):
    # two arrows pulling apart
    d.line([(x + w * 0.50, y + h * 0.50), (x + w * 0.18, y + h * 0.30)], fill=c1, width=5)
    d.polygon([(x + w * 0.18, y + h * 0.30), (x + w * 0.34, y + h * 0.26),
               (x + w * 0.32, y + h * 0.42)], fill=c1)
    d.line([(x + w * 0.50, y + h * 0.50), (x + w * 0.82, y + h * 0.70)], fill=c2, width=5)
    d.polygon([(x + w * 0.82, y + h * 0.70), (x + w * 0.66, y + h * 0.74),
               (x + w * 0.68, y + h * 0.58)], fill=c2)
    d.ellipse([x + w * 0.44, y + h * 0.44, x + w * 0.56, y + h * 0.56], fill=NAVY)

def draw_tent(d, x, y, w, h, c1, c2):
    # tent + medical cross
    d.polygon([(x + w * 0.10, y + h * 0.85), (x + w * 0.50, y + h * 0.25),
               (x + w * 0.90, y + h * 0.85)], fill=c1)
    d.polygon([(x + w * 0.42, y + h * 0.85), (x + w * 0.50, y + h * 0.60),
               (x + w * 0.58, y + h * 0.85)], fill=(60, 40, 30))
    d.rectangle([x + w * 0.68, y + h * 0.12, x + w * 0.94, y + h * 0.38], fill=WHITE)
    d.rectangle([x + w * 0.76, y + h * 0.18, x + w * 0.86, y + h * 0.32], fill=RED)
    d.rectangle([x + w * 0.72, y + h * 0.22, x + w * 0.90, y + h * 0.28], fill=RED)

def draw_boat(d, x, y, w, h, c1, c2):
    # rescue boat on waves
    d.polygon([(x + w * 0.10, y + h * 0.45), (x + w * 0.90, y + h * 0.45),
               (x + w * 0.78, y + h * 0.72), (x + w * 0.22, y + h * 0.72)], fill=c1)
    d.rectangle([x + w * 0.45, y + h * 0.15, x + w * 0.55, y + h * 0.45], fill=NAVY)
    d.polygon([(x + w * 0.55, y + h * 0.15), (x + w * 0.85, y + h * 0.30),
               (x + w * 0.55, y + h * 0.38)], fill=RED)
    for wy in (0.78, 0.88):
        d.arc([x, y + h * wy, x + w, y + h * wy + h * 0.16], 0, 180, fill=(38, 80, 110), width=3)

def draw_rain(d, x, y, w, h, c1, c2):
    # storm cloud + rain + waves
    d.ellipse([x + w * 0.12, y + h * 0.12, x + w * 0.55, y + h * 0.45], fill=(90, 110, 130))
    d.ellipse([x + w * 0.40, y + h * 0.05, x + w * 0.88, y + h * 0.42], fill=(70, 90, 110))
    for rx in (0.20, 0.38, 0.56, 0.74):
        d.line([(x + w * rx, y + h * 0.52), (x + w * (rx - 0.05), y + h * 0.68)],
               fill=(38, 80, 140), width=3)
    d.arc([x + w * 0.05, y + h * 0.78, x + w * 0.45, y + h * 0.98], 180, 360,
          fill=(38, 80, 110), width=3)
    d.arc([x + w * 0.55, y + h * 0.78, x + w * 0.95, y + h * 0.98], 180, 360,
          fill=(38, 80, 110), width=3)

def draw_vial(d, x, y, w, h, c1, c2):
    # vaccine vial + syringe
    d.rectangle([x + w * 0.30, y + h * 0.30, x + w * 0.52, y + h * 0.85], fill=c1)
    d.rectangle([x + w * 0.30, y + h * 0.18, x + w * 0.52, y + h * 0.30], fill=NAVY)
    d.line([(x + w * 0.62, y + h * 0.15), (x + w * 0.88, y + h * 0.55)], fill=GREY, width=3)
    d.polygon([(x + w * 0.70, y + h * 0.35), (x + w * 0.82, y + h * 0.30),
               (x + w * 0.86, y + h * 0.48), (x + w * 0.74, y + h * 0.52)], fill=(200, 220, 235))
    d.line([(x + w * 0.88, y + h * 0.55), (x + w * 0.96, y + h * 0.68)], fill=GREY, width=2)

def draw_storm(d, x, y, w, h, c1, c2):
    # dark cloud + lightning + snowflake dots
    d.ellipse([x + w * 0.08, y + h * 0.18, x + w * 0.55, y + h * 0.55], fill=(60, 70, 90))
    d.ellipse([x + w * 0.42, y + h * 0.08, x + w * 0.92, y + h * 0.50], fill=(45, 55, 75))
    d.polygon([(x + w * 0.52, y + h * 0.52), (x + w * 0.40, y + h * 0.78),
               (x + w * 0.52, y + h * 0.78), (x + w * 0.44, y + h * 0.95),
               (x + w * 0.62, y + h * 0.62), (x + w * 0.50, y + h * 0.62)],
              fill=(255, 200, 60))
    for sx, sy in [(0.15, 0.80), (0.30, 0.88), (0.80, 0.82)]:
        d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2, y + h * sy + 2],
                  fill=(180, 200, 220))

def draw_chart(d, x, y, w, h, c1, c2):
    # rising bars + arrow
    base = y + h * 0.85
    bars = [(0.08, 0.30, c2), (0.26, 0.45, c1), (0.44, 0.38, c2),
            (0.62, 0.60, c1), (0.80, 0.75, (21, 128, 61))]
    for bx, bh, col in bars:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + 0.14), base], fill=col)
    d.line([(x + w * 0.05, base - h * 0.28), (x + w * 0.95, base - h * 0.78)],
           fill=RED, width=3)
    d.polygon([(x + w * 0.95, base - h * 0.78), (x + w * 0.82, base - h * 0.78),
               (x + w * 0.92, base - h * 0.62)], fill=RED)

ART = {"ballot": draw_ballot, "tanker": draw_tanker, "drone": draw_drone,
       "flags": draw_flags, "split": draw_split, "tent": draw_tent,
       "boat": draw_boat, "rain": draw_rain, "vial": draw_vial,
       "storm": draw_storm, "chart": draw_chart}

# ---------- card drawing ----------
def draw_card(d, x, y, w, h, card, hero=False):
    n, region, place, status, stat, banner, head, body, src, art = card
    rcol = RCOL[region]
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=2, fill=PAPER)
    # top strip: number + region
    d.rectangle([x, y, x + w, y + 20], fill=rcol)
    f_num = font(SANS_B, 11)
    d.text((x + 6, y + 3), str(n), font=f_num, fill=WHITE)
    f_reg = font(SANS_B, 10)
    d.text((x + 24, y + 4), region, font=f_reg, fill=WHITE)
    # status chip top-right (inside strip)
    f_st = font(SANS_B, 8)
    stw = d.textlength(status, font=f_st) + 10
    sx = x + w - stw - 4
    fill = STATUS_FILL[status]
    fg = STATUS_FG[status]
    d.rounded_rectangle([sx, y + 3, sx + stw, y + 17], radius=7, fill=fill,
                        outline=RED_DK if status == "CLAIM" else None, width=1)
    d.text((sx + 5, y + 5), status, font=f_st, fill=fg)
    # place line
    f_pl = font(SANS_B, 9 if hero else 8)
    d.text((x + 6, y + 22), place, font=f_pl, fill=GREY)
    # illustration (fixed slot so nothing below can overflow)
    ill_h = 68 if hero else 36
    iw = w - 12
    ix, iy = x + 6, y + 34
    d.rectangle([ix, iy, ix + iw, iy + ill_h], fill=(235, 230, 210),
                outline=(200, 190, 160))
    ART[art](d, ix + 4, iy + 3, iw - 8, ill_h - 6, rcol, NAVY)
    cy = iy + ill_h + 3
    # stat chip
    stat_h = 16 if hero else 14
    if stat:
        f_sc = font(SANS_B, 10 if hero else 9)
        sw = d.textlength(stat, font=f_sc) + 12
        sw = min(sw, w - 12)
        d.rectangle([x + 6, cy, x + 6 + sw, cy + stat_h], fill=NAVY)
        d.text((x + 12, cy + 2), stat, font=f_sc, fill=(255, 200, 60))
        cy += stat_h + 2
    # banner (hero only)
    if banner:
        f_bn = font(SANS_B, 10)
        d.text((x + 6, cy), banner, font=f_bn, fill=RED)
        cy += 12
    # headline (max 2 lines)
    f_hd = font(SANS_B, 20 if hero else 12)
    hd_lead = 22 if hero else 14
    hl = fit_lines(d, head, f_hd, w - 12, 2)
    for line in hl:
        d.text((x + 6, cy), line, font=f_hd, fill=NAVY)
        cy += hd_lead
    cy += 2
    # body: clamp lines so text never passes the source line
    src_y = y + h - 12
    f_bd = font(SANS, 12 if hero else 10)
    bd_lead = 13 if hero else 11
    avail = max(1, (src_y - 2 - cy) // bd_lead)
    bl = fit_lines(d, body, f_bd, w - 12, min(2, avail))
    for line in bl:
        d.text((x + 6, cy), line, font=f_bd, fill=INK)
        cy += bd_lead
    # source (fixed at card bottom)
    f_sr = font(SANS, 9)
    d.text((x + 6, src_y), src, font=f_sr, fill=GREY)

# ---------- map ----------
MAP_X0, MAP_Y0, KX, KY = 18, 738, 0.95, 1.46

def lonlat(lon, lat):
    return (MAP_X0 + (lon + 170) * KX, MAP_Y0 + (75 - lat) * KY)

CONTINENTS = [
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-115, 73), (-105, 72),
     (-95, 80), (-85, 73), (-80, 70), (-75, 62), (-70, 45), (-75, 35),
     (-80, 25), (-85, 20), (-90, 15), (-95, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-80, -5), (-80, -15), (-70, -20), (-70, -35),
     (-65, -45), (-68, -55), (-60, -50), (-55, -35), (-50, -30), (-40, -20),
     (-35, -8), (-40, 0), (-50, 0), (-60, 5), (-70, 10)],
    [(-10, 35), (-5, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 20), (43, 12), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20),
     (30, -30), (20, -35), (15, -30), (12, -18), (12, -5), (8, 4), (-8, 4),
     (-15, 10), (-17, 15), (-15, 25)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 68), (10, 64), (5, 58), (0, 50), (-5, 48), (-10, 44)],
    [(30, 62), (40, 68), (50, 70), (60, 72), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 76), (120, 73), (130, 72), (140, 72), (150, 70),
     (160, 66), (170, 66), (178, 65), (170, 60), (162, 58), (158, 52),
     (150, 45), (142, 40), (135, 35), (130, 32), (127, 35), (122, 38),
     (120, 30), (115, 22), (110, 20), (105, 10), (100, 8), (95, 15),
     (90, 22), (85, 20), (80, 15), (77, 8), (75, 12), (70, 20), (65, 25),
     (60, 25), (55, 26), (50, 29), (48, 30), (43, 32), (38, 36), (35, 36),
     (30, 36), (28, 41), (25, 40), (22, 40)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (150, -22),
     (145, -15), (142, -11), (137, -12), (132, -12), (126, -14), (122, -17),
     (118, -20)],
]

# pins: (story n, region, lon, lat, badge_x, badge_y) — badge None = true point
PINS = [
    (1, "EUROPE", -3.7, 40.4, None, None),
    (2, "MIDDLE EAST", 56.5, 26.5, 248, 780),
    (3, "RUSSIA-UKRAINE", 31, 49, 200, 742),
    (4, "MIDDLE EAST", 45, 24.5, 244, 812),
    (5, "E. ASIA", 121, 23.5, None, None),
    (6, "MIDDLE EAST", 34.8, 31.5, 224, 758),
    (7, "MIDDLE EAST", 34.45, 31.5, 192, 804),
    (8, "EUROPE", 24.8, 35.2, 218, 790),
    (9, "LATIN AMERICA", -78.5, -1.5, None, None),
    (10, "AFRICA", 30, 13, 196, 836),
    (11, "AFRICA", 32.5, 0.5, 230, 846),
    (12, "N. AMERICA", -95, 39, None, None),
    (13, "GLOBAL", -74, 40.7, 132, 748),
]

BRIEF_REGION = {14: "EUROPE", 15: "EUROPE", 16: "MIDDLE EAST", 17: "MIDDLE EAST",
                18: "MIDDLE EAST", 19: "MIDDLE EAST", 20: "RUSSIA-UKRAINE",
                21: "AFRICA", 22: "RUSSIA-UKRAINE", 23: "RUSSIA-UKRAINE",
                24: "RUSSIA-UKRAINE", 25: "RUSSIA-UKRAINE", 26: "N. AMERICA",
                27: "N. AMERICA", 28: "N. AMERICA", 29: "GLOBAL",
                30: "E. ASIA", 31: "E. ASIA", 32: "S. ASIA", 33: "S. ASIA",
                34: "SE ASIA", 35: "SE ASIA", 36: "AFRICA",
                37: "LATIN AMERICA", 38: "LATIN AMERICA", 39: "LATIN AMERICA"}

def draw_map(d):
    d.rectangle([14, 738, 364, 928], fill=MAP_SEA, outline=NAVY, width=2)
    for poly in CONTINENTS:
        pts = [lonlat(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=MAP_LAND, outline=MAP_LINE)
    f_pin = font(SANS_B, 11)
    for n, region, lon, lat, bx, by in PINS:
        tx, ty = lonlat(lon, lat)
        cx, cy = (bx, by) if bx is not None else (tx, ty)
        if bx is not None:
            d.line([(cx, cy), (tx, ty)], fill=NAVY, width=1)
            d.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=NAVY)
        col = RCOL[region]
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=col, outline=WHITE, width=2)
        t = str(n)
        twd = d.textlength(t, font=f_pin)
        d.text((cx - twd / 2, cy - 7), t, font=f_pin, fill=WHITE)

def draw_also(d, x0, y0, col_w):
    f_hd = font(SANS_B, 12)
    d.text((x0, y0), "ALSO ON SUNDAY 29 NOVEMBER — 26 MORE DATED BRIEFS",
           font=f_hd, fill=RED)
    f_b = font(SANS, 10)
    f_bb = font(SANS_B, 10)
    f_n = font(SANS_B, 10)
    rows = 13
    rh = 15
    for i, (n, text, src) in enumerate(BRIEFS):
        col = i // rows
        row = i % rows
        x = x0 + col * col_w
        y = y0 + 20 + row * rh
        colr = RCOL[BRIEF_REGION[n]]
        # number square
        d.rectangle([x, y, x + 16, y + 13], fill=colr)
        t = str(n)
        d.text((x + 8 - d.textlength(t, font=f_n) / 2, y + 1), t, font=f_n, fill=WHITE)
        # text: bold lead word(s) + rest, then source in grey
        lead = text.split(":")[0] if ":" in text and len(text.split(":")[0]) <= 14 else text.split(" ")[0]
        rest = text[len(lead):]
        tx = x + 20
        d.text((tx, y + 1), lead, font=f_bb, fill=NAVY)
        lw = d.textlength(lead, font=f_bb)
        full = rest + " — " + src
        fl = fit_lines(d, full, f_b, col_w - 20 - lw - 4, 1)
        d.text((tx + lw, y + 1), fl[0] if fl else "", font=f_b, fill=INK)

# ---------- page ----------
def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([2, 2, W - 3, H - 3], outline=NAVY, width=3)
    d.rectangle([7, 7, W - 8, H - 8], outline=NAVY, width=1)

    # masthead
    f_mh = font(SANS_B, 13)
    d.text((14, 11), "THE WORLD IN ONE DAY", font=f_mh, fill=RED)
    f_mr = font(SANS_B, 12)
    mr = "39 DATED STORIES • 10 REGIONS • ALL FROM SUN 29 NOV 2026 (UTC)"
    d.text((1010 - d.textlength(mr, font=f_mr), 12), mr, font=f_mr, fill=NAVY)
    d.line([(14, 34), (1010, 34)], fill=NAVY, width=1)

    # title
    f_t = font(SERIF_B, 54)
    center_text(d, W // 2, 38, "Sunday 29 November 2026", f_t, NAVY)
    # subhead
    f_sh = font(SANS_B, 15)
    center_text(d, W // 2, 98,
                "SPAIN VOTES RIGHT  •  3RD TANKER HIT OFF HORMUZ  •  1,000-DRONE NIGHTS",
                f_sh, RED)

    # region chips
    f_ch = font(SANS_B, 10)
    chips = []
    total = 0
    for name, col in REGIONS:
        label = f"{name} {REGION_COUNT[name]}"
        wch = d.textlength(label, font=f_ch) + 14
        chips.append((label, col, wch))
        total += wch
    total += 6 * (len(chips) - 1)
    x = (W - total) // 2
    for label, col, wch in chips:
        d.rounded_rectangle([x, 120, x + wch, 140], radius=10, fill=col)
        d.text((x + 7, 124), label, font=f_ch, fill=WHITE)
        x += wch + 6

    # timeline strip
    d.rectangle([14, 142, 1010, 162], fill=NAVY)
    f_tl = font(SANS_B, 11)
    d.text((22, 146), "SUNDAY UTC", font=f_tl, fill=(255, 200, 60))
    tx = 120
    f_ti = font(SANS, 11)
    for t, ev in TIMELINE:
        d.text((tx, 146), t, font=f_tl, fill=(255, 200, 60))
        tx += d.textlength(t, font=f_tl) + 5
        d.text((tx, 146), ev, font=f_ti, fill=WHITE)
        tx += d.textlength(ev, font=f_ti) + 14

    # hero row: 3 large cards
    hx = [14, 350, 686]
    for i, card in enumerate(CARDS[:3]):
        draw_card(d, hx[i], 168, 324, 224, card, hero=True)

    # medium rows: 10 cards, 5 per row
    mx = [14, 215, 416, 617, 818]
    for i, card in enumerate(CARDS[3:]):
        row = i // 5
        col = i % 5
        draw_card(d, mx[col], 398 + row * 161, 192, 155, card, hero=False)

    # bottom: map + also list
    f_bh = font(SANS_B, 12)
    d.text((14, 720), "WHERE IT HAPPENED • SCENES 1–13", font=f_bh, fill=RED)
    draw_map(d)
    f_lg = font(SANS, 9)
    d.text((14, 932), "Pins 1–13 = stories 1–13, color-coded by region",
           font=f_lg, fill=GREY)
    draw_also(d, 372, 720, 318)

    # date check strip
    d.rectangle([14, 946, 1010, 976], fill=RED_DK)
    f_dc = font(SANS_B, 10)
    dc_lines = fit_lines(d, "DATE CHECK — " + DATE_CHECK, f_dc, 1010 - 14 - 16, 2)
    yy = 949
    for line in dc_lines:
        d.text((20, yy), line, font=f_dc, fill=WHITE)
        yy += 13

    # footer
    f_f1 = font(SANS_B, 10)
    d.text((14, 980),
           "HOW SURE: CONFIRMED = 2+ outlets  •  OFFICIAL = on the record  •  "
           "REPORTED = single wire / local  •  CLAIM = one side's account, unverified",
           font=f_f1, fill=NAVY)
    f_f2 = font(SANS, 9)
    d.text((14, 994),
           "All 39 stories are dated Sunday 29 November 2026 (UTC). Scenes and map are "
           "drawn in code, not photographs.",
           font=f_f2, fill=GREY)
    d.text((14, 1005),
           "Sources: Reuters, AP, BBC, Al Jazeera, NPR, CNN, DW, France 24, SCMP, NHK, "
           "ABC, Politico, Foreign Policy, The Guardian, Channel News Asia, Sky, go.com, "
           "ICC, WHO, UKMTO, market data",
           font=f_f2, fill=GREY)

    img.save(OUT, optimize=True)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)
    print("wrote", OUT, img.size)
    return img

if __name__ == "__main__":
    import hashlib
    build()
    with open(OUT, "rb") as f:
        print("entry.png sha256:", hashlib.sha256(f.read()).hexdigest())
    print("size:", os.path.getsize(OUT), "bytes")
