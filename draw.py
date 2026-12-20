"""Render the guilty-cat entry image (1024x1024) with PIL."""
import math
from PIL import Image, ImageDraw, ImageFont

W = 1024
img = Image.new("RGB", (W, W), (250, 243, 226))
d = ImageDraw.Draw(img, "RGBA")

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

# wall / table
d.rectangle([0, 0, W, 640], fill=(244, 231, 199))
d.rectangle([0, 640, W, W], fill=(196, 141, 92))
for y in range(665, W, 72):
    d.line([0, y, W, y], fill=(176, 122, 74), width=5)
# window light patch
d.polygon([(60, 60), (380, 60), (300, 640), (0, 640)], fill=(255, 250, 230, 90))
# hanging sign
d.rounded_rectangle([618, 52, 972, 168], 14, fill=(255, 252, 244), outline=(120, 92, 60), width=5)
f = ImageFont.truetype(BOLD, 40)
d.text((795, 92), "RULE #1", font=f, fill=(150, 60, 40), anchor="mm")
f2 = ImageFont.truetype(BOLD, 27)
d.text((795, 138), "NO CATS ON TABLE", font=f2, fill=(90, 66, 44), anchor="mm")

# ---- coffee spill (drawn first, under cat paws) ----
spill = (92, 58, 34)
d.ellipse([470, 800, 980, 952], fill=spill)
d.ellipse([380, 838, 720, 940], fill=spill)
d.ellipse([760, 760, 1010, 880], fill=spill)
for cx, cy, r in [(430, 820, 26), (960, 790, 20), (560, 930, 18), (900, 940, 24), (350, 900, 14)]:
    d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=spill)
d.ellipse([520, 828, 900, 900], fill=(120, 76, 42))  # sheen

# ---- knocked-over mug, lying on its side, mouth toward spill ----
mx, my = 800, 742
# handle (behind body)
d.arc([mx + 60, my - 62, mx + 190, my + 62], start=290, end=70, fill=(38, 92, 140), width=24)
# body as horizontal rounded shape
d.rounded_rectangle([mx - 130, my - 78, mx + 110, my + 78], 34, fill=(52, 120, 176), outline=(30, 70, 110), width=6)
# mouth ellipse (left end)
d.ellipse([mx - 168, my - 78, mx - 92, my + 78], fill=(24, 54, 84), outline=(30, 70, 110), width=6)
d.ellipse([mx - 150, my - 58, mx - 110, my + 58], fill=(70, 42, 22))
# stripe + label text on mug
d.rectangle([mx - 60, my - 78, mx - 28, my + 78], fill=(255, 214, 90))
fm = ImageFont.truetype(BOLD, 34)
d.text((mx + 42, my), "MINE", font=fm, fill=(255, 255, 255), anchor="mm")
# drip from mouth
d.polygon([(mx - 150, my + 60), (mx - 118, my + 60), (mx - 134, my + 128)], fill=spill)

# ---- cat: big sitting tabby, left of mug ----
fur, dark, cream = (232, 146, 64), (176, 96, 36), (255, 238, 214)
# tail curling around, tip twitching up
tail_pts = [(170, 890), (105, 830), (88, 745), (105, 668), (152, 622)]
d.line(tail_pts, fill=fur, width=52, joint="curve")
for tx, ty in tail_pts:
    d.ellipse([tx - 26, ty - 26, tx + 26, ty + 26], fill=fur)
d.ellipse([126, 596, 178, 648], fill=cream)
for tx, ty in [(104, 760), (112, 700)]:
    d.line([(tx - 24, ty), (tx + 24, ty - 10)], fill=dark, width=12)
# body
d.ellipse([150, 470, 560, 930], fill=fur, outline=dark, width=6)
d.ellipse([240, 600, 470, 920], fill=cream)
# body stripes
for y in range(560, 780, 54):
    d.line([(176, y), (238, y + 22)], fill=dark, width=13)
    d.line([(534, y), (472, y + 22)], fill=dark, width=13)
# front legs straight down, paws together (too innocent)
for x in (288, 392):
    d.rounded_rectangle([x, 720, x + 64, 918], 30, fill=fur, outline=dark, width=5)
    d.ellipse([x - 6, 884, x + 70, 934], fill=cream, outline=dark, width=5)
    for toe in (x + 18, x + 38):
        d.line([(toe, 900), (toe, 922)], fill=dark, width=4)
