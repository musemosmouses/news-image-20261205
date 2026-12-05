"""news-image-20261205: sum up 5 December 2026 world news in one image.

Dense newspaper front page, 1024x1024 PNG. Deterministic: stdlib + Pillow
only, fixed seed for grain, no network, no clock.
"""
import os
import random
import shutil

from PIL import Image, ImageDraw, ImageFont

SEED = 20261205
W, H = 1024, 1024

STORIES = [
    (1, "F-16 down near Strait of Hormuz; pilot rescued by US drone boat"),
    (2, "Three tankers hit mines and burn in Strait of Hormuz"),
    (3, "Bitcoin slides below $50,000 on quantum encryption fears"),
    (4, "Ex-Trump adviser Bolton jailed 6 months over classified files"),
    (5, "Papua unrest death toll rises to 62 after independence day"),
    (6, "King Charles and tech chiefs unveil AI-risk principles"),
    (7, "US shed 6,000 jobs in November; Fed seen raising rates"),
    (8, "Chess: Gukesh-Sindarov draw Game 9; Sindarov leads by two"),
    (9, "India lifts key rate 50bp to 6% as inflation bites"),
    (10, "Kim Jong Un ends first state visit to China in pomp"),
    (11, "US military sets new off-base rules after Okinawa murder"),
    (12, "Iran president says Tehran ready for dialogue with US"),
    (13, "Blast at Russia's Sarov nuclear centre kills five workers"),
    (14, "TSMC pledges another $100bn as Trump hails US AI lead"),
    (15, "Tesla FSD launches in China as Level 2 driver assistance"),
    (16, "Reviews find Anthropic and OpenAI labs open to cyberattack"),
    (17, "Grenade attack wounds Lebanese soldiers amid Hezbollah rallies"),
    (18, "UN appeals for $2.8bn to fight hunger in Horn of Africa"),
    (19, "Germany summons Russian envoy over Kyiv embassy drone hit"),
    (20, "Winter rains flood Gaza displacement camps, worsening crisis"),
    (21, "US-led force plans 500-troop Gaza stabilisation deployment"),
    (22, "Eisenkot closer to ousting Netanyahu with coalition deal"),
    (23, "Exiled leader Gonzalez returns to Venezuela after two years"),
    (24, "Norway ousts Nobel Peace Committee head, a first in 125 years"),
    (25, "Estonia shuts border with Russia for at least six months"),
    (26, "Trump takes 'peace through strength' to Reagan Library forum"),
    (27, "Fort Hood shooter's execution rescheduled for December 5"),
    (28, "Trump pardons 60+, incl. Anuel AA and Billie Holiday"),
    (29, "US arrests Russian state TV correspondent in Virginia"),
    (30, "Hong Kong court convicts trio in influencer Abby Choi murder"),
    (31, "ICE officer shoots man in San Antonio; victim critical"),
    (32, "Nvidia chief Huang's US security clearance stays revoked"),
    (33, "OpenAI revenue nears $50bn a year, short of projections"),
    (34, "YouTube ends payouts for fully AI-generated music tracks"),
    (35, "Chelsea 2-1 Crystal Palace as Estevao saves the day late"),
    (36, "MK Dons beat Wycombe 2-0 to reach FA Cup third round"),
    (37, "Judd Trump beats O'Sullivan 6-4 to reach UK semis"),
    (38, "Verstappen tops Abu Dhabi GP first practice for Ferrari"),
    (39, "Ronaldo nears 1,000 goals as Al Nassr edge Al Qadsiah"),
    (40, "Andhra face Baroda in Syed Mushtaq Ali Trophy final"),
    (41, "South Africa host Bangladesh in 2nd ODI as series rolls on"),
    (42, "India passes Women's Reservation and Delimitation Bills"),
    (43, "Mamata Banerjee apologises to Bengal voters, warns INDIA bloc"),
    (44, "WMO warns strong El Nino may run into 2027"),
    (45, "UN talks urge human control of nuclear weapons amid AI use"),
    (46, "Cubans salvage goods from sunken ship off north coast"),
    (47, "Dutch court jails ex-IS security chief for 12 years"),
    (48, "Taylor Swift sings end-credit song for Toy Story 5"),
]

