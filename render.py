"""Render the entry picture: a snowman patiently queuing for hot coffee.

Flat vector style drawn with Pillow at 2x, downscaled to 1024x1024.
The joke in one glance: snowman + queue rope + steaming coffee counter,
with a little melt puddle under him for comedic timing.
"""
from PIL import Image, ImageDraw, ImageFont
import math

S = 2                      # supersample factor
W = H = 1024 * S
img = Image.new("RGB", (W, H), (255, 243, 224))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for n in names:
        try:
            return ImageFont.truetype(n, sc(size))
        except OSError:
            continue
    return ImageFont.load_default()


# ---------- background: warm cafe wall + floor ----------
for y in range(H):
    t = y / H
    if t < 0.72:   # wall: cream to soft peach
        r = int(255 - 18 * t / 0.72)
        g = int(243 - 34 * t / 0.72)
        b = int(224 - 52 * t / 0.72)
    else:          # floor: warm wood
        u = (t - 0.72) / 0.28
        r = int(196 - 46 * u)
        g = int(138 - 40 * u)
        b = int(92 - 30 * u)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# floor boards
for i in range(9):
    y = sc(737 + i * 36)
    d.line([(0, y), (W, y)], fill=(150, 98, 58, 90), width=sc(2))
for i in range(7):
    x0 = sc(60 + i * 150)
    d.line([(x0, sc(737)), (x0 - sc(90), H)], fill=(150, 98, 58, 60), width=sc(2))

# ---------- window with falling snow (left) ----------
d.rounded_rectangle([sc(48), sc(56), sc(330), sc(384)], radius=sc(26),
                    fill=(176, 216, 240), outline=(122, 82, 52), width=sc(12))
d.line([(sc(189), sc(56)), (sc(189), sc(384))], fill=(122, 82, 52), width=sc(9))
d.line([(sc(48), sc(220)), (sc(330), sc(220))], fill=(122, 82, 52), width=sc(9))
for (x, y, r) in [(95, 110, 9), (150, 175, 7), (120, 300, 8), (250, 120, 8),
                  (285, 285, 7), (230, 345, 9), (90, 350, 6), (300, 190, 6),
                  (165, 95, 6), (262, 320, 6)]:
    d.ellipse([sc(x - r), sc(y - r), sc(x + r), sc(y + r)], fill=(255, 255, 255, 235))
# snowy sill
d.rounded_rectangle([sc(36), sc(378), sc(342), sc(408)], radius=sc(14),
                    fill=(255, 255, 255), outline=(214, 228, 240), width=sc(3))

# ---------- string lights ----------
for (x, y, c) in [(420, 92, (244, 164, 66)), (520, 70, (226, 96, 84)),
                  (620, 92, (244, 164, 66)), (720, 70, (96, 168, 140)),
                  (820, 92, (244, 164, 66)), (920, 72, (226, 96, 84))]:
    d.line([(sc(x), 0), (sc(x), sc(y - 14))], fill=(120, 90, 60), width=sc(3))
    d.ellipse([sc(x - 30), sc(y - 30), sc(x + 30), sc(y + 30)], fill=c + (60,))
    d.ellipse([sc(x - 13), sc(y - 13), sc(x + 13), sc(y + 13)], fill=c)


# ---------- coffee counter (right) ----------
# awning
for i in range(6):
    x0 = 596 + i * 72
    col = (198, 74, 62) if i % 2 == 0 else (252, 240, 222)
    d.polygon([(sc(x0), sc(150)), (sc(x0 + 72), sc(150)),
               (sc(x0 + 62), sc(216)), (sc(x0 + 10), sc(216))], fill=col)
    d.pieslice([sc(x0 + 10), sc(196), sc(x0 + 62), sc(238)], 0, 180, fill=col)
d.rectangle([sc(596), sc(140), sc(1028), sc(154)], fill=(140, 52, 44))
# sign
d.rounded_rectangle([sc(650), sc(238), sc(976), sc(316)], radius=sc(16),
                    fill=(74, 48, 34), outline=(244, 200, 130), width=sc(4))
d.text((sc(813), sc(277)), "HOT COFFEE", font=font(40), fill=(255, 226, 170),
       anchor="mm")
# menu board
d.rounded_rectangle([sc(612), sc(336), sc(742), sc(478)], radius=sc(12),
                    fill=(58, 64, 62), outline=(122, 82, 52), width=sc(7))
