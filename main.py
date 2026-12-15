#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Draws one editorial cartoon, procedurally, with PIL only:
a golden retriever sits proudly in the middle of a sofa cushion
that has well and truly exploded, white fluff everywhere, wearing
the unshakeable calm of a dog who is certain nothing happened.

Deterministic: all randomness comes from one seeded generator, so
two runs produce byte-identical output. Writes exactly one image
to /output/entry.png (1024x1024 PNG, mode 0644).
"""

import os
import random

from PIL import Image, ImageDraw, ImageFont

SS = 2                      # supersampling factor for clean line work
W = H = 1024                # final image size
OUT = "/output/entry.png"
RNG = random.Random(20261215)

# ---------------------------------------------------------------- palette
INK = (51, 44, 34)          # dark brown cartoon outline
WALL_TOP = (249, 235, 203)
WALL_BOT = (243, 217, 164)
FLOOR = (200, 154, 102)
FLOOR_LINE = (176, 130, 79)
RUG = (201, 111, 74)
RUG_IN = (168, 84, 54)
SOFA = (47, 126, 122)
SOFA_DARK = (37, 102, 100)
SOFA_LIGHT = (58, 147, 142)
GOLD = (232, 180, 90)
GOLD_DARK = (201, 138, 46)
GOLD_LIGHT = (242, 205, 133)
CREAM = (247, 227, 176)
FLUFF = (255, 255, 255)
FLUFF_SHADE = (232, 228, 218)
NOSE = (43, 32, 26)
BLUSH = (240, 184, 160)


def s(v):
    """Scale a 1024-space coordinate to the supersampled canvas."""
    return v * SS


def xy(x, y):
    return (s(x), s(y))


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def w(n):
    """Scale a line width; never below 1."""
    return max(1, n * SS)


def get_font(size):
    """Bold caption font: DejaVu if present, else Pillow's built-in."""
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, s(size))
            except OSError:
                continue
    return ImageFont.load_default(s(size))


def puff(d, cx, cy, r, fill=FLUFF, shade=FLUFF_SHADE, outline=None, ow=4):
    """A fluffy ball: a cluster of overlapping circles, shaded at the base."""
    n = 7
    for i in range(n):
        ang = (i / n) * 6.28318 + 0.35
        rr = r * (0.55 + 0.18 * ((i * 37) % 5) / 4.0)
        ox = cx + int(r * 0.52 * __import__("math").cos(ang))
        oy = cy + int(r * 0.42 * __import__("math").sin(ang))
        d.ellipse(box(ox - rr, oy - rr, ox + rr, oy + rr), fill=fill)
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=fill)
    # soft shade crescent at the bottom
    d.ellipse(box(cx - r * 0.85, cy + r * 0.15, cx + r * 0.85, cy + r * 0.95),
              fill=shade)
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=None,
              outline=outline, width=w(ow)) if outline else None
    d.ellipse(box(cx - r * 0.55, cy - r * 0.6, cx + r * 0.45, cy + r * 0.35),
              fill=fill)


def spike(d, cx, cy, length, angle_deg, width, fill=FLUFF):
    """A sharp burst spike radiating from (cx, cy)."""
    import math
    a = math.radians(angle_deg)
    tip = (cx + length * math.cos(a), cy + length * math.sin(a))
    perp = (math.cos(a + 1.5708), math.sin(a + 1.5708))
    base = (cx, cy)
    p1 = (base[0] + perp[0] * width, base[1] + perp[1] * width)
    p2 = (base[0] - perp[0] * width, base[1] - perp[1] * width)
    d.polygon([xy(*p1), xy(*tip), xy(*p2)], fill=fill, outline=INK,
              width=w(3))


