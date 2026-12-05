"""Draws the pictures for "मेहर और प्यासा कौआ" (Mehar and the Thirsty Crow). Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "explorer"   # khaki explorer tunic and satchel, with her sun hat: a hot, dry land
FONT = "&apos;Baloo 2&apos;, &apos;Noto Sans Devanagari&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "sunhat")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffd23f", size=46, edge="#5a2a10"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def hot_sky(gid):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb35a"/>'
            f'<stop offset="1" stop-color="#ffe6a8"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#{gid})"/>')


def courtyard(gid):
    """A village courtyard: a mud wall with a little window, dry ground."""
    return [hot_sky(gid), sun(500, 90, 44, "happy"),
            '<rect x="0" y="230" width="600" height="250" fill="#d9a46a"/>',
            '<rect x="0" y="220" width="600" height="18" rx="6" fill="#b9824a"/>',
            '<rect x="60" y="290" width="80" height="70" rx="8" fill="#7a4a2a"/><path d="M100,290 V360 M60,325 H140" stroke="#b9824a" stroke-width="6"/>',
            '<path d="M380,300 q20,-14 40,0 M240,330 q16,-10 32,0" fill="none" stroke="#c08a50" stroke-width="5" stroke-linecap="round"/>',
            dry_ground(470, cracks=False)]


def heat(points):
    return "".join(f'<path d="M{x},{y} q8,-10 0,-20 q-8,-10 0,-20" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.6" stroke-linecap="round"/>' for x, y in points)


PEB = pebbles([(0, 0)], 9)
STONES = pebbles([(360, 560), (390, 572), (420, 556), (450, 575), (480, 560), (400, 590), (440, 596), (510, 585)], 9)

pics = {}

pics["cover"] = scene(courtyard("hc") + [
    matka(330, 560, 1.4, level=0.85, pebbles=10),
    crow(340, 300, 1.1, wings="up"),
    STONES,
    m(150, 595, 1.05, "happy", arms="wave"),
])

# 1. Phurr! A hot gust blows Mehar to a dry village
pics["01"] = scene([hot_sky("h1"), sun(470, 110, 60, "sleepy"),
    dry_ground(450),
    pond(420, 520, 130, 32, dry=True),
    bare_tree(110, 470, 0.9),
    gust(160, 180, 1.0, "#fff6d8"),
    heat([(300, 420), (520, 420), (60, 440)]),
    word(300, 330, "फुर्र!", "#ffffff", 56),
    m(250, 590, 1.0, "surprised", arms="up"),
])

# 2. Kalu the crow, panting on a dry tree: "Paani!"
pics["02"] = scene([hot_sky("h2"), sun(520, 80, 40, "happy"),
    dry_ground(460),
    bare_tree(420, 470, 1.2),
    crow(360, 270, 1.1, mood="sad"),
    word(400, 130, "काँव! काँव!", "#ffffff", 40),
    m(170, 590, 1.05, "curious", arms="point"),
])

# 3. A clay pot in the courtyard, but the water is too low. Can you guess?
pics["03"] = scene(courtyard("h3") + [
    matka(360, 560, 1.4, level=0.22),
    crow(330, 320, 1.0, mood="sad"),
    word(470, 210, "?", "#ffffff", 64),
    m(150, 595, 1.05, "thinking", arms="hold"),
])

# 4. Tip the pot? Dagmag, dagmag! "Ruko!"
pics["04"] = scene(courtyard("h4") + [
    matka(360, 560, 1.4, level=0.22, tilt=14),
    '<path d="M450,360 q14,10 0,20 M462,330 q18,14 0,28 M270,360 q-14,10 0,20" fill="none" stroke="#5a2a10" stroke-width="4" stroke-linecap="round"/>',
    crow(500, 590, 0.9, wings="up", flip=True),
    word(300, 150, "रुको!", "#ffffff", 56, "#9a2a3a"),
    m(170, 595, 1.05, "scared", arms="cheeks"),
])

# 5. A deep breath; lots of little pebbles on the ground
pics["05"] = scene(courtyard("h5") + [
    matka(470, 560, 1.2, level=0.22),
    STONES,
    crow(300, 600, 1.0),
    m(130, 595, 1.05, "thinking", arms="down"),
])

# 6. Tap! The first pebbles go in, and the water creeps up
pics["06"] = scene(courtyard("h6") + [
    matka(380, 560, 1.4, level=0.4, pebbles=3),
    crow(330, 300, 1.0, holding=PEB),
    '<path d="M396,250 v24" stroke="#5a2a10" stroke-width="3" stroke-dasharray="4 5"/>',
    word(440, 200, "टप!", "#ffffff", 50),
    word(160, 160, "एक, दो, तीन...", "#ffd23f", 34),
    m(150, 595, 1.05, "curious", arms="point"),
])

# 7. Kalu is tired. "Haar mat maano! We'll do it together."
pics["07"] = scene(courtyard("h7") + [
    matka(400, 560, 1.3, level=0.55, pebbles=6),
    pebbles([(520, 580), (560, 570)], 9),
    crow(520, 600, 0.9, mood="sad", flip=True),
    m(200, 595, 1.05, "determined", arms="up", holding=PEB),
])

# 8. Eight, nine, ten! Gat-gat-gat: a cool drink at last
pics["08"] = scene(courtyard("h8") + [
    matka(380, 560, 1.4, level=0.95, pebbles=10),
    crow(330, 320, 1.0, wings="up"),
    word(470, 210, "गट-गट-गट!", "#ffffff", 40),
    word(160, 160, "आठ, नौ, दस!", "#ffd23f", 38),
    m(150, 595, 1.05, "joy", arms="up"),
])

# 9. Thirsty friends arrive, but Kalu covers the pot: "It's MY water!"
pics["09"] = scene(courtyard("h9") + [
    matka(330, 560, 1.4, level=0.9, pebbles=10),
    crow(300, 330, 1.1, wings="up"),
    word(330, 160, "यह मेरा पानी है!", "#ffffff", 36),
    squirrel(480, 595, 1.0, "sad", flip=True),
    sparrow(565, 598, 0.75, flip=True, mood="sad"),
    m(120, 595, 1.0, "cross", arms="hips"),
])

# 10. Sharing: leaf cups of water for everyone
pics["10"] = scene(courtyard("h10") + [
    matka(300, 560, 1.2, level=0.6, pebbles=10),
    crow(300, 350, 1.0),
    leaf_cup(450, 590, 1.0), squirrel(480, 590, 0.9, "laugh", flip=True),
    leaf_cup(530, 510, 0.7), sparrow(560, 510, 0.7, flip=True),
    m(130, 595, 1.05, "proud", arms="hold", holding=leaf_cup(0, 14, 0.7)),
])

# 11. Gad-gad! The rain comes, the pond fills, everyone dances. Chhapaak!
pics["11"] = scene([sky("grey", "h11"),
    cloud(150, 90, 0.8, "happy", cid="c11a"), cloud(450, 80, 0.9, "happy", cid="c11b"),
    hill("#7fc07a", 470, 40),
    pond(380, 540, 190, 46),
    rain([(60, 200), (140, 250), (230, 210), (320, 260), (400, 220), (480, 270), (560, 210), (100, 330), (270, 330), (450, 340), (540, 320)]),
    word(380, 420, "छपाक!", "#ffffff", 46, "#2a3a6a"),
    crow(320, 520, 0.8, wings="up"),
    squirrel(470, 540, 0.8, "laugh", flip=True),
    sparrow(540, 500, 0.6, wings="up", flip=True),
    m(130, 595, 1.05, "laugh", arms="up"),
])

# 12. Home: a glass of water, rain on the window, sweet sleep
pics["12"] = scene([bedroom("#2b2a5a"),
    window_frame(70, 80, 200, 160, sky("grey", "w12") + rain([(100, 110), (150, 150), (200, 100), (240, 170), (120, 200), (210, 220)], 5)),
    '<rect x="520" y="380" width="26" height="40" rx="4" fill="#d8f1ff" opacity="0.8"/><rect x="520" y="396" width="26" height="24" rx="3" fill="#5aa8e0" opacity="0.8"/>',
    mehar_in_bed(360, 470, 0.85, blanket="#ffd27a"),
    zzz(440, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
