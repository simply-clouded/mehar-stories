"""मेहर और कछुए की दौड़ (Mehar and the Tortoise's Race): draws the pictures. Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "romper"   # pink striped summer romper, with pigtails, for a sunny meadow
FONT = "&apos;Baloo 2&apos;, &apos;Noto Sans Devanagari&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
MANGO = "#ffb020"


def m(x, y, s, mood, **kw):
    kw.setdefault("hair", "pigtails")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#d8343f", size=44):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="#ffffff" stroke-width="6" paint-order="stroke">{text}</text>')


def meadow(gid, time="day"):
    out = [sky(time, gid)]
    out.append('<circle cx="500" cy="130" r="50" fill="#ffe38a"/><circle cx="500" cy="130" r="80" fill="#ffe38a" opacity="0.25"/>' if time == "day"
               else '<circle cx="480" cy="180" r="55" fill="#ffb35c"/>')
    out.append(hill("#7cc46a", 470, 70, back="#a6d98a"))
    out.append("".join(flower(fx, fy, 0.6, c) for fx, fy, c in ((40, 560, "#ff7fb6"), (110, 590, "#ffd23f"), (560, 570, "#9b6ef3"), (500, 595, "#ff7fb6"), (250, 590, "#ffd23f"))))
    return out


def mango_tree(x, y, s=1):
    return fruit_tree(x, y, s, color="#3f9a55", fruit=MANGO)


def dheemu(x, y, s=1, **kw):
    return tortoise(x, y, s, **kw)


def tear(x, y, s=1):
    return g('<path d="M0,0 q-5,9 0,12 q5,-3 0,-12 Z" fill="#7fb3ff"/>', x, y, s)


pics = {}

pics["cover"] = scene(meadow("sky-c") + [
    finish_line(360, 560, 380),
    bunny(150, 570, 0.9),
    dheemu(380, 570, 0.9, mouth="talk"),
    m(270, 590, 1.0, "joy", arms="up", holding=flag(0, 0, 0.6)),
])

# 1. A sunny meadow, Hasi boasting
pics["01"] = scene(meadow("sky-1") + [
    bunny(420, 470, 1.0),
    '<path d="M370,520 q30,-40 60,-10 M430,520 q30,-40 60,-10" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="6 8"/>',
    word(420, 230, "सबसे तेज़!", "#d8343f", 44),
    m(170, 590, 1.05, "joy", arms="wave"),
])

# 2. Hasi laughs at Dheemu, and Mehar laughs too
pics["02"] = scene(meadow("sky-2") + [
    bunny(110, 560, 0.85, eyes="closed"),
    word(110, 300, "हा हा हा!", "#9b6ef3", 36),
    dheemu(380, 580, 1.0),
    m(240, 590, 0.95, "laugh", arms="cheeks"),
])

# 3. Dheemu's eyes fill up; Mehar says sorry
pics["03"] = scene(meadow("sky-3") + [
    dheemu(380, 570, 1.25, eyes="closed"),
    tear(500, 470, 1.4),
    m(170, 590, 1.05, "sad", arms="hold"),
])

# 4. "Let's race!"
pics["04"] = scene(meadow("sky-4") + [
    mango_tree(560, 470, 0.55),
    bunny(110, 560, 0.85, ear_flop=True),
    dheemu(250, 580, 0.95, mouth="talk"),
    word(300, 200, "दौड़?!", "#3f7be8", 48),
    m(450, 590, 0.95, "surprised", arms="cheeks"),
])

# 5. Moti makes Mehar the judge. One, two, three, go!
pics["05"] = scene(meadow("sky-5") + [
    race_path(500),
    elephant(440, 520, 0.7, trunk="up"),
    bunny(150, 570, 0.7, ear_flop=True), dheemu(260, 585, 0.7),
    m(320, 590, 0.95, "determined", arms="up", holding=flag(0, 0, 0.7)),
    word(260, 200, "एक, दो, तीन... भागो!", "#d8343f", 40),
])

# 6. Hasi naps under the mango tree
pics["06"] = scene(meadow("sky-6") + [
    mango_tree(320, 500, 0.9),
    '<ellipse cx="320" cy="500" rx="170" ry="26" fill="#3f7a35" opacity="0.4"/>',
    g(bunny(0, 0, 0.75, eyes="closed"), 330, 500, 1),
    zzz(360, 380, "#2a2440"),
    word(160, 200, "खर्र... खर्र...", "#7a5236", 36),
    m(110, 590, 0.9, "worried", arms="point"),
])

# 7. Slowly, slowly, Dheemu keeps going
pics["07"] = scene(meadow("sky-7") + [
    race_path(500),
    dheemu(300, 520, 0.8),
    '<path d="M150,560 q20,-10 40,0 M200,550 q20,-10 40,0" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="4 6"/>',
    crow(500, 300, 0.8),
    word(300, 200, "धीरे-धीरे चलते जाओ!", "#3f7be8", 38),
    m(450, 590, 0.9, "happy", arms="wave"),
])

# 8. Hasi wakes at sunset. What happened?
pics["08"] = scene(meadow("sky-8", "dusk") + [
    mango_tree(150, 500, 0.8),
    bunny(330, 530, 1.0, ear_flop=True),
    '<path d="M400,470 L560,450 M410,500 L570,490 M400,530 L560,530" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>',
    word(420, 210, "?", "#ffd23f", 80),
])

# 9. Dheemu is already at the finish, with a garland
pics["09"] = scene(meadow("sky-9", "dusk") + [
    finish_line(200, 420, 360),
    mango_tree(530, 470, 0.55),
    dheemu(260, 560, 0.95, mouth="talk", blush=True),
    garland(338, 462, 0.42),
    bunny(520, 590, 0.6, ear_flop=True),
    m(130, 590, 0.95, "proud", arms="up"),
])

# 10. Hasi says sorry
pics["10"] = scene(meadow("sky-10", "dusk") + [
    bunny(170, 560, 0.95, ear_flop=True, eyes="closed"),
    tear(152, 494, 1.0),
    dheemu(390, 570, 1.0, mouth="talk"),
    g('<path d="M0,10 C-22,-6 -16,-24 -6,-24 C-2,-24 0,-20 0,-18 C0,-20 2,-24 6,-24 C16,-24 22,-6 0,10 Z" fill="#ff7fb6"/>', 290, 380, 1.6),
    m(530, 590, 0.75, "happy", arms="down"),
])

# 11. Rolling down the hill together
pics["11"] = scene(meadow("sky-11", "dusk") + [
    '<path d="M0,420 Q300,330 600,470 V600 H0 Z" fill="#6ab45a"/>',
    g(bunny(0, 0, 0.7), 140, 470, 1, 'transform-origin="0 0"'),
    dheemu(420, 560, 0.8, mouth="talk"),
    '<path d="M60,420 q30,-30 60,0 M450,460 q30,-30 60,0" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="6 8"/>',
    word(300, 200, "हा हा हा!", "#9b6ef3", 44),
    m(280, 580, 1.0, "cheeky", arms="hold"),
])

# 12. Home in bed, Chanda Mama smiling
pics["12"] = scene([bedroom(), window_frame(380, 70, 180, 160, sky("night", "w12") + moon(470, 140, 34, "happy")),
    mehar_in_bed(250, 460, 1.0, blanket="#ff9ec4"),
    zzz(140, 300),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
