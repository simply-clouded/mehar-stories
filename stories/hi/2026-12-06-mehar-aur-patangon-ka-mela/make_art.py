"""Draws the pictures for "मेहर और पतंगों का मेला". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "kurta"   # her red festive kurta: Sankranti, the kite festival
FONT = "&apos;Baloo 2&apos;, &apos;Noto Sans Devanagari&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
LAALI = ("#ef5350", "#ffd23f")      # Mehar's red kite
AASMAANI = ("#3f7be8", "#1f3f8a")   # the big blue kite
PEELI = ("#ffd23f", "#ff9a3d")
MUNNI = ("#ff8fb1", "#c2185b")
HARIYAL = ("#4cbf6b", "#2f7a45")
RAINBOW = ["#ef5350", "#ff9a3d", "#ffd23f", "#4cbf6b", "#3f7be8", "#9b6ef3"]


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffd23f", size=46, edge="#5a2a10"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def k(x, y, s, colors, mood="happy", **kw):
    return kite_friend(x, y, s * 1.2, colors[0], colors[1], mood, **kw)


def hand(x, y, s, arms="up"):
    """Where Mehar's right hand is (feet at x, y), to tie a kite string to it."""
    hx, hy = {"up": (46, -148), "wave": (46, -146), "down": (34, -62)}[arms]
    return (x + hx * s, y + hy * s)


def rooftop():
    houses = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{600 - y}" fill="#4a3a6a"/>'
                     f'<rect x="{x + 14}" y="{y + 20}" width="14" height="18" fill="#ffd27a"/>'
                     for x, y, w in ((0, 380, 90), (100, 350, 80), (420, 360, 100), (530, 390, 80)))
    return (houses + '<rect y="500" width="600" height="100" fill="#c98a6a"/>'
            '<rect y="480" width="600" height="24" fill="#e0a882"/><rect y="500" width="600" height="6" fill="#00000022"/>')


def notes(points, color="#ffffff"):
    return "".join(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="7" ry="5.5" fill="{color}" transform="rotate(-20)"/>'
                   f'<path d="M6,-2 V-28 l12,5" fill="none" stroke="{color}" stroke-width="3"/></g>' for x, y in points)


def long_string(points, colors=RAINBOW):
    """A string knotted together from many coloured pieces."""
    out = []
    for i in range(len(points) - 1):
        (x1, y1), (x2, y2) = points[i], points[i + 1]
        out.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{colors[i % len(colors)]}" stroke-width="5" stroke-linecap="round"/>')
        if i:
            out.append(f'<circle cx="{x1}" cy="{y1}" r="6" fill="{colors[(i - 1) % len(colors)]}" stroke="#ffffff" stroke-width="2"/>')
    return "".join(out)


pics = {}

pics["cover"] = scene([sky("dusk", "s0"), cloud_land(480, gid="cl0"),
    k(470, 150, 0.9, AASMAANI, "laugh", angle=10),
    k(120, 170, 0.6, PEELI, "happy", angle=-12), k(330, 110, 0.55, MUNNI, "laugh"),
    k(300, 290, 0.7, LAALI, "laugh", string=hand(160, 595, 1.0)),
    word(400, 470, "पतंगों का मेला", "#ffd23f", 44),
    m(160, 595, 1.0, "joy", arms="up"),
])

# 1. Sankranti evening on the roof; Laali tugs, and Mehar flies up
pics["01"] = scene([sky("dusk", "s1"), rooftop(),
    k(90, 160, 0.4, PEELI, angle=-10), k(530, 200, 0.35, HARIYAL, angle=14),
    k(380, 150, 0.8, LAALI, "laugh", string=hand(300, 430, 0.95)),
    '<path d="M250,470 q-14,20 0,40 M350,470 q14,20 0,40" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>',
    word(170, 300, "अरे-अरे-अरे!", "#ffffff", 40),
    m(300, 430, 0.95, "surprised", arms="up"),
])