# one hind paw stretched toward spill with coffee on it
d.ellipse([470, 862, 640, 934], fill=fur, outline=dark, width=5)
d.ellipse([560, 876, 640, 928], fill=cream, outline=dark, width=5)
d.ellipse([588, 888, 632, 920], fill=spill)  # coffee-soaked toes

# head
hx, hy, hr = 356, 356, 196
# flattened guilty ears
d.polygon([(hx - 168, hy - 96), (hx - 236, hy - 196), (hx - 60, hy - 168)], fill=fur, outline=dark)
d.polygon([(hx + 168, hy - 96), (hx + 236, hy - 196), (hx + 60, hy - 168)], fill=fur, outline=dark)
d.polygon([(hx - 150, hy - 116), (hx - 196, hy - 176), (hx - 84, hy - 152)], fill=(244, 178, 168))
d.polygon([(hx + 150, hy - 116), (hx + 196, hy - 176), (hx + 84, hy - 152)], fill=(244, 178, 168))
d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=fur, outline=dark, width=6)
# forehead stripes
for dx in (-70, 0, 70):
    d.line([(hx + dx, hy - 188), (hx + dx, hy - 128)], fill=dark, width=14)
# muzzle
d.ellipse([hx - 118, hy + 52, hx + 118, hy + 186], fill=cream)
# wide side-eye eyes looking away from mug (to the left), pupils tiny
for ex in (hx - 88, hx + 88):
    d.ellipse([ex - 56, hy - 66, ex + 56, hy + 46], fill=(255, 255, 255), outline=dark, width=5)
    d.ellipse([ex - 52, hy - 34, ex - 12, hy + 18], fill=(52, 130, 84))
    d.ellipse([ex - 40, hy - 24, ex - 24, hy + 8], fill=(20, 20, 20))
    d.ellipse([ex - 46, hy - 30, ex - 34, hy - 18], fill=(255, 255, 255))
# raised guilty brows
d.arc([hx - 150, hy - 128, hx - 30, hy - 58], start=200, end=330, fill=dark, width=11)
d.arc([hx + 30, hy - 128, hx + 150, hy - 58], start=210, end=340, fill=dark, width=11)
# nose + tight wobbly mouth (whistling innocence)
d.polygon([(hx - 22, hy + 86), (hx + 22, hy + 86), (hx, hy + 112)], fill=(216, 110, 110), outline=dark)
pts = [(hx - 62 + i * 8, hy + 140 + (10 if i % 2 else -6)) for i in range(16)]
d.line(pts, fill=(120, 60, 40), width=7)
# whiskers, drooping
for s in (-1, 1):
    for i, dy in enumerate((-6, 22, 50)):
        d.line([(hx + s * 96, hy + 96 + dy // 2), (hx + s * 252, hy + 78 + dy + i * 8)],
               fill=(90, 66, 44), width=5)
# sweat drop of guilt
d.polygon([(hx + 196, hy - 150), (hx + 168, hy - 92), (hx + 224, hy - 92)], fill=(120, 190, 235))
d.ellipse([hx + 166, hy - 108, hx + 226, hy - 52], fill=(120, 190, 235))

# paw prints in the coffee, leading away
for px, py, s in [(660, 868, 1.0), (740, 902, 0.9), (828, 866, 0.8)]:
    d.ellipse([px - 20 * s, py - 14 * s, px + 20 * s, py + 16 * s], fill=(60, 36, 18))
    for dx in (-22, -8, 8, 22):
        d.ellipse([px + dx * s - 7 * s, py - 34 * s, px + dx * s + 7 * s, py - 18 * s], fill=(60, 36, 18))

# caption band
d.rectangle([0, 950, W, W], fill=(44, 34, 28))
fc = ImageFont.truetype(SERIF, 31)
d.text((512, 987), "\u201cI was nowhere near the mug.\u201d \u2014 the only cat here",
       font=fc, fill=(255, 246, 226), anchor="mm")

img.save("entry.png", optimize=True)
print("saved", img.size)
