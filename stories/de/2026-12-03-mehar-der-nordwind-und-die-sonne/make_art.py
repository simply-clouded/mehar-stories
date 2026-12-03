"""Draws the pictures for "Mehar, der Nordwind und die Sonne". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "coat"   # her navy puffer coat, snow boots and bobble hat, on a windy autumn morning
UNDER = "dress"   # once the Sun warms her up, the coat comes off and her red pinafore shows
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "bobble")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def m_warm(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=UNDER, **kw)


def word(x, y, text, color="#ffffff", size=44, edge="#2c4a7a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def autumn(gid, kind="day", trees=True, bend=0):
    parts = [sky(kind, gid), hill("#8aa84a", 470, 50, back="#b8b25a")]
    if trees:
        lean = f' transform="rotate({bend} 80 470)"' if bend else ""
        parts += [f'<g{lean}>' + tree(80, 470, 0.8, "#e8873a") + '</g>',
                  f'<g{lean.replace("80 470", "520 480")}>' + tree(520, 480, 0.7, "#d9a13a") + '</g>']
    return parts


def leaves(points):
    return "".join(leaf(x, y, sc, c, a) for x, y, sc, c, a in points)


FLY = [(150, 260, 1.2, "#e8873a", 20), (230, 330, 1.0, "#d9a13a", -40), (380, 280, 1.3, "#c0504a", 60),
       (470, 360, 1.0, "#e8873a", -10), (300, 220, 0.9, "#d9a13a", 35), (540, 250, 1.1, "#c0504a", -50)]


def hanging_coat(x, y, s=1):
    """Mehar's navy puffer coat hanging from a branch at (x, y)."""
    return g('<path d="M0,0 v14" stroke="#5a3a22" stroke-width="3"/>'
             '<path d="M-34,20 Q0,8 34,20 L46,60 L36,64 L30,40 L32,110 L-32,110 L-30,40 L-36,64 L-46,60 Z" fill="#2c3e78"/>'
             '<path d="M-30,48 H30 M-31,72 H31 M-32,96 H32" stroke="#22305e" stroke-width="3"/>'
             '<path d="M0,16 V110" stroke="#22305e" stroke-width="3"/>', x, y, s)


pics = {}

pics["cover"] = scene(autumn("gc") + [
    sun(470, 140, 55, "happy"),
    north_wind(140, 160, 0.6, "gentle"),
    kite(330, 200, 0.7, string=(285, 470)),
    leaves(FLY[:3]),
    bunny(400, 590, 0.75),
    m(270, 595, 1.05, "happy", arms="up"),
])

# 1. A cold morning: coat and bobble hat
pics["01"] = scene(autumn("g1") + [
    sun(500, 140, 45, "sleepy"),
    kite(450, 420, 0.55),
    leaves([(120, 560, 1.0, "#e8873a", 20), (450, 575, 1.0, "#c0504a", -30)]),
    m(300, 595, 1.05, "happy", arms="wave"),
])

# 2. The Wind and the Sun argue
pics["02"] = scene([sky("day", "g2"), hill("#8aa84a", 520, 40, back="#b8b25a"),
    north_wind(170, 230, 0.9, "puff", gusts=False),
    sun(450, 220, 70, "proud"),
    word(170, 380, "Ich bin der Stärkste!", "#ffffff", 30),
    m(300, 600, 0.6, "curious", arms="down"),
])

# 3. The bet. Was glaubst du?
pics["03"] = scene(autumn("g3") + [
    north_wind(140, 180, 0.65, "puff", gusts=False),
    sun(480, 160, 50, "happy"),
    word(300, 180, "?", "#ffe680", 80),
    m(320, 595, 1.0, "thinking", arms="hold"),
])

# 4. HUUUUSCH! Her hat nearly flies away
pics["04"] = scene(autumn("g4", bend=8) + [
    north_wind(130, 190, 0.75, "puff"),
    leaves(FLY),
    word(330, 160, "HUUUUSCH!", "#ffffff", 50),
    m(380, 600, 1.0, "surprised", arms="cheeks"),
])

# 5. Brrr! She holds the coat tight
pics["05"] = scene(autumn("g5", bend=6) + [
    north_wind(120, 200, 0.7, "puff"),
    leaves(FLY[1:5]),
    word(450, 230, "Brrr!", "#cfe8ff", 52),
    m(380, 600, 1.05, "determined", arms="hold"),
])

# 6. "He, Wind! What's wrong with you?"
pics["06"] = scene(autumn("g6", bend=10) + [
    north_wind(140, 210, 0.85, "puff"),
    leaves(FLY),
    m(430, 600, 1.05, "cross", arms="hips"),
])

# 7. The Wind is only lonely
pics["07"] = scene(autumn("g7") + [
    north_wind(200, 230, 0.95, "sad"),
    m(420, 600, 1.0, "amazed", arms="down"),
])

# 8. The Sun shines softly; the coat goes on a branch
pics["08"] = scene(autumn("g8", trees=False) + [
    sun(440, 150, 75, "happy"),
    tree(110, 480, 0.85, "#e8873a"),
    hanging_coat(150, 290, 1.0),
    word(470, 320, "Puh!", "#fff3a8", 46, "#c0703a"),
    m_warm(320, 600, 1.05, "joy", arms="up"),
])

# 9. The Sun wins; Mehar has an idea
pics["09"] = scene(autumn("g9") + [
    sun(480, 140, 50, "laugh"),
    north_wind(170, 200, 0.6, "sad"),
    word(310, 330, "Gewonnen!", "#fff3a8", 40, "#c0703a"),
    m_warm(320, 600, 1.0, "curious", arms="point", look=-4),
])

# 10. Hui! The gentle wind lifts the kite
pics["10"] = scene(autumn("g10") + [
    sun(520, 130, 40, "happy"),
    north_wind(130, 170, 0.6, "laugh", gusts=False),
    '<path d="M200,200 q40,-14 80,0 q40,14 80,0" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.8"/>',
    kite(400, 230, 0.8, string=(300, 470)),
    word(470, 380, "Hui!", "#ffffff", 46),
    bunny(440, 595, 0.8),
    m_warm(260, 600, 1.0, "laugh", arms="up"),
])

# 11. Bedtime: the wind hums a lullaby
pics["11"] = scene([bedroom("#2b2a5a"),
    window_frame(360, 70, 200, 160, sky("night", "w11") + moon(480, 130, 26, "sleepy")
                 + '<path d="M380,190 q20,-10 40,0 q20,10 40,0 q20,-10 40,0" fill="none" stroke="#cfe8ff" stroke-width="4" stroke-linecap="round" opacity="0.8"/>'),
    '<text x="300" y="300" font-family="sans-serif" font-size="34" fill="#cfe8ff" opacity="0.8">♪</text>'
    '<text x="250" y="260" font-family="sans-serif" font-size="26" fill="#cfe8ff" opacity="0.7">♫</text>',
    mehar_in_bed(330, 460, 0.95, blanket="#4a6fb8"),
    zzz(430, 320),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
