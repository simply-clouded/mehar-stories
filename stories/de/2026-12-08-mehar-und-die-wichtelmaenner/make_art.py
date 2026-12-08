"""Draws the pictures for "Mehar und die Wichtelmänner". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "dress"   # her red pinafore with the white collar: a cosy visit inside an old fairy-tale book
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#4a2a14"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def midnight():
    """Darken the workshop for night scenes, leaving the candle light."""
    return '<rect width="600" height="600" fill="#0d1030" opacity="0.45"/>'


def curtain(x, w=150):
    return (f'<rect x="{x}" y="40" width="{w}" height="440" fill="#5a7a3a"/>'
            + "".join(f'<path d="M{x + i}, 40 V480" stroke="#3f5a28" stroke-width="5" opacity="0.6"/>' for i in range(20, w, 32))
            + f'<rect x="{x - 10}" y="30" width="{w + 20}" height="14" rx="6" fill="#6e4628"/>')


def tiny_jacket(x, y, s=1, color="#d42f3c"):
    return g(f'<path d="M-16,-20 L16,-20 L26,-8 L20,-2 L16,-8 L16,18 L-16,18 L-16,-8 L-20,-2 L-26,-8 Z" fill="{color}"/>'
             '<circle cx="0" cy="-6" r="2" fill="#ffd23f"/><circle cx="0" cy="6" r="2" fill="#ffd23f"/>', x, y, s)


def tiny_cap(x, y, s=1, color="#3f8a4a"):
    return g(f'<path d="M-16,0 Q0,-6 16,0 L2,-34 Z" fill="{color}"/><circle cx="2" cy="-35" r="4" fill="#ffffff"/>', x, y, s)


def note(x, y):
    return (f'<g transform="rotate(-6 {x} {y})"><rect x="{x - 34}" y="{y - 22}" width="68" height="44" rx="3" fill="#fffdf2" stroke="#d6c6a8" stroke-width="2"/>'
            f'<path d="M{x - 24},{y - 8} h44 M{x - 24},{y + 2} h36 M{x - 24},{y + 12} h40" stroke="#8a7a6a" stroke-width="2.4" stroke-linecap="round"/></g>')


TOP = 432   # table top of the workbench at y=560, s=1 (560 - 128)

pics = {}

pics["cover"] = scene([workshop("c0"),
    candle(110, TOP, 0.9),
    workbench(300, 560, 1.0, items=False),
    shoe(220, TOP, 0.8), shoe(390, TOP, 0.8, "#3a2a6a", flip=True),
    wichtel(280, TOP, 0.9, "laugh", "new", arms="up"),
    wichtel(340, TOP, 0.9, "laugh", "new", cap="#3f7be8", arms="up", flip=True),
    music_notes([(250, 250), (380, 230)], "#fff3a8"),
    word(300, 150, "Die Wichtelmänner", "#fff3a8", 46),
    m(520, 600, 0.8, "joy", arms="wave"),
])

# 1. Mehar taps the glowing window in her fairy-tale book: HUSCH!
pics["01"] = scene([bedroom("#3b3770", "#5a4636"),
    story_book(300, 470, 1.2, glow=True, cover="#9e1f2b",
               pip=cottage(-70, 40, 0.45) + snowfall([(-110, -20), (-40, -30), (-80, 0)], ("star",), 5)),
    sparkles([(220, 330), (300, 300), (380, 330), (250, 280), (350, 270)], "#fff3a8", 4),
    word(300, 140, "HUSCH!", "#ffffff", 60),
    m(480, 600, 0.8, "amazed", arms="point", flip=True),
])

# 2. Old Hans sighs: leather for only one more pair of shoes
pics["02"] = scene([workshop("s2", night=False),
    workbench(330, 560, 1.0),
    shoe(330, TOP, 0.9, done=False),
    shoemaker(220, 600, 0.75, "sad", arms="hold"),
    m(500, 600, 0.85, "sad", arms="down"),
])

# 3. Hans yawns off to bed; Mehar snuggles on the bench by the stove
pics["03"] = scene([workshop("s3"), midnight(),
    candle(470, TOP, 0.9),
    workbench(380, 560, 1.0, items=False),
    shoe(330, TOP, 0.8, done=False), shoe(400, TOP, 0.6, "#8a4a2a", done=False),
    '<rect x="30" y="470" width="190" height="30" rx="8" fill="#8a5a34"/><rect x="40" y="500" width="16" height="80" fill="#6e4628"/><rect x="194" y="500" width="16" height="80" fill="#6e4628"/>',
    m(120, 560, 0.75, "sleepy", arms="down", legs=False),
    zzz(170, 350),
])

# 4. Morning: finished shoes, stitch by stitch! Who made them?
pics["04"] = scene([workshop("s4", night=False),
    workbench(300, 560, 1.0, items=False),
    shoe(250, TOP, 0.95), shoe(350, TOP, 0.95, flip=True),
    sparkles([(220, 360), (300, 340), (380, 360)], "#fff3a8", 5),
    word(300, 150, "Was glaubst du?", "#fff3a8", 40),
    shoemaker(90, 600, 0.65, "surprised", arms="up"),
    m(510, 600, 0.85, "surprised", arms="cheeks"),
])

# 5. Coins, leather for two pairs, and again done by morning; "tonight we watch"
pics["05"] = scene([workshop("s5", night=False),
    workbench(320, 560, 1.0, items=False),
    shoe(230, TOP, 0.75), shoe(300, TOP, 0.75, flip=True), shoe(370, TOP, 0.75, "#3a2a6a"), shoe(440, TOP, 0.75, "#3a2a6a", flip=True),
    gold_coins(120, 590, 0.8),
    shoemaker(200, 600, 0.6, "laugh", arms="hold"),
    word(300, 150, "Psst...", "#ffffff", 44),
    m(520, 600, 0.85, "cheeky", arms="point", flip=True),
])

# 6. Midnight: behind the curtain; two tiny elves hammer and sew
pics["06"] = scene([workshop("s6"), midnight(),
    candle(440, TOP, 0.9),
    workbench(370, 560, 1.0, items=False),
    shoe(330, TOP, 0.7, done=False),
    wichtel(290, TOP, 1.1, "happy", arms="hammer"),
    wichtel(390, TOP, 1.1, "happy", arms="hammer", flip=True),
    word(360, 180, "Stich, stich, klopf, klopf!", "#fff3a8", 32),
    curtain(0, 150),
    m(150, 600, 0.8, "amazed", arms="cheeks"),
])

# 7. HATSCHI! the elves freeze
pics["07"] = scene([workshop("s7"), midnight(),
    candle(470, TOP, 0.9),
    workbench(380, 560, 1.0, items=False),
    wichtel(320, TOP, 1.1, "surprised", arms="up"),
    wichtel(420, TOP, 1.1, "surprised", flip=True),
    word(330, 190, "HATSCHI!", "#ffffff", 60),
    curtain(0, 150),
    m(150, 600, 0.8, "worried", arms="cheeks"),
])

# 8. A closer look: thin torn shirts, bare feet, shivering
pics["08"] = scene([workshop("s8"), midnight(),
    candle(500, 520, 1.1),
    '<rect x="0" y="520" width="600" height="80" fill="#a0683e"/><rect y="520" width="600" height="10" fill="#7a4e2e"/>',
    wichtel(290, 540, 1.6, "cold"),
    wichtel(420, 540, 1.6, "cold", flip=True),
    snowfall([(450, 100), (500, 140), (520, 90)], ("star",), 5),
    word(300, 110, "brrr...", "#bfe3ff", 44, "#1d3f6e"),
    m(110, 600, 0.95, "sad", arms="hold"),
])

# 9. Sewing thank-you clothes; Hans makes the tiniest shoes of his life
pics["09"] = scene([workshop("s9", night=False),
    workbench(300, 560, 1.0, items=False),
    tiny_jacket(220, 414, 1.1), tiny_jacket(270, 414, 1.1),
    tiny_cap(320, TOP, 1.0), tiny_cap(355, TOP, 1.0, "#d42f3c"),
    shoe(405, TOP, 0.3), shoe(430, TOP, 0.3, flip=True),
    word(300, 150, "Danke!", "#fff3a8", 52),
    shoemaker(530, 600, 0.65, "laugh", arms="hold"),
    m(90, 600, 0.85, "determined", arms="hold"),
])

# 10. Tipp and Topp put everything on and dance on the table
pics["10"] = scene([workshop("s10"), midnight(),
    candle(500, TOP, 0.9),
    workbench(320, 560, 1.0, items=False),
    wichtel(270, TOP, 1.1, "laugh", "new", arms="up"),
    wichtel(380, TOP, 1.1, "laugh", "new", cap="#3f7be8", arms="up", flip=True),
    music_notes([(200, 250), (440, 230), (320, 200)], "#fff3a8"),
    word(320, 140, "Warm und fein!", "#fff3a8", 42),
    curtain(-90, 150),
    m(90, 600, 0.75, "laugh", arms="cheeks"),
])

# 11. They wave goodbye through the window into the snow; a little note
pics["11"] = scene([workshop("s11"), midnight(),
    wichtel(450, 200, 0.6, "laugh", "new", arms="up"),
    wichtel(510, 200, 0.6, "laugh", "new", cap="#3f7be8", arms="up", flip=True),
    workbench(300, 560, 1.0, items=False),
    note(300, 410), candle(180, TOP, 0.8),
    shoemaker(80, 600, 0.6, "happy", arms="down"),
    m(450, 600, 0.85, "happy", arms="wave"),
])

# 12. Back in bed; a tiny red shoe beside her pillow
pics["12"] = scene([bedroom("#3b3770", "#5a4636"),
    window_frame(330, 70, 230, 210, sky("night", "w12")
                 + snowfall([(370, 110), (430, 150), (500, 100), (530, 190), (400, 230)], ("star", "lumpy"), 7)),
    mehar_in_bed(260, 470, 1.0, friend=shoe(150, -24, 0.45, "#d42f3c")),
    zzz(400, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
