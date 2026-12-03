# draw.py — draws "THE WORLD TODAY", a one-page newspaper summing up
# Thursday 3 December 2026, into entry.png (1024x1024, Pillow only).
# Every story below was reported on 3 December 2026 (see README Sources).
# Run:  python3 draw.py   (writes entry.png next to this file)

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)   # newsprint cream
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (90, 86, 76)
BLUE = (31, 58, 95)
SKY = (214, 228, 240)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines fitting `width` px."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, leading, fill=INK):
    for ln in wrap(draw, text, fnt, width):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 34  # margin
R = W - M

# ---- top dateline -------------------------------------------------------
f_small = font(SANS_B, 15)
d.text((M, 18), "THURSDAY 3 DECEMBER 2026", font=f_small, fill=INK)
right = "WORLD EDITION  •  ONE DAY, ONE PICTURE"
d.text((R - d.textlength(right, font=f_small), 18), right, font=f_small, fill=INK)
rule(d, M, R, 42, 3)

# ---- masthead (auto-fit so it never clips) ------------------------------
size = 96
f_mast = font(SERIF_B, size)
while d.textlength("THE WORLD TODAY", font=f_mast) > R - M and size > 40:
    size -= 2
    f_mast = font(SERIF_B, size)
title = "THE WORLD TODAY"
d.text(((W - d.textlength(title, font=f_mast)) / 2, 52), title, font=f_mast, fill=INK)
f_tag = font(SERIF, 20)
tag = "One day's world news, in one picture"
d.text(((W - d.textlength(tag, font=f_tag)) / 2, 158), tag, font=f_tag, fill=GREY)
rule(d, M, R, 192, 4)
rule(d, M, R, 198, 1)

# ---- lead story: Kim in Beijing ----------------------------------------
LX, LW = M, 610
y = 216
f_kick = font(SANS_B, 16)
d.text((LX, y), "BEIJING  •  STATE VISIT", font=f_kick, fill=RED)
y += 26
f_lead = font(SERIF_B, 58)
y = para(d, LX, y, LW, "KIM IN BEIJING", f_lead, 62)
y += 4
f_sub = font(SERIF_B, 24)
y = para(d, LX, y, LW,
         "Kim Jong Un arrives by armoured train on his first state visit "
         "to China in 15 years, at Xi Jinping's invitation.",
         f_sub, 30)
y += 8
f_body = font(SERIF, 16)
y = para(d, LX, y, LW,
         "The North Korean leader rolled into Beijing for talks with "
         "President Xi — a rare trip abroad.",
         f_body, 22)
y += 6

# flat illustration: Beijing skyline, red train, flags
ix0, iy0, iw, ih = LX, y, LW, 92
d.rectangle([ix0, iy0, ix0 + iw, iy0 + ih], fill=SKY)
d.ellipse([ix0 + iw - 74, iy0 + 8, ix0 + iw - 38, iy0 + 44], fill=(232, 178, 90))
# skyline silhouettes
d.rectangle([ix0 + 16, iy0 + ih - 64, ix0 + 52, iy0 + ih - 40], fill=BLUE)
d.rectangle([ix0 + 60, iy0 + ih - 46, ix0 + 88, iy0 + ih - 40], fill=BLUE)
# Tiananmen-style gate
d.rectangle([ix0 + 380, iy0 + ih - 56, ix0 + 480, iy0 + ih - 40], fill=(150, 52, 44))
d.polygon([(ix0 + 372, iy0 + ih - 56), (ix0 + 430, iy0 + ih - 80), (ix0 + 488, iy0 + ih - 56)], fill=(150, 52, 44))
d.rectangle([ix0 + 418, iy0 + ih - 52, ix0 + 442, iy0 + ih - 40], fill=PAPER)
d.line([(ix0 + 430, iy0 + ih - 80), (ix0 + 430, iy0 + ih - 98)], fill=INK, width=2)
d.polygon([(ix0 + 430, iy0 + ih - 98), (ix0 + 450, iy0 + ih - 92), (ix0 + 430, iy0 + ih - 86)], fill=RED)
# tower
d.polygon([(ix0 + 520, iy0 + ih - 40), (ix0 + 532, iy0 + ih - 74), (ix0 + 544, iy0 + ih - 40)], fill=BLUE)
# ground + red train
d.rectangle([ix0, iy0 + ih - 40, ix0 + iw, iy0 + ih], fill=(120, 116, 104))
d.rectangle([ix0 + 24, iy0 + ih - 38, ix0 + iw - 24, iy0 + ih - 14], fill=RED)
for wx in range(ix0 + 36, ix0 + iw - 36, 34):
    d.rectangle([wx, iy0 + ih - 32, wx + 20, iy0 + ih - 20], fill=(255, 240, 200))
d.ellipse([ix0 + 44, iy0 + ih - 12, ix0 + 60, iy0 + ih - 2], fill=INK)
d.ellipse([ix0 + iw - 60, iy0 + ih - 12, ix0 + iw - 44, iy0 + ih - 2], fill=INK)
y = iy0 + ih + 4
y = para(d, LX, y, LW, "BEIJING — THE ARMOURED TRAIN ROLLS IN",
         font(SANS_B, 12), 15, fill=GREY)
