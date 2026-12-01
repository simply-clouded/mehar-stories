"""Draws the pictures for "मेहर और तेनाली राम की चाल". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "kurta"   # her red festive kurta, for a visit to old Vijayanagar
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "flower")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffd23f", size=46, edge="#3a2a20"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def kallu(x, y, s, mood="sly", arms="down"):
    return man(x, y, s, mood=mood, arms=arms, turban="#4a3a5a", top="#5a5d7a", dhoti="#8a8ca8", sash="#2a2a3a", skin="#b07a52")


def mallu(x, y, s, mood="sly", arms="down"):
    return man(x, y, s, mood=mood, arms=arms, turban="#6a4a3a", top="#7a5a4a", dhoti="#a89a8a", sash="#3a2a20", skin="#a8704a", beard=True)


def courtyard(time="day", gid="cy"):
    """Tenali Raman's courtyard: a whitewashed wall with arches, earth floor."""
    night = time == "night"
    wall, arch = ("#4a4470", "#2b2747") if night else ("#f6e6c8", "#c98e5a")
    out = [sky(time, gid)]
    if time == "day":
        out.append('<circle cx="500" cy="90" r="44" fill="#ffe38a"/>')
    if night:
        out.append(sparkles([(60, 50), (200, 80), (330, 40), (470, 70), (560, 40)], "#ffffff", 2) + moon(520, 80, 34, "happy"))
    out.append(f'<rect x="0" y="200" width="600" height="230" fill="{wall}"/>'
               + "".join(f'<path d="M{ax},430 V300 Q{ax + 45},250 {ax + 90},300 V430 Z" fill="{arch}"/>' for ax in (30, 260, 480))
               + f'<rect x="0" y="190" width="600" height="16" fill="{"#3a345a" if night else "#d9b98a"}"/>')
    out.append(f'<rect y="430" width="600" height="170" fill="{"#4a3a30" if night else "#b98a5a"}"/>')
    return "".join(out)


def bush(x, y, s=1, color="#2f6b4f"):
    return g(f'<circle cx="-50" cy="-40" r="44" fill="{color}"/><circle cx="0" cy="-60" r="56" fill="{color}"/>'
             f'<circle cx="54" cy="-38" r="44" fill="{color}"/><rect x="-90" y="-40" width="180" height="40" fill="{color}"/>', x, y, s)


def channels(color="#5aa8e0"):
    return (f'<path d="M230,520 C180,540 150,520 110,540 M230,520 C300,560 380,520 450,545 M300,540 C320,570 400,580 520,575" '
            f'fill="none" stroke="#7a5236" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M230,520 C180,540 150,520 110,540 M230,520 C300,560 380,520 450,545 M300,540 C320,570 400,580 520,575" '
            f'fill="none" stroke="{color}" stroke-width="12" stroke-linecap="round"/>')