d.text((sc(677), sc(366)), "MENU", font=font(30), fill=(240, 240, 230), anchor="mm")
for i, wdt in enumerate([86, 64, 96, 56]):
    y = 402 + i * 22
    d.line([(sc(636), sc(y)), (sc(636 + wdt), sc(y))],
           fill=(220, 226, 220, 200), width=sc(6))
# espresso machine
d.rounded_rectangle([sc(846), sc(392), sc(986), sc(540)], radius=sc(14),
                    fill=(96, 104, 112), outline=(60, 66, 74), width=sc(5))
d.rounded_rectangle([sc(866), sc(412), sc(966), sc(466)], radius=sc(10),
                    fill=(140, 150, 160))
d.ellipse([sc(898), sc(474), sc(934), sc(510)], fill=(52, 56, 62))
d.rectangle([sc(908), sc(504), sc(924), sc(530)], fill=(52, 56, 62))
for x in (884, 948):
    d.ellipse([sc(x - 9), sc(420), sc(x + 9), sc(438)], fill=(226, 96, 84))
# counter body + top
d.rectangle([sc(596), sc(560), sc(1024), sc(756)], fill=(146, 96, 60))
for i in range(5):
    x = 660 + i * 84
    d.line([(sc(x), sc(576)), (sc(x), sc(740))], fill=(122, 78, 46), width=sc(5))
d.rounded_rectangle([sc(580), sc(532), sc(1024), sc(568)], radius=sc(10),
                    fill=(94, 60, 38))
# the steaming cup waiting on the counter
cx, cy = 800, 532
d.polygon([(sc(cx - 34), sc(cy - 64)), (sc(cx + 34), sc(cy - 64)),
           (sc(cx + 26), sc(cy)), (sc(cx - 26), sc(cy))], fill=(255, 252, 246),
          outline=(190, 170, 150))
d.rectangle([sc(cx - 38), sc(cy - 74), sc(cx + 38), sc(cy - 62)], fill=(198, 74, 62))
d.rectangle([sc(cx - 31), sc(cy - 44), sc(cx + 31), sc(cy - 26)], fill=(244, 200, 130))
for dx in (-14, 0, 14):
    pts = []
    for t in range(15):
        yy = cy - 84 - t * 3.2
        xx = cx + dx + 5 * math.sin(t / 2.6 + dx)
        pts.append((sc(xx), sc(yy)))
    d.line(pts, fill=(206, 220, 232, 190), width=sc(5))
# pastry dome
d.pieslice([sc(664), sc(452), sc(760), sc(548)], 180, 360,
           fill=(210, 232, 244, 130), outline=(170, 200, 220), width=sc(4))
d.ellipse([sc(686), sc(496), sc(738), sc(532)], fill=(222, 158, 92))
d.ellipse([sc(704), sc(442), sc(720), sc(458)], fill=(146, 96, 60))


# ---------- two bundled-up humans ahead in the queue ----------
def person(x, base, coat, hat, skin=(244, 196, 160)):
    # legs + boots
    d.rounded_rectangle([sc(x - 34), sc(base - 96), sc(x - 4), sc(base - 8)],
                        radius=sc(12), fill=(70, 72, 88))
    d.rounded_rectangle([sc(x + 6), sc(base - 96), sc(x + 36), sc(base - 8)],
                        radius=sc(12), fill=(70, 72, 88))
    d.rounded_rectangle([sc(x - 40), sc(base - 20), sc(x + 2), sc(base)],
                        radius=sc(8), fill=(52, 40, 34))
    d.rounded_rectangle([sc(x + 2), sc(base - 20), sc(x + 44), sc(base)],
                        radius=sc(8), fill=(52, 40, 34))
    # coat
    d.rounded_rectangle([sc(x - 58), sc(base - 268), sc(x + 58), sc(base - 78)],
                        radius=sc(42), fill=coat)
    d.line([(sc(x), sc(base - 258)), (sc(x), sc(base - 92))],
           fill=(0, 0, 0, 55), width=sc(5))
    # arm holding a phone / cup
    d.line([(sc(x + 48), sc(base - 220)), (sc(x + 86), sc(base - 168))],
           fill=coat, width=sc(30))
    d.ellipse([sc(x + 74), sc(base - 182), sc(x + 100), sc(base - 156)], fill=skin)
    # head + beanie + scarf
    d.ellipse([sc(x - 40), sc(base - 356), sc(x + 40), sc(base - 276)], fill=skin)
    d.pieslice([sc(x - 44), sc(base - 372), sc(x + 44), sc(base - 284)], 180, 360,
               fill=hat)
    d.rounded_rectangle([sc(x - 46), sc(base - 330), sc(x + 46), sc(base - 308)],
                        radius=sc(10), fill=hat)
    d.ellipse([sc(x - 13), sc(base - 386), sc(x + 13), sc(base - 360)], fill=(252, 248, 240))
    d.rounded_rectangle([sc(x - 42), sc(base - 292), sc(x + 42), sc(base - 262)],
                        radius=sc(13), fill=(244, 200, 130))


