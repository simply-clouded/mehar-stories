"""Draws the pictures for "Mehar and the Night Garden". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "teddy"   # her black satin suit with teddy patches: just right for a night-time adventure
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#1b2050"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def moonflower(x, y, s=1, open_=True):
    if not open_:
        return g('<path d="M0,0 Q4,-20 0,-38" stroke="#2f6b4f" stroke-width="4" fill="none"/>'
                 '<ellipse cx="0" cy="-44" rx="6" ry="12" fill="#e8ecf8"/>', x, y, s)
    return (f'<circle cx="{x}" cy="{y - 40*s:.0f}" r="{26*s:.0f}" fill="#fff6c8" opacity="0.2"/>'
            + flower(x, y, s, petal="#f4f6ff", center="#fff3a8"))


def bush(x, y, s=1, color="#1f4a3a"):
    return g(f'<circle cx="-50" cy="-30" r="44" fill="{color}"/><circle cx="10" cy="-50" r="56" fill="{color}"/>'
             f'<circle cx="62" cy="-28" r="42" fill="{color}"/><rect x="-90" y="-30" width="190" height="30" fill="{color}"/>', x, y, s)


def cricket(x, y, s=1):
    return g('<ellipse cx="0" cy="-8" rx="16" ry="7" fill="#5cb85c"/><circle cx="16" cy="-12" r="6" fill="#5cb85c"/>'
             '<path d="M18,-16 q10,-18 22,-20 M14,-16 q4,-20 14,-26" fill="none" stroke="#5cb85c" stroke-width="1.6"/>'
             '<path d="M-8,-4 l-8,10 M4,-4 l-4,10 M-2,-12 l-14,-12 l-8,16" fill="none" stroke="#3f9a45" stroke-width="2.5" stroke-linecap="round"/>'
             '<circle cx="18" cy="-13" r="1.6" fill="#1f3a1a"/>', x, y, s)


def garden(gid, flowers=True, glow=True):
    parts = [sky("night", gid), sparkles([(60, 80), (140, 150), (250, 60), (330, 120), (520, 210), (40, 260)], "#ffffff", 2.4),
             hill("#1f4a3a", 470, 50, back="#24305a"), bush(70, 470, 0.9), bush(540, 480, 0.8, "#1b4034")]
    if flowers:
        parts += [moonflower(fx, fy, fs) for fx, fy, fs in ((160, 520, 1.0), (210, 545, 0.8), (430, 540, 0.9), (490, 560, 1.1))]
    return parts


def night_pond(x, y):
    return (f'<ellipse cx="{x}" cy="{y}" rx="230" ry="60" fill="#203a78"/>'
            f'<ellipse cx="{x - 40}" cy="{y - 10}" rx="120" ry="18" fill="#3b5fb0" opacity="0.6"/>')


pics = {}

pics["cover"] = scene(garden("gc") + [
    moon(470, 130, 55, "happy"),
    firefly(220, 300, 1.3), firefly(380, 240, 0.9), firefly(120, 380, 0.8), firefly(500, 340, 1.0),
    hedgehog(450, 595, 0.85, "happy", flip=True),
    m(290, 590, 1.05, "happy", arms="wave"),
])

# 1. Click! The night light goes out
pics["01"] = scene([bedroom("#1a1838", "#2a2230"),
    window_frame(380, 140, 160, 150, sky("dusk", "w1") + moon(505, 175, 22) + sparkles([(420, 170), (500, 240), (460, 250)])),
    firefly(420, 220, 1.0),
    '<rect x="60" y="400" width="70" height="70" rx="6" fill="#3a2e3a"/><path d="M80,400 L95,350 L110,400 Z" fill="#5a5070"/><circle cx="95" cy="360" r="9" fill="#5a5070"/>',
    word(150, 220, "Click!", "#c9c3ff", 46),
    word(470, 340, "tap, tap!", "#fff3a8", 32),
    m(250, 590, 1.05, "scared", arms="cheeks"),
])

# 2. Glim the firefly
pics["02"] = scene([bedroom("#1a1838", "#2a2230"),
    window_frame(380, 140, 160, 150, sky("dusk", "w2") + moon(500, 190, 24)),
    '<circle cx="300" cy="260" r="90" fill="#e8ff7a" opacity="0.10"/>',
    firefly(300, 260, 2.2),
    sparkles([(250, 210), (350, 220), (330, 310), (260, 300)], "#f6ff9e", 3),
    m(160, 590, 1.0, "curious", arms="point"),
])

# 3. The garden at night is sparkly
pics["03"] = scene(garden("g3") + [
    moon(480, 120, 45, "happy"),
    cricket(120, 580, 1.4), cricket(560, 590, 1.2),
    '<path d="M150,520 q10,-14 20,0 M548,535 q10,-14 20,0" fill="none" stroke="#fff3a8" stroke-width="2.5" stroke-linecap="round"/>',
    word(330, 200, "cri-cri-cri!", "#c8ff9e", 38),
    firefly(220, 280, 1.0), firefly(420, 300, 0.8),
    m(310, 600, 1.0, "amazed", arms="up"),
])

# 4. Yellow eyes in the bushes: can you guess?
pics["04"] = scene([sky("night", "g4"), hill("#1f4a3a", 470, 50, back="#24305a"),
    bush(150, 470, 1.6, "#173a2e"), bush(470, 470, 1.3, "#173a2e"),
    eyes_in_dark([(110, 380), (180, 410), (230, 360)]),
    word(450, 260, "?", "#fff3a8", 90),
    firefly(330, 300, 0.9),
    m(400, 600, 1.05, "scared", arms="cheeks"),
])

# 5. Only the owls!
pics["05"] = scene(garden("g5") + [
    '<path d="M40,330 Q200,300 360,330" stroke="#4a3426" stroke-width="16" stroke-linecap="round" fill="none"/>',
    owl(110, 320, 1.15, wings="up"), owl(210, 316, 0.75), owl(290, 320, 0.7, eyes="closed"),
    word(200, 180, "Hoo-hoo!", "#fff3a8", 44),
    firefly(480, 260, 0.9),
    m(440, 600, 1.0, "laugh", arms="up"),
])

# 6. Oops! Glim is gone
pics["06"] = scene([sky("night", "g6"), hill("#1a3d32", 470, 40, back="#1d2850"),
    bush(80, 470, 1.0, "#14332a"), bush(520, 480, 1.0, "#14332a"),
    '<path d="M180,560 C220,540 280,580 330,556" stroke="#4a3426" stroke-width="12" stroke-linecap="round" fill="none"/>',
    '<circle cx="520" cy="200" r="6" fill="#e8ff7a" opacity="0.4"/>',
    word(300, 210, "Oops!", "#c9c3ff", 46),
    m(300, 590, 1.0, "worried", arms="hold"),
])

# 7. All alone. Snuffle, snuffle... big breath
pics["07"] = scene([sky("night", "g7"), hill("#1a3d32", 470, 40, back="#1d2850"),
    bush(460, 480, 1.4, "#14332a"),
    '<path d="M400,380 l-14,-16 M440,370 l4,-22 M480,384 l16,-14" stroke="#c9c3ff" stroke-width="4" stroke-linecap="round"/>',
    word(450, 220, "snuffle, snuffle", "#c9c3ff", 32),
    m(180, 600, 1.05, "thinking", arms="down"),
])

# 8. Prickles the hedgehog, scared too
pics["08"] = scene([sky("night", "g8"), hill("#1f4a3a", 470, 40, back="#1d2850"),
    bush(500, 480, 1.0, "#173a2e"),
    hedgehog(400, 560, 1.3, "scared", flip=True),
    word(400, 300, "Don't eat me!", "#fff3a8", 34),
    m(170, 600, 1.0, "surprised", arms="cheeks"),
])

# 9. Brave together, the moon's silver path
pics["09"] = scene(garden("g9", flowers=False) + [
    moon(470, 120, 50, "happy"),
    moonbeam(470, 160, 260, 600, 40, 260),
    moonflower(80, 560, 1.0), moonflower(540, 570, 0.9),
    hedgehog(390, 600, 1.0, "happy"),
    m(250, 600, 1.0, "determined", arms="hold"),
])

# 10. The secret: a pond full of fireflies
pics["10"] = scene([sky("night", "g10"), hill("#1f4a3a", 440, 40, back="#24305a"),
    night_pond(300, 470),
    "".join(firefly(fx, fy, fs) for fx, fy, fs in ((120, 300, 0.7), (180, 240, 0.6), (250, 320, 0.8), (320, 220, 0.6), (390, 290, 0.7),
                                                     (460, 230, 0.6), (520, 300, 0.7), (200, 440, 0.6), (300, 460, 0.7), (420, 450, 0.6))),
    firefly(420, 180, 1.4),
    hedgehog(500, 595, 0.9, "laugh", flip=True),
    m(170, 600, 1.0, "joy", arms="up"),
])

# 11. Home, not scared any more
pics["11"] = scene([bedroom("#2b2a5a"),
    window_frame(360, 70, 200, 160, sky("night", "w11") + moon(470, 140, 30, "sleepy")),
    firefly(400, 236, 0.9),
    '<circle cx="400" cy="236" r="40" fill="#e8ff7a" opacity="0.12"/>',
    mehar_in_bed(330, 460, 0.95, blanket="#3b3550"),
    zzz(420, 320),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
