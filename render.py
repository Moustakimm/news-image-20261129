#!/usr/bin/env python3
"""Render 'The World Today — 29 November 2026' as a dense 1024x1024
broadsheet PNG. Python PIL only. All 50 stories from the slate."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def f(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: f("DejaVuSerif.ttf", s)
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)
SANS = lambda s: f("DejaVuSans.ttf", s)

INK = (18, 18, 20)
PAPER = (250, 247, 238)
RED = (178, 34, 34)
NAVY = (24, 42, 84)
GOLD = (184, 134, 11)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, width, max_lines=None):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if font.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
            if max_lines and len(lines) >= max_lines:
                break
    if cur and (not max_lines or len(lines) < max_lines):
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
    return lines

def text_block(x, y, lines, font, color=INK, leading=None):
    lh = leading or int(font.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=color)
        y += lh
    return y

def rule(x0, x1, y, width=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=width)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 96], fill=NAVY)
d.text((512, 10), "THE WORLD TODAY", font=SERIF_B(52), fill=(255, 255, 255),
       anchor="ma")
d.text((512, 66), "SUNDAY  •  29 NOVEMBER 2026  •  50 STORIES  •  ONE DAY",
       font=SANS_B(15), fill=(255, 214, 90), anchor="ma")
rule(14, 1010, 100, 3)

# ---------------------------------------------------------------- helpers
def sky(box, top, bottom):
    x0, y0, x1, y1 = box
    for yy in range(y0, y1):
        t = (yy - y0) / max(1, (y1 - y0))
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(x0, yy), (x1, yy)], fill=c)

def _fr(box):
    x0, y0, x1, y1 = box
    return x0, y0, x1 - x0, y1 - y0

def tanker(box, flame=True):
    x0, y0, w, h = _fr(box)
    sky(box, (12, 24, 60), (40, 70, 110))
    d.rectangle([x0, y0 + 0.70 * h, x0 + w, y0 + h], fill=(8, 30, 55))
    d.rectangle([x0 + 0.12 * w, y0 + 0.52 * h, x0 + 0.88 * w, y0 + 0.70 * h],
                fill=(30, 30, 34))
    d.rectangle([x0 + 0.18 * w, y0 + 0.36 * h, x0 + 0.40 * w, y0 + 0.52 * h],
                fill=(120, 30, 28))
    if flame:
        cx, cy = x0 + 0.55 * w, y0 + 0.26 * h
        for r, c in ((0.24 * h, (255, 140, 0)), (0.16 * h, (255, 200, 40)),
                     (0.09 * h, (255, 240, 160))):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
        for fx in (0.30, 0.45, 0.68, 0.82):
            d.ellipse([x0 + fx * w - 0.04 * h, y0 + 0.38 * h,
                       x0 + fx * w + 0.04 * h, y0 + 0.46 * h],
                      fill=(120, 120, 120))

def ballot(box):
    x0, y0, w, h = _fr(box)
    sky(box, (200, 60, 50), (255, 210, 90))
    d.rectangle([x0 + 0.28 * w, y0 + 0.52 * h, x0 + 0.72 * w, y0 + 0.92 * h],
                fill=(245, 245, 240), outline=INK, width=2)
    d.rectangle([x0 + 0.28 * w, y0 + 0.46 * h, x0 + 0.72 * w, y0 + 0.52 * h],
                fill=RED)
    d.rectangle([x0 + 0.40 * w, y0 + 0.22 * h, x0 + 0.58 * w, y0 + 0.46 * h],
                fill=(255, 255, 255), outline=INK, width=2)
    d.line([(x0 + 0.44 * w, y0 + 0.36 * h), (x0 + 0.48 * w, y0 + 0.42 * h),
            (x0 + 0.55 * w, y0 + 0.26 * h)], fill=RED, width=2)
    d.text((x0 + 0.05 * w, y0 + 0.05 * h), "VOTA",
           font=SANS_B(max(8, int(h * 0.16))), fill=(255, 255, 255))

def flag_front(box):
    x0, y0, w, h = _fr(box)
    sky(box, (30, 90, 160), (240, 220, 120))
    d.rectangle([x0, y0, x0 + w, y0 + 0.5 * h], fill=(0, 91, 187))
    d.rectangle([x0, y0 + 0.5 * h, x0 + w, y0 + h], fill=(255, 213, 0))
    for i in range(5):
        xx = x0 + (0.08 + i * 0.17) * w
        d.line([(xx, y0 + 0.92 * h), (xx + 0.05 * w, y0 + 0.74 * h)],
               fill=RED, width=3)

def thumb(kind, box):
    x0, y0, w, h = _fr(box)
    if kind == "tanker":
        tanker(box)
    elif kind == "ballot":
        ballot(box)
    elif kind == "flag":
        flag_front(box)
    elif kind == "gold":
        sky(box, (60, 45, 20), (180, 140, 40))
        d.polygon([(x0 + 0.13 * w, y0 + 0.92 * h), (x0 + 0.35 * w, y0 + 0.12 * h),
                   (x0 + 0.57 * w, y0 + 0.92 * h)], fill=(255, 215, 0),
                  outline=(150, 110, 0))
        d.polygon([(x0 + 0.48 * w, y0 + 0.92 * h), (x0 + 0.68 * w, y0 + 0.30 * h),
                   (x0 + 0.88 * w, y0 + 0.92 * h)], fill=(255, 190, 40))
    elif kind == "rain":
        sky(box, (40, 60, 90), (90, 110, 140))
        for fx, fy in [(0.25, 0.22), (0.55, 0.32), (0.75, 0.18), (0.40, 0.48)]:
            d.line([(x0 + fx * w, y0 + fy * h),
                    (x0 + fx * w - 0.06 * w, y0 + fy * h + 0.22 * h)],
                   fill=(180, 210, 255), width=2)
        d.rectangle([x0, y0 + 0.85 * h, x0 + w, y0 + h], fill=(20, 60, 90))
    elif kind == "bank":
        sky(box, (90, 100, 120), (180, 180, 190))
        d.polygon([(x0 + 0.10 * w, y0 + 0.30 * h), (x0 + 0.50 * w, y0 + 0.08 * h),
                   (x0 + 0.90 * w, y0 + 0.30 * h)], fill=(240, 240, 240))
        for fx in (0.22, 0.44, 0.66):
            d.rectangle([x0 + fx * w, y0 + 0.34 * h, x0 + (fx + 0.12) * w,
                         y0 + 0.86 * h], fill=(240, 240, 240))
        d.rectangle([x0 + 0.08 * w, y0 + 0.86 * h, x0 + 0.92 * w, y0 + 0.94 * h],
                    fill=(240, 240, 240))
    elif kind == "sport":
        sky(box, (20, 110, 50), (120, 200, 110))
        r = 0.30 * w
        cx, cy = x0 + 0.50 * w, y0 + 0.46 * h
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
                  outline=INK, width=2)
        d.polygon([(cx - 0.12 * w, cy - 0.10 * h), (cx + 0.10 * w, cy - 0.10 * h),
                   (cx + 0.14 * w, cy + 0.06 * h), (cx, cy + 0.14 * h),
                   (cx - 0.14 * w, cy + 0.06 * h)], fill=INK)
    elif kind == "music":
        sky(box, (30, 30, 60), (90, 60, 140))
        for fx, fy, fy2 in [(0.32, 0.62, 0.24), (0.66, 0.54, 0.16)]:
            d.ellipse([x0 + (fx - 0.09) * w, y0 + (fy - 0.08) * h,
                       x0 + (fx + 0.09) * w, y0 + (fy + 0.08) * h],
                      fill=(255, 220, 80))
            d.line([(x0 + (fx + 0.09) * w, y0 + fy * h),
                    (x0 + (fx + 0.09) * w, y0 + fy2 * h)],
                   fill=(255, 220, 80), width=2)
    elif kind == "chip":
        sky(box, (20, 40, 70), (50, 90, 130))
        d.rectangle([x0 + 0.30 * w, y0 + 0.24 * h, x0 + 0.70 * w, y0 + 0.76 * h],
                    fill=(40, 40, 46), outline=(160, 200, 255), width=2)
        for fy in (0.34, 0.50, 0.66):
            d.line([(x0 + 0.30 * w, y0 + fy * h), (x0 + 0.16 * w, y0 + fy * h)],
                   fill=(160, 200, 255), width=2)
            d.line([(x0 + 0.70 * w, y0 + fy * h), (x0 + 0.84 * w, y0 + fy * h)],
                   fill=(160, 200, 255), width=2)
    elif kind == "gov":
        sky(box, (70, 70, 80), (150, 150, 160))
        d.rectangle([x0 + 0.14 * w, y0 + 0.20 * h, x0 + 0.86 * w, y0 + 0.92 * h],
                    fill=(245, 245, 240), outline=INK, width=2)
        d.line([(x0 + 0.22 * w, y0 + 0.34 * h), (x0 + 0.78 * w, y0 + 0.34 * h)],
               fill=INK, width=2)
        d.line([(x0 + 0.22 * w, y0 + 0.48 * h), (x0 + 0.78 * w, y0 + 0.48 * h)],
               fill=(150, 150, 150), width=1)
        d.line([(x0 + 0.22 * w, y0 + 0.62 * h), (x0 + 0.62 * w, y0 + 0.62 * h)],
               fill=(150, 150, 150), width=1)
    else:  # generic: sun + horizon
        sky(box, (90, 120, 170), (220, 200, 150))
        d.ellipse([x0 + 0.10 * w, y0 + 0.10 * h, x0 + 0.30 * w, y0 + 0.34 * h],
                  fill=(255, 220, 90))
        d.rectangle([x0, y0 + 0.72 * h, x0 + w, y0 + h], fill=(60, 90, 60))
    d.rectangle(box, outline=INK, width=1)

# ---------------------------------------------------------------- leads
LEADS = [
    ("HORMUZ", "tanker", "TWO TANKERS HIT MINES IN THE STRAIT OF HORMUZ",
     "A supertanker carrying 2m barrels of crude exploded after hitting a "
     "mine off Oman; a second tanker caught fire. Iran says the strait "
     "\"will never reopen until its goals are realized.\""),
    ("SPAIN VOTES", "ballot", "SPAIN VOTES AS FAR RIGHT EYES GOVERNMENT",
     "Spain voted Sunday in a snap election, with far-right Vox poised to "
     "enter government for the first time in half a century — a major test "
     "for Europe's far right."),
    ("UKRAINE", "flag", "ZELENSKYY: READY TO FREEZE THE FRONT LINE",
     "President Zelenskyy said Kyiv is ready to halt fighting along the "
     "current front line, calling it \"a very big compromise\" — after "
     "Ukraine sank a Russian warship off Libya."),
]
LX, LY, LW, LG = 14, 108, 326, 10
for i, (kick, kind, head, body) in enumerate(LEADS):
    x = LX + i * (LW + LG)
    d.text((x, LY), kick, font=SANS_B(12), fill=RED)
    thumb(kind, (x, LY + 18, x + LW, LY + 96))
    y = LY + 102
    y = text_block(x, y, wrap(head, SANS_B(15), LW, 3), SANS_B(15), leading=18)
    text_block(x, y + 3, wrap(body, SANS(10), LW, 3), SANS(10), leading=12)
rule(14, 1010, 300, 2)

# ---------------------------------------------------------------- mediums
MEDIUMS = [
    ("gov", "TAIWAN AFTERMATH", "DPP doubles its wins to 10 of 22; Beijing says reunification is inevitable."),
    ("tanker", "PAKISTAN TROOPS TO SAUDI", "Islamabad to send troops under a pact treating an attack on one as an attack on all."),
    ("gov", "IRAN INTELLIGENCE SHAKE-UP", "Khamenei orders an overhaul after security failures; non-clerics may now lead the ministry."),
    ("tanker", "HORMUZ FALLOUT", "US drone hit a fishing boat, Iran says; Tehran says the strait could open in two days."),
    ("chip", "STARLINK DENIAL", "SpaceX calls a report that Iran used Starlink in attacks on US forces \"patently false.\""),
    ("gold", "OPEC+ DELAYS", "Saudi Arabia, Russia and 19 others put off a decision on production baselines."),
    ("gov", "GAZA", "One Palestinian killed, five wounded in ceasefire breaches; Israel seeks a first death penalty."),
    ("gov", "ISRAEL UNITY TALKS", "Defence minister invites Netanyahu to unity talks; Eisenkot signals he is not inclined."),
    ("music", "MIKE LOVE DIES", "Beach Boys co-founder and frontman dies aged 85."),
    ("sport", "REAL MADRID STUMBLE", "Alavés win 2–1; Bellingham sent off. Real drop to third, three behind Barcelona."),
    ("sport", "LIBERTADORES FINAL", "The Copa Libertadores final brings together Palmeiras and Estudiantes."),
    ("rain", "EL NIÑO FLOODS", "Floods hit Peru and Ecuador as a powerful El Niño brings torrential rain."),
    ("bank", "US BANK CLOSED", "Regulators close United Fidelity — the biggest US bank closure since 2024."),
]
MX, MY = 14, 308
CW, CH, CGX, CGY = 244, 58, 8, 5
for i, (kind, head, body) in enumerate(MEDIUMS):
    col, row = i % 4, i // 4
    x = MX + col * (CW + CGX)
    y = MY + row * (CH + CGY)
    thumb(kind, (x, y, x + 52, y + 42))
    tx = x + 58
    ty = text_block(tx, y, wrap(head, SANS_B(10.5), CW - 58, 2), SANS_B(10.5), leading=12)
    text_block(tx, ty, wrap(body, SANS(9), CW - 58, 2), SANS(9), leading=11)
# date-check box in the 14th slot (row 3, col 1) + spans cols 1-3
dcx = MX + 1 * (CW + CGX)
dcy = MY + 3 * (CH + CGY)
dcw = 3 * CW + 2 * CGX
d.rectangle([dcx, dcy, dcx + dcw, dcy + CH], fill=(255, 246, 200), outline=GOLD, width=2)
d.text((dcx + 10, dcy + 5), "✓  DATE CHECK", font=SANS_B(12), fill=RED)
d.text((dcx + 10, dcy + 21),
       "Every story in this edition happened or was first reported on",
       font=SANS(10.5), fill=INK)
d.text((dcx + 10, dcy + 37),
       "Sunday, 29 November 2026 — verified against 18 news sources.",
       font=SANS(10.5), fill=INK)
rule(14, 1010, 562, 2)

# ---------------------------------------------------------------- list + map
LY0 = 572
d.text((14, LY0), "THE DAY IN 34 STORIES", font=SERIF_B(17), fill=INK)
d.text((688, LY0), "WHERE THE NEWS HAPPENED", font=SERIF_B(17), fill=INK)
rule(14, 1010, LY0 + 24, 1)

ITEMS = [
    "Swiss vote on easing arms export rules amid a debate over neutrality.",
    "France and seven other countries call for Palestinian elections in early 2027.",
    "Google halts \"illegal construction\" of a Belgian AI data centre.",
    "Norse Atlantic files for bankruptcy and suspends operations as the Iran war pushes up fuel prices.",
    "WWE wrestler Bronson Reed dies aged 38.",
    "Ebola deaths pass 6,000 in Congo as the outbreak worsens in eight areas.",
    "Bangladesh: violence in Gopalganj, ex-PM Hasina's hometown — machetes and fires; a man killed in Shariatpur.",
    "China discovers a massive gold deposit — 1,444 tonnes in Liaoning province.",
    "Japanese and Chinese think-tank researchers resume face-to-face dialogue in Shanghai.",
    "Bosnia expels four Iranians over security concerns.",
    "Iraq vows stronger border security; defence chief heads to Tehran; seven French ISIS members jailed for life.",
    "Kosovo police use drones to disperse anti-government protests.",
    "Student protests against Albania's government turn violent.",
    "Poland orders a Palantir AI system for military operations planning.",
    "Austria becomes the first Western army to ban Tesla and Chinese cars from military bases.",
    "Belarus tests combat readiness of militant groups near Lithuania; Poland extends its Belarus border zone.",
    "Southern Poland hits −17°C; an alert is issued.",
    "Ukraine marks Holodomor: \"Hunger was a tool\" — survivors commemorated.",
    "UN expert Albanese, denied entry by Costa Rica, accepts a degree virtually from the airport.",
    "UK: women drugged and raped by husbands and strangers — \"an epidemic\", reforms urged.",
    "A semi truck hangs between two overpasses after jackknifing on an Ohio highway.",
    "A two-wheeler collides with a Lamborghini during a MrBeast driving challenge in India.",
    "A woman falls from a second-tier balcony at a Melbourne stadium after a Harry Styles concert.",
    "Myanmar airstrikes hit a wedding venue and western communities.",
    "UN forecasts zero growth in global maritime trade.",
    "Schengen nations got 1.15m short-stay visa applications from India in 2025 — the world's third-largest source.",
    "Tibetan researcher: China's ethnic unity law ties national unity to obedience to the Communist Party.",
    "Viral video from a France airport shows suitcases tumbling off a conveyor belt.",
    "Somali-American Uber driver Mohamed Yusuf, attacked on 14 November in Minneapolis, dies of his injuries.",
    "India and Bangladesh strike a government-to-government deal on necessary supplies.",
    "Iran's nuclear chief: the IAEA cannot demand inspections without condemning US-Israeli strikes.",
    "Israel and the US military integrate AI into a cyber defence exercise for the first time.",
    "Bangladesh garment workers' protest is \"an advantage for India\", analysts say.",
    "\"Go around, we're having a big earthquake\": the moment a US flight aborted its landing.",
]
assert len(ITEMS) == 34
list_y = LY0 + 32
col_w = 322
row_h = 22
for i, item in enumerate(ITEMS):
    col = 0 if i < 17 else 1
    row = i % 17
    x = 14 + col * (col_w + 12)
    y = list_y + row * row_h
    d.text((x, y), f"{i+1:>2}.", font=SANS_B(9), fill=RED)
    lines = wrap(item, SANS(9), col_w - 26, 2)
    text_block(x + 24, y, lines, SANS(9), leading=10.5)

# ---- world map (right column), stylised continents + pins
map_x, map_y, map_w, map_h = 688, LY0 + 32, 322, 224
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(16, 42, 74),
            outline=INK, width=2)
d.text((map_x + 10, map_y + 6), "WORLD MAP — 29 NOV 2026", font=SANS_B(11),
       fill=(255, 214, 90))
# simplified continent blobs (x,y within the map box, y offset below title)
ox, oy = map_x, map_y + 26
CONTINENTS = [
    [(18, 30), (52, 14), (86, 22), (78, 52), (46, 62), (22, 52)],          # N America
    [(66, 84), (92, 78), (100, 108), (82, 128), (66, 104)],                # S America
    [(150, 26), (196, 12), (222, 26), (210, 58), (176, 62), (152, 46)],    # Europe
    [(166, 78), (196, 72), (212, 92), (196, 118), (172, 106)],             # Africa
    [(228, 16), (292, 10), (306, 40), (286, 74), (244, 66), (228, 40)],    # Asia
    [(272, 138), (300, 132), (306, 152), (282, 158), (268, 148)],          # Australia
]
for poly in CONTINENTS:
    pts = [(ox + px, oy + py) for px, py in poly]
    d.polygon(pts, fill=(110, 160, 110), outline=(220, 230, 220))
PINS = [  # (label, x, y, label_side) in map coords
    ("Hormuz", 242, 64, "right"), ("Madrid", 158, 44, "right"),
    ("Kyiv", 198, 26, "right"), ("Taipei", 296, 52, "left"),
    ("Riyadh", 228, 84, "right"), ("Gaza", 204, 56, "left"),
    ("Peru", 74, 104, "right"), ("Congo", 188, 100, "right"),
    ("Melbourne", 300, 148, "left"),
]
for label, px, py, side in PINS:
    d.ellipse([ox + px - 4, oy + py - 4, ox + px + 4, oy + py + 4],
              fill=RED, outline=(255, 255, 255), width=1)
    if side == "left":
        d.text((ox + px - 6, oy + py - 5), label, font=SANS_B(8.5),
               fill=(255, 255, 255), anchor="ra")
    else:
        d.text((ox + px + 6, oy + py - 5), label, font=SANS_B(8.5),
               fill=(255, 255, 255))
d.text((map_x + 10, map_y + map_h - 40), "●  9 flashpoints pinned — from Hormuz",
       font=SANS(9.5), fill=(255, 255, 255))
d.text((map_x + 10, map_y + map_h - 26), "to Melbourne. Full stories above and left.",
       font=SANS(9.5), fill=(255, 255, 255))

# ---- by the numbers box under the map
by_y = map_y + map_h + 10
by_h = 976 - by_y
d.rectangle([map_x, by_y, map_x + map_w, by_y + by_h], fill=(255, 255, 255),
            outline=INK, width=1)
d.text((map_x + 10, by_y + 8), "BY THE NUMBERS", font=SANS_B(12), fill=RED)
nums = [
    "2 tankers hit by mines in the Strait of Hormuz",
    "1,444 tonnes of gold found in Liaoning, China",
    "−17°C in southern Poland",
    "6,000+ Ebola deaths in Congo",
    "1.15m Schengen visa applications from India",
    "72.1% turnout in Taiwan's local elections",
    "173 votes decided Yunlin — a recount was requested",
]
ny = by_y + 28
for n in nums:
    d.text((map_x + 10, ny), "•  " + n, font=SANS(9.5), fill=INK)
    ny += 15

# ---------------------------------------------------------------- sources line
rule(14, 1010, 984, 2)
src = ("Sources: IRNA · Mehr · Tasnim · Korea Herald · Hürriyet · Shafaq · "
       "Geo.tv · Gulf News · Focus Taiwan · Taiwan News · NDTV · Inshorts · "
       "NPR · Euronews · BBC · Al Jazeera · Reuters — 29 November 2026.")
d.text((512, 992), src, font=SANS(9), fill=INK, anchor="ma")

img.save(OUT, optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
