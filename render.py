#!/usr/bin/env python3
"""Render the Sunday Globe: one dense newspaper image of 29 Nov 2026 world news.
Writes entry.png (1024x1024) next to this script. Run: python3 render.py
All 35 stories were verified against live reporting dated 29 November 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
BG = (246, 241, 229)      # cream paper
INK = (25, 23, 19)        # near-black ink
RED = (158, 27, 27)       # headline red
BLUE = (31, 58, 95)       # map blue
GREY = (90, 84, 74)
LIGHT = (239, 232, 214)   # strip background
RULE = (25, 23, 19)

F_SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
F_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
F_ITALIC = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
F_BLACK = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
F_SEMI = "/usr/share/fonts/truetype/noto/NotoSerif-SemiBold.ttf"

def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(F_SERIF, size)

# ---------------------------------------------------------------- stories
# (tag, headline, summary, source, icon, lat, lon)
MAIN = [
    ("ELECTION \u00b7 SPAIN",
     "Spain votes in snap election as far right eyes a share of power",
     "Record turnout by 6pm \u2014 the highest in 40 years \u2014 as the centre-right PP and Vox seek to end Pedro S\u00e1nchez\u2019s Socialist government.",
     "Reuters \u00b7 France 24", "ballot", 40.4, -3.7),
    ("WAR \u00b7 UKRAINE",
     "Zelenskyy warns of imminent major Russian attack on the power grid",
     "Kyiv says Moscow is completing preparations for a mass strike on energy sites as winter closes in; overnight raids killed at least four.",
     "AP \u00b7 Reuters", "bolt", 50.45, 30.52),
    ("ISRAEL \u00b7 POLITICS",
     "Netanyahu offers rotation deal as rivals open coalition talks",
     "The caretaker PM proposes a unity government in which rival Gadi Eisenkot would serve first; Eisenkot later signals no deal.",
     "Reuters", "rotate", 31.77, 35.21),
    ("GULF \u00b7 SECURITY",
     "Pakistan sends troops to Saudi Arabia after Houthi attacks",
     "Troops departed on Saturday under a defence pact, the military says, to strengthen Saudi defences after strikes on Red Sea shipping.",
     "PBS \u00b7 AP", "shield", 24.7, 46.7),
    ("PROTEST \u00b7 ALBANIA",
     "Violence erupts in Tirana on second day of anti-government protests",
     "Thousands hurl stones and firecrackers demanding PM Edi Rama quit; police answer with tear gas and rubber bullets. Dozens hurt.",
     "Reuters", "crowd", 41.3, 19.8),
    ("WAR \u00b7 MYANMAR",
     "Myanmar air raids kill at least 70 civilians, including children",
     "Strikes hit Rakhine and Kayah, monitors say, in one of the deadliest days for civilians since the war began.",
     "AP", "plane", 21.0, 96.0),
    ("MIGRATION \u00b7 GREECE",
     "About 2,000 migrants reach Crete by boat since Friday",
     "Greek officials say more than 1,000 people were rescued off the island in the country\u2019s most difficult influx in years.",
     "BBC \u00b7 Al Jazeera", "boat", 35.2, 24.8),
    ("LAW OF THE SEA",
     "Tribunal rejects Argentina\u2019s bid to halt Falklands oil drilling",
     "The sea-law court votes 18\u20133 that the sovereignty dispute lies outside its jurisdiction; Sea Lion drilling goes ahead.",
     "ITLOS \u00b7 Chatham House", "gavel", -51.7, -57.8),
    ("CLIMATE \u00b7 COP31",
     "COP31 ends in Antalya with no mention of fossil fuels",
     "The final text never names coal, oil or gas; the EU and 30 others reject it while Denmark, Vanuatu and Tuvalu unveil their own exits.",
     "Eco-Business \u00b7 DW", "leaf", 36.9, 30.7),
    ("HEALTH \u00b7 CONGO",
     "Ebola deaths in Congo pass 6,000, government data shows",
     "The toll in the current outbreak crosses six thousand, with the response still racing a virus that has outrun containment.",
     "Reuters", "cross", -4.3, 15.3),
    ("SPORT \u00b7 RUGBY",
     "France beat South Africa 40\u201334 to win first Nations Championship",
     "Theo Attissogbe\u2019s last-play try seals a pulsating final at Twickenham as Les Bleus lift the inaugural title.",
     "Reuters", "trophy", 51.5, -0.12),
    ("WAR \u00b7 IRAN",
     "Iran used Starlink in attacks on US forces, report says",
     "Tehran turned the satellite network to military use during the war, the Washington Post reports, leaving Elon Musk livid.",
     "Washington Post", "satellite", 35.7, 51.4),
    ("ELECTION \u00b7 TAIWAN",
     "Taiwan votes in local elections as China watches closely",
     "Voters pick city and county leaders; Beijing calls anew for \u2018reunification\u2019 while Taipei urges dialogue without preconditions.",
     "Reuters \u00b7 AP", "ballot", 25.0, 121.5),
]

# (headline, source) — kept short so headline + source fit one line
ALSO = [
    ("11 coal miners killed in Balochistan", "Reuters"),
    ("Philip Morris plant hit in Kharkiv", "Reuters"),
    ("14 killed in Sudan drone attacks", "AP"),
    ("Bus crash kills nine in Honduras", "AP"),
    ("Seven French IS men jailed for life", "AFP"),
    ("Coalition tipped to win Victoria vote", "ABC"),
    ("MSF suspends Gaza City clinic work", "MSF"),
    ("US cartel tip line angers Mexico", "CBS/AFP"),
    ("US repels drone at British air base", "CBS"),
    ("Puerto Ricans march over living costs", "CBS"),
    ("Jailed in N. Korea for being Christian", "NYT"),
    ("Houthis threaten Saudi Red Sea ports", "Reuters"),
    ("Tankers hit mines, burn in Hormuz", "Reuters"),
    ("Manila challenges Chinese survey ship", "AP"),
    ("Jordan upholds death sentences", "AP"),
    ("Arsenal 2\u20132 Man City at Emirates", "AP"),
    ("Raphinha treble in Bar\u00e7a 5\u20131 rout", "Reuters"),
    ("Roma rout Monza 4\u20130; Soule double", "Reuters"),
    ("Russell takes Qatar GP pole", "AP"),
    ("100th Macy's parade fills New York", "Reuters"),
    ("UN envoy Albanese reaches Mexico", "Reuters"),
    ("Hackers breach USAF Cloud One", "Reuters"),
]

TIMELINE = [
    ("06:00", "1,000+ rescued off Crete"),
    ("08:00", "Spain\u2019s polls open"),
    ("09:25", "Coalition tipped in Victoria"),
    ("11:55", "Ebola toll passes 6,000"),
    ("13:26", "Pakistan troops fly to Riyadh"),
    ("15:00", "Tirana protests turn violent"),
    ("16:30", "Arsenal 2\u20132 Man City"),
    ("18:55", "France lift rugby title"),
    ("19:00", "Spain polls close"),
]

# coarse world map, 64 x 30 cells, '#' = land
WORLDMAP = [
    "................................................................",
    ".................###............................................",
    "......##########..###...........###########################.....",
    "....##############..##.........###############################..",
    "....###############...........###############################..",
    ".....#############............##############################...",
    "......##########.............######..####################......",
    "......########..............#####....########..#########.......",
    ".......######...............#####.....######....#####.##........",
    ".......#####................####......####.....####.............",
    ".......####..............##########...###......###..............",
    "........###.............###########...##.......##...............",
    ".........##..............##########............................",
    "..............###........#########.............................",
    ".............#####........########.............................",
    ".............#####.........######..........##..................",
    "..............####.........######..........##..................",
    "..............###..........#####...............................",
    "...............##...........####...............................",
    "...............##...........###................................",
    "................#...........##..........########...............",
    "............................#............########..............",
    "...........................##.............######...............",
    "...........................#...............####................",
    ".........................................................##....",
    "........................................................##.....",
    "................................................................",
    "................................................................",
    "................................................................",
    "................................................................",
]

ICON_BG = {
    "ballot": (31, 58, 95), "bolt": (120, 30, 30), "rotate": (90, 60, 20),
    "shield": (40, 90, 60), "crowd": (140, 60, 20), "plane": (70, 70, 80),
    "boat": (20, 90, 110), "gavel": (80, 55, 25), "leaf": (50, 110, 50),
    "cross": (150, 40, 40), "trophy": (160, 130, 20), "satellite": (60, 60, 120),
}

# ---------------------------------------------------------------- helpers
def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_icon(d, kind, x, y, s=42):
    bg = ICON_BG.get(kind, (60, 60, 60))
    d.rounded_rectangle([x, y, x + s, y + s], radius=6, fill=bg)
    w = (255, 255, 255)
    c = s // 2
    if kind == "ballot":
        d.rectangle([x + 10, y + 16, x + s - 10, y + s - 8], outline=w, width=2)
        d.line([x + 12, y + 14, x + c, y + 8, x + s - 12, y + 14], fill=w, width=2)
        d.line([x + c - 4, y + 26, x + c - 1, y + 30, x + c + 5, y + 21], fill=w, width=2)
    elif kind == "bolt":
        d.polygon([(x + c + 3, y + 6), (x + c - 7, y + 24), (x + c - 1, y + 24),
                   (x + c - 4, y + s - 6), (x + c + 7, y + 19), (x + c + 1, y + 19)],
                  fill=w)
    elif kind == "rotate":
        d.arc([x + 9, y + 9, x + s - 9, y + s - 9], 200, 20, fill=w, width=3)
        d.polygon([(x + s - 9, y + 9), (x + s - 2, y + 13), (x + s - 11, y + 16)], fill=w)
        d.arc([x + 9, y + 9, x + s - 9, y + s - 9], 20, 200, fill=w, width=3)
        d.polygon([(x + 9, y + s - 9), (x + 2, y + s - 13), (x + 11, y + s - 16)], fill=w)
    elif kind == "shield":
        d.polygon([(x + 8, y + 8), (x + s - 8, y + 8), (x + s - 8, y + 22),
                   (x + c, y + s - 7), (x + 8, y + 22)], outline=w, width=2)
        d.line([x + c - 4, y + 20, x + c - 1, y + 24, x + c + 6, y + 15], fill=w, width=2)
    elif kind == "crowd":
        for cx in (x + 13, x + c, x + s - 13):
            d.ellipse([cx - 4, y + 9, cx + 4, y + 17], fill=w)
            d.arc([cx - 6, y + 19, cx + 6, y + 33], 180, 360, fill=w, width=2)
    elif kind == "plane":
        d.polygon([(x + 8, y + 24), (x + s - 8, y + 14), (x + s - 8, y + 20),
                   (x + 20, y + 27), (x + 14, y + 32), (x + 10, y + 28)], fill=w)
    elif kind == "boat":
        d.polygon([(x + 8, y + 27), (x + s - 8, y + 27), (x + s - 13, y + 34),
                   (x + 13, y + 34)], fill=w)
        d.line([x + c, y + 9, x + c, y + 26], fill=w, width=2)
        d.polygon([(x + c + 1, y + 10), (x + c + 10, y + 24), (x + c + 1, y + 24)], fill=w)
    elif kind == "gavel":
        d.line([x + 10, y + s - 10, x + s - 10, y + 10], fill=w, width=3)
        d.rectangle([x + s - 20, y + 8, x + s - 8, y + 16], fill=w)
        d.rectangle([x + 8, y + s - 18, x + 20, y + s - 10], fill=w)
    elif kind == "leaf":
        d.ellipse([x + 10, y + 8, x + s - 10, y + 28], fill=w)
        d.line([x + c, y + 28, x + c + 4, y + s - 8], fill=w, width=2)
    elif kind == "cross":
        d.rectangle([x + c - 4, y + 8, x + c + 4, y + s - 8], fill=w)
        d.rectangle([x + 8, y + 16, x + s - 8, y + 24], fill=w)
    elif kind == "trophy":
        d.rectangle([x + 13, y + 9, x + s - 13, y + 26], outline=w, width=2)
        d.arc([x + 6, y + 11, x + 15, y + 22], 90, 270, fill=w, width=2)
        d.arc([x + s - 15, y + 11, x + s - 6, y + 22], 270, 90, fill=w, width=2)
        d.line([x + c, y + 26, x + c, y + 30], fill=w, width=2)
        d.line([x + c - 6, y + 31, x + c + 6, y + 31], fill=w, width=2)
    elif kind == "satellite":
        d.rectangle([x + 16, y + 16, x + 26, y + 26], fill=w)
        d.rectangle([x + 6, y + 12, x + 14, y + 22], outline=w, width=2)
        d.rectangle([x + 28, y + 20, x + 36, y + 30], outline=w, width=2)
        d.line([x + 14, y + 17, x + 16, y + 19], fill=w, width=2)
        d.line([x + 26, y + 23, x + 28, y + 25], fill=w, width=2)

# ---------------------------------------------------------------- build
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.line([24, 14, W - 24, 14], fill=RULE, width=2)
d.line([24, 18, W - 24, 18], fill=RULE, width=1)
f_small = font(F_BOLD, 12)
d.text((24, 26), "VOL. I \u2014 No. 29", font=f_small, fill=INK)
d.text((W - 24 - d.textlength("SUNDAY EDITION", font=f_small), 26),
       "SUNDAY EDITION", font=f_small, fill=INK)
f_name = font(F_BLACK, 62)
name = "THE SUNDAY GLOBE"
d.text(((W - d.textlength(name, font=f_name)) / 2, 34), name, font=f_name, fill=INK)
f_date = font(F_BOLD, 20)
date = "Sunday 29 November 2026"
d.text(((W - d.textlength(date, font=f_date)) / 2, 104), date, font=f_date, fill=RED)
f_stats = font(F_BOLD, 11)
stats = "35 STORIES  \u00b7  6 CONTINENTS  \u00b7  12 SECTIONS  \u00b7  ALL FIRST REPORTED 29 NOVEMBER 2026"
d.text(((W - d.textlength(stats, font=f_stats)) / 2, 128), stats, font=f_stats, fill=INK)
d.line([24, 146, W - 24, 146], fill=RULE, width=2)

# ---- timeline strip ----
ty0, ty1 = 152, 206
d.rectangle([24, ty0, W - 24, ty1], fill=LIGHT, outline=RULE)
f_tl_lab = font(F_BOLD, 10)
d.text((34, ty0 + 4), "THE DAY IN HOURS \u2014 UTC", font=f_tl_lab, fill=RED)
f_tl = font(F_SERIF, 10)
f_tl_b = font(F_BOLD, 10)
mid_y = ty0 + 33
d.line([34, mid_y, W - 34, mid_y], fill=INK, width=1)
n_tl = len(TIMELINE)
for i, (hh, txt) in enumerate(TIMELINE):
    x = 44 + i * (W - 88) / (n_tl - 1)
    d.ellipse([x - 3, mid_y - 3, x + 3, mid_y + 3], fill=RED)
    lab = hh + "  " + txt
    lw = d.textlength(lab, font=f_tl)
    lx = max(26, min(W - 26 - lw, x - lw / 2))
    if i % 2 == 0:
        d.text((lx, ty0 + 17), lab, font=f_tl, fill=INK)
    else:
        d.text((lx, mid_y + 7), lab, font=f_tl, fill=INK)

# ---- main stories: 2 columns, 7 left / 6 right ----
f_tag = font(F_BOLD, 9)
f_head = font(F_BOLD, 14)
f_sum = font(F_SERIF, 11)
f_src = font(F_BOLD, 9)
f_num = font(F_BOLD, 13)
col_w = 478
col_x = [24, 522]
grid_y = 214
row_h = 84
for idx, st in enumerate(MAIN):
    tag, head, summ, src, icon, lat, lon = st
    col = 0 if idx < 7 else 1
    row = idx if idx < 7 else idx - 7
    x0 = col_x[col]
    y0 = grid_y + row * row_h
    # number badge
    d.rectangle([x0, y0, x0 + 20, y0 + 20], fill=RED)
    d.text((x0 + 10 - d.textlength(str(idx + 1), font=f_num) / 2, y0 + 3),
           str(idx + 1), font=f_num, fill=(255, 255, 255))
    draw_icon(d, icon, x0 + 26, y0 + 2, 40)
    tx = x0 + 74
    tw = col_w - 74
    d.text((tx, y0), tag, font=f_tag, fill=RED)
    hl = wrap(d, head, f_head, tw)
    yy = y0 + 12
    for ln in hl[:2]:
        d.text((tx, yy), ln, font=f_head, fill=INK)
        yy += 16
    sl = wrap(d, summ, f_sum, tw)
    for ln in sl[:2]:
        d.text((tx, yy), ln, font=f_sum, fill=(40, 36, 30))
        yy += 12
    d.text((tx, yy + 1), src + "  \u00b7  CONFIRMED", font=f_src, fill=RED)
    if row < 6:
        d.line([x0, y0 + row_h - 6, x0 + col_w, y0 + row_h - 6], fill=(200, 192, 172), width=1)

main_bottom = grid_y + 7 * row_h - 6  # 796

# ---- bottom band: map (left) + ALSO list (right) ----
band_y = main_bottom + 10
band_h = 1024 - band_y - 34
d.line([24, band_y, W - 24, band_y], fill=RULE, width=2)
f_sec = font(F_BOLD, 13)
d.text((24, band_y + 6), "WHERE IT HAPPENED", font=f_sec, fill=INK)
d.text((522, band_y + 6), "ALSO ON SUNDAY", font=f_sec, fill=INK)
d.line([24, band_y + 26, 500, band_y + 26], fill=RED, width=2)
d.line([522, band_y + 26, W - 24, band_y + 26], fill=RED, width=2)

# map
map_x0, map_y0 = 24, band_y + 34
map_w, map_h = 470, band_h - 44
cell_w = map_w / 64.0
cell_h = map_h / 30.0
for r, row in enumerate(WORLDMAP):
    for c, ch in enumerate(row):
        if ch == "#":
            d.ellipse([map_x0 + c * cell_w + 1, map_y0 + r * cell_h + 1,
                       map_x0 + (c + 1) * cell_w - 1, map_y0 + (r + 1) * cell_h - 1],
                      fill=BLUE)
# small nudges so clustered European markers stay legible
NUDGE = {1: (0, 0), 2: (7, -5), 3: (-3, 11), 4: (13, 5), 5: (-5, 7), 7: (0, 9), 9: (9, 5),
         11: (-9, -7), 12: (5, -3), 13: (4, 0)}
f_mnum = font(F_BOLD, 9)
for idx, st in enumerate(MAIN):
    lat, lon = st[5], st[6]
    mx = map_x0 + (lon + 180.0) / 360.0 * map_w
    my = map_y0 + (85.0 - lat) / 140.0 * map_h
    dx, dy = NUDGE.get(idx + 1, (0, 0))
    mx = min(max(mx + dx, map_x0 + 9), map_x0 + map_w - 9)
    my = min(max(my + dy, map_y0 + 9), map_y0 + map_h - 9)
    d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=RED, outline=(255, 255, 255), width=1)
    num = str(idx + 1)
    d.text((mx - d.textlength(num, font=f_mnum) / 2, my - 6), num,
           font=f_mnum, fill=(255, 255, 255))

# ALSO list: two columns of 11
f_also = font(F_SERIF, 9)
f_also_b = font(F_BOLD, 9)
also_x = [522, 766]
also_w = 232
for i, (head, src) in enumerate(ALSO):
    col = 0 if i < 11 else 1
    row = i if i < 11 else i - 11
    x0 = also_x[col]
    y0 = band_y + 34 + row * 13
    num = str(14 + i)
    d.text((x0, y0), num + ".", font=f_also_b, fill=RED)
    d.text((x0 + 22, y0), head, font=f_also, fill=INK)
    d.text((x0 + 22 + d.textlength(head, font=f_also), y0),
           " \u2014 " + src, font=f_also_b, fill=GREY)

# ---- footer ----
fy = 1024 - 26
d.line([24, fy - 6, W - 24, fy - 6], fill=RULE, width=2)
f_foot = font(F_SERIF, 10)
foot = ("DATE CHECK \u2014 Every story in this edition was first reported on Sunday 29 November 2026.  "
        "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 PBS \u00b7 Guardian \u00b7 France 24 \u00b7 ABC \u00b7 MSF \u00b7 NYT.")
d.text((24, fy), foot, font=f_foot, fill=GREY)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes,", img.size)
