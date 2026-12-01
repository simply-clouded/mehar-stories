"""Draws the pictures for "Mehar in der Sternenbäckerei". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "sweater"   # her cosy grey jumper with the lace band, for a warm bakery that smells of cinnamon
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hair", "bun")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffe680", size=46):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="#3a2a5a" stroke-width="6" paint-order="stroke">{text}</text>')


def baker_moon(cx, cy, r=70, mood="happy"):
    """Herr Mond with his baker's hat."""
    return moon(cx, cy, r, mood) + chef_hat(cx + r * 0.1, cy - r * 0.78, r / 60)


def ladder(x1, y1, x2, y2, w=50):
    """A glowing ladder made of moonlight from (x1, y1) down to (x2, y2)."""
    import math as _m
    dx, dy = x2 - x1, y2 - y1
    L = _m.hypot(dx, dy)
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    rails = (f'<path d="M{x1+nx:.0f},{y1+ny:.0f} L{x2+nx:.0f},{y2+ny:.0f} M{x1-nx:.0f},{y1-ny:.0f} L{x2-nx:.0f},{y2-ny:.0f}" '
             f'stroke="#fff3c4" stroke-width="8" stroke-linecap="round"/>')
    rungs = "".join(f'<path d="M{x1 + dx*t + nx:.0f},{y1 + dy*t + ny:.0f} L{x1 + dx*t - nx:.0f},{y1 + dy*t - ny:.0f}" stroke="#fff3c4" stroke-width="6" stroke-linecap="round"/>'
                    for t in [i / 9 for i in range(1, 9)])
    glow = f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#fff3c4" stroke-width="{w + 40}" stroke-linecap="round" opacity="0.12"/>'
    return glow + rails + rungs


def bakery(outside_stars=False, gid="bk"):
    """Inside the star bakery on the moon: creamy crater walls, a round window, a counter."""
    sky_in = sky("night", gid + "s") + (sparkles([(90, 90), (130, 140), (170, 100), (120, 60)], "#ffe680", 4) if outside_stars else "")
    craters = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f2dc9a"/>' for cx, cy, r in ((420, 80, 26), (540, 200, 18), (60, 300, 22), (500, 330, 14), (300, 60, 12)))
    shelf = ('<rect x="330" y="150" width="240" height="12" rx="4" fill="#a8774a"/>'
             + "".join(f'<rect x="{bx}" y="{110 - h}" width="34" height="{40 + h}" rx="8" fill="{c}"/>' for bx, h, c in ((350, 0, "#ffffff"), (396, 10, "#f6c9a0"), (442, -6, "#ffe0ea"), (490, 4, "#ffffff")))
             + '<text x="367" y="140" text-anchor="middle" font-size="14" fill="#8a7a66" font-family="Arial">Mehl</text>')
    return ('<rect width="600" height="600" fill="#fbecb8"/>' + craters
            + window_frame(40, 40, 180, 150, sky_in, frame="#e8c46a") + shelf
            + '<rect y="470" width="600" height="130" fill="#d9b06a"/><rect y="462" width="600" height="12" fill="#00000018"/>')


def counter(x=300, y=470, w=360):
    return (f'<rect x="{x - w/2}" y="{y - 90}" width="{w}" height="90" rx="6" fill="#b07a48"/>'
            f'<rect x="{x - w/2 - 10}" y="{y - 100}" width="{w + 20}" height="16" rx="6" fill="#d9a46a"/>'
            f'<rect x="{x - w/2 + 20}" y="{y - 70}" width="{w/2 - 40}" height="50" rx="6" fill="#9a6236"/>'
            f'<rect x="{x + 20}" y="{y - 70}" width="{w/2 - 40}" height="50" rx="6" fill="#9a6236"/>')


def notes(points, color="#7f5af0"):
    return "".join(f'<text x="{nx}" y="{ny}" font-size="{ns}" fill="{color}" font-family="{FONT}" font-weight="800">♪</text>' for nx, ny, ns in points)


def falling_star(x, y, angle=20):
    return g(f'<g transform="rotate({angle})"><path d="{star_path(0, 0, 18, inner=0.5)}" fill="#f4ead0" stroke="#e3d3ac" stroke-width="3" stroke-linejoin="round" transform="scale(1.1 0.7)"/></g>'
             '<path d="M-6,-30 v-14 M8,-28 v-18 M20,-24 v-12" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.7"/>', x, y)


pics = {}

pics["cover"] = scene([bakery(True, "bc"),
    baker_moon(470, 250, 70, "happy"),
    counter(300, 560, 520),
    baking_tray(300, 455, 0.9, "gold"),
    dragon(110, 470, 0.7, "happy", fire=True),
    m(400, 600, 0.95, "joy", arms="wave"),
])

# 1. A ladder of moonlight
empty_sky = sky("night", "w1") + moon(130, 110, 26, "sleepy")
pics["01"] = scene([bedroom("#3b3770"),
    window_frame(300, 50, 260, 190, empty_sky),
    ladder(470, 0, 330, 520, 56),
    word(170, 190, "?", "#ffe680", 70),
    m(170, 590, 1.0, "amazed", arms="cheeks"),
])