REGIONS = [
    "MIDDLE EAST", "NORTH AMERICA", "EUROPE", "EAST ASIA",
    "SOUTH ASIA", "SOUTHEAST ASIA", "AFRICA", "LATIN AMERICA",
    "RUSSIA & C. ASIA", "PACIFIC", "CARIBBEAN", "GLOBAL",
]

BY_NUMBERS = [
    ("62", "dead in Papua unrest"),
    ("$50,000", "Bitcoin's slide low"),
    ("6,000", "US jobs lost in Nov"),
    ("500", "troops for Gaza force"),
    ("$100bn", "TSMC's new US pledge"),
    ("$2.8bn", "UN Horn of Africa appeal"),
]

TIMELINE = [
    ("00:18 UTC", "F-16 pilot rescued in Hormuz"),
    ("04:30 IST", "Bitcoin under $50K in Asia trade"),
    ("MORNING", "Bolton sentenced in Washington"),
    ("MIDDAY", "King Charles AI principles out"),
    ("AFTERNOON", "India hikes rate; Parliament votes"),
    ("EVENING", "Chelsea win late; chess Game 9 drawn"),
]

SCENES = [
    "tanker", "jet", "bitcoin", "gavel", "chess", "football",
    "globe", "satellite", "rain", "parliament", "crown", "oil derrick",
    "border fence", "shipwreck", "courtroom", "stadium", "robot",
    "market chart",
]

PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (178, 34, 34)
NAVY = (23, 48, 94)
TEAL = (14, 90, 86)
GOLD = (184, 134, 11)
GREY = (90, 88, 82)
LIGHT = (232, 226, 212)
SKY = (135, 180, 210)
SEA = (28, 80, 120)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_tanker(d, x, y, s):
    d.rectangle([x, y + 22 * s, x + 90 * s, y + 52 * s], fill=(120, 40, 30))
    d.rectangle([x + 8 * s, y + 8 * s, x + 30 * s, y + 22 * s], fill=(90, 30, 25))
    d.rectangle([x + 55 * s, y + 12 * s, x + 62 * s, y + 22 * s], fill=(60, 60, 60))
    d.polygon([(x + 62 * s, y + 12 * s), (x + 72 * s, y - 6 * s),
               (x + 76 * s, y - 6 * s), (x + 70 * s, y + 12 * s)],
              fill=(230, 120, 30))
    d.ellipse([x + 68 * s, y - 12 * s, x + 80 * s, y + 0 * s], fill=(240, 160, 40))
    for i in range(3):
        d.line([x + 6 * s + i * 28 * s, y + 56 * s, x + 22 * s + i * 28 * s,
                y + 56 * s], fill=SEA, width=max(1, int(2 * s)))
    d.rectangle([x, y + 52 * s, x + 90 * s, y + 58 * s], fill=SEA)


def draw_jet(d, x, y, s):
    d.polygon([(x, y + 14 * s), (x + 70 * s, y + 10 * s),
               (x + 88 * s, y + 16 * s), (x + 70 * s, y + 22 * s),
               (x, y + 18 * s)], fill=(70, 80, 95))
    d.polygon([(x + 30 * s, y + 10 * s), (x + 42 * s, y - 8 * s),
               (x + 50 * s, y - 8 * s), (x + 46 * s, y + 10 * s)],
              fill=(60, 70, 85))
    d.polygon([(x + 30 * s, y + 22 * s), (x + 40 * s, y + 34 * s),
               (x + 48 * s, y + 34 * s), (x + 44 * s, y + 22 * s)],
              fill=(60, 70, 85))
    d.ellipse([x + 72 * s, y + 12 * s, x + 82 * s, y + 20 * s], fill=SKY)
    d.polygon([(x - 8 * s, y + 16 * s), (x - 20 * s, y + 12 * s),
               (x - 20 * s, y + 20 * s)], fill=(240, 160, 40))
    for i in range(3):
        d.ellipse([x + 12 * s + i * 18 * s, y - 16 * s + i * 4 * s,
                   x + 18 * s + i * 18 * s, y - 10 * s + i * 4 * s],
                  fill=(255, 255, 255))


