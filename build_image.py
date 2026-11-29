#!/usr/bin/env python3
"""Build entry.png: the world news of Saturday 28 November 2026 on one page.

Layout, hottest first: a giant date masthead, one hero panel, then tiers of
shrinking panels (2, 3, 4), then a flowing wire digest with the rest of the
day. All stories happened, or were first reported, on Saturday 28 November
2026, cross-checked against AP, Reuters and BBC reporting of the day.
Illustrations are flat drawings made with PIL; no text sits inside them.
The build is deterministic: fixed seeds, no clocks, no network.
"""

import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (13, 20, 38)
PANEL = (22, 33, 58)
PANEL_ALT = (18, 28, 50)
EDGE = (52, 72, 110)
PAPER = (243, 239, 226)
MUTED = (178, 190, 212)
FAINT = (140, 154, 182)
RED = (224, 72, 58)
GOLD = (232, 182, 76)
TEAL = (63, 167, 160)
INK = (10, 14, 26)

FDIR = "/usr/share/fonts/truetype/liberation/"
F_BOLD = FDIR + "LiberationSans-Bold.ttf"
F_REG = FDIR + "LiberationSans-Regular.ttf"
F_SERIF = FDIR + "LiberationSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(draw, trial, fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, maxw, leading):
    for line in wrap(draw, text, fnt, maxw):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def gradient(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for i in range(span):
        t = i / span
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def panel(draw, box, fill=PANEL):
    draw.rounded_rectangle(box, radius=7, fill=fill, outline=EDGE, width=1)


def place_tag(draw, x, y, text):
    f = font(F_BOLD, 11)
    w = tw(draw, text, f)
    draw.rounded_rectangle([x, y, x + w + 14, y + 19], radius=4, fill=INK)
    draw.text((x + 7, y + 3), text, font=f, fill=GOLD)


# --------------------------------------------------------------------------
# Flat illustrations (no text inside)
# --------------------------------------------------------------------------

def ill_hero(draw, box):
    """Night over Riyadh: incoming missile arcs, interceptor bursts, skyline."""
    x0, y0, x1, y1 = box
    gradient(draw, box, (8, 12, 32), (38, 52, 92))
    rng = random.Random(2811)
    for _ in range(70):
        sx = rng.uniform(x0 + 4, x1 - 4)
        sy = rng.uniform(y0 + 3, y0 + (y1 - y0) * 0.55)
        draw.point((sx, sy), fill=(200, 210, 235))
    horizon = y1 - 34
    # incoming arcs (red) from upper left
    for dx, peak in ((0.06, 0.30), (0.16, 0.42), (0.27, 0.24)):
        sx, sy = x0 + 30, y0 + 8
        ex, ey = x0 + (x1 - x0) * (0.45 + dx), horizon - 26
        pts = []
        for i in range(41):
            t = i / 40
            px = sx + (ex - sx) * t
            py = sy + (ey - sy) * t - (y1 - y0) * peak * 4 * t * (1 - t) * 0.55
            pts.append((px, py))
        draw.line(pts, fill=(255, 120, 84), width=2)
        draw.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(255, 170, 90))
        # interceptor burst at the head
        for ang in range(0, 360, 45):
            import math
            bx = ex + 13 * math.cos(math.radians(ang))
            by = ey + 13 * math.sin(math.radians(ang))
            draw.line([(ex, ey), (bx, by)], fill=(255, 226, 150), width=2)
    # interceptor trails rising from the city
    for fx in (0.62, 0.78):
        sx = x0 + (x1 - x0) * fx
        pts = [(sx - 14 * (i / 30), horizon - i * 2.6) for i in range(31)]
        draw.line(pts, fill=(235, 240, 250), width=2)
    # skyline silhouette with an airport tower
    draw.rectangle([x0, horizon, x1, y1], fill=(6, 9, 18))
    rng2 = random.Random(47)
    bx = x0 + 8
    while bx < x1 - 30:
        bw = rng2.randint(22, 52)
        bh = rng2.randint(12, 30)
        draw.rectangle([bx, horizon - bh, bx + bw, horizon], fill=(6, 9, 18))
        for wy in range(horizon - bh + 4, horizon - 3, 6):
            for wx in range(bx + 4, bx + bw - 3, 7):
                if rng2.random() < 0.4:
                    draw.point((wx, wy), fill=(250, 214, 130))
        bx += bw + rng2.randint(3, 10)
    tx = x0 + (x1 - x0) * 0.70
    draw.rectangle([tx, horizon - 44, tx + 5, horizon], fill=(6, 9, 18))
    draw.rectangle([tx - 7, horizon - 52, tx + 12, horizon - 43], fill=(6, 9, 18))


