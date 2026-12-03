"""Draws the pictures for "मेहर और जंगल का झूला" (Mehar aur jungle ka jhoola). Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "kurta_green"   # her green kurta with gold dots and a flower in her hair, for the jungle fair (mela)
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "flower")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffffff", size=44, edge="#2f6b3f"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def chinki(x, y, s=0.8, mood="happy", flip=False):
    return mouse(x, y, s, mood, flip=flip)


def mela(gid, tree_=True, flags=True):
    """The jungle fair: a sunny sky, green ground, the big banyan, bunting and balloons."""
    parts = [sky("day", gid), hill("#5cae5e", 480, 40, back="#7cc46a")]
    if tree_:
        parts.append(banyan(300, 500, 0.9))
    if flags:
        parts += [bunting(-10, 140, 150, 20), bunting(460, 610, 150, 20),
                  balloon(50, 260, 0.9, "#ef5350"), balloon(90, 230, 0.8, "#ffd23f"), balloon(555, 250, 0.9, "#3f7be8")]
    return parts


# The banyan at (300, 500) scale 0.9 has its branch at y = 500 - 300*0.9 = 230, from x = 120 to 480.
BRANCH = 230


def jhoola(mood="happy", rope=230, rider=None, width=150, x=300, sway=0):
    sw = swing(0, 0, 1, rope=rope, mood=mood, rider=rider, width=width)
    return f'<g transform="translate({x} {BRANCH}) rotate({sway})">{sw}</g>'


pics = {}

pics["cover"] = scene(mela("gc") + [
    jhoola("laugh", 210, rider=m(0, 210, 0.75, "joy", arms="up", legs=False), sway=-8),
    monkey(110, 595, 0.8, "laugh", arms="up"),
    peacock(480, 590, 0.9, dance=True, flip=True),
    chinki(220, 595, 0.6),
])

# 1. Moti comes: "the jungle fair is today!"
pics["01"] = scene(jungle("day", "j1") + [
    word(200, 200, "धम-धम-धम!", "#ffffff", 40),
    elephant(290, 590, 1.1, rider=m(-10, -118, 0.8, "joy", arms="wave", legs=False), trunk="up"),
])

# 2. The mela and the magic swing
pics["02"] = scene(mela("g2") + [
    jhoola("happy", 230),
    sparkles([(220, 300), (380, 290), (300, 520), (240, 440)], "#fff3a8", 3),
    peacock(500, 595, 0.85, flip=True),
    m(150, 600, 0.95, "amazed", arms="cheeks"),
])

# 3. "Me first!" pushing and shoving; little Chinki falls
pics["03"] = scene(mela("g3") + [
    jhoola("surprised", 230),
    word(300, 140, "पहले मैं!", "#fff3a8", 40),
    monkey(410, 595, 0.85, "cheeky", arms="up"),
    peacock(520, 590, 0.8, flip=True),
    '<g transform="rotate(-25 260 590)">' + chinki(260, 590, 0.55, "sad") + '</g>',
    '<path d="M250,555 l-10,-14 M262,552 l0,-16 M274,556 l10,-14" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>',
    m(150, 600, 0.95, "cheeky", arms="point"),
])

# 4. The swing stops and sulks. What will happen?
pics["04"] = scene(mela("g4") + [
    jhoola("cross", 230),
    word(300, 140, "चर्र-चूँ!", "#ffffff", 40, "#7a3a2a"),
    word(460, 330, "?", "#fff3a8", 80),
    monkey(500, 595, 0.75, "scared", arms="down"),
    m(140, 600, 0.95, "surprised", arms="cheeks"),
])

# 5. Plan one: biggest first. Moti on the swing... charrrr!
pics["05"] = scene(mela("g5", flags=False) + [
    jhoola("surprised", 190, rider=elephant(20, 200, 0.55, trunk="up"), width=170),
    '<path d="M190,260 l-12,8 l12,8 l-12,8 M410,260 l12,8 l-12,8 l12,8" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
    word(300, 140, "चर्र्र्र!", "#ffffff", 40, "#7a3a2a"),
    m(110, 600, 0.9, "worried", arms="cheeks"),
])

# 6. Everyone laughs, the swing still sulks; Mehar is sad
pics["06"] = scene(mela("g6", flags=False) + [
    jhoola("cross", 230),
    elephant(470, 595, 0.75, trunk="down"),
    monkey(90, 595, 0.7, "laugh", arms="up"),
    m(260, 600, 0.95, "sad", arms="down"),
])

# 7. Little Chinki alone in a corner, crying
pics["07"] = scene([sky("day", "g7"), hill("#5cae5e", 480, 40, back="#7cc46a"),
    tree(470, 480, 1.1, "#3f9a55"), rock(500, 595, 0.5),
    chinki(330, 595, 1.0, "sad"),
    '<path d="M398,520 q-6,12 0,16 q6,-4 0,-16 Z" fill="#9cdcff"/>',
    m(160, 600, 1.0, "curious", arms="hold"),
])

# 8. A new plan: stand in a line, Chinki first, and count to ten
pics["08"] = scene(mela("g8", tree_=False) + [
    '<path d="M60,600 L560,600" stroke="#ffffff" stroke-width="0"/>',
    chinki(250, 595, 0.6, "happy"),
    monkey(340, 595, 0.65, "happy"),
    peacock(430, 595, 0.65),
    elephant(540, 595, 0.5, trunk="up"),
    word(400, 300, "१, २, ३...", "#fff3a8", 40),
    m(120, 600, 1.0, "determined", arms="point"),
])

# 9. "...ten!" The swing smiles and whooshes Chinki up to the clouds
pics["09"] = scene(mela("g9") + [
    puff_cloud(110, 150, 0.45, "happy", cid="c9a"), puff_cloud(500, 150, 0.4, "happy", cid="c9b"),
    jhoola("laugh", 200, rider=chinki(-30, 200, 0.6, "happy"), sway=-26),
    word(300, 140, "...दस!", "#fff3a8", 42),
    monkey(250, 595, 0.6, "laugh", arms="up"),
    m(140, 600, 0.95, "laugh", arms="up"),
])

# 10. Now everyone together, the swing grows as big as Moti
pics["10"] = scene(mela("g10", tree_=False) + [
    banyan(300, 520, 1.0),
    f'<g transform="translate(300 220) rotate(-6)">'
    + swing(0, 0, 1, rope=250, mood="laugh", width=380,
            rider=(elephant(140, 250, 0.45, trunk="up") + monkey(-150, 250, 0.55, "laugh", arms="up")
                   + peacock(70, 250, 0.5) + chinki(-80, 250, 0.45)
                   + m(-10, 250, 0.7, "proud", arms="up", legs=False)))
    + '</g>',
    word(300, 150, "सब एक साथ!", "#fff3a8", 40),
])

# 11. Bedtime: still swinging, up and down, and asleep
pics["11"] = scene([bedroom("#2b2a5a"),
    window_frame(360, 70, 200, 160, sky("night", "w11") + moon(470, 140, 30, "sleepy")),
    '<path d="M230,300 q50,-40 100,0 q50,40 100,0" fill="none" stroke="#cfe8ff" stroke-width="4" stroke-dasharray="8 10" stroke-linecap="round" opacity="0.7"/>',
    mehar_in_bed(330, 460, 0.95, blanket="#4cbf6b"),
    zzz(440, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