# 2. Herr Mond's star bakery
pics["02"] = scene([bakery(False, "b2"),
    baker_moon(430, 300, 100, "happy"),
    counter(300, 560, 540),
    baking_tray(300, 455, 0.9, "raw"),
    m(150, 600, 1.0, "joy", arms="up"),
])

# 3. The oven is... a little dragon!
pics["03"] = scene([bakery(False, "b3"),
    dragon(330, 500, 1.25, "happy", fire=True),
    word(490, 480, "Fffff!", "#ff8a3d", 46),
    word(360, 200, "?", "#7f5af0", 70),
    m(120, 600, 1.0, "surprised", arms="cheeks"),
])

# 4. Pieks, pieks, pieks!
pics["04"] = scene([bakery(False, "b4"),
    counter(300, 560, 540),
    baking_tray(250, 455, 0.9, "raw"),
    hourglass(470, 460, 0.9, 1.0),
    dragon(520, 380, 0.55, "happy"),
    word(220, 260, "Pieks, pieks!", "#7f5af0", 42),
    m(90, 600, 0.95, "happy", arms="hold"),
])

# 5. Schnell, schnell! The sand is sooo slow
pics["05"] = scene([bakery(False, "b5"),
    owl(140, 160, 0.7, wings="up"),
    word(330, 250, "Schnell, schnell!", "#ffe680", 40),
    counter(300, 560, 540),
    hourglass(420, 460, 1.0, 0.6),
    dragon(540, 470, 0.6, "happy", fire=True),
    m(220, 600, 1.0, "cheeky", arms="point"),
])

# 6. Plumps! Soft pudding stars
pics["06"] = scene([bakery(False, "b6"),
    falling_star(110, 180, 30),
    word(150, 260, "Plumps!", "#ffffff", 44),
    counter(300, 560, 540),
    baking_tray(330, 455, 0.9, "pale"),
    dragon(530, 470, 0.6, "sad"),
    m(130, 600, 1.0, "worried", arms="cheeks"),
])

# 7. Gute Sterne brauchen Zeit
pics["07"] = scene([bakery(False, "b7"),
    baker_moon(400, 300, 110, "happy"),
    m(170, 600, 1.05, "sad", arms="hold"),
])

# 8. Eins, zwei, drei, Geduld ist mit dabei!
pics["08"] = scene([bakery(False, "b8"),
    notes(((200, 250, 44), (260, 200, 36), (340, 240, 40), (420, 190, 32))),
    counter(300, 560, 540),
    hourglass(300, 460, 1.0, 0.35),
    dragon(500, 470, 0.65, "laugh", fire=True),
    baker_moon(470, 150, 60, "happy"),
    m(140, 600, 1.0, "laugh", arms="up"),
])

# 9. Pling! Golden stars that stay up
pics["09"] = scene([bakery(True, "b9"),
    owl(260, 170, 0.55, wings="up"), star(320, 140, 14, "#ffd23f"),
    word(450, 280, "Pling!", "#ffd23f", 46),
    counter(300, 560, 540),
    baking_tray(360, 455, 0.9, "gold"),
    hourglass(170, 460, 0.8, 0.0),
    m(90, 600, 0.95, "proud", arms="hips"),
])

# 10. A shooting star!
moon_ground = '<path d="M0,470 Q160,430 320,460 T600,450 V600 H0 Z" fill="#f2dc9a"/>' + "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.35:.0f}" fill="#e0c47a"/>' for cx, cy, r in ((90, 520, 30), (420, 500, 22), (520, 560, 34)))
pics["10"] = scene([sky("night", "s10"),
    sparkles([(60, 80), (140, 200), (230, 70), (380, 120), (480, 60), (560, 180), (300, 230), (90, 300)], "#ffe680", 4),
    shooting_star(470, 170, 1.4, -25),
    word(330, 320, "Wuuusch!", "#ffffff", 46),
    moon_ground,
    dragon(470, 560, 0.7, "laugh"),
    m(200, 590, 1.05, "amazed", arms="up"),
])

# 11. Home, with a tiny star in her pocket
full_sky = sky("night", "w11") + sparkles([(320, 80), (360, 140), (420, 70), (470, 160), (520, 100), (540, 200), (380, 200)], "#ffe680", 4) \
    + shooting_star(500, 120, 0.5, -25)
pics["11"] = scene([bedroom("#3b3770"),
    window_frame(310, 50, 250, 190, full_sky),
    '<rect x="40" y="380" width="90" height="90" rx="6" fill="#8a5a3c"/>',
    '<circle cx="85" cy="360" r="34" fill="#ffe680" opacity="0.25"/>', star(85, 360, 16, "#ffd23f", face=True),
    mehar_in_bed(330, 460, 0.95, blanket="#e8a33a"),
    zzz(420, 320),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