def draw_background(d):
    """Warm living-room wall, wooden floor, rug, framed picture."""
    # wall gradient in horizontal bands
    for i in range(64):
        t = i / 63.0
        col = tuple(int(WALL_TOP[c] + (WALL_BOT[c] - WALL_TOP[c]) * t)
                    for c in range(3))
        d.rectangle(box(0, i * 11, W, (i + 1) * 11 + 1), fill=col)
    # framed picture, top left: a simple sunny hill scene
    d.rectangle(box(88, 88, 252, 212), fill=(139, 94, 52), outline=INK,
                width=w(5))
    d.rectangle(box(100, 100, 240, 200), fill=(168, 210, 235))
    d.ellipse(box(200, 112, 232, 144), fill=(255, 214, 90), outline=INK,
              width=w(3))
    d.polygon([xy(100, 200), xy(160, 150), xy(240, 200)], fill=(96, 160, 90))
    d.polygon([xy(150, 200), xy(205, 158), xy(240, 200)], fill=(74, 138, 74))
    # small wall clock, top right
    d.ellipse(box(812, 108, 892, 188), fill=FLUFF, outline=INK, width=w(5))
    d.line([xy(852, 148), xy(852, 122)], fill=INK, width=w(4))
    d.line([xy(852, 148), xy(872, 158)], fill=INK, width=w(4))
    d.ellipse(box(848, 144, 856, 152), fill=INK)
    # floor
    d.rectangle(box(0, 700, W, H), fill=FLOOR)
    for y in (768, 838, 912, 984):
        d.line([xy(0, y), xy(W, y)], fill=FLOOR_LINE, width=w(3))
    for x, y in ((180, 700), (420, 768), (700, 838), (300, 912), (860, 700)):
        d.line([xy(x, y), xy(x, y + 68)], fill=FLOOR_LINE, width=w(3))
    # baseboard
    d.rectangle(box(0, 688, W, 704), fill=(232, 214, 180), outline=INK,
                width=w(3))
    # rug
    d.ellipse(box(132, 800, 892, 968), fill=RUG, outline=INK, width=w(5))
    d.ellipse(box(172, 824, 852, 944), fill=RUG_IN, outline=INK, width=w(3))


def draw_sofa(d):
    """Teal three-seat sofa; the middle cushion is gone (exploded)."""
    # backrest
    d.rounded_rectangle(box(70, 380, 954, 660), radius=s(28), fill=SOFA,
                        outline=INK, width=w(6))
    # intact back cushions, left and right
    d.rounded_rectangle(box(102, 402, 336, 622), radius=s(20),
                        fill=SOFA_LIGHT, outline=INK, width=w(5))
    d.rounded_rectangle(box(688, 402, 922, 622), radius=s(20),
                        fill=SOFA_LIGHT, outline=INK, width=w(5))
    # backrest buttons
    for cx, cy in ((219, 470), (219, 550), (805, 470), (805, 550)):
        d.ellipse(box(cx - 9, cy - 9, cx + 9, cy + 9), fill=SOFA_DARK,
                  outline=INK, width=w(3))
    # arms
    d.rounded_rectangle(box(70, 560, 172, 800), radius=s(24), fill=SOFA_DARK,
                        outline=INK, width=w(6))
    d.rounded_rectangle(box(852, 560, 954, 800), radius=s(24),
                        fill=SOFA_DARK, outline=INK, width=w(6))
    # seat base
    d.rounded_rectangle(box(70, 640, 954, 800), radius=s(18), fill=SOFA,
                        outline=INK, width=w(6))
    # intact seat cushions, left and right
    d.rounded_rectangle(box(182, 648, 358, 786), radius=s(16),
                        fill=SOFA_LIGHT, outline=INK, width=w(5))
    d.rounded_rectangle(box(666, 648, 842, 786), radius=s(16),
                        fill=SOFA_LIGHT, outline=INK, width=w(5))
    # cushion seam stitches
    for x0 in (182, 666):
        for i in range(6):
            x = x0 + 14 + i * 28
            d.line([xy(x, 660), xy(x + 14, 660)], fill=SOFA_DARK, width=w(3))
    # legs
    for x0 in (100, 880):
        d.rectangle(box(x0, 800, x0 + 44, 836), fill=(94, 62, 36),
                    outline=INK, width=w(4))