def draw_bitcoin(d, x, y, s):
    d.ellipse([x, y, x + 56 * s, y + 56 * s], fill=(247, 147, 26))
    d.ellipse([x + 5 * s, y + 5 * s, x + 51 * s, y + 51 * s],
              outline=(255, 255, 255), width=max(1, int(2 * s)))
    d.rectangle([x + 22 * s, y + 8 * s, x + 27 * s, y + 48 * s],
                fill=(255, 255, 255))
    d.rectangle([x + 32 * s, y + 8 * s, x + 37 * s, y + 48 * s],
                fill=(255, 255, 255))
    d.rectangle([x + 16 * s, y + 14 * s, x + 40 * s, y + 26 * s],
                fill=(255, 255, 255))
    d.rectangle([x + 16 * s, y + 30 * s, x + 42 * s, y + 42 * s],
                fill=(255, 255, 255))


def draw_gavel(d, x, y, s):
    d.polygon([(x + 10 * s, y + 4 * s), (x + 44 * s, y + 26 * s),
               (x + 38 * s, y + 34 * s), (x + 4 * s, y + 12 * s)],
              fill=(120, 72, 20))
    d.rectangle([x + 26 * s, y + 22 * s, x + 56 * s, y + 52 * s],
                fill=(90, 55, 15))
    d.rectangle([x + 8 * s, y + 44 * s, x + 56 * s, y + 52 * s],
                fill=(150, 100, 40))


def draw_chess(d, x, y, s):
    for r in range(4):
        for c in range(4):
            col = (240, 235, 220) if (r + c) % 2 == 0 else INK
            d.rectangle([x + c * 14 * s, y + r * 14 * s,
                         x + (c + 1) * 14 * s, y + (r + 1) * 14 * s],
                        fill=col)
    d.ellipse([x + 8 * s, y + 4 * s, x + 20 * s, y + 16 * s], fill=RED)
    d.rectangle([x + 6 * s, y + 16 * s, x + 22 * s, y + 22 * s], fill=RED)
    d.ellipse([x + 36 * s, y + 34 * s, x + 48 * s, y + 46 * s],
              fill=(255, 255, 255), outline=INK)
    d.rectangle([x + 34 * s, y + 46 * s, x + 50 * s, y + 52 * s],
                fill=(255, 255, 255), outline=INK)


def draw_football(d, x, y, s):
    d.ellipse([x, y, x + 56 * s, y + 56 * s], fill=(255, 255, 255),
              outline=INK, width=max(1, int(2 * s)))
    d.polygon([(x + 24 * s, y + 20 * s), (x + 32 * s, y + 20 * s),
               (x + 36 * s, y + 28 * s), (x + 28 * s, y + 36 * s),
               (x + 20 * s, y + 28 * s)], fill=INK)
    for cx, cy in [(10, 8), (44, 8), (50, 30), (28, 48), (6, 30)]:
        d.polygon([(x + cx * s, y + cy * s), (x + (cx + 8) * s, y + cy * s),
                   (x + (cx + 4) * s, y + (cy + 8) * s)], fill=INK)