# 2. A soft cloud full of kites with faces: welcome to the kite fair!
pics["02"] = scene([sky("day", "s2"), cloud_land(470, gid="cl2"),
    k(450, 290, 0.85, PEELI, "laugh"),
    k(330, 140, 0.55, MUNNI, angle=-10), k(530, 130, 0.5, HARIYAL, angle=12),
    k(110, 150, 0.6, LAALI, "happy", string=hand(200, 595, 1.0, "down")),
    word(420, 470, "स्वागत है!", "#ffffff", 40),
    m(200, 595, 1.0, "amazed", arms="cheeks"),
])

# 3. Kites dance in a circle; everyone sings "udi-udi, patang udi!"
pics["03"] = scene([sky("day", "s3"), cloud_land(470, gid="cl3"),
    k(300, 150, 0.6, PEELI, "laugh", angle=-15), k(460, 200, 0.6, MUNNI, "laugh", angle=15),
    k(520, 340, 0.55, HARIYAL, "laugh", angle=30), k(110, 260, 0.6, LAALI, "laugh", angle=-25),
    '<ellipse cx="320" cy="260" rx="200" ry="110" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="6 12" opacity="0.8"/>',
    notes([(220, 330), (390, 320), (330, 230)]),
    word(470, 460, "उड़ी-उड़ी!", "#ffd23f", 44),
    m(300, 595, 1.0, "joy", arms="up"),
])

# 4. Big blue Aasmaani cuts the little kites' strings. Sarr! Sarr!
pics["04"] = scene([sky("day", "s4"), cloud_land(480, gid="cl4"),
    k(420, 200, 1.4, AASMAANI, "cross", string=(600, 480)),
    k(150, 170, 0.5, PEELI, "surprised", cut=True, angle=-30),
    k(250, 300, 0.5, MUNNI, "surprised", cut=True, angle=25),
    '<path d="M300,190 l30,-20 M310,215 l40,-6" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
    word(250, 430, "सर्र! सर्र!", "#ffffff", 46, "#1f3f8a"),
    m(110, 595, 0.95, "scared", arms="cheeks"),
])

# 5. The little kites spin down; Mehar catches Munni: "That's not fair!"
pics["05"] = scene([sky("day", "s5"), cloud_land(480, gid="cl5"),
    k(470, 140, 0.9, AASMAANI, "laugh"),
    k(140, 200, 0.45, PEELI, "sad", cut=True, angle=60),
    k(520, 360, 0.45, HARIYAL, "sad", cut=True, angle=-50),
    '<path d="M110,140 a40,40 0 1 0 60,0 M490,300 a40,40 0 1 1 60,0" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="5 8" opacity="0.8"/>',
    k(340, 420, 0.55, MUNNI, "sad", cut=True, angle=-20),
    word(300, 300, "यह ठीक नहीं!", "#ffffff", 40, "#9a2a3a"),
    m(240, 595, 1.0, "cross", arms="hips"),
])

# 6. Aasmaani flies higher and higher, all alone. What happened next?
pics["06"] = scene([sky("dusk", "s6"), star(80, 60, 6), star(220, 40, 5), star(400, 80, 6), star(560, 40, 5),
    cloud_land(500, gid="cl6"),
    k(450, 150, 0.6, AASMAANI, "laugh", angle=8),
    '<path d="M450,300 q-30,60 10,120 q30,40 -10,90" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.8"/>',
    word(250, 300, "?", "#ffffff", 70),
    k(560, 470, 0.4, MUNNI, "sad"),
    m(160, 595, 1.0, "thinking", arms="hold"),
])

