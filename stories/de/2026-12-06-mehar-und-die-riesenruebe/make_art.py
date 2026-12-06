"""Draws the pictures for "Mehar und die Riesenrübe". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "dress"   # her red pinafore with the white collar, and her sun hat: a day in the garden
HAT = "sunhat"
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", HAT)
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#3a1f4a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def garden(gid, time="day"):
    return [sky(time, gid), hill("#5cc46a", 440, 30, back="#4cbf6b"),
            fence(-10, 610, 470, 90), garden_bed(470)]


def hedge(door=True):
    p = ['<rect x="-10" y="250" width="620" height="240" fill="#2f7a45"/>']
    p += [f'<circle cx="{x}" cy="{250 + (x % 3) * 8}" r="46" fill="#3f9a55"/>' for x in range(0, 640, 60)]
    p += [f'<circle cx="{x}" cy="{320 + (x % 5) * 10}" r="10" fill="#4cbf6b"/>' for x in range(20, 600, 70)]
    if door:
        p.append('<path d="M340,490 V380 A50,50 0 0 1 440,380 V490 Z" fill="#4caf50" stroke="#2e7d32" stroke-width="6"/>'
                 '<circle cx="424" cy="440" r="7" fill="#ffd23f"/>'
                 '<path d="M372,330 q18,-30 36,0" fill="none" stroke="#ff7fb6" stroke-width="6"/>')
    p.append('<rect y="490" width="600" height="110" fill="#5cc46a"/>')
    return p


def seed(x, y, s=1):
    return g('<ellipse cx="0" cy="0" rx="9" ry="6" fill="#8a5a36"/><circle cx="-3" cy="-2" r="2" fill="#c98a4b"/>'
             + sparkles([(-14, -14), (14, -12), (0, -22)], "#fff3a8", 2.5), x, y, s)


def leaf_pile(x, y, s=1):
    cols = ("#e8873a", "#d9534f", "#ffd23f", "#c9651f")
    return g('<ellipse cx="0" cy="-10" rx="130" ry="40" fill="#c98a4b"/>'
             + "".join(leaf(dx, dy, 0.9, cols[i % 4], i * 40) for i, (dx, dy) in enumerate(
                 ((-100, -10), (-60, -30), (-20, -40), (30, -36), (70, -24), (100, -6), (-40, -10), (50, -8), (0, -20)))), x, y, s)


def chain(n, x0=300, step=0, mood="determined", y=560):
    """The pulling line, from the turnip on the right to the left: Mehar, Hasi, Stachel, Uhu, Krümel."""
    p = [m(x0, y, 0.78, mood, arms="up")]
    if n >= 2:
        p.append(bunny(x0 - 95, y, 0.65))
    if n >= 3:
        p.append(hedgehog(x0 - 190, y, 0.75))
    if n >= 4:
        p.append(owl(x0 - 280, y - 10, 0.55, wings="up"))
    if n >= 5:
        p.append(mouse(x0 - 340, y, 0.6))
    return p


def pull_marks(x, y):
    return f'<path d="M{x},{y} l-30,-10 M{x},{y + 16} l-34,0 M{x},{y + 32} l-30,10" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.8"/>'


pics = {}

pics["cover"] = scene(garden("s0") + [sun(500, 110, 50),
    giant_turnip(400, 520, 0.85, mood="happy"),
    word(300, 180, "Die Riesenrübe", "#ffffff", 50),
    mouse(250, 590, 0.8),
    m(140, 595, 1.0, "joy", arms="wave"),
])

# 1. The little green door in the hedge; Hasi gives her a seed
pics["01"] = scene([sky("day", "s1"), sun(520, 100, 44)] + hedge() + [
    bunny(440, 590, 1.0),
    seed(370, 470, 1.4),
    word(300, 200, "Zaubergarten!", "#ffffff", 46),
    m(220, 595, 1.05, "curious", arms="hold"),
])

# 2. "Wachse, Rübe, wachse!" Next morning: a giant turnip
pics["02"] = scene(garden("s2") + [sun(90, 100, 46),
    giant_turnip(390, 530, 0.9),
    bunny(560, 580, 0.6),
    word(300, 170, "Riesig!", "#ffffff", 50),
    m(150, 595, 1.0, "amazed", arms="cheeks"),
])

# 3. Mehar pulls alone. Hau-ruck! Plumps!
pics["03"] = scene(garden("s3") + [sun(90, 100, 46),
    giant_turnip(450, 540, 0.85),
    pull_marks(220, 330),
    word(260, 180, "Hau-ruck!", "#ffffff", 48),
    word(160, 260, "Plumps!", "#ffd23f", 34),
    m(300, 580, 0.95, "determined", arms="up"),
])

# 4. Hasi and Stachel join in. "Autsch, du piekst!"
pics["04"] = scene(garden("s4") + [sun(80, 90, 40),
    giant_turnip(480, 540, 0.75),
    word(200, 200, "Autsch, du piekst!", "#ffffff", 36),
    *chain(3, 340, mood="laugh"),
])

# 5. Uhu helps too, and still the turnip won't move
pics["05"] = scene(garden("s5") + [sun(80, 90, 40),
    giant_turnip(490, 540, 0.75),
    word(250, 190, "Hau-ruck!", "#ffffff", 44),
    *chain(4, 360, mood="worried"),
])

# 6. Krümel: "Darf ich mithelfen?" Mehar laughs: "Du bist viel zu klein!"
pics["06"] = scene(garden("s6") + [sun(80, 90, 40),
    giant_turnip(480, 540, 0.7),
    mouse(360, 590, 0.9),
    word(360, 450, "Darf ich?", "#ffffff", 32),
    word(220, 190, "Viel zu klein!", "#ffd23f", 42),
    m(200, 595, 1.0, "cheeky", arms="hips"),
])

# 7. Krümel walks off sadly; Mehar runs after him: "Entschuldige!"
pics["07"] = scene(garden("s7", "dusk") + [
    giant_turnip(520, 530, 0.55),
    mouse(110, 595, 0.85, mood="sad", flip=True),
    word(320, 190, "Entschuldige, Krümel!", "#ffffff", 36),
    m(300, 595, 1.0, "sad", arms="hold", flip=True),
])

# 8. All five together. Eins, zwei, drei ... HAU-RUCK! What happens now?
pics["08"] = scene(garden("s8") + [sun(80, 90, 40),
    giant_turnip(500, 540, 0.72),
    word(300, 180, "HAU-RUCK!", "#ffffff", 52),
    word(500, 260, "?", "#ffd23f", 60),
    *chain(5, 380, mood="determined"),
])

# 9. FLUTSCH! Everyone tumbles, and the turnip rolls towards Krümel
pics["09"] = scene(garden("s9") + [
    '<g transform="rotate(-30 330 380)">' + giant_turnip(330, 380, 0.6, buried=False, mood="surprised") + '</g>',
    '<path d="M420,470 q30,-20 60,0 M440,500 q30,-20 60,0" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.8"/>',
    word(300, 170, "FLUTSCH!", "#ffffff", 52),
    mouse(140, 590, 0.75),
    '<g transform="rotate(-70 470 560)">' + bunny(470, 560, 0.55) + '</g>',
    hedgehog(380, 590, 0.6, "scared"),
    '<g transform="rotate(20 500 560)">' + m(500, 590, 0.75, "scared", arms="up") + '</g>',
])

# 10. "Pass auf!" Uhu swoops Krümel up; the turnip rolls into the soft leaves
pics["10"] = scene(garden("s10") + [sun(520, 90, 40),
    leaf_pile(450, 590, 1.0),
    '<g transform="rotate(80 450 540)">' + giant_turnip(450, 540, 0.45, buried=False) + '</g>',
    owl(230, 260, 0.7, wings="up"),
    mouse(250, 330, 0.55),
    word(250, 150, "Schwupp!", "#ffffff", 40),
    hedgehog(330, 590, 0.6, "laugh"),
    m(140, 595, 1.0, "laugh", arms="up"),
])

# 11. A huge pot of turnip soup under the stars; the first spoon for Krümel
pics["11"] = scene([sky("dusk", "s11"), star(80, 60, 6), star(300, 40, 5), star(520, 70, 6), moon(470, 140, 40),
    hill("#3f9a55", 470, 30, back="#2f8445"),
    campfire(300, 590, small=True),
    handi(300, 540, 1.1, steam=True, color="#7f5af0"),
    spoon(210, 470, 0.9, -30),
    mouse(200, 590, 0.9),
    bunny(460, 590, 0.7), owl(540, 590, 0.5),
    m(90, 595, 0.95, "proud", arms="wave"),
])

# 12. Back through the green door, home to bed. Gute Nacht!
pics["12"] = scene([bedroom("#2e2a5e", "#4a3a30"),
    window_frame(330, 70, 230, 210, sky("night", "w12") + moon(470, 140, 36, mood="sleepy") + star(380, 110, 5) + star(530, 230, 4)),
    mehar_in_bed(270, 470, 1.0),
    mouse(360, 296, 0.45, eyes="closed"),
    zzz(410, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