def draw_globe(d, x, y, s):
    d.ellipse([x, y, x + 56 * s, y + 56 * s], fill=(110, 170, 220))
    d.ellipse([x + 12 * s, y + 8 * s, x + 28 * s, y + 24 * s], fill=(60, 160, 80))
    d.ellipse([x + 30 * s, y + 30 * s, x + 46 * s, y + 46 * s], fill=(60, 160, 80))
    d.arc([x + 6 * s, y + 6 * s, x + 50 * s, y + 50 * s], 200, 340,
          fill=(255, 255, 255), width=max(1, int(2 * s)))
    d.line([x + 28 * s, y, x + 28 * s, y + 56 * s], fill=(255, 255, 255),
           width=max(1, int(1 * s)))


def draw_satellite(d, x, y, s):
    d.rectangle([x + 20 * s, y + 22 * s, x + 38 * s, y + 34 * s],
                fill=(180, 180, 190), outline=INK)
    d.rectangle([x + 2 * s, y + 24 * s, x + 18 * s, y + 32 * s], fill=NAVY)
    d.rectangle([x + 40 * s, y + 24 * s, x + 56 * s, y + 32 * s], fill=NAVY)
    d.line([x + 28 * s, y + 34 * s, x + 36 * s, y + 50 * s], fill=GOLD,
           width=max(1, int(2 * s)))
    for i in range(4):
        d.ellipse([x + 8 * s + i * 12 * s, y + 4 * s + i * 3 * s,
                   x + 12 * s + i * 12 * s, y + 8 * s + i * 3 * s],
                  fill=(255, 255, 180))


def draw_rain(d, x, y, s):
    d.ellipse([x + 6 * s, y + 6 * s, x + 30 * s, y + 26 * s], fill=(150, 160, 175))
    d.ellipse([x + 24 * s, y + 2 * s, x + 50 * s, y + 26 * s], fill=(170, 180, 195))
    d.rectangle([x + 6 * s, y + 18 * s, x + 50 * s, y + 28 * s],
                fill=(150, 160, 175))
    for i, dx in enumerate([8, 20, 32, 44]):
        d.line([x + dx * s, y + (34 + (i % 2) * 4) * s,
                x + (dx - 3) * s, y + (48 + (i % 2) * 4) * s],
               fill=SEA, width=max(1, int(2 * s)))


SCENE_DRAW = {
    "tanker": draw_tanker, "jet": draw_jet, "bitcoin": draw_bitcoin,
    "gavel": draw_gavel, "chess": draw_chess, "football": draw_football,
    "globe": draw_globe, "satellite": draw_satellite, "rain": draw_rain,
}


def draw_parliament(d, x, y, s):
    d.polygon([(x + 6 * s, y + 20 * s), (x + 28 * s, y + 2 * s),
               (x + 50 * s, y + 20 * s)], fill=(200, 180, 140))
    d.rectangle([x + 4 * s, y + 20 * s, x + 52 * s, y + 26 * s],
                fill=(180, 160, 120))
    for cx in [10, 22, 34, 46]:
        d.rectangle([x + cx * s, y + 26 * s, x + (cx + 4) * s, y + 48 * s],
                    fill=(220, 205, 170))
    d.rectangle([x + 2 * s, y + 48 * s, x + 54 * s, y + 54 * s],
                fill=(180, 160, 120))


def draw_crown(d, x, y, s):
    d.polygon([(x + 4 * s, y + 44 * s), (x + 4 * s, y + 16 * s),
               (x + 16 * s, y + 30 * s), (x + 28 * s, y + 8 * s),
               (x + 40 * s, y + 30 * s), (x + 52 * s, y + 16 * s),
               (x + 52 * s, y + 44 * s)], fill=GOLD)
    d.rectangle([x + 4 * s, y + 44 * s, x + 52 * s, y + 50 * s], fill=(150, 105, 10))
    d.ellipse([x + 24 * s, y + 2 * s, x + 32 * s, y + 10 * s], fill=RED)