def draw_explosion(d):
    """The burst middle cushion: torn flaps, fluff cloud, flying puffs."""
    # (torn flaps are drawn after the cloud, so they read as fabric
    # shards in front of the fluff instead of hiding behind it)
    # burst spikes radiating behind the dog
    for ang, ln in ((-150, 150), (-120, 190), (-90, 210), (-60, 190),
                    (-30, 150), (170, 120), (10, 120)):
        spike(d, 512, 470, ln, ang, 26)
    # the big fluff cloud behind the dog: kept high and wide, with the
    # shoulder-height puffs removed so it cannot read as white shoulders
    # on the dog -- teal sofa shows through at the dog's chest instead
    cloud = [(512, 430, 95), (420, 470, 80), (604, 470, 80), (452, 380, 70),
             (572, 380, 70), (512, 330, 75),
             (470, 520, 60), (554, 520, 60), (322, 452, 46), (702, 452, 46),
             (396, 332, 56), (628, 332, 56)]
    for cx, cy, r in cloud:
        puff(d, cx, cy, r)
    # torn fabric flaps peeling out of the burst seat, over the fluff
    d.polygon([xy(372, 668), xy(252, 520), xy(330, 712), xy(404, 736)],
              fill=SOFA_LIGHT, outline=INK, width=w(5))
    d.polygon([xy(652, 668), xy(772, 520), xy(694, 712), xy(620, 736)],
              fill=SOFA_LIGHT, outline=INK, width=w(5))
    # stitch dashes along the torn edges
    for (x0, y0, x1, y1) in ((368, 656, 262, 528), (656, 656, 762, 528)):
        for i in range(4):
            t0, t1 = i / 4.0, (i + 0.55) / 4.0
            d.line([xy(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0),
                    xy(x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)],
                   fill=FLUFF, width=w(4))
    # fluff spilling over the seat front and onto the floor
    for cx, cy, r in ((430, 700, 42), (594, 700, 42), (512, 720, 50),
                      (380, 760, 38), (644, 760, 38), (300, 820, 44),
                      (724, 820, 44), (512, 800, 40)):
        puff(d, cx, cy, r)
    # airborne drifting puffs (seeded, fixed order)
    drift = [(150, 300, 26), (250, 210, 20), (880, 260, 28), (800, 170, 18),
             (120, 480, 22), (920, 420, 24), (330, 180, 16), (700, 130, 15),
             (60, 620, 20), (970, 600, 18), (180, 700, 16), (850, 720, 17),
             (420, 150, 14), (620, 110, 16), (950, 330, 15), (70, 330, 17)]
    for cx, cy, r in drift:
        puff(d, cx, cy, r)
    # motion streaks near the burst
    for (x0, y0, x1, y1) in ((300, 380, 250, 340), (724, 380, 774, 340),
                             (330, 300, 300, 250), (694, 300, 724, 250)):
        d.line([xy(x0, y0), xy(x1, y1)], fill=INK, width=w(4))


DOG_LIFT = -36               # lift the dog onto the seat, out of the rug


