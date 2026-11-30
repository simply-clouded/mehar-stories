"""Draws the pictures for "Mehar and the Moonbeam Train". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "astronaut"   # her white space suit for a ride across the night sky (pyjamas at home)
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
DOTS = [(40, 40), (150, 90), (240, 30), (350, 110), (430, 40), (520, 160), (60, 170), (570, 60), (300, 200), (120, 260)]


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "space")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffe680", size=46):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="#1b1d4a" stroke-width="6" paint-order="stroke">{text}</text>')


def puff(x, y, s=1, color="#ffffff", op=0.85):
    return g(f'<g fill="{color}" opacity="{op}"><circle cx="-40" cy="0" r="26"/><circle cx="-10" cy="-16" r="34"/>'
             f'<circle cx="28" cy="-6" r="28"/><rect x="-66" y="0" width="122" height="22" rx="11"/></g>', x, y, s)


def night(gid, stars=True):
    out = [sky("night", gid)]
    if stars:
        out.append(sparkles(DOTS, "#ffffff", 2))
    return out


def inside_tunnel(lit=0.0):
    """The inside of the Dark Tunnel; lit (0-1) brightens it."""
    return ('<rect width="600" height="600" fill="#0e1030"/>'
            '<path d="M-40,600 V150 C80,10 520,10 640,150 V600 Z" fill="#1b1d4a"/>'
            '<path d="M40,600 V210 C140,90 460,90 560,210 V600 Z" fill="#12143a"/>'
            + (f'<rect width="600" height="600" fill="#3a8a4a" opacity="{lit}"/>' if lit else ""))


def glowing(points, s=0.5):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{14*s/0.5:.0f}" fill="#c8ff6a" opacity="0.5"/><circle cx="{x}" cy="{y}" r="{6*s/0.5:.0f}" fill="#f6ffc8"/>' for x, y in points)


pip = lambda mood: star_friend(66, -112, 0.52, mood)   # Pip in the engine's window

pics = {}

pics["cover"] = scene(night("sky-c") + [moon(500, 120, 60, "happy"),
    puff(110, 380, 1.1), puff(480, 400, 0.9),
    moonbeam(500, 120, 260, 470, 40, 520),
    moon_track(470),
    moon_train(300, 470, 0.95, driver=pip("happy")),
    m(190, 590, 0.95, "joy", arms="wave"),
    dream_bubble(140, 250, 22, "star"), dream_bubble(420, 250, 26, "puppy"), dream_bubble(330, 190, 18, "heart"),
])

# 1. A train at the window
outside = sky("night", "w1") + sparkles([(360, 90), (420, 120), (520, 80)], "#ffffff", 2) + moonbeam(560, 60, 420, 260, 20, 180) \
    + moon_train(470, 236, 0.42, driver=pip("happy"), bubbles=("star", "heart", "", ""))
pics["01"] = scene([bedroom("#3b3770"), window_frame(320, 60, 250, 200, outside),
    star_friend(250, 150, 0.6, "happy"),
    word(220, 260, "Toot-toot!", "#ffe680", 40),
    mehar(150, 590, 1.05, mood="amazed", outfit="pyjama", arms="cheeks"),
])

# 2. Pip and the dream bubbles
pics["02"] = scene(night("sky-2") + [
    puff(120, 300, 1.0), puff(500, 260, 0.8),
    moon_track(500),
    moon_train(330, 500, 1.05, driver=pip("happy"), bubbles=("puppy", "pancake", "wings", "heart")),
    dream_bubble(160, 170, 30, "pancake"), dream_bubble(270, 120, 26, "puppy"), dream_bubble(380, 180, 30, "wings"),
    m(90, 590, 0.85, "curious", arms="point"),
])

# 3. Chanda Mama's station
pics["03"] = scene([sky("dusk", "sky-3"), sparkles(DOTS[:6], "#ffffff", 2),
    moon(430, 190, 95, "happy"),
    puff(120, 250, 1.2), puff(250, 330, 0.8),
    owl(90, 170, 0.45, wings="up"), owl(190, 120, 0.35, wings="up"),
    '<rect x="0" y="470" width="600" height="130" fill="#e9e2ff" opacity="0.5"/>',
    puff(80, 520, 1.4, op=1), puff(520, 530, 1.3, op=1),
    moon_track(460),
    moon_train(330, 460, 0.85, driver=pip("happy"), bubbles=("star", "puppy", "heart", "pancake")),
    m(120, 590, 0.8, "joy", arms="up"),
])

# 4. The Dark Tunnel: SCREECH!
pics["04"] = scene(night("sky-4") + [
    tunnel(430, 520, 1.0),
    moon_track(520),
    moon_train(-10, 520, 0.85, driver=pip("scared"), bubbles=("star", "heart", "puppy", "wings")),
    star_friend(310, 250, 0.75, "scared"),
    word(310, 150, "SCREECH!", "#ffffff", 46),
    m(110, 600, 0.75, "worried", arms="cheeks"),
])

# 5. Let's be brave together
flicker = "".join(f'<g opacity="{op}">{dream_bubble(bx, by, 22, k)}</g>' for bx, by, k, op in
                  ((120, 170, "puppy", 0.8), (470, 160, "pancake", 0.35), (520, 260, "heart", 0.7), (80, 290, "wings", 0.3)))
pics["05"] = scene(night("sky-5") + [
    tunnel(300, 640, 1.4),
    flicker,
    star_friend(400, 400, 0.85, "sad"),
    m(220, 590, 1.05, "determined", arms="hold"),
])

# 6. WHOOSH! The lantern blows out
pics["06"] = scene([inside_tunnel(),
    '<path d="M600,180 C520,190 470,150 420,170 M600,240 C500,250 450,210 380,230 M600,300 C520,300 480,280 440,290" fill="none" stroke="#5a5d9e" stroke-width="6" stroke-linecap="round"/>',
    word(420, 140, "WHOOSH!", "#c9d6ea", 46),
    '<path d="M268,430 q-10,-20 4,-36 q14,-16 0,-34" fill="none" stroke="#8a8ccc" stroke-width="4" stroke-linecap="round" opacity="0.7"/>',
    star_friend(450, 400, 0.7, "scared"),
    m(220, 590, 1.05, "scared", arms="hold", holding=lantern(color="#6b6e9a")),
    '<rect width="600" height="600" fill="#05061a" opacity="0.35"/>',
])

# 7. Mehar sings
notes = "".join(f'<text x="{nx}" y="{ny}" font-size="{ns}" fill="#ffe680" font-family="{FONT}" font-weight="800">♪</text>'
                for nx, ny, ns in ((320, 260, 44), (380, 200, 36), (450, 250, 40), (300, 170, 30)))
pics["07"] = scene([inside_tunnel(),
    '<circle cx="220" cy="440" r="160" fill="#ffffff" opacity="0.05"/>',
    notes,
    word(300, 110, "Chug along, chug along...", "#ffe680", 32),
    star_friend(470, 420, 0.7, "sad"),
    m(220, 590, 1.05, "determined", mouth="open", arms="up"),
])

# 8. Blink, blink! Can you guess?
pics["08"] = scene([inside_tunnel(),
    glowing([(100, 250), (160, 200), (470, 220), (520, 290), (300, 150), (60, 380), (540, 400), (230, 120), (390, 140), (110, 470), (500, 480), (420, 300)]),
    word(300, 330, "?", "#e8ff7a", 90),
    word(160, 110, "Blink!", "#e8ff7a", 34), word(460, 120, "Blink, blink!", "#e8ff7a", 34),
    star_friend(470, 460, 0.6, "happy"),
    m(200, 590, 1.05, "amazed", arms="cheeks"),
])

# 9. Glow-worms!
worms = "".join(glow_worm(wx, wy, ws, md, flip=fl) for wx, wy, ws, md, fl in
                ((90, 250, 0.9, "laugh", False), (200, 160, 0.8, "happy", False), (420, 160, 0.8, "laugh", True),
                 (520, 260, 0.9, "happy", True), (60, 410, 0.9, "happy", False), (540, 420, 0.9, "laugh", True), (310, 110, 0.7, "happy", False)))
pics["09"] = scene([inside_tunnel(0.12),
    sparkles([(150, 300), (250, 220), (350, 240), (450, 330), (120, 330), (480, 200), (380, 380), (200, 380)], "#f0ffb0", 3),
    worms,
    star_friend(430, 460, 0.65, "laugh"),
    m(220, 590, 1.05, "laugh", arms="up"),
])

# 10. Out of the tunnel, the dreams fly
pics["10"] = scene([sky("dusk", "sky-10"), sparkles(DOTS[:7], "#ffffff", 2),
    tunnel(40, 380, 0.7),
    glowing([(30, 260), (70, 250), (-10, 300)], 0.4),
    moon_track(380),
    m(285, 352, 0.6, "joy", arms="wave", legs=False),
    moon_train(330, 380, 0.75, driver=pip("laugh"), bubbles=("", "", "", "")),
    hill("#2f4f7f", 520, 40, back="#3b5f8f"),
    cottage(110, 560, 0.5, snow=False), cottage(300, 545, 0.45, wall="#f6d9b0", roof="#5a8ad8", snow=False), cottage(490, 560, 0.5, roof="#4cbf6b", snow=False),
    dream_bubble(130, 450, 20, "puppy"), dream_bubble(300, 430, 20, "wings"), dream_bubble(470, 440, 20, "pancake"),
    dream_bubble(220, 220, 22, "heart"), dream_bubble(420, 200, 22, "star"),
    word(300, 150, "Pop, pop, pop!", "#ffffff", 40),
])

# 11. Home, and a pancake dream
outside11 = sky("night", "w11") + sparkles([(360, 90), (420, 130), (520, 80)], "#ffffff", 2) \
    + moon_train(520, 200, 0.3, driver=pip("happy"), bubbles=None) + moon(380, 110, 30, "sleepy")
pics["11"] = scene([bedroom(), window_frame(330, 60, 230, 170, outside11),
    star_friend(250, 150, 0.45, "sleepy"),
    mehar_in_bed(260, 460, 1.0, blanket="#7f8cff"),
    dream_bubble(130, 300, 34, "pancake"),
    zzz(330, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