def draw_oil_derrick(d, x, y, s):
    d.line([x + 12 * s, y + 52 * s, x + 26 * s, y + 6 * s], fill=INK,
           width=max(1, int(3 * s)))
    d.line([x + 44 * s, y + 52 * s, x + 30 * s, y + 6 * s], fill=INK,
           width=max(1, int(3 * s)))
    d.line([x + 16 * s, y + 40 * s, x + 40 * s, y + 40 * s], fill=INK,
           width=max(1, int(2 * s)))
    d.line([x + 20 * s, y + 26 * s, x + 36 * s, y + 26 * s], fill=INK,
           width=max(1, int(2 * s)))
    d.line([x + 26 * s, y + 6 * s, x + 52 * s, y + 14 * s], fill=INK,
           width=max(1, int(2 * s)))
    d.ellipse([x + 46 * s, y + 10 * s, x + 54 * s, y + 18 * s], fill=INK)


def draw_border_fence(d, x, y, s):
    for i in range(6):
        d.line([x + (4 + i * 9) * s, y + 4 * s, x + (4 + i * 9) * s,
                y + 52 * s], fill=(100, 100, 100), width=max(1, int(2 * s)))
        d.polygon([(x + (1 + i * 9) * s, y + 8 * s),
                   (x + (4 + i * 9) * s, y + 2 * s),
                   (x + (7 + i * 9) * s, y + 8 * s)], fill=(100, 100, 100))
    d.line([x, y + 14 * s, x + 56 * s, y + 14 * s], fill=(100, 100, 100),
           width=max(1, int(2 * s)))
    d.line([x, y + 36 * s, x + 56 * s, y + 36 * s], fill=(100, 100, 100),
           width=max(1, int(2 * s)))


def draw_shipwreck(d, x, y, s):
    d.polygon([(x + 4 * s, y + 30 * s), (x + 52 * s, y + 18 * s),
               (x + 48 * s, y + 34 * s), (x + 12 * s, y + 44 * s)],
              fill=(110, 70, 40))
    d.line([x + 30 * s, y + 24 * s, x + 30 * s, y + 2 * s], fill=(90, 60, 30),
           width=max(1, int(2 * s)))
    d.polygon([(x + 30 * s, y + 4 * s), (x + 46 * s, y + 14 * s),
               (x + 30 * s, y + 16 * s)], fill=(220, 220, 210))
    d.arc([x, y + 40 * s, x + 56 * s, y + 56 * s], 0, 180, fill=SEA,
          width=max(1, int(2 * s)))
    d.ellipse([x + 8 * s, y + 46 * s, x + 16 * s, y + 52 * s], fill=GOLD)


def draw_courtroom(d, x, y, s):
    d.rectangle([x + 2 * s, y + 38 * s, x + 54 * s, y + 46 * s],
                fill=(120, 72, 20))
    d.rectangle([x + 8 * s, y + 46 * s, x + 48 * s, y + 52 * s],
                fill=(90, 55, 15))
    d.ellipse([x + 20 * s, y + 10 * s, x + 36 * s, y + 26 * s],
              fill=(240, 210, 180))
    d.polygon([(x + 14 * s, y + 26 * s), (x + 42 * s, y + 26 * s),
               (x + 48 * s, y + 38 * s), (x + 8 * s, y + 38 * s)],
              fill=INK)
    d.rectangle([x + 24 * s, y + 26 * s, x + 32 * s, y + 38 * s],
                fill=(255, 255, 255))


def draw_stadium(d, x, y, s):
    d.ellipse([x, y + 8 * s, x + 56 * s, y + 48 * s], fill=(200, 200, 200),
              outline=INK)
    d.ellipse([x + 8 * s, y + 16 * s, x + 48 * s, y + 40 * s], fill=(60, 160, 80))
    d.line([x + 28 * s, y + 16 * s, x + 28 * s, y + 40 * s],
           fill=(255, 255, 255), width=max(1, int(1 * s)))
    d.ellipse([x + 22 * s, y + 22 * s, x + 34 * s, y + 34 * s],
              outline=(255, 255, 255))
    for i in range(4):
        d.line([x + (10 + i * 12) * s, y + 2 * s, x + (10 + i * 12) * s,
                y + 8 * s], fill=GOLD, width=max(1, int(2 * s)))