# 7. Zoom! A gust tangles Aasmaani's string around a star. "Help!"
pics["07"] = scene([sky("night", "s7"), cloud_land(510, gid="cl7"),
    star(420, 110, 40, face=True),
    '<path d="M400,140 c40,30 60,-10 30,-30 c-30,-20 -50,30 -10,40 c30,6 40,-20 20,-30" fill="none" stroke="#ffffff" stroke-width="2.5"/>',
    k(330, 210, 0.85, AASMAANI, "sad", angle=-20),
    gust(60, 160, 1.0), gust(80, 250, 0.8),
    word(220, 130, "ज़ूऊऊम!", "#ffffff", 40, "#1f3f8a"),
    word(470, 280, "बचाओ!", "#ffd23f", 40),
    m(200, 595, 1.0, "worried", arms="cheeks"),
])

# 8. Mehar jumps, but he's too high. Then her eyes light up: an idea!
pics["08"] = scene([sky("night", "s8"), cloud_land(510, gid="cl8"),
    star(420, 110, 40, face=True),
    '<path d="M400,140 c40,30 60,-10 30,-30 c-30,-20 -50,30 -10,40 c30,6 40,-20 20,-30" fill="none" stroke="#ffffff" stroke-width="2.5"/>',
    k(330, 210, 0.85, AASMAANI, "sad", angle=-20),
    '<path d="M330,320 v40" stroke="#ffffff" stroke-width="3" stroke-dasharray="4 6"/>',
    sparkles([(120, 300), (180, 280), (150, 340)], "#ffe680", 5), word(150, 330, "!", "#ffd23f", 70),
    k(520, 440, 0.4, PEELI), k(560, 330, 0.35, HARIYAL),
    m(250, 560, 1.0, "determined", arms="up"),
])

# 9. "But he cut our strings!" They knot all their strings into one
pics["09"] = scene([sky("night", "s9"), cloud_land(500, gid="cl9"),
    k(90, 220, 0.5, PEELI, angle=-10), k(220, 160, 0.5, MUNNI, "cross"), k(380, 170, 0.5, HARIYAL, angle=10),
    k(520, 240, 0.5, LAALI, angle=14),
    long_string([(60, 440), (150, 420), (240, 445), (330, 418), (420, 440), (510, 420), (580, 440)]),
    word(300, 330, "गाँठ!", "#ffffff", 40),
    m(300, 595, 1.0, "happy", arms="hold"),
])

# 10. "Ek, do, teen... pull!" Aasmaani comes free and says sorry
pics["10"] = scene([sky("night", "s10"), cloud_land(500, gid="cl10"), star(480, 100, 30, face=True),
    k(380, 300, 0.8, AASMAANI, "sad", angle=30),
    long_string([(360, 380), (300, 430), (240, 470)]),
    k(120, 190, 0.45, PEELI, "happy"), k(240, 130, 0.45, MUNNI, "happy"), k(540, 400, 0.45, HARIYAL),
    word(470, 210, "माफ़ करो", "#ffffff", 36),
    m(200, 595, 1.0, "proud", arms="up"),
])

# 11. All the kites fly together like a long rainbow tail
pics["11"] = scene([sky("dusk", "s11"), moon(80, 90, 40),
    cloud_land(500, gid="cl11"),
    *[k(90 + i * 80, 330 - i * 40, 0.45 + (0.25 if i == 5 else 0), c, "laugh", angle=-20)
      for i, c in enumerate((PEELI, MUNNI, HARIYAL, ("#9b6ef3", "#5b3aa8"), LAALI, AASMAANI))],
    word(300, 460, "साथ-साथ!", "#ffd23f", 44),
    m(110, 595, 1.0, "laugh", arms="wave"),
])

# 12. Home in bed; Chanda Mama smiles through the window
pics["12"] = scene([bedroom("#2e2a5e", "#4a3a30"),
    window_frame(330, 70, 230, 210, sky("night", "w12") + moon(450, 150, 42, mood="happy") + star(380, 110, 5) + star(530, 230, 4)),
    k(110, 220, 0.6, LAALI, "sleepy", angle=-10),
    mehar_in_bed(270, 470, 1.0),
    zzz(410, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