def ill_kunar(draw, box):
    """Mountain valley, a schoolhouse, an explosion plume beside it."""
    x0, y0, x1, y1 = box
    gradient(draw, box, (70, 96, 138), (196, 168, 128))
    draw.ellipse([x1 - 58, y0 + 6, x1 - 30, y0 + 34], fill=(250, 220, 140))
    # mountains
    draw.polygon([(x0, y1), (x0 + 90, y0 + 16), (x0 + 190, y1)], fill=(88, 84, 92))
    draw.polygon([(x0 + 130, y1), (x0 + 250, y0 + 8), (x0 + 380, y1)], fill=(74, 72, 86))
    draw.rectangle([x0, y1 - 10, x1, y1], fill=(96, 88, 70))
    # schoolhouse
    hx, hy = x0 + 42, y1 - 34
    draw.rectangle([hx, hy, hx + 62, hy + 24], fill=(226, 214, 188))
    draw.polygon([(hx - 5, hy), (hx + 31, hy - 16), (hx + 67, hy)], fill=(150, 62, 48))
    draw.rectangle([hx + 26, hy + 8, hx + 37, hy + 24], fill=(90, 62, 44))
    draw.line([(hx + 31, hy - 16), (hx + 31, hy - 27)], fill=(60, 50, 40), width=2)
    draw.polygon([(hx + 31, hy - 27), (hx + 43, hy - 24), (hx + 31, hy - 21)], fill=RED)
    # explosion burst and smoke to the right of the school
    ex, ey = x0 + 205, y1 - 30
    import math
    for ang in range(0, 360, 30):
        bx = ex + 26 * math.cos(math.radians(ang))
        by = ey + 16 * math.sin(math.radians(ang))
        draw.line([(ex, ey), (bx, by)], fill=(255, 150, 60), width=3)
    draw.ellipse([ex - 11, ey - 8, ex + 11, ey + 8], fill=(255, 196, 90))
    for i, r in enumerate((16, 22, 28)):
        cx, cy = ex + 16 + i * 15, ey - 14 - i * 11
        draw.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], fill=(104, 100, 104))


def ill_oman(draw, box):
    """A tanker stopped at sea, a jet overhead, a dashed warning ring."""
    x0, y0, x1, y1 = box
    gradient(draw, box, (24, 62, 96), (38, 110, 138))
    sea = y0 + (y1 - y0) * 0.52
    draw.rectangle([x0, sea, x1, y1], fill=(18, 74, 104))
    for i in range(9):
        wy = sea + 5 + i * 5
        draw.line([(x0 + (i * 37) % 90, wy), (x0 + (i * 37) % 90 + 44, wy)], fill=(70, 140, 170), width=1)
    # tanker silhouette
    hx, hy = x0 + 120, sea - 14
    draw.polygon([(hx, hy), (hx + 190, hy), (hx + 176, hy + 14), (hx + 12, hy + 14)], fill=(16, 20, 30))
    draw.rectangle([hx + 18, hy - 9, hx + 150, hy], fill=(120, 58, 44))
    draw.rectangle([hx + 152, hy - 16, hx + 168, hy], fill=(30, 36, 48))
    draw.rectangle([hx + 157, hy - 22, hx + 163, hy - 16], fill=(30, 36, 48))
    # dashed ring around the ship
    import math
    cx, cy = hx + 95, hy + 2
    for a in range(0, 360, 14):
        x_a = cx + 128 * math.cos(math.radians(a))
        y_a = cy + 27 * math.sin(math.radians(a))
        x_b = cx + 128 * math.cos(math.radians(a + 7))
        y_b = cy + 27 * math.sin(math.radians(a + 7))
        draw.line([(x_a, y_a), (x_b, y_b)], fill=(250, 214, 130), width=2)
    # jet silhouette
    jx, jy = x1 - 120, y0 + 12
    draw.polygon([(jx, jy + 6), (jx + 34, jy), (jx + 44, jy + 5), (jx + 36, jy + 8), (jx + 46, jy + 13),
                  (jx + 30, jy + 11), (jx + 8, jy + 13), (jx - 4, jy + 15)], fill=(14, 18, 28))
    # short stopped wake
    draw.line([(hx - 34, hy + 9), (hx, hy + 9)], fill=(150, 200, 220), width=2)


