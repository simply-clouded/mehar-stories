"""Draws the pictures for "Mehar und der süße Brei". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "raincoat"   # yellow raincoat and red wellies: for puddle-jumping, and for wading through porridge
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#c0504a", size=44):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="#ffffff" stroke-width="7" paint-order="stroke">{text}</text>')


def village(gid, kind="day", ground="#7cc46a"):
    """Breidorf: little crooked houses on a green hill."""
    return [sky(kind, gid),
            '<g fill="#ffffff" opacity="0.8"><circle cx="90" cy="110" r="26"/><circle cx="120" cy="100" r="32"/><circle cx="150" cy="114" r="22"/></g>',
            hill(ground, 460, 40, back="#5fae58"),
            f'<g transform="rotate(-4 120 430)">{cottage(120, 430, 0.75, snow=False)}</g>',
            f'<g transform="rotate(3 470 420)">{cottage(470, 420, 0.7, wall="#f6d9b0", roof="#5a8ad8", snow=False)}</g>',
            cottage(300, 400, 0.5, roof="#4cbf6b", snow=False)]


def table(x, y, w=260):
    return (f'<rect x="{x - w/2}" y="{y}" width="{w}" height="18" rx="6" fill="#a8774a"/>'
            f'<rect x="{x - w/2 + 16}" y="{y + 18}" width="14" height="80" fill="#8a5a3c"/><rect x="{x + w/2 - 30}" y="{y + 18}" width="14" height="80" fill="#8a5a3c"/>')


def kitchen():
    return ('<rect width="600" height="600" fill="#f3d9b5"/><rect y="470" width="600" height="130" fill="#b07a48"/>'
            '<rect y="462" width="600" height="12" fill="#00000018"/>'
            + "".join(f'<rect x="{x}" y="0" width="6" height="470" fill="#e8c9a0"/>' for x in range(40, 600, 90)))


def tree_with_branch():
    return tree(470, 540, 1.4, "#3f9a55")


pics = {}

pics["cover"] = scene(village("sky-c") + [
    porridge_flood(500),
    magic_pot(355, 470, 0.9, overflow=True, mood="happy"),
    m(190, 590, 1.05, "joy", arms="up"),
    bunny(455, 575, 0.65),
    owl(430, 210, 0.6, wings="up"),
])

# 1. PLATSCH! into Breidorf
pics["01"] = scene(village("sky-1") + [
    pond(260, 550, 170, 34),
    '<g fill="#7fc0ee">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((130, 470, 10), (170, 440, 8), (360, 450, 9), (400, 480, 11), (220, 430, 6), (310, 425, 7))) + '</g>',
    word(300, 180, "PLATSCH!", "#3f7be8", 54),
    m(260, 560, 1.05, "surprised", arms="up"),
    mouse(70, 590, 0.6, "sad"), mouse(520, 590, 0.6, "sad", flip=True),
])

# 2. Uhu gives her a pot
pics["02"] = scene([sky("day", "sky-2"), hill("#7cc46a", 480, 40, back="#5fae58"), tree_with_branch(),
    owl(470, 330, 0.75, wings="down"),
    magic_pot(250, 330, 0.45),
    sparkles([(220, 250), (280, 240), (250, 220), (210, 300), (290, 300)], "#ffd23f", 4),
    m(170, 590, 1.05, "curious", arms="hold"),
])

# 3. The two magic words
pics["03"] = scene([sky("day", "sky-3"), hill("#7cc46a", 480, 40, back="#5fae58"), tree_with_branch(),
    owl(470, 330, 0.75, wings="up"),
    word(220, 170, "Töpfchen, koche!", "#4cbf6b", 36),
    word(220, 230, "Töpfchen, steh!", "#c0504a", 36),
    magic_pot(320, 560, 0.55),
    m(170, 590, 1.0, "thinking", arms="down"),
])

# 4. Blubb, blubb! Everyone eats
pics["04"] = scene([kitchen(), table(300, 400, 380),
    magic_pot(300, 400, 0.8, cooking=True, mood="happy"),
    word(300, 150, "Blubb, blubb!", "#c0504a", 44),
    mouse(110, 590, 0.75, "chew"), mouse(330, 590, 0.75, "happy", flip=True),
    spoon(150, 560, 0.7, -20), spoon(300, 560, 0.7, 20),
    m(490, 600, 0.85, "joy", arms="wave"),
])

# 5. A little nap... and Hasi
pics["05"] = scene([kitchen(), table(420, 380, 240),
    magic_pot(420, 380, 0.6, mood="sleepy"),
    mehar_in_bed(170, 360, 0.6, blanket="#ffd23f"),
    bunny(330, 590, 0.85),
    word(450, 170, "?", "#3f7be8", 80),
])

# 6. Halt! Stopp! Aus!
pics["06"] = scene([kitchen(), table(300, 400, 380),
    magic_pot(300, 400, 0.9, overflow=True),
    '<path d="M230,410 q-10,40 4,60 M380,410 q10,50 -6,70" fill="none" stroke="#f6e2b3" stroke-width="22" stroke-linecap="round"/>',
    porridge_flood(540),
    bunny(120, 560, 0.85, ear_flop=True),
    word(300, 150, "Halt! Stopp! Aus!", "#c0504a", 44),
])

# 7. Porridge everywhere! Hasi on the roof
pics["07"] = scene([sky("day", "sky-7"),
    cottage(130, 450, 1.0, snow=False), cottage(460, 450, 1.0, wall="#f6d9b0", roof="#5a8ad8", snow=False),
    bunny(460, 312, 0.6, ear_flop=True),
    porridge_flood(400),
    mouse(250, 445, 0.55, "sad"), mouse(330, 470, 0.5, "sad", flip=True),
    word(300, 170, "Hilfe!", "#c0504a", 54),
])

# 8. Matsch, matsch, matsch!
pics["08"] = scene(village("sky-8") + [
    m(260, 590, 1.05, "determined", arms="down"),
    porridge_flood(520),
    word(400, 300, "matsch, matsch!", "#a8774a", 40),
    magic_pot(500, 520, 0.5, cooking=True),
])

# 9. Töpfchen, steh!
pics["09"] = scene(village("sky-9") + [
    porridge_flood(500),
    magic_pot(430, 500, 0.8, mood="sleepy"),
    m(190, 590, 1.05, "determined", arms="point", mouth="open"),
    porridge_flood(560),
    word(300, 170, "Töpfchen, steh!", "#4cbf6b", 46),
])

# 10. Sorry, Mehar
pics["10"] = scene(village("sky-10") + [
    porridge_flood(520),
    m(230, 590, 1.05, "happy", arms="hold"),
    bunny(380, 580, 0.85, ear_flop=True),
    '<path d="M380,410 q-8,-14 -16,0 q-8,-14 -16,0 q0,14 16,24 q16,-10 16,-24 Z" fill="#ff7fb6"/>',
])

# 11. Eat your way home
pics["11"] = scene(village("sky-11") + [
    porridge_flood(460),
    mouse(90, 520, 0.6, "chew"), spoon(120, 520, 0.5, 30),
    bunny(470, 520, 0.7),
    mouse(560, 560, 0.55, "chew", flip=True),
    m(270, 600, 1.0, "laugh", arms="wave", holding=spoon(0, 0, 0.55, -10)),
    word(300, 170, "Mampf, mampf!", "#c0504a", 46),
])

# 12. Home, goodnight
pics["12"] = scene([bedroom(), window_frame(360, 70, 200, 160, sky("grey", "w12") + "".join(f'<path d="M{x},{y} l-6,16" stroke="#9fd8ff" stroke-width="3" stroke-linecap="round"/>' for x, y in ((390, 100), (430, 140), (470, 90), (510, 150), (540, 110), (410, 190), (500, 200)))),
    mehar_in_bed(260, 460, 1.0, blanket="#ffd23f"),
    zzz(340, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
