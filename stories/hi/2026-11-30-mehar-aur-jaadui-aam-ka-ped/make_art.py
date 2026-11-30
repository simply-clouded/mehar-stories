"""Draws the pictures for "मेहर और जादुई आम का पेड़". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "kurta_green"   # green kurta with gold dots, for a sunny mango orchard
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#e2445c", size=46):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="#ffffff" stroke-width="7" paint-order="stroke">{text}</text>')


def orchard(gid, kind="day"):
    return [sky(kind, gid),
            '<circle cx="90" cy="150" r="40" fill="#ffd23f" opacity="0.9"/><circle cx="90" cy="150" r="60" fill="#ffd23f" opacity="0.2"/>',
            hill("#8fd16a", 470, 40, back="#6fbf5a"),
            tree(40, 440, 0.6, "#4cbf6b"), tree(570, 430, 0.55, "#3f9a55")]


def hold_mango(x, y, s=1):
    return mango(x, y, s)


pics = {}

pics["cover"] = scene(orchard("sky-c") + [
    mango_tree(310, 510, 1.0),
    butterfly(440, 190, 0.8, flip=True),
    m(190, 590, 1.0, "joy", arms="up"),
    monkey(420, 590, 0.85, "laugh", arms="up"),
    mango(390, 468, 1.2), mango(465, 468, 1.2),
])

# 1. The golden butterfly leads her to Aamnagar
pics["01"] = scene(orchard("sky-1") + [
    mango_tree(400, 520, 0.95),
    butterfly(220, 230, 0.9),
    '<path d="M110,420 C150,350 160,300 210,250" fill="none" stroke="#ffd23f" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>',
    m(150, 590, 1.05, "amazed", arms="cheeks"),
])

# 2. Moti tells the tree's secret
pics["02"] = scene(orchard("sky-2") + [
    mango_tree(430, 500, 0.85),
    elephant(170, 590, 0.95, trunk="up"),
    m(400, 590, 0.95, "curious", arms="down"),
    word(170, 180, "नमस्ते मेहर!", "#e2445c", 40),
])

# 3. Bholu builds a fence: all mine!
pics["03"] = scene(orchard("sky-3") + [
    mango_tree(330, 470, 0.85),
    fence(140, 520, 500, 140),
    monkey(330, 380, 0.75, "cheeky", arms="up"),
    m(90, 600, 0.9, "surprised", arms="cheeks"),
    word(330, 160, "सारे आम मेरे हैं!", "#8a5a36", 40),
])

# 4. Hungry friends; Mehar is cross
pics["04"] = scene(orchard("sky-4") + [
    mango_tree(380, 450, 0.75),
    fence(220, 560, 470, 130),
    monkey(450, 350, 0.6, "cheeky", arms="down"),
    bunny(90, 590, 0.75, ear_flop=True),
    tortoise(200, 595, 0.65),
    m(320, 600, 0.95, "cross", arms="hips"),
])

# 5. Sour mangoes, drooping leaves. Can you guess why?
pics["05"] = scene(orchard("sky-5") + [
    mango_tree(320, 480, 0.9, mood="sad", fruit="sour"),
    fence(110, 530, 510, 120),
    monkey(450, 600, 0.75, "sad", arms="down"),
    mango(400, 560, 0.7, "#9bc94a", "#6a9a2a", leaf=False),
    word(410, 470, "छी!", "#6a9a2a", 44),
    m(120, 600, 0.9, "worried", arms="down"),
    word(300, 150, "?", "#e2445c", 80),
])

# 6. Mehar thinks it through
pics["06"] = scene(orchard("sky-6") + [
    mango_tree(420, 480, 0.85, mood="sad", fruit="sour"),
    fence(260, 580, 510, 110),
    m(170, 590, 1.1, "thinking", arms="down"),
])

# 7. Moti is angry: dhoon-dhoon!
pics["07"] = scene(orchard("sky-7") + [
    mango_tree(460, 470, 0.75, mood="sad", fruit="sour"),
    fence(330, 600, 480, 110),
    monkey(560, 440, 0.5, "scared", arms="up"),
    elephant(160, 590, 1.0, trunk="up"),
    word(200, 170, "ढूँ-ढूँ!", "#8592b2", 50),
    m(380, 600, 0.75, "scared", arms="cheeks"),
])

# 8. Stop! Mehar offers her last mango
pics["08"] = scene(orchard("sky-8") + [
    mango_tree(470, 470, 0.75, mood="sad", fruit="none"),
    fence(380, 600, 500, 120),
    monkey(500, 600, 0.75, "sad", arms="down"),
    m(230, 590, 1.05, "determined", arms="hold"),
    mango(328, 430, 1.4),
    '<circle cx="328" cy="430" r="40" fill="#ffd23f" opacity="0.25"/>',
    word(150, 170, "रुको!", "#e2445c", 50),
])

# 9. Bholu tastes it and says sorry
pics["09"] = scene(orchard("sky-9") + [
    mango_tree(470, 470, 0.75, mood="sad", fruit="none"),
    monkey(380, 590, 0.95, "sad", arms="down"),
    mango(422, 548, 1.2),
    m(160, 590, 1.0, "happy", arms="down"),
    '<path d="M300,300 q-8,-14 -16,0 q-8,-14 -16,0 q0,14 16,24 q16,-10 16,-24 Z" fill="#ff7fb6"/>',
])

# 10. The fence comes down, the tree turns golden
pics["10"] = scene(orchard("sky-10") + [
    mango_tree(300, 470, 0.95),
    sparkles([(150, 150), (450, 140), (120, 250), (480, 260), (300, 120)], "#ffd23f", 5),
    '<g transform="rotate(-80 520 580)">' + fence(520, 640, 580, 80) + '</g>',
    monkey(360, 600, 0.65, "laugh", arms="up"),
    bunny(70, 590, 0.55), tortoise(170, 595, 0.5),
    m(250, 600, 0.75, "proud", arms="up"),
    mango(415, 492, 0.9),
])

# 11. The mango feast: share and it grows!
pics["11"] = scene(orchard("sky-11") + [
    mango_tree(300, 460, 0.72),
    '<ellipse cx="300" cy="540" rx="260" ry="40" fill="#e2445c" opacity="0.85"/>'
    '<ellipse cx="300" cy="536" rx="240" ry="30" fill="#ff7f8f" opacity="0.6"/>',
    "".join(mango(mx, 535, 0.9) for mx in (180, 230, 330, 380, 420)),
    elephant(520, 600, 0.55),
    monkey(410, 600, 0.6, "laugh", arms="up"),
    bunny(70, 600, 0.55), tortoise(150, 600, 0.45),
    m(260, 600, 0.75, "laugh", arms="wave"),
    word(300, 160, "बाँटो तो बढ़े!", "#e2445c", 44),
])

# 12. Home, with a little golden mango
pics["12"] = scene([bedroom(), window_frame(360, 70, 200, 160, sky("night", "w12") + moon(470, 140, 34, "sleepy")),
    butterfly(300, 260, 0.6),
    mehar_in_bed(260, 460, 1.0, blanket="#4cbf6b", friend=mango(-170, -30, 0.9)),
    zzz(360, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