person(548, 792, (64, 110, 140), (198, 74, 62))     # at the counter
person(408, 836, (96, 140, 104), (240, 176, 72))    # next in line


# ---------- the snowman: patient, hopeful, slightly melting ----------
sx, sbase = 196, 922
# melt puddle
d.ellipse([sc(sx - 150), sc(sbase - 26), sc(sx + 156), sc(sbase + 34)],
          fill=(168, 210, 238, 200))
d.ellipse([sc(sx - 104), sc(sbase - 14), sc(sx + 110), sc(sbase + 24)],
          fill=(196, 228, 250, 220))
# body: three spheres with soft shading
for (cy, r) in [(sbase - 118, 128), (sbase - 308, 96), (sbase - 462, 74)]:
    d.ellipse([sc(sx - r), sc(cy - r), sc(sx + r), sc(cy + r)],
              fill=(252, 253, 255), outline=(196, 216, 236), width=sc(4))
    d.pieslice([sc(sx - r), sc(cy - r), sc(sx + r), sc(cy + r)], 300, 70,
               fill=(226, 238, 252, 150))
    d.ellipse([sc(sx - r * 0.62), sc(cy - r * 0.78), sc(sx - r * 0.1), sc(cy - r * 0.34)],
              fill=(255, 255, 255, 190))
# coal buttons
for cy in (sbase - 348, sbase - 308, sbase - 268):
    d.ellipse([sc(sx - 10), sc(cy - 10), sc(sx + 10), sc(cy + 10)], fill=(44, 46, 56))
# scarf (red, with tail)
d.rounded_rectangle([sc(sx - 76), sc(sbase - 404), sc(sx + 76), sc(sbase - 362)],
                    radius=sc(20), fill=(198, 62, 58))
for i in range(5):
    x = sx - 60 + i * 30
    d.line([(sc(x), sc(sbase - 402)), (sc(x), sc(sbase - 364))],
           fill=(168, 46, 44), width=sc(7))
d.polygon([(sc(sx + 44), sc(sbase - 380)), (sc(sx + 88), sc(sbase - 372)),
           (sc(sx + 80), sc(sbase - 268)), (sc(sx + 40), sc(sbase - 282))],
          fill=(198, 62, 58))
for i in range(4):
    x = sx + 46 + i * 11
    d.line([(sc(x), sc(sbase - 272)), (sc(x - 2), sc(sbase - 248))],
           fill=(168, 46, 44), width=sc(5))
# stick arms: clasped politely in front, holding a coin
d.line([(sc(sx - 84), sc(sbase - 330)), (sc(sx - 152), sc(sbase - 300)),
        (sc(sx - 128), sc(sbase - 238))], fill=(110, 74, 44), width=sc(11))
d.line([(sc(sx + 84), sc(sbase - 330)), (sc(sx + 150), sc(sbase - 268)),
        (sc(sx + 116), sc(sbase - 220))], fill=(110, 74, 44), width=sc(11))
for (fx, fy, dx, dy) in [(sx - 128, sbase - 238, -20, -18), (sx - 128, sbase - 238, -2, -28),
                         (sx + 116, sbase - 220, 22, -14), (sx + 116, sbase - 220, 4, -26)]:
    d.line([(sc(fx), sc(fy)), (sc(fx + dx), sc(fy + dy))],
           fill=(110, 74, 44), width=sc(7))
d.ellipse([sc(sx + 96), sc(sbase - 252), sc(sx + 138), sc(sbase - 210)],
          fill=(248, 196, 76), outline=(204, 148, 40), width=sc(4))
d.text((sc(sx + 117), sc(sbase - 231)), "$", font=font(30), fill=(160, 108, 24),
       anchor="mm")