def draw_dog(img):
    """The golden retriever, sitting proudly in the wreckage."""
    # Draw on a layer, then paste it lifted: the dog sits ON the seat,
    # in the burst middle cushion, instead of on the rug in front of it.
    layer = Image.new("RGBA", (s(W), s(H)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # tail curling up at the dog's right side, fluff-tipped at its end
    d.arc(box(600, 620, 800, 800), start=180, end=300, fill=GOLD_DARK,
          width=w(26))
    puff(d, 750, 632, 22)
    # haunches and chest (sitting body)
    d.ellipse(box(362, 600, 662, 812), fill=GOLD, outline=INK, width=w(6))
    d.ellipse(box(410, 496, 614, 690), fill=GOLD, outline=INK, width=w(6))
    # cream chest patch
    d.ellipse(box(458, 560, 566, 716), fill=CREAM, outline=INK, width=w(4))
    # back paws peeking out at the sides of the haunches
    d.ellipse(box(356, 770, 428, 812), fill=GOLD_LIGHT, outline=INK,
              width=w(4))
    d.ellipse(box(596, 770, 668, 812), fill=GOLD_LIGHT, outline=INK,
              width=w(4))
    # front legs, planted straight down
    d.rounded_rectangle(box(438, 640, 500, 806), radius=s(18), fill=GOLD,
                        outline=INK, width=w(5))
    d.rounded_rectangle(box(524, 640, 586, 806), radius=s(18), fill=GOLD,
                        outline=INK, width=w(5))
    # front paws with toe lines
    d.ellipse(box(428, 786, 506, 830), fill=GOLD_LIGHT, outline=INK,
              width=w(5))
    d.ellipse(box(518, 786, 596, 830), fill=GOLD_LIGHT, outline=INK,
              width=w(5))
    for x in (458, 478, 548, 568):
        d.line([xy(x, 796), xy(x, 824)], fill=INK, width=w(3))
    # ---- head ----
    # head
    d.ellipse(box(390, 278, 634, 512), fill=GOLD, outline=INK, width=w(6))
    # cheeks
    d.ellipse(box(404, 420, 480, 500), fill=GOLD_LIGHT)
    d.ellipse(box(544, 420, 620, 500), fill=GOLD_LIGHT)
    # blush of pure innocence
    d.ellipse(box(414, 452, 452, 478), fill=BLUSH)
    d.ellipse(box(572, 452, 610, 478), fill=BLUSH)
    # long floppy ears, hanging in front of the head's sides
    d.polygon([xy(398, 325), xy(368, 480), xy(396, 560), xy(436, 490),
               xy(434, 355)], fill=GOLD_DARK, outline=INK, width=w(5))
    d.polygon([xy(626, 325), xy(656, 480), xy(628, 560), xy(588, 490),
               xy(590, 355)], fill=GOLD_DARK, outline=INK, width=w(5))
    # ---- eyes: half-lidded, pupils slid sideways (the shifty look) ----
    for cx in (456, 568):
        d.ellipse(box(cx - 26, 368, cx + 26, 408), fill=FLUFF, outline=INK,
                  width=w(4))
        d.ellipse(box(cx - 24, 374, cx - 2, 406), fill=NOSE)  # pupil left
        d.ellipse(box(cx - 20, 377, cx - 12, 387), fill=FLUFF)
        # heavy upper lid = the smug half-mast look
        d.pieslice(box(cx - 28, 350, cx + 28, 408), start=180, end=360,
                   fill=GOLD)
        d.arc(box(cx - 28, 350, cx + 28, 408), start=180, end=360,
              fill=INK, width=w(4))
    # one eyebrow raised, one flat: pure "who, me?"
    d.arc(box(424, 330, 490, 372), start=200, end=340, fill=INK, width=w(5))
    d.arc(box(534, 342, 600, 380), start=200, end=340, fill=INK, width=w(5))
    # ---- muzzle, nose, smug little smile ----
    d.ellipse(box(448, 428, 576, 512), fill=CREAM, outline=INK, width=w(4))
    d.ellipse(box(480, 430, 544, 470), fill=NOSE)
    d.ellipse(box(492, 436, 510, 452), fill=(120, 120, 120))
    d.arc(box(456, 466, 568, 518), start=15, end=165, fill=INK, width=w(5))
    # smug flick at the right corner of the mouth
    d.line([xy(560, 490), xy(578, 476)], fill=INK, width=w(5))
    d.line([xy(512, 470), xy(512, 492)], fill=INK, width=w(4))
    # fluff stuck to the top of the head and one ear: the evidence
    puff(d, 512, 288, 26)
    puff(d, 396, 500, 16)
    puff(d, 640, 620, 15)
    puff(d, 470, 640, 13)
    # fluff nestling the dog's haunches: it is sitting IN the wreckage
    puff(d, 388, 758, 34)
    puff(d, 636, 758, 34)
    img.paste(layer, (0, s(DOG_LIFT)), layer)


def draw_caption(d):
    """The denial, in words, so the joke lands even at a glance."""
    d.rounded_rectangle(box(128, 902, 896, 988), radius=s(22), fill=FLUFF,
                        outline=INK, width=w(6))
    font = get_font(58)
    d.text(xy(512, 945), "I did NOTHING.", font=font, fill=INK,
           anchor="mm")


def main():
    img = Image.new("RGB", (s(W), s(H)), WALL_TOP)
    d = ImageDraw.Draw(img)
    draw_background(d)
    draw_sofa(d)
    draw_explosion(d)
    draw_dog(img)
    draw_caption(d)
    img = img.resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")
    os.chmod(OUT, 0o644)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
