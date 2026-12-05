"""Draws the pictures for "Mehar und der Nikolausstiefel". Run: python3 make_art.py"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "coat"   # her navy puffer coat and snow boots, with the bobble hat: a snowy night
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
FLAKES = [(40, 60), (130, 120), (220, 40), (300, 150), (390, 70), (470, 140), (560, 50), (80, 250), (520, 260), (250, 230)]


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "bobble")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def pj(x, y, s, mood, **kw):
    """Mehar in her pyjamas, in the middle of the night."""
    return mehar(x, y, s, mood=mood, outfit="pyjama", **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#1f2a5e"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def snowy_night(gid, ground=470):
    return [sky("night", gid), snowfall(FLAKES, ("star",), 7), snow_ground(ground)]


def doorstep(gid, lit=False, day=False):
    return [sky("day" if day else "night", gid),
            snowfall(FLAKES, ("star",), 7),
            front_door(300, 470, 1.05, lit=lit),
            snow_ground(480)]


def heart_points(cx, cy, r, n=14):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((round(cx + x * r / 16), round(cy - y * r / 16)))
    return pts


def snow_mountain(x, y, s=1):
    return g('<path d="M-200,0 C-190,-150 -80,-230 0,-230 C90,-230 200,-140 210,0 Z" fill="#f4f8ff"/>'
             '<path d="M-150,-60 C-120,-150 -40,-200 20,-200" fill="none" stroke="#d6e2f5" stroke-width="10" stroke-linecap="round"/>', x, y, s)


def giant_trunk(x, y):
    """The bottom of the apple tree, seen from mouse height: a giant trunk with snow on its roots."""
    return (f'<path d="M{x - 90},{y} C{x - 70},{y - 200} {x - 60},{y - 400} {x - 70},-20 H{x + 70} '
            f'C{x + 60},{y - 400} {x + 70},{y - 200} {x + 90},{y} Z" fill="#8a5a36"/>'
            f'<path d="M{x - 30},{y - 60} C{x - 20},{y - 200} {x - 20},{y - 300} {x - 30},-10" fill="none" stroke="#6e4224" stroke-width="8"/>')


def nest_glow(x, y, s=1):
    return g('<ellipse cx="0" cy="0" rx="110" ry="80" fill="#ffd36b" opacity="0.25"/>'
             '<path d="M-90,30 C-90,-80 90,-80 90,30 Z" fill="#3a2a1a"/>'
             '<ellipse cx="0" cy="20" rx="70" ry="24" fill="#6fb04a"/><ellipse cx="0" cy="14" rx="50" ry="14" fill="#8fd06a"/>', x, y, s)


pics = {}

pics["cover"] = scene(snowy_night("sc") + [
    moon(480, 110, 50, "happy"),
    boot(380, 560, 1.4, peek=3),
    m(180, 590, 1.1, "joy", arms="wave"),
])

# 1. Polishing the boot and putting it outside
pics["01"] = scene(doorstep("s1", lit=True) + [
    boot(400, 500, 1.0),
    sparkles([(360, 360), (440, 380), (420, 330)], "#ffffff", 4),
    word(300, 110, "Morgen ist Nikolaus!", "#fff3a8", 40),
    m(180, 560, 1.0, "proud", arms="hips"),
])

# 2. Tipp-tapp! The boot is wobbling
pics["02"] = scene(doorstep("s2") + [
    boot(400, 500, 1.0),
    '<path d="M330,380 q-14,10 0,20 M330,410 q-14,10 0,20 M470,380 q14,10 0,20 M470,410 q14,10 0,20" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
    word(300, 110, "Tipp-tapp!", "#ffffff", 46),
    word(400, 320, "?", "#fff3a8", 56),
    pj(170, 560, 1.0, "curious", arms="point"),
])

# 3. Three little mice peep out, wet and shivering
pics["03"] = scene(snowy_night("s3", 480) + [
    boot(360, 560, 2.2, peek=3),
    pj(120, 590, 1.0, "surprised", arms="cheeks"),
])

# 4. "Raus da!" The mice tiptoe sadly into the snow. Hatschi!
pics["04"] = scene(doorstep("s4") + [
    boot(380, 500, 0.9),
    paw_prints([(430, 540), (470, 552), (510, 546)]),
    mouse(470, 580, 0.6, "sad"), mouse(530, 590, 0.45, "sad"), mouse(580, 595, 0.4, "sad"),
    word(470, 300, "Hatschi!", "#ffffff", 38),
    pj(170, 560, 1.0, "cross", arms="hips"),
])

# 5. "Es tut mir leid! I'll help you!"
pics["05"] = scene(snowy_night("s5") + [
    mouse(440, 560, 0.8, "sad", flip=True), mouse(500, 575, 0.6, "happy", flip=True), mouse(550, 585, 0.55, "sad", flip=True),
    word(300, 110, "Es tut mir leid!", "#fff3a8", 42),
    m(200, 590, 1.1, "sad", arms="wave"),
])

# 6. Pling! Krümel blows on a snowflake and Mehar shrinks
pics["06"] = scene(snowy_night("s6", 480) + [
    snowflake(330, 300, 40),
    sparkles([(250, 250), (300, 220), (390, 240), (420, 330), (230, 350), (350, 380), (280, 420)], "#fff3a8", 4),
    word(300, 150, "Pling!", "#fff3a8", 50),
    mouse(440, 560, 1.5, "happy", flip=True),
    m(200, 570, 0.75, "amazed", arms="up"),
])

# 7. A giant snow world: flakes like plates, a fence like a tower
pics["07"] = scene([sky("night", "s7"),
    fence(-10, 610, 480, 420, "#9c7a58", "#7a5a3a"),
    giant_trunk(470, 480),
    snowflake(110, 110, 34), snowflake(300, 70, 28, kind="heart"), snowflake(230, 240, 40), snowflake(80, 320, 26),
    snow_ground(470),
    mouse(380, 570, 1.0, "happy"), mouse(300, 580, 0.8, "happy"), mouse(440, 590, 0.7, "happy"),
    m(150, 590, 0.95, "amazed", arms="cheeks"),
])

# 8. A snow mountain blocks the nest. Uff!
pics["08"] = scene([sky("night", "s8"),
    giant_trunk(470, 480),
    snowfall([(60, 80), (200, 50), (330, 120), (120, 200)], ("star",), 12),
    snow_ground(470),
    snow_mountain(430, 560, 1.0),
    word(220, 150, "Uff!", "#ffffff", 50),
    mouse(110, 590, 0.9, "sad"),
    m(260, 590, 0.95, "determined", arms="hold", flip=True),
])

# 9. Walnut-shell shovels: Schipp, schapp!
pics["09"] = scene([sky("night", "s9"),
    giant_trunk(470, 480),
    snow_ground(470),
    snow_mountain(470, 560, 0.75),
    snowfall([(330, 300), (360, 260), (400, 290), (310, 340)], ("star",), 9),
    mouse(330, 580, 0.9, "happy", flip=True), walnut_shell(290, 540, 0.8, -30),
    mouse(420, 600, 0.8, "chew", flip=True), walnut_shell(380, 560, 0.7, -30),
    word(260, 140, "Schipp, schapp!", "#ffffff", 44),
    m(170, 590, 0.95, "joy", arms="up", holding=walnut_shell(0, -16, 0.8)),
])

# 10. The tunnel is clear; the warm moss nest; a big hug
pics["10"] = scene([sky("night", "s10"),
    giant_trunk(430, 480),
    snow_ground(470),
    nest_glow(430, 460, 1.1),
    mouse(400, 470, 0.8, "happy"), mouse(470, 470, 0.6, "happy", flip=True),
    mouse(270, 590, 1.0, "happy", flip=True),
    word(300, 120, "Danke, Mehar!", "#fff3a8", 44),
    m(150, 590, 0.95, "laugh", arms="hold"),
])

# 11. Morning: a full boot and a heart of tiny mouse prints
pics["11"] = scene(doorstep("s11", day=True) + [
    boot(330, 500, 1.0, filled=True),
    paw_prints(heart_points(480, 525, 62, 22), "#8fa3cc", 3.5),
    m(170, 560, 1.0, "joy", arms="cheeks"),
])

# 12. Warm in bed. "Gute Nacht, Krümel."
pics["12"] = scene([bedroom("#2b2a5a"),
    window_frame(70, 80, 200, 160, sky("night", "w12") + snowfall([(110, 110), (170, 150), (230, 110), (140, 200), (220, 210)], ("star",), 6)
                 + snow_ground(230) + mouse(200, 228, 0.25, "happy")),
    mehar_in_bed(370, 470, 0.85, blanket="#9fb8ff"),
    zzz(450, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