# face: hopeful raised brows, eyes glancing at the coffee, small patient smile
hy = sbase - 462
for ex in (sx - 30, sx + 34):
    d.ellipse([sc(ex - 9), sc(hy - 22), sc(ex + 9), sc(hy - 2)], fill=(36, 38, 48))
    d.ellipse([sc(ex + 1), sc(hy - 20), sc(ex + 8), sc(hy - 13)], fill=(255, 255, 255))
d.arc([sc(sx - 48), sc(hy - 52), sc(sx - 12), sc(hy - 26)], 200, 330,
      fill=(90, 70, 54), width=sc(6))
d.arc([sc(sx + 16), sc(hy - 52), sc(sx + 52), sc(hy - 26)], 210, 340,
      fill=(90, 70, 54), width=sc(6))
# carrot nose pointing toward the counter
d.polygon([(sc(sx + 2), sc(hy - 4)), (sc(sx + 96), sc(hy + 12)),
           (sc(sx + 2), sc(hy + 22))], fill=(240, 128, 44))
for t in (0.35, 0.6):
    x = sx + 2 + 94 * t
    d.line([(sc(x), sc(hy + 2 + 8 * t)), (sc(x), sc(hy + 18 - 2 * t))],
           fill=(204, 100, 30), width=sc(4))
# rosy cheeks + patient smile
for ex in (sx - 52, sx + 56):
    d.ellipse([sc(ex - 17), sc(hy + 16), sc(ex + 17), sc(hy + 38)],
              fill=(248, 168, 168, 170))
d.arc([sc(sx - 26), sc(hy + 14), sc(sx + 30), sc(hy + 54)], 25, 140,
      fill=(90, 70, 54), width=sc(6))
# one melt drip off the chin
d.polygon([(sc(sx - 58), sc(hy + 56)), (sc(sx - 44), sc(hy + 56)),
           (sc(sx - 51), sc(hy + 88))], fill=(168, 210, 238))
d.ellipse([sc(sx - 59), sc(hy + 82), sc(sx - 43), sc(hy + 102)],
          fill=(168, 210, 238))
# earmuffs
d.arc([sc(sx - 78), sc(hy - 84), sc(sx + 78), sc(hy + 60)], 180, 360,
      fill=(64, 110, 140), width=sc(12))
for ex in (sx - 76, sx + 76):
    d.ellipse([sc(ex - 22), sc(hy - 34), sc(ex + 22), sc(hy + 16)],
              fill=(84, 138, 172), outline=(64, 110, 140), width=sc(4))


# ---------- queue rope on brass posts (the line reads instantly) ----------
posts = [(96, 968), (330, 940), (556, 912), (760, 884)]
for (x0, y0), (x1, y1) in zip(posts, posts[1:]):
    pts = []
    for t in range(41):
        u = t / 40
        x = x0 + (x1 - x0) * u
        y = y0 + (y1 - y0) * u + 44 * math.sin(math.pi * u)
        pts.append((sc(x), sc(y)))
    d.line(pts, fill=(168, 46, 54), width=sc(13))
    d.line([(x, y - sc(4)) for x, y in pts], fill=(206, 84, 92), width=sc(5))
for x, y in posts:
    d.ellipse([sc(x - 34), sc(y + 74), sc(x + 34), sc(y + 96)], fill=(120, 88, 40))
    d.rectangle([sc(x - 7), sc(y - 6), sc(x + 7), sc(y + 82)], fill=(196, 152, 74))
    d.ellipse([sc(x - 17), sc(y - 34), sc(x + 17), sc(y)], fill=(222, 178, 92),
              outline=(160, 118, 52), width=sc(3))

# ---------- steam hearts drifting from the cup toward the snowman ----------
def heart(x, y, r, alpha):
    d.ellipse([sc(x - r), sc(y - r * 0.7), sc(x), sc(y + r * 0.3)],
              fill=(232, 110, 120, alpha))
    d.ellipse([sc(x), sc(y - r * 0.7), sc(x + r), sc(y + r * 0.3)],
              fill=(232, 110, 120, alpha))
    d.polygon([(sc(x - r * 0.92), sc(y + r * 0.05)), (sc(x + r * 0.92), sc(y + r * 0.05)),
               (sc(x), sc(y + r * 1.25))], fill=(232, 110, 120, alpha))


heart(566, 386, 15, 200)
heart(516, 352, 12, 160)
heart(472, 326, 10, 120)

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png written")