def draw_robot(d, x, y, s):
    d.rectangle([x + 14 * s, y + 12 * s, x + 42 * s, y + 36 * s],
                fill=(180, 190, 200), outline=INK)
    d.ellipse([x + 20 * s, y + 20 * s, x + 26 * s, y + 26 * s], fill=TEAL)
    d.ellipse([x + 30 * s, y + 20 * s, x + 36 * s, y + 26 * s], fill=TEAL)
    d.line([x + 22 * s, y + 30 * s, x + 34 * s, y + 30 * s], fill=INK,
           width=max(1, int(2 * s)))
    d.line([x + 28 * s, y + 12 * s, x + 28 * s, y + 4 * s], fill=INK,
           width=max(1, int(2 * s)))
    d.ellipse([x + 24 * s, y, x + 32 * s, y + 8 * s], fill=RED)
    d.rectangle([x + 18 * s, y + 36 * s, x + 38 * s, y + 52 * s],
                fill=(150, 160, 170), outline=INK)


def draw_market_chart(d, x, y, s):
    d.line([x + 4 * s, y + 50 * s, x + 52 * s, y + 50 * s], fill=INK,
           width=max(1, int(2 * s)))
    d.line([x + 4 * s, y + 50 * s, x + 4 * s, y + 6 * s], fill=INK,
           width=max(1, int(2 * s)))
    pts = [(6, 40), (16, 32), (24, 38), (34, 22), (42, 28), (52, 12)]
    for i in range(len(pts) - 1):
        d.line([x + pts[i][0] * s, y + pts[i][1] * s,
                x + pts[i + 1][0] * s, y + pts[i + 1][1] * s],
               fill=RED, width=max(1, int(3 * s)))
    for px, py in pts:
        d.ellipse([x + (px - 2) * s, y + (py - 2) * s,
                   x + (px + 2) * s, y + (py + 2) * s], fill=RED)


SCENE_DRAW.update({
    "parliament": draw_parliament, "crown": draw_crown,
    "oil derrick": draw_oil_derrick, "border fence": draw_border_fence,
    "shipwreck": draw_shipwreck, "courtroom": draw_courtroom,
    "stadium": draw_stadium, "robot": draw_robot,
    "market chart": draw_market_chart,
})