def ill_drones(draw, box):
    """A night sky full of small drones and tracer fire over rooftops."""
    x0, y0, x1, y1 = box
    gradient(draw, box, (10, 14, 30), (34, 44, 74))
    rng = random.Random(1128)
    for _ in range(26):
        draw.point((rng.uniform(x0 + 3, x1 - 3), rng.uniform(y0 + 2, y0 + 16)), fill=(190, 200, 225))
    base = y1 - 8
    draw.rectangle([x0, base, x1, y1], fill=(8, 10, 18))
    bx = x0 + 4
    while bx < x1 - 16:
        bw = rng.randint(14, 30)
        draw.rectangle([bx, base - rng.randint(3, 8), bx + bw, base], fill=(8, 10, 18))
        bx += bw + 4
    for i in range(9):
        dx = x0 + 18 + i * ((x1 - x0 - 30) / 8) + rng.randint(-4, 4)
        dy = y0 + 6 + (i % 3) * 6
        draw.line([(dx - 5, dy - 3), (dx + 5, dy + 3)], fill=(220, 226, 240), width=1)
        draw.line([(dx - 5, dy + 3), (dx + 5, dy - 3)], fill=(220, 226, 240), width=1)
        draw.ellipse([dx - 1, dy - 1, dx + 1, dy + 1], fill=(255, 120, 84))
    for sx in (0.2, 0.55, 0.85):
        gx = x0 + (x1 - x0) * sx
        draw.line([(gx, base), (gx + 22, y0 + 8)], fill=(255, 196, 90), width=1)


def ill_myanmar(draw, box):
    """Village rooftops and a celebration tent; a smoke column far away."""
    x0, y0, x1, y1 = box
    gradient(draw, box, (96, 128, 108), (168, 178, 128))
    draw.rectangle([x0, y1 - 9, x1, y1], fill=(74, 96, 58))
    # huts
    for hx in (x0 + 14, x0 + 74):
        draw.rectangle([hx, y1 - 22, hx + 34, y1 - 9], fill=(120, 96, 66))
        draw.polygon([(hx - 4, y1 - 22), (hx + 17, y1 - 32), (hx + 38, y1 - 22)], fill=(84, 62, 40))
    # celebration tent with bunting
    tx, ty = x0 + 140, y1 - 9
    draw.polygon([(tx, ty - 26), (tx + 42, ty - 38), (tx + 84, ty - 26), (tx + 84, ty), (tx, ty)], fill=(238, 232, 214))
    cols = [(214, 84, 70), (240, 190, 90), (90, 150, 190)]
    for i in range(6):
        px = tx + 6 + i * 13
        draw.polygon([(px, ty - 27 + (i % 2) * 2), (px + 10, ty - 26 + (i % 2) * 2), (px + 5, ty - 18)], fill=cols[i % 3])
    draw.line([(tx + 4, ty), (tx + 4, ty - 25)], fill=(90, 70, 50), width=2)
    draw.line([(tx + 80, ty), (tx + 80, ty - 25)], fill=(90, 70, 50), width=2)
    # distant smoke column
    sx = x1 - 34
    for i, r in enumerate((5, 8, 11, 14)):
        cy = y1 - 16 - i * 7
        draw.ellipse([sx - r + i * 2, cy - r * 0.6, sx + r + i * 2, cy + r * 0.6], fill=(96, 96, 100))
    # small jet
    draw.polygon([(x1 - 92, y0 + 6), (x1 - 70, y0 + 3), (x1 - 62, y0 + 7), (x1 - 72, y0 + 9), (x1 - 66, y0 + 13),
                  (x1 - 78, y0 + 10), (x1 - 90, y0 + 12)], fill=(40, 44, 52))