def secret(x, y, r=80):
    """A dashed 'secret' circle showing the stones in the chest."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6e0" stroke="#e8a33a" stroke-width="5" stroke-dasharray="12 8"/>'
            + chest(x, y + 46, 0.75, open_=True, stones=True))


pics = {}

pics["cover"] = scene([courtyard("dusk", "cc"),
    well(430, 520, 0.8),
    plant(80, 560, 1.0), plant(130, 575, 0.8, bloom="#ffd23f"), plant(560, 570, 0.9, bloom="#ef5350"),
    tenali(330, 590, 0.95, "wink", arms="wave"),
    m(170, 600, 1.0, "joy", arms="up"),
])

# 1. Woosh! Into old Vijayanagar
pics["01"] = scene([courtyard("day", "c1"),
    magic_book(150, 520, 0.9, title="विजयनगर"),
    '<path d="M60,330 q60,-40 120,0 t120,0 M90,380 q50,-30 100,0" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/>',
    word(170, 270, "वूश!", "#ffffff", 50, "#3f7be8"),
    tenali(440, 590, 0.95, "happy", arms="wave"),
    m(290, 600, 1.0, "amazed", arms="cheeks"),
])

# 2. A dry, thirsty garden
pics["02"] = scene([courtyard("day", "c2"),
    well(430, 500, 0.75),
    plant(60, 560, 1.0, wilted=True), plant(130, 580, 0.9, wilted=True), plant(560, 580, 0.9, wilted=True),
    tenali(300, 590, 0.95, "tired", arms="hold"), bucket(300, 478, 0.9),
    m(150, 600, 0.9, "worried", arms="down"),
])

# 3. Two shadows in the bushes
garden_night = sky("night", "w3") + sparkles([(360, 90), (500, 80)], "#ffffff", 2) + bush(380, 300, 1.0) + bush(500, 310, 0.9) \
    + eyes_in_dark([(370, 250), (490, 262)])
pics["03"] = scene([courtyard("night", "c3"),
    '<rect x="0" y="0" width="600" height="600" fill="#2b2747"/>',
    window_frame(300, 120, 260, 220, garden_night, frame="#c98e5a"),
    word(180, 200, "चोर!", "#ffe680", 48, "#1b1d4a"),
    m(170, 600, 1.05, "scared", arms="cheeks"),
])

# 4. Tenali winks
pics["04"] = scene([courtyard("night", "c4"),
    bush(520, 470, 1.0), eyes_in_dark([(500, 420), (560, 430)]),
    tenali(320, 590, 1.0, "wink", arms="point"),
    chest(440, 590, 0.6),
    m(130, 600, 0.95, "curious", arms="down"),
])

# 5. Chhapaak! What was really in the chest?
pics["05"] = scene([courtyard("night", "c5"),
    '<path d="M240,380 q-30,-40 0,-80 M360,380 q30,-40 0,-80" fill="none" stroke="#7fc0ee" stroke-width="8" stroke-linecap="round"/>',
    well(300, 560, 0.9),
    word(300, 260, "छपाक!", "#7fc0ee", 54, "#1b1d4a"),
    word(470, 330, "?", "#ffe680", 90, "#1b1d4a"),
    bush(540, 560, 0.7), eyes_in_dark([(530, 510)]),
    m(110, 600, 0.95, "thinking", arms="down"),
])

# 6. Only stones! Bucket after bucket
pics["06"] = scene([courtyard("night", "c6"),
    secret(110, 200, 80),
    well(330, 540, 0.75),
    kallu(220, 590, 0.85, "sly", arms="pull"),
    mallu(470, 590, 0.85, "sly", arms="pull"),
    bucket(330, 330, 0.9),
    '<path d="M330,274 V150" stroke="#c8a46a" stroke-width="4"/>',
    m(560, 600, 0.55, "cheeky", arms="cheeks"),
])

# 7. Mehar's channels: kal-kal!
pics["07"] = scene([courtyard("night", "c7"),
    well(230, 470, 0.55),
    channels(),
    plant(110, 545, 0.9), plant(450, 548, 0.8, bloom="#ffd23f"), plant(530, 578, 0.8, bloom="#ef5350"),
    word(420, 280, "कल-कल!", "#7fc0ee", 50, "#1b1d4a"),
    m(330, 600, 1.0, "determined", arms="point"),
])

# 8. Hee-hee! ... Hoo-hoo!
pics["08"] = scene([courtyard("night", "c8"),
    tree(470, 440, 1.0, color="#2f6b4f"),
    owl(470, 300, 0.6, wings="up"),
    word(420, 200, "हू-हू!", "#ffe680", 44, "#1b1d4a"),
    kallu(250, 590, 0.8, "surprised", arms="down"),
    bush(120, 600, 1.1),
    m(110, 600, 0.9, "worried", arms="cheeks"),
])

# 9. Morning: stones, and a thank-you note
pics["09"] = scene([courtyard("dusk", "c9"),
    '<circle cx="500" cy="170" r="50" fill="#ffd27a"/>',
    chest(300, 560, 1.0, open_=True, stones=True, note=True, wet=True),
    kallu(140, 590, 0.8, "tired", arms="down"),
    mallu(460, 590, 0.8, "tired", arms="down"),
    word(300, 300, "पत्थर!", "#ffffff", 50, "#3a2a20"),
    m(560, 600, 0.6, "laugh", arms="cheeks"),
])

# 10. The garden is green again!
flowers = "".join(plant(px, py, ps, bloom=c) for px, py, ps, c in
                  ((40, 520, 0.9, "#ff7fb6"), (100, 540, 1.0, "#ffd23f"), (500, 530, 0.9, "#ef5350"), (560, 550, 1.0, "#ff7fb6"), (240, 545, 0.7, "#9b6ef3"), (380, 548, 0.7, "#ffd23f")))
pics["10"] = scene([courtyard("day", "c10"), flowers,
    kallu(200, 590, 0.75, "shy", arms="down"),
    mallu(400, 590, 0.75, "shy", arms="down"),
    tenali(520, 600, 0.85, "laugh", arms="hips"),
    m(80, 600, 0.85, "joy", arms="up"),
])

# 11. Honest work tastes sweetest
pics["11"] = scene([courtyard("day", "c11"), flowers,
    kallu(150, 590, 0.75, "happy", arms="hold"), bucket(150, 485, 0.8),
    mallu(300, 590, 0.75, "happy", arms="wave"),
    tenali(450, 590, 0.85, "happy", arms="point"),
    m(560, 600, 0.75, "proud", arms="hips"),
])

# 12. Home, with a red rose
rose = '<path d="M0,0 V-50" stroke="#3f9a55" stroke-width="4"/><circle cx="0" cy="-58" r="14" fill="#d42f3c"/><path d="M-8,-60 q8,-10 16,0" fill="none" stroke="#9e1f2b" stroke-width="3"/>'
pics["12"] = scene([bedroom("#3b3770"),
    window_frame(360, 70, 200, 160, sky("night", "w12") + moon(470, 140, 30, "sleepy")),
    '<rect x="40" y="380" width="90" height="90" rx="6" fill="#8a5a3c"/>',
    '<rect x="70" y="340" width="30" height="40" rx="6" fill="#9fd6ff" opacity="0.8"/>',
    g(rose, 85, 360, 1.0),
    mehar_in_bed(330, 460, 0.95, blanket="#d42f3c"),
    zzz(420, 320),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
