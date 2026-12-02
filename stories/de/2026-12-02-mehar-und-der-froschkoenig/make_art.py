"""Draws the pictures for "Mehar und der Froschkönig". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "gown"   # her white tulle princess gown with a headband and a little tiara, for a fairy-tale castle
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hair", "headband")
    kw.setdefault("hat", "tiara")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffffff", size=44, edge="#5a3a7a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def frog_king(x, y, s=1, mood="happy", crown=True, glow=False, croak=False):
    out = ""
    if glow:
        out += (f'<circle cx="{x}" cy="{y - 40*s:.0f}" r="{120*s:.0f}" fill="#ffe680" opacity="0.25"/>'
                f'<circle cx="{x}" cy="{y - 40*s:.0f}" r="{80*s:.0f}" fill="#fff3b0" opacity="0.35"/>')
    out += frog(x, y, s, mood=mood, croak=croak)
    if crown:
        out += g('<path d="M-18,-70 L-18,-90 L-9,-80 L0,-96 L9,-80 L18,-90 L18,-70 Z" fill="#ffd23f" stroke="#d49a12" stroke-width="2" stroke-linejoin="round"/>'
                 '<circle cx="0" cy="-78" r="3" fill="#ef5350"/>', x, y, s)
    return out


def garden_bg(gid, kind="day"):
    return [sky(kind, gid), castle(470, 430, 0.55, lit=(kind != "day")), hill("#6cc070", 470, 30, back="#4fa65a"),
            flower(60, 560, 1.1, "#ff7fb6"), flower(100, 580, 0.9, "#ffd23f"), flower(560, 570, 1.0, "#9b6ef3")]


def hall(lit=True):
    wall, floor = "#d9c2ef", "#a8774a"
    return (f'<rect width="600" height="600" fill="{wall}"/>'
            '<path d="M0,0 H600 V40 Q300,90 0,40 Z" fill="#b39ddb"/>'
            + "".join(f'<rect x="{40 + i*140}" y="120" width="60" height="150" rx="30" fill="#2b2f7a"/>'
                      f'<path d="{star_path(70 + i*140, 170, 7)}" fill="#ffe680"/>' for i in range(4))
            + f'<rect y="470" width="600" height="130" fill="{floor}"/><rect y="462" width="600" height="12" fill="#00000022"/>')


def table(x, y, plate=True, frog_on=None):
    out = (f'<rect x="{x - 150}" y="{y - 70}" width="300" height="24" rx="8" fill="#ffffff"/>'
           f'<path d="M{x - 150},{y - 50} h300 l-10,40 h-280 Z" fill="#ef9ab8"/>'
           f'<rect x="{x - 120}" y="{y - 10}" width="16" height="60" fill="#8a5a3c"/><rect x="{x + 104}" y="{y - 10}" width="16" height="60" fill="#8a5a3c"/>')
    if plate:
        out += (f'<ellipse cx="{x + 40}" cy="{y - 70}" rx="44" ry="12" fill="#ffc23a" stroke="#d49a12" stroke-width="3"/>'
                f'<circle cx="{x + 30}" cy="{y - 76}" r="8" fill="#ff7f8f"/><circle cx="{x + 48}" cy="{y - 76}" r="7" fill="#4cbf6b"/>'
                f'<rect x="{x - 90}" y="{y - 112}" width="20" height="44" rx="4" fill="#fff3b0"/><path d="M{x - 80},{y - 112} q6,-12 0,-20 q-6,8 0,20 Z" fill="#ff9a3d"/>')
    return out + (frog_on or "")


def door(x, y, s=1, open_=False):
    if open_:
        return g('<path d="M-60,0 V-180 A60,60 0 0 1 60,-180 V0 Z" fill="#1b2050"/>'
                 + sparkles([(-20, -160), (30, -190), (10, -120)])
                 + '<path d="M-60,0 V-180 A60,60 0 0 1 60,-180 V0" fill="none" stroke="#6b4630" stroke-width="10"/>'
                 '<path d="M60,0 V-210 L96,-196 V10 Z" fill="#8a5a3c"/>', x, y, s)
    return g('<path d="M-60,0 V-180 A60,60 0 0 1 60,-180 V0 Z" fill="#8a5a3c" stroke="#6b4630" stroke-width="10"/>'
             '<path d="M0,-238 V0" stroke="#6b4630" stroke-width="4"/><circle cx="36" cy="-100" r="7" fill="#ffd23f"/>', x, y, s)


pics = {}

pics["cover"] = scene([sky("dusk", "gc"), castle(300, 420, 0.75, lit=True), hill("#4fa65a", 470, 30, back="#3f8f4f"),
    sparkles([(80, 90), (520, 120), (150, 200), (450, 230)], "#fff3b0", 3),
    well(140, 590, 0.6, roof=False),
    frog_king(140, 500, 0.7, "happy"),
    m(400, 595, 1.05, "happy", arms="wave", holding=golden_ball(4, 10, 16, glow=False)),
])

# 1. A golden ball, and suddenly: a fairy-tale castle
pics["01"] = scene(garden_bg("g1", "dusk") + [
    sparkles([(120, 160), (200, 220), (380, 180), (520, 260), (300, 140)], "#fff3b0", 3.5),
    golden_ball(420, 560, 20),
    '<path d="M360,566 h-40 M350,556 h-30" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>',
    m(240, 595, 1.1, "amazed", arms="up"),
])

# 2. PLATSCH! Into the well
pics["02"] = scene(garden_bg("g2") + [
    well(380, 590, 0.75, roof=False, inside='<ellipse cx="10" cy="-150" rx="40" ry="10" fill="none" stroke="#7fc0ee" stroke-width="5"/><ellipse cx="10" cy="-150" rx="70" ry="16" fill="none" stroke="#7fc0ee" stroke-width="3"/>'),
    '<path d="M360,470 q-10,-30 -24,-40 M400,470 q10,-34 26,-44" stroke="#7fc0ee" stroke-width="7" stroke-linecap="round" fill="none"/>',
    word(380, 230, "PLATSCH!", "#7fc0ee", 50, "#1b4a7a"),
    m(160, 595, 1.05, "sad", arms="down"),
])

# 3. A little frog on the well
pics["03"] = scene(garden_bg("g3") + [
    well(380, 590, 0.75, roof=False),
    frog(380, 478, 0.9, "happy"),
    word(420, 250, "Quak!", "#c8ff9e", 44, "#2f6b3f"),
    m(160, 595, 1.05, "curious", arms="point"),
])

# 4. "Versprochen!" Blubb!
pics["04"] = scene(garden_bg("g4") + [
    well(400, 590, 0.75, roof=False, inside=bubbles([(-20, -152, 8), (16, -146, 6), (40, -156, 5)])),
    bubbles([(390, 440, 9), (414, 410, 7), (380, 380, 6)]),
    word(410, 300, "Blubb!", "#7fc0ee", 42, "#1b4a7a"),
    word(170, 240, "Versprochen!", "#ffffff", 40),
    m(170, 595, 1.05, "joy", arms="up"),
])

# 5. Running off with the ball, forgetting the frog
pics["05"] = scene([sky("day", "g5"), castle(470, 470, 0.7, lit=False), hill("#6cc070", 480, 20),
    well(90, 590, 0.5, roof=False),
    frog(90, 515, 0.55, "sad"),
    word(110, 410, "...", "#2f6b3f", 40, "#ffffff"),
    '<path d="M200,580 h-40 M210,560 h-34 M200,540 h-28" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>',
    m(300, 595, 1.05, "laugh", arms="up", holding=golden_ball(4, -6, 16, glow=False)),
])

# 6. Knock, knock at the door
pics["06"] = scene([hall(),
    door(480, 470, 1.0),
    word(420, 200, "klopf, klopf!", "#5a3a7a", 36, "#ffffff"),
    table(200, 520),
    m(120, 600, 1.0, "surprised", arms="cheeks"),
])

# 7. Iiih! RUMMS!
pics["07"] = scene([hall(),
    door(400, 470, 1.0),
    '<path d="M460,300 l30,-14 M470,340 l36,0 M460,380 l30,14 M340,300 l-30,-14 M330,340 l-36,0" stroke="#5a3a7a" stroke-width="6" stroke-linecap="round"/>',
    word(400, 170, "RUMMS!", "#ffffff", 50, "#8a3a5a"),
    word(150, 230, "Iiih!", "#ffffff", 40, "#8a3a5a"),
    word(530, 450, "quak...", "#3f8f4f", 26, "#ffffff"),
    m(160, 600, 1.05, "cross", arms="hips"),
])

# 8. A promise is a promise
pics["08"] = scene([hall(),
    door(470, 470, 1.0),
    golden_ball(150, 560, 16, glow=False),
    m(280, 600, 1.1, "thinking", arms="down"),
])

# 9. Sorry, little frog: dinner and a song
pics["09"] = scene([hall(),
    table(330, 540, frog_on=frog(420, 468, 0.7, "happy")),
    word(380, 330, "Quak-quak, hurra!", "#5a3a7a", 34, "#ffffff"),
    '<text x="200" y="300" font-size="40" fill="#7f5af0">♪</text><text x="250" y="270" font-size="30" fill="#ef5350">♫</text>',
    m(130, 600, 1.0, "shy", arms="hold"),
])

# 10. Midnight: the frog begins to glow... a crown!
pics["10"] = scene([hall(),
    '<rect width="600" height="600" fill="#1b2050" opacity="0.45"/>',
    window_frame(420, 80, 130, 120, sky("night", "w10") + moon(485, 140, 24)),
    frog_king(320, 540, 1.3, "happy", glow=True),
    sparkles([(240, 380), (400, 370), (280, 330), (380, 420), (320, 300)], "#fff3b0", 4),
    word(300, 300, "Funkel, funkel!", "#ffe680", 36, "#5a3a7a"),
    m(120, 600, 1.0, "amazed", arms="cheeks"),
])

# 11. The Frog King and the pond choir
pics["11"] = scene([sky("night", "g11"), moon(480, 120, 50, "happy"), hill("#3f8f4f", 450, 30),
    pond(300, 520, 260, 60),
    frog_king(300, 500, 1.1, "happy", croak=True),
    frog(120, 540, 0.6, croak=True), frog(470, 540, 0.6, "happy"), frog(200, 580, 0.5, "happy"), frog(410, 585, 0.5, croak=True),
    '<text x="190" y="380" font-size="40" fill="#ffe680">♪</text><text x="400" y="350" font-size="36" fill="#ffe680">♫</text>',
    m(540, 600, 0.85, "laugh", arms="wave"),
])

# 12. Home, on a lily pad dream
pics["12"] = scene([bedroom("#3b3770"),
    window_frame(360, 70, 200, 160, sky("night", "w12") + moon(470, 140, 30, "sleepy")),
    mehar_in_bed(330, 460, 0.95, blanket="#7fc88a",
                 friend='<ellipse cx="90" cy="-30" rx="40" ry="12" fill="#4cbf6b"/>' + frog_king(90, -32, 0.45, "happy")),
    zzz(420, 320),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