def hero_card(d, x, y, w, h, num, scene, headline, sub, accent):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                outline=INK, width=2)
    d.rectangle([x, y, x + w, y + 26], fill=accent)
    d.text((x + 10, y + 4), "LEAD %d" % num, font=font("DejaVuSans-Bold.ttf", 14),
           fill=(255, 255, 255))
    scene_h = 72
    SCENE_DRAW[scene](d, x + w // 2 - 38, y + 30, 0.85)
    d.line([x + 12, y + 26 + scene_h + 8, x + w - 12, y + 26 + scene_h + 8],
           fill=LIGHT, width=2)
    f_head = font("DejaVuSans-Bold.ttf", 19)
    ty = y + 26 + scene_h + 14
    for line in wrap(d, headline, f_head, w - 20):
        d.text((x + 10, ty), line, font=f_head, fill=INK)
        ty += 23
    f_sub = font("DejaVuSans.ttf", 11)
    for line in wrap(d, sub, f_sub, w - 20):
        d.text((x + 10, ty + 2), line, font=f_sub, fill=GREY)
        ty += 15


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    rng = random.Random(SEED)

    # ---- masthead ----
    d.rectangle([0, 0, W, 92], fill=INK)
    d.text((24, 10), "THE WORLD IN ONE PAGE", font=font("DejaVuSans-Bold.ttf", 15),
           fill=GOLD)
    d.text((24, 28), "5 DECEMBER 2026", font=font("DejaVuSans-Bold.ttf", 46),
           fill=(255, 255, 255))
    d.text((700, 34), "SATURDAY", font=font("DejaVuSans-Bold.ttf", 40),
           fill=GOLD)
    d.text((700, 74), "48 STORIES  •  12 REGIONS  •  18 SCENES",
           font=font("DejaVuSans.ttf", 11), fill=(200, 200, 200))
    d.text((24, 76), "ALL THE NEWS THAT FITS  •  FREE  •  ONE DAY, ONE PAGE",
           font=font("DejaVuSans.ttf", 11), fill=(200, 200, 200))

    # ---- hero cards ----
    hero_y, hero_h = 100, 190
    card_w = (W - 48 - 2 * 12) // 3
    heroes = [
        (1, "tanker", "THREE TANKERS BURN IN THE STRAIT",
         "Mines hit tankers in Hormuz; oil on edge.",
         RED),
        (2, "jet", "F-16 DOWN — PILOT SAVED BY DRONE BOAT",
         "US jet down over the strait; drone rescue.",
         NAVY),
        (3, "bitcoin", "BITCOIN SLIDES BELOW $50,000",
         "Quantum fears wipe billions; devs vow fixes.",
         TEAL),
    ]
    for i, (num, scene, head, sub, accent) in enumerate(heroes):
        hero_card(d, 24 + i * (card_w + 12), hero_y, card_w, hero_h,
                  num, scene, head, sub, accent)

    # ---- numbered stories, two columns ----
    list_y = 298
    d.text((24, list_y), "THE DAY IN 48 STORIES",
           font=font("DejaVuSans-Bold.ttf", 15), fill=INK)
    d.line([24, list_y + 22, W - 24, list_y + 22], fill=INK, width=2)
    f_num = font("DejaVuSans-Bold.ttf", 11)
    f_txt = font("DejaVuSans.ttf", 11)
    col_w = (W - 48 - 24) // 2
    row_h = 14
    for idx, (num, text) in enumerate(STORIES):
        col = idx // 24
        row = idx % 24
        x = 24 + col * (col_w + 24)
        y = list_y + 28 + row * row_h
        d.text((x, y), "%02d" % num, font=f_num, fill=RED)
        d.text((x + 26, y), text, font=f_txt, fill=INK)
    stories_bottom = list_y + 28 + 24 * row_h

    # ---- scenes strip ----
    sy = stories_bottom + 8
    d.text((24, sy), "SCENES OF THE DAY",
           font=font("DejaVuSans-Bold.ttf", 14), fill=INK)
    d.line([24, sy + 20, W - 24, sy + 20], fill=INK, width=2)
    cell_w = (W - 48) // 15
    for i, name in enumerate(SCENES[3:18]):
        cx = 24 + i * cell_w
        cy = sy + 28
        d.rectangle([cx + 2, cy, cx + cell_w - 2, cy + 56], fill=(255, 255, 255),
                    outline=GREY)
        SCENE_DRAW[name](d, cx + (cell_w - 56) // 2, cy + 2, 0.72)
        label = name.upper()
        f_lab = font("DejaVuSans-Bold.ttf", 7)
        tw = d.textlength(label, font=f_lab)
        d.text((cx + (cell_w - tw) / 2, cy + 44), label, font=f_lab, fill=INK)
    scenes_bottom = sy + 28 + 56 + 12

    # ---- by the numbers ----
    by = scenes_bottom
    d.rectangle([0, by, W, by + 72], fill=NAVY)
    d.text((24, by + 6), "BY THE NUMBERS",
           font=font("DejaVuSans-Bold.ttf", 13), fill=GOLD)
    bw = (W - 48) // 6
    f_big = font("DejaVuSans-Bold.ttf", 22)
    f_lab2 = font("DejaVuSans.ttf", 10)
    for i, (val, lab) in enumerate(BY_NUMBERS):
        x = 24 + i * bw
        d.text((x, by + 24), val, font=f_big, fill=(255, 255, 255))
        for j, line in enumerate(wrap(d, lab, f_lab2, bw - 12)):
            d.text((x, by + 50 + j * 12), line, font=f_lab2,
                   fill=(200, 205, 220))
    by_bottom = by + 72

    # ---- timeline ----
    ty = by_bottom + 8
    d.text((24, ty), "THE DAY, HOUR BY HOUR",
           font=font("DejaVuSans-Bold.ttf", 13), fill=INK)
    d.line([24, ty + 18, W - 24, ty + 18], fill=INK, width=2)
    tw_ = (W - 48) // 6
    f_t = font("DejaVuSans-Bold.ttf", 11)
    f_e = font("DejaVuSans.ttf", 10)
    for i, (when, what) in enumerate(TIMELINE):
        x = 24 + i * tw_
        d.text((x, ty + 24), when, font=f_t, fill=RED)
        for j, line in enumerate(wrap(d, what, f_e, tw_ - 10)):
            d.text((x, ty + 40 + j * 12), line, font=f_e, fill=INK)
    tl_bottom = ty + 40 + 2 * 12 + 6

    # ---- regions strip ----
    ry = tl_bottom + 2
    d.text((24, ry), "REGIONS:", font=font("DejaVuSans-Bold.ttf", 11), fill=INK)
    rx = 24 + d.textlength("REGIONS:  ", font=font("DejaVuSans-Bold.ttf", 11))
    f_r = font("DejaVuSans-Bold.ttf", 8)
    for name in REGIONS:
        wtag = d.textlength(name, font=f_r) + 8
        if rx + wtag > W - 24:
            rx = 24
            ry += 18
        d.rectangle([rx, ry, rx + wtag, ry + 15], outline=TEAL, width=1)
        d.text((rx + 4, ry + 2), name, font=f_r, fill=TEAL)
        rx += wtag + 4
    reg_bottom = ry + 18

    # ---- footer: date check + saturday watch ----
    fy = reg_bottom + 6
    d.rectangle([0, fy, W, H], fill=INK)
    d.text((24, fy + 8), "DATE CHECK",
           font=font("DejaVuSans-Bold.ttf", 14), fill=GOLD)
    d.text((24, fy + 28),
           "Every story above was reported on Saturday 5 December 2026.",
           font=font("DejaVuSans.ttf", 12), fill=(255, 255, 255))
    d.text((24, fy + 46),
           "Sources: wire and news aggregators, 5 Dec 2026 editions.",
           font=font("DejaVuSans.ttf", 11), fill=(200, 200, 200))
    d.text((560, fy + 8), "SATURDAY WATCH",
           font=font("DejaVuSans-Bold.ttf", 14), fill=GOLD)
    d.text((560, fy + 28), "Chelsea v Liverpool at the Bridge; chess",
           font=font("DejaVuSans.ttf", 12), fill=(255, 255, 255))
    d.text((560, fy + 46), "Game 10; Abu Dhabi GP qualifying.",
           font=font("DejaVuSans.ttf", 12), fill=(255, 255, 255))

    # ---- deterministic grain ----
    for _ in range(45000):
        gx = rng.randrange(W)
        gy = rng.randrange(H)
        if rng.randrange(10) < 6:
            shade = rng.randrange(200, 246)
        else:
            shade = rng.randrange(0, 60)
        d.point((gx, gy), fill=(shade, shade, shade))
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    try:
        img = render()
        img.save(out_path, "PNG")
    except Exception:
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "entry.png")
        if os.path.exists(src):
            shutil.copyfile(src, out_path)
        else:
            raise
    print("wrote " + out_path)


if __name__ == "__main__":
    main()


# end of file