def ill_taiwan(draw, box):
    """A ballot going into a box, a tapered tower behind."""
    x0, y0, x1, y1 = box
    gradient(draw, box, (52, 74, 116), (110, 138, 178))
    # tapered tower
    tx = x1 - 66
    for i, wseg in enumerate((30, 25, 20, 15)):
        sy = y1 - 12 - i * 9
        draw.rectangle([tx - wseg // 2, sy - 9, tx + wseg // 2, sy], fill=(30, 40, 62))
    draw.line([(tx, y0 + 2), (tx, y1 - 48)], fill=(30, 40, 62), width=2)
    # ballot box and paper
    bx, by = x0 + 58, y1 - 26
    draw.rectangle([bx, by, bx + 74, by + 20], fill=(196, 60, 48))
    draw.rectangle([bx, by, bx + 74, by + 5], fill=(160, 44, 36))
    draw.rectangle([bx + 22, by + 2, bx + 52, by + 4], fill=(30, 26, 26))
    draw.polygon([(bx + 28, by - 14), (bx + 48, by - 17), (bx + 46, by + 1), (bx + 26, by + 3)], fill=(245, 243, 235))
    draw.line([(bx + 31, by - 9), (bx + 43, by - 10)], fill=(120, 128, 140), width=1)
    draw.line([(bx + 31, by - 5), (bx + 43, by - 6)], fill=(120, 128, 140), width=1)
    # polling booth hint
    draw.rectangle([x0 + 12, y1 - 30, x0 + 34, y1 - 6], fill=(38, 52, 84))
    draw.rectangle([x0 + 12, y1 - 30, x0 + 34, y1 - 25], fill=(240, 190, 90))


ILLUS = {}


def build():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---------------- masthead ----------------
    d.rectangle([0, 0, W, 4], fill=RED)
    kick = font(F_BOLD, 12)
    ktext = "T H E   W O R L D   I N   O N E   I M A G E"
    d.text(((W - tw(d, ktext, kick)) / 2, 10), ktext, font=kick, fill=MUTED)
    dfont = font(F_SERIF, 47)
    dtext = "SATURDAY, 28 NOVEMBER 2026"
    d.text(((W - tw(d, dtext, dfont)) / 2, 26), dtext, font=dfont, fill=PAPER)
    sub = font(F_REG, 12)
    stext = ("Every story on this page happened, or was first reported, on Saturday 28 November 2026"
             "  ·  Compiled from AP · Reuters · BBC · Al Jazeera · France 24")
    d.text(((W - tw(d, stext, sub)) / 2, 82), stext, font=sub, fill=GOLD)
    d.line([(12, 102), (W - 12, 102)], fill=EDGE, width=1)

    # ---------------- hero ----------------
    hx0, hy0, hx1, hy1 = 12, 108, W - 12, 388
    panel(d, [hx0, hy0, hx1, hy1])
    ill_hero(d, [hx0 + 1, hy0 + 1, hx1 - 1, hy0 + 158])
    place_tag(d, hx0 + 12, hy0 + 10, "TOP STORY · RIYADH, SAUDI ARABIA")
    hf = font(F_BOLD, 26)
    y = text_block(d, hx0 + 16, hy0 + 168, "SAUDI ARABIA INTERCEPTS MISSILE BARRAGE AIMED AT RIYADH",
                   hf, PAPER, hx1 - hx0 - 32, 31)
    bf = font(F_REG, 14)
    text_block(d, hx0 + 16, y + 4,
               "Air defences stopped several Houthi projectiles on Saturday, among them a cruise missile aimed at "
               "King Khalid airport in Riyadh and a ballistic missile fired at the south. The Houthis claimed hits "
               "on Aramco's Jazan refinery and two power stations. Saudi jets struck Sanaa, wounding at least 15, "
               "and Pakistan and Turkey pledged to back the kingdom.",
               bf, MUTED, hx1 - hx0 - 32, 19)

    # ---------------- tier 2 ----------------
    t2 = [
        ("ASADABAD, AFGHANISTAN", ill_kunar,
         "BLAST BESIDE A SCHOOL IN AFGHANISTAN KILLS 10 STUDENTS",
         "A depot storing mining explosives blew up beside a school in Asadabad, Kunar province. "
         "Ten people died, most of them students, and about 110 were wounded."),
        ("GULF OF OMAN", ill_oman,
         "US DISABLES SHIP IT SAYS TRIED TO BREACH IRAN BLOCKADE",
         "CENTCOM said an aircraft hit the Palau-flagged tanker Pacific Archer with precision munitions "
         "after warnings, disabling its propulsion: the second blockade-runner stopped."),
    ]
    ty0, ty1 = 396, 556
    for i, (tag, ill, head, body) in enumerate(t2):
        px0 = 12 + i * 506
        px1 = px0 + 494
        panel(d, [px0, ty0, px1, ty1], PANEL if i == 0 else PANEL_ALT)
        ill(d, [px0 + 1, ty0 + 1, px1 - 1, ty0 + 76])
        place_tag(d, px0 + 10, ty0 + 8, tag)
        y = text_block(d, px0 + 12, ty0 + 84, head, font(F_BOLD, 17), PAPER, px1 - px0 - 24, 21)
        text_block(d, px0 + 12, y + 3, body, font(F_REG, 11), MUTED, px1 - px0 - 24, 14)

    # ---------------- tier 3 ----------------
    t3 = [
        ("KYIV, UKRAINE", ill_drones,
         "RUSSIA SAYS IT DOWNED 1,246 UKRAINIAN DRONES OVERNIGHT",
         "One of the war's biggest drone nights: at least 9 civilians died in Ukraine, 7 at a "
         "Nizhyn plant, and Kyiv's forces hit 3 Russian refineries."),
        ("MYANMAR", ill_myanmar,
         "AIRSTRIKE ON A MYANMAR WEDDING VENUE KILLS ABOUT 20",
         "Witnesses said children were among the dead at the celebration; a rights group put "
         "the toll at 21 or more."),
        ("TAIPEI, TAIWAN", ill_taiwan,
         "TAIWAN'S OPPOSITION HOLDS TAIPEI AS RULING PARTY GAINS",
         "The Kuomintang kept Taipei and New Taipei in Saturday's local elections; the ruling "
         "DPP nearly doubled the seats it holds."),
    ]
    ty0, ty1 = 562, 674
    for i, (tag, ill, head, body) in enumerate(t3):
        px0 = 12 + i * 337
        px1 = px0 + 326
        panel(d, [px0, ty0, px1, ty1], PANEL if i != 1 else PANEL_ALT)
        ill(d, [px0 + 1, ty0 + 1, px1 - 1, ty0 + 42])
        place_tag(d, px0 + 8, ty0 + 6, tag)
        y = text_block(d, px0 + 10, ty0 + 48, head, font(F_BOLD, 13), PAPER, px1 - px0 - 20, 16)
        text_block(d, px0 + 10, y + 2, body, font(F_REG, 10), MUTED, px1 - px0 - 20, 12)

    # ---------------- tier 4 ----------------
    t4 = [
        ("7", "SPAIN FALLS SILENT ON THE EVE OF ITS SNAP ELECTION",
         "Polls put PP and Vox ahead of Sanchez"),
        ("8", "NETANYAHU OFFERS EISENKOT A ROTATING PREMIERSHIP",
         "The rival would serve first, two years each"),
        ("9", "LABOR LOSES VICTORIA AFTER 12 YEARS IN POWER",
         "Jess Wilson to be premier; Carroll loses his seat"),
        ("10", "TRIBUNAL REJECTS ARGENTINA'S BID TO HALT FALKLANDS OIL",
         "Sea Lion drilling cleared in an 18-to-3 ruling"),
    ]
    ty0, ty1 = 680, 754
    for i, (num, head, micro) in enumerate(t4):
        px0 = 12 + i * 253
        px1 = px0 + 244
        panel(d, [px0, ty0, px1, ty1], PANEL if i % 2 == 0 else PANEL_ALT)
        d.rectangle([px0 + 1, ty0 + 1, px1 - 1, ty0 + 5], fill=RED if i % 2 == 0 else GOLD)
        nf = font(F_BOLD, 15)
        d.ellipse([px0 + 9, ty0 + 12, px0 + 31, ty0 + 34], fill=GOLD if i % 2 == 0 else RED)
        ntxt = num
        d.text((px0 + 20 - tw(d, ntxt, nf) / 2, ty0 + 15), ntxt, font=nf, fill=INK)
        y = text_block(d, px0 + 38, ty0 + 11, head, font(F_BOLD, 12), PAPER, px1 - px0 - 46, 14)
        text_block(d, px0 + 10, max(y + 2, ty0 + 44), micro, font(F_REG, 9), FAINT, px1 - px0 - 20, 11)

    # ---------------- also on ----------------
    ay = 762
    d.rectangle([12, ay, W - 12, ay + 22], fill=RED)
    ahf = font(F_BOLD, 13)
    atext = "ALSO ON SATURDAY 28 NOVEMBER 2026 — 40 MORE STORIES FROM THE DAY"
    d.text((22, ay + 4), atext, font=ahf, fill=(255, 255, 255))

    items = [
        ("GAZA", "an Israeli strike kills two guards outside an MSF clinic in Gaza City; the WHO condemns it"),
        ("GAZA", "Hamas says the chief's youngest son survived a dawn strike that wounded his family"),
        ("KUWAIT", "Italy confirms an Iranian-made drone killed two Italians; the UN chief condemns it"),
        ("LEBANON", "the PM says a proposal could keep UN peacekeepers in the south past their year-end mandate"),
        ("PALESTINE", "eight countries urge the Palestinian Authority to hold elections by early 2027"),
        ("KYIV", "Zelenskyy tells the BBC that Trump calling Putin a friend is 'strange' and urges harder US pressure"),
        ("IRAQ", "Baghdad orders a federal takeover of Kurdish oil exports and border crossings"),
        ("BRUSSELS", "EU leaders fail to agree the 2028-34 budget; talks resume in December"),
        ("BERLIN", "Germany passes a record \u20ac556bn budget, with \u20ac12bn for Ukraine"),
        ("PARIS", "44,500 people march across France, 12,500 of them in Paris; turnout is down sharply on last week"),
        ("PARIS", "S&P cuts France's rating outlook to negative while keeping its A+ grade"),
        ("BRUSSELS", "the EU delays its plug-in hybrid emissions rating update until 2030"),
        ("LONDON", "UK energy bills will rise 26% in January as gas prices surge"),
        ("LONDON", "UK net migration falls to 77,000, the lowest figure in about 30 years"),
        ("LONDON", "a cyber-attack takes the UK pensions department's services offline"),
        ("NEW YORK", "the S&P 500 jumps 1.6% in its best week in over a year as AI fears ease"),
        ("SHANGHAI", "stocks leap 3.73%; US online Black Friday sales rise 11% to $13.1bn"),
        ("RED SEA", "Brent crude holds near $91 a barrel as attacks and the blockade squeeze supply"),
        ("OSLO", "budget airline Norse Atlantic files for bankruptcy as fuel costs soar"),
        ("WASHINGTON", "United Fidelity is closed in the biggest US bank failure in over two years"),
        ("KENYA", "cult leader Paul Mackenzie is convicted of manslaughter over 123 more deaths at Shakahola"),
        ("OTTAWA", "the top court largely upholds Quebec's religious symbols ban"),
        ("PYONGYANG", "North Korean hackers are laundering a $6.3bn crypto haul, the largest theft on record"),
        ("WASHINGTON", "the Air Force cloud platform is reportedly breached; the military denies any security lapse"),
        ("UGANDA", "Africa's first mRNA Ebola vaccine trial begins, against the Bundibugyo strain"),
        ("GENEVA", "the WHO says measles progress has stalled; the US, Mexico and Bolivia lose elimination status"),
        ("ROME", "UN agencies warn hunger will deepen in 16 countries within six months"),
        ("CHINA", "Denisovan remains and an unknown archaic human lineage are found in the south"),
        ("SPACE", "the Event Horizon Telescope images a black hole jet in extreme new detail"),
        ("SPACE", "NASA's twin ESCAPADE probes photograph Earth from 62,000 km away, en route to Mars"),
        ("UNITED STATES", "storms cut power to nearly 700,000 homes; the Macy's parade runs a day late"),
        ("LOS ANGELES", "a magnitude 5.0 earthquake strikes off the coast, followed by aftershocks"),
        ("PERU AND ECUADOR", "El Nino rains flood cities: 34 dead and 47,000 people affected in Ecuador"),
        ("PERU", "a military helicopter crashes on a rescue mission, killing 8; the pilot survives"),
        ("CANARY ISLANDS", "14 people are found dead on a migrant boat off the Spanish islands"),
        ("IBIZA", "a tanker carrying 7,000 tonnes of diesel capsizes; its fuel tanks stay intact"),
        ("TIRANA", "student-led protests turn violent; police answer with tear gas and water cannon"),
        ("TALLINN", "Estonia will close all five of its road crossings with Russia on 1 December"),
        ("ISTANBUL", "Turkey detains nine people in a third wave of the Halk TV investigation"),
        ("TOKYO", "Ilia Malinin breaks the short-program world record with 114.81 points at the NHK Trophy"),
    ]
    end_y = flow_digest(d, 14, ay + 30, W - 28, items, 1018)
    print("digest ends at y =", end_y)
    return img


def digest_tokens(items, fb, fr):
    tokens = []
    for idx, (head, body) in enumerate(items):
        tokens.append((head, fb, GOLD))
        for w in ("— " + body).split():
            tokens.append((w, fr, PAPER))
        if idx < len(items) - 1:
            tokens.append(("▪", fr, RED))
    return tokens


def flow_lines(draw, tokens, x, maxw, fr):
    """How many lines the token stream takes at the given width."""
    x1 = x + maxw
    space_w = tw(draw, " ", fr)
    cx, lines = x, 1
    for word, fnt, _col in tokens:
        w = tw(draw, word, fnt)
        if cx + w > x1 and cx > x:
            cx = x
            lines += 1
        cx += w + space_w
    return lines


def flow_digest(draw, x, y, maxw, items, y_limit):
    """Render the digest as flowing wire copy: bold place heads, plain bodies.

    Picks the largest type size whose lines still fit above y_limit.
    """
    chosen = None
    for size, leading in ((11, 14), (11, 13), (10, 12.6), (10, 12), (9, 11.4)):
        fb = font(F_BOLD, size)
        fr = font(F_REG, size)
        lines = flow_lines(draw, digest_tokens(items, fb, fr), x, maxw, fr)
        if y + lines * leading <= y_limit:
            chosen = (fb, fr, leading)
            break
    if chosen is None:
        fb, fr, leading = font(F_BOLD, 9), font(F_REG, 9), 11.4
        chosen = (fb, fr, leading)
    fb, fr, leading = chosen
    x1 = x + maxw
    space_w = tw(draw, " ", fr)
    cx, cy = x, y
    for word, fnt, col in digest_tokens(items, fb, fr):
        w = tw(draw, word, fnt)
        if cx + w > x1 and cx > x:
            cx = x
            cy += leading
        draw.text((cx, cy), word, font=fnt, fill=col)
        cx += w + space_w
    return cy + leading


if __name__ == "__main__":
    build().save("entry.png", optimize=True)
    print("wrote entry.png")