lead_end = y + 8

# ---- right column: two giants fall --------------------------------------
RX, RW = 676, R - 676
ry = 216
d.text((RX, ry), "TWO GIANTS FALL", font=f_kick, fill=RED)
ry += 26
rule(d, RX, R, ry, 2)
ry += 10
f_obit = font(SERIF_B, 27)
ry = para(d, RX, ry, RW, "BUFFETT DEAD AT 96", f_obit, 31)
ry += 4
f_obit_body = font(SERIF, 15)
ry = para(d, RX, ry, RW,
         "Warren Buffett, the investor who built Berkshire Hathaway into "
         "an empire and taught the world value investing, has died aged 96.",
         f_obit_body, 20)
ry += 12
rule(d, RX, R, ry, 1, fill=GREY)
ry += 10
ry = para(d, RX, ry, RW, "CAINE DEAD AT 93", f_obit, 31)
ry += 4
ry = para(d, RX, ry, RW,
         "Sir Michael Caine, the Cockney star of Alfie, The Italian Job "
         "and a six-decade screen career, has died aged 93.",
         f_obit_body, 20)
ry += 12
rule(d, RX, R, ry, 2)
ry += 10
d.text((RX, ry), "MARKETS", font=f_kick, fill=INK)
ry += 26
f_mkt = font(SERIF, 16)
for line in ("Brent crude above $96 a barrel",
             "Sensex down 852 to 83,630"):
    d.text((RX, ry), "•  " + line, font=f_mkt, fill=INK)
    ry += 22
right_end = ry

# ---- middle row: three columns ------------------------------------------
mid_top = max(lead_end, right_end) + 10
rule(d, M, R, mid_top, 3)
my = mid_top + 12
col_w = (R - M - 2 * 24) // 3
f_head = font(SERIF_B, 23)
f_mid = font(SERIF, 14)

cols = [
    ("INDIA REDRAWS ITS MAP",
     "The Lok Sabha passes the Delimitation Bill: parliament grows from "
     "790 to 850 seats, with a 33% quota for women. The India–New Zealand "
     "Test ends in a draw; the series stands 0–0."),
    ("EARTH SHAKES TWICE",
     "A magnitude 6.8 earthquake strikes southern Mexico, and a 7.5 "
     "quake off Alaska's Aleutian Islands triggers a tsunami warning."),
    ("SPACE WEAPON TEST",
     "China tested a new space weapon in orbit in October, Reuters "
     "reported on 1 December — a test the Pentagon has now confirmed."),
]
mid_bottom = my
for i, (head, body) in enumerate(cols):
    cx = M + i * (col_w + 24)
    cy = my
    d.text((cx, cy), head, font=font(SANS_B, 14), fill=RED)
    cy += 22
    words = head.split()
    first, rest = words[0], " ".join(words[1:])
    d.text((cx, cy), first, font=f_head, fill=INK)
    cy += 27
    cy = para(d, cx, cy, col_w, rest, f_head, 27)
    cy += 4
    cy = para(d, cx, cy, col_w, body, f_mid, 19)
    mid_bottom = max(mid_bottom, cy)

# ---- around the world in brief ------------------------------------------
rule(d, M, R, mid_bottom + 10, 3)
by = mid_bottom + 22
d.text((M, by), "AROUND THE WORLD IN BRIEF", font=font(SANS_B, 17), fill=RED)
by += 28
briefs_l = [
    "UN report: Israel committed war crimes in Lebanon.",
    "Israeli strike kills two MSF staff at a Gaza clinic.",
    "Iran used Starlink in an attack on US forces (Washington Post).",
    "Bus crash in Myanmar kills at least 24, pupils and staff among them.",
    "Sinner has knee surgery; Australian Open in doubt.",
]
briefs_r = [
    "German embassy in Kyiv damaged; 25 killed in Russian strikes on Ukraine.",
    "US Supreme Court weighs a ban on assault-style rifles.",
    "OpenAI countersues Apple, alleging trade-secret theft.",
    "Pantone names 'Aqua Splash' Colour of the Year 2027. Oxford Word of "
    "the Year: 'slopaganda'.",
]
f_brief = font(SERIF, 14)
bw = (R - M - 24) // 2
brief_end = by
for col, briefs in ((M, briefs_l), (M + bw + 24, briefs_r)):
    yy = by
    for b in briefs:
        yy = para(d, col, yy, bw, "•  " + b, f_brief, 18)
        yy += 2
    brief_end = max(brief_end, yy)

# ---- footer ---------------------------------------------------------------
rule(d, M, R, H - 44, 3)
f_foot = font(SANS_B, 14)
foot = "THE WORLD TODAY  •  THURSDAY 3 DECEMBER 2026  •  ALL STORIES REPORTED ON 3 DECEMBER 2026"
d.text(((W - d.textlength(foot, font=f_foot)) / 2, H - 34), foot, font=f_foot, fill=INK)

assert brief_end <= H - 52, f"briefs overflow: end at {brief_end}"
img.save("entry.png", optimize=True)
print("saved entry.png", img.size, "briefs end at", brief_end)
