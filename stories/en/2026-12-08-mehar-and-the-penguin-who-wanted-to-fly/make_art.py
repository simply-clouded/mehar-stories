"""Draws the pictures for "Mehar and the Penguin Who Wanted to Fly". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "coat"   # her navy puffer coat, snow boots and bobble hat: a trip to the Land of Ice
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "bobble")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#1d3f6e"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def ice_day(gid, sea=430):
    """Pale polar sky, a far iceberg and the sea."""
    return [sky("day", gid), '<rect width="600" height="600" fill="#ffffff" opacity="0.25"/>',
            iceberg(500, sea, 0.8), iceberg(90, sea, 0.5), ice_sea(sea, gid + "-sea")]


def scarf(x1, y1, x2, y2, sag=110, color="#e2445c"):
    mx, my = (x1 + x2) / 2, max(y1, y2) + sag
    fringe = "".join(f'<path d="M{x},{y} l{dx},14" stroke="{color}" stroke-width="3" stroke-linecap="round"/>'
                     for x, y in ((x1, y1), (x2, y2)) for dx in (-4, 0, 4))
    return (f'<path d="M{x1},{y1} Q{mx:.0f},{my:.0f} {x2},{y2}" fill="none" stroke="{color}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M{x1},{y1} Q{mx:.0f},{my:.0f} {x2},{y2}" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="6 10" opacity="0.6"/>' + fringe)


def snow_dots(n=14, seed=3):
    pts = [((seed * 97 + i * 131) % 600, (seed * 53 + i * 89) % 420) for i in range(n)]
    return snowfall(pts, ("star", "lumpy"), 6)


def ice_slide():
    return ('<path d="M-20,220 C150,240 240,420 620,470" fill="none" stroke="#bfe3ff" stroke-width="70" stroke-linecap="round"/>'
            '<path d="M-20,220 C150,240 240,420 620,470" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.8"/>'
            + sparkles([(80, 200), (200, 290), (330, 380), (470, 420), (150, 260)], "#ffffff", 4))


def drops(x, y):
    return "".join(f'<path d="M{x + dx},{y + dy} q-5,10 0,13 q5,-3 0,-13 Z" fill="#bfe3ff"/>'
                   for dx, dy in ((-30, -10), (30, -14), (-14, -34), (18, -40)))


pics = {}

pics["cover"] = scene(ice_day("c0", 420) + [
    goose(250, 110, 0.6), goose(470, 80, 0.5),
    ice_floe(170, 470, 300, 46),
    penguin(470, 520, 0.7, "laugh", pose="swim", angle=60),
    bubbles([(380, 540, 8), (360, 500, 6), (410, 570, 10)]),
    word(300, 250, "The Penguin Who", "#fff3a8", 42),
    word(300, 300, "Wanted to Fly", "#fff3a8", 42),
    m(140, 474, 0.85, "joy", arms="wave"),
    penguin(240, 474, 0.55, "happy", pose="flap"),
])

# 1. Building a snowman; a sparkly ice slide appears; WHEEEE!
pics["01"] = scene([sky("dusk", "s1"), snow_ground(470), snow_dots(16, 1),
    ice_slide(),
    snowman(470, 600, 0.6, "surprised"),
    word(300, 120, "WHEEEE!", "#ffffff", 58),
    m(190, 300, 0.85, "joy", arms="up"),
])

# 2. Landing in the Land of Ice; a penguin flapping on a rock: flap, flap... flop
pics["02"] = scene(ice_day("s2") + [
    ice_floe(300, 440, 560, 60),
    rock(410, 450, 0.75),
    penguin(410, 362, 0.75, "sad", pose="flap"),
    word(420, 150, "flap, flap... flop", "#ffffff", 36),
    m(150, 470, 0.95, "curious", arms="down"),
])

# 3. Pippa points at the snow geese flying high; "my wings are no good"
pics["03"] = scene(ice_day("s3") + [
    goose(330, 120, 0.6), goose(520, 90, 0.5),
    ice_floe(300, 440, 560, 60),
    penguin(380, 460, 0.95, "sad"),
    word(300, 260, "I can't fly...", "#ffffff", 38),
    m(150, 470, 0.95, "worried", arms="hold"),
])

# 4. Plan one: down the snowy hill... FLUMP into a snowdrift, only feet wiggling
pics["04"] = scene([sky("day", "s4"), '<rect width="600" height="600" fill="#ffffff" opacity="0.25"/>',
    '<path d="M0,250 Q160,240 300,380 T600,470 V600 H0 Z" fill="#f4f8ff"/>',
    '<path d="M0,250 Q160,240 300,380" fill="none" stroke="#d6e2f5" stroke-width="6"/>',
    snow_ground(500),
    '<ellipse cx="420" cy="500" rx="110" ry="70" fill="#ffffff"/><ellipse cx="400" cy="470" rx="60" ry="30" fill="#f4f8ff"/>',
    '<ellipse cx="400" cy="430" rx="14" ry="7" fill="#ff9a3d" transform="rotate(-20 400 430)"/>'
    '<ellipse cx="440" cy="432" rx="14" ry="7" fill="#ff9a3d" transform="rotate(20 440 432)"/>',
    '<path d="M384,412 l-8,-8 M456,412 l8,-8 M420,404 v-12" stroke="#9fb8e0" stroke-width="4" stroke-linecap="round"/>',
    snowfall([(360, 380), (470, 370), (330, 420), (500, 410)], ("lumpy",), 6),
    word(420, 300, "FLUMP!", "#ffffff", 56),
    m(150, 540, 0.95, "laugh", arms="cheeks"),
])

# 5. Plan two: the geese carry Pippa in Mehar's red scarf, like a hammock
pics["05"] = scene(ice_day("s5", 470) + [
    goose(250, 150, 0.6, feet=True), goose(520, 170, 0.6, feet=True),
    penguin(320, 268, 0.6, "laugh", pose="flap"),
    scarf(192, 187, 462, 207, 90),
    word(300, 80, "I'm flying!", "#fff3a8", 44),
    ice_floe(150, 520, 280, 40),
    m(130, 530, 0.75, "determined", arms="up"),
])

# 6. WHOOOSH! the wind; Pippa slips out above the icy sea
pics["06"] = scene([sky("grey", "s6"), ice_sea(430, "s6-sea"),
    gust(30, 110, 1.0), gust(260, 330, 0.8),
    goose(330, 110, 0.5, feet=True), goose(560, 70, 0.5, feet=True, eyes="closed"),
    scarf(282, 141, 512, 101, 60),
    penguin(420, 340, 0.6, "scared", pose="flap", angle=35),
    word(420, 210, "WHOOOSH!", "#ffffff", 46),
    ice_floe(110, 470, 260, 40),
    m(110, 480, 0.85, "scared", arms="cheeks"),
])

# 7. SPLASH! and Pippa zooms through the sea like a little rocket
pics["07"] = scene([sky("day", "s7"), '<rect width="600" height="200" fill="#ffffff" opacity="0.25"/>',
    ice_sea(200, "s7-sea"), ice_floe(140, 200, 300, 40),
    fish(170, 450, 0.8), fish(520, 520, 0.7, "#ffd23f", flip=True), fish(460, 330, 0.6, "#ff7fb6"),
    penguin(330, 410, 0.85, "laugh", pose="swim", angle=70),
    '<g stroke="#e6fbff" stroke-width="5" stroke-linecap="round" opacity="0.7"><path d="M120,390 H230 M150,420 H250 M130,450 H220"/></g>',
    bubbles([(240, 380, 8), (220, 440, 6), (260, 470, 10), (90, 360, 5)]),
    word(450, 120, "SPLASH!", "#ffffff", 50),
    m(120, 204, 0.7, "amazed", arms="cheeks"),
])

# 8. Pippa pops up: "My wings DO work!" Mehar laughs
pics["08"] = scene(ice_day("s8") + [
    ice_floe(170, 440, 340, 50),
    '<ellipse cx="450" cy="470" rx="80" ry="16" fill="#bfe3ff" opacity="0.7"/>',
    penguin(450, 476, 0.9, "laugh", pose="flap"), drops(450, 340),
    word(300, 140, "They DO work!", "#fff3a8", 44),
    m(170, 450, 0.95, "laugh", arms="up"),
])

# 9. Plop! Mehar's red mitten blows into the sea; the geese honk
pics["09"] = scene(ice_day("s9") + [
    ice_floe(200, 440, 400, 50),
    goose(330, 360, 0.55, pose="stand"), goose(220, 370, 0.5, pose="stand"),
    mitten(470, 420, 1.2, angle=30),
    '<path d="M400,370 q30,-20 60,10" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" stroke-dasharray="4 8"/>',
    '<ellipse cx="490" cy="460" rx="40" ry="8" fill="none" stroke="#e6fbff" stroke-width="3"/>',
    word(420, 160, "Honk! Honk!", "#ffffff", 42),
    m(90, 470, 0.9, "surprised", arms="point"),
])

# 10. Pippa dives deep and comes up with the mitten; proud as can be
pics["10"] = scene(ice_day("s10") + [
    ice_floe(300, 440, 560, 60),
    goose(140, 220, 0.5), goose(540, 200, 0.5, flip=True),
    penguin(380, 450, 1.0, "proud", holding=mitten(0, 14, 0.9, angle=-10)),
    drops(380, 330),
    word(300, 130, "Hooray, Pippa!", "#fff3a8", 44),
    m(170, 470, 0.95, "proud", arms="hips"),
])

# 11. Tummy-sliding across the ice: Whee-SPLASH!
pics["11"] = scene(ice_day("s11") + [
    ice_floe(260, 440, 520, 50),
    goose(500, 120, 0.5), goose(380, 90, 0.4),
    penguin(380, 440, 0.8, "laugh", pose="swim", angle=90),
    '<g stroke="#ffffff" stroke-width="5" stroke-linecap="round"><path d="M220,410 H290 M230,426 H300"/></g>',
    '<path d="M560,440 q10,-40 30,-50 M540,440 q-6,-36 6,-60" fill="none" stroke="#bfe3ff" stroke-width="6" stroke-linecap="round"/>',
    word(300, 230, "Whee-SPLASH!", "#ffffff", 50),
    m(150, 470, 0.85, "laugh", arms="up"),
])

# 12. Home in bed; snow falling past the window
pics["12"] = scene([bedroom("#2f3566", "#5a4636"),
    window_frame(330, 70, 230, 210, sky("night", "w12")
                 + snowfall([(370, 110), (430, 150), (500, 100), (530, 190), (400, 230), (470, 250)], ("star", "lumpy"), 7)),
    mehar_in_bed(260, 470, 1.0, friend=penguin(150, -14, 0.3, "happy")),
    zzz(400, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
