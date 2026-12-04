"""Draws the pictures for "Mehar and the Scribble Monster". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa
from storyart import _tiny_face

OUTFIT = "dress"   # her red pinafore with the white collar: her painting clothes
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
RAINBOW = ["#ef5350", "#ff9a3d", "#ffd23f", "#4cbf6b", "#3f7be8", "#9b6ef3"]


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#3a1f4a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def lumpy_sun(cx, cy, r=60, mood="happy"):
    """Mehar's painted sun: a bit lumpy, but very cheerful."""
    blob = (f'<path d="M{cx - r},{cy} C{cx - r},{cy - r*1.2} {cx + r*0.6},{cy - r*1.1} {cx + r},{cy - r*0.2} '
            f'C{cx + r*1.2},{cy + r*0.8} {cx - r*0.2},{cy + r*1.1} {cx - r},{cy} Z" fill="#ffd23f"/>')
    rays = "".join(f'<path d="M{cx + (r + 10) * math.cos(a):.0f},{cy + (r + 10) * math.sin(a):.0f} '
                   f'L{cx + (r + 34) * math.cos(a):.0f},{cy + (r + 34) * math.sin(a):.0f}" stroke="#ffd23f" stroke-width="10" stroke-linecap="round"/>'
                   for a in [i * math.pi / 4 + 0.2 for i in range(8)])
    face = _tiny_face(cx, cy - 6, mood, ink="#8a4a10", r=r / 22)
    return rays + blob + face


def meadow(grey=0.0, gid="meadow"):
    """The painted meadow inside Mehar's picture: brushy sky, green hills, flowers.
    grey: how much of the meadow the grey puddle has washed out (0 to 1)."""
    p = [sky("day", gid),
         stroke("M-20,120 C120,90 260,150 620,100", "#ffffff", 40, 0.35),
         stroke("M-20,220 C160,190 340,240 620,200", "#ffffff", 30, 0.25),
         hill("#6fd08a", 450, 70, back="#4cbf6b"),
         stroke("M-20,520 C140,500 300,540 620,505", "#3fae6a", 26, 0.5)]
    for fx, fy, c in ((70, 520, PAINT["pink"]), (520, 500, "#ffffff"), (440, 560, PAINT["pink"]), (40, 580, "#ffd23f")):
        p.append(flower(fx, fy, 0.9, c))
    if grey:
        p.append(f'<rect width="{W}" height="{H}" fill="#8c8f99" opacity="{0.55 * grey:.2f}"/>')
    return p


def picture(scrib=None, glow=False, cid="cv"):
    """Mehar's painting on the easel, in canvas space (top-left -100,-300, 200 x 160)."""
    inner = ('<rect x="-100" y="-300" width="200" height="160" fill="#a8dcff"/>'
             '<path d="M-100,-190 Q-40,-230 20,-196 T100,-204 V-140 H-100 Z" fill="#6fd08a"/>'
             + lumpy_sun(-48, -258, 20)
             + bunny(40, -158, 0.55, ear_flop=True))
    if scrib == "black":
        inner += scribble(66, -232, 0.32, "cross", cid=cid + "s")
    elif scrib == "rainbow":
        inner += scribble(66, -232, 0.32, "happy", colors=RAINBOW, feet=True, cid=cid + "s")
    elif scrib == "tangle":   # the plain crayon tangle, no face yet
        inner += ('<path d="M40,-270 c40,-10 40,40 0,30 c-30,-8 10,-40 30,-10 c18,26 -30,30 -20,0 c8,-20 40,-6 30,14 '
                  'c-10,16 -40,4 -30,-14" fill="none" stroke="#1f1a2e" stroke-width="5" stroke-linecap="round"/>')
    return inner


def paint_pot(x, y, color):
    return g(f'<rect x="-22" y="-40" width="44" height="40" rx="6" fill="#ffffff" stroke="#cfd6e6" stroke-width="3"/>'
             f'<ellipse cx="0" cy="-40" rx="22" ry="7" fill="{color}"/>', x, y)


def water_cloud(x, y, s=1):
    return g('<circle cx="-30" cy="0" r="30" fill="#d8f1ff"/><circle cx="10" cy="-14" r="36" fill="#d8f1ff"/><circle cx="44" cy="4" r="26" fill="#d8f1ff"/>'
             + "".join(raindrop(dx, dy, 7, "#3f8fd0") for dx, dy in ((-30, 50), (0, 70), (30, 46), (-10, 100), (40, 90))), x, y, s)


pics = {}

pics["cover"] = scene(meadow(gid="mc") + [
    lumpy_sun(470, 150, 56, "laugh"),
    scribble(420, 560, 1.1, "laugh", colors=RAINBOW, feet=True, cid="cvs"),
    bunny(560, 560, 0.9, ear_flop=True),
    m(200, 595, 1.1, "laugh", arms="brush", brush="#ef5350"),
])

# 1. The painting goes wrong. "It's all WRONG!"
pics["01"] = scene([bedroom("#f1e2c8", "#a8774a"),
    window_frame(410, 150, 150, 130, sky("day", "w1")),
    easel(220, 560, 1.15, picture(), cid="e1"),
    paint_pot(440, 560, "#ef5350"), paint_pot(500, 560, "#ffd23f"), paint_pot(470, 590, "#3f7be8"),
    word(410, 380, "WRONG!", "#ffffff", 48, "#9a2a3a"),
    m(400, 595, 0.95, "cross", arms="hips"),
])

# 2. Scritch-scratch! The black scribble
pics["02"] = scene([bedroom("#e9d5b4", "#a8774a"),
    easel(270, 560, 1.3, picture("tangle"), cid="e2"),
    word(300, 150, "Scritch-scratch!", "#ffffff", 44, "#3a2a5e"),
    m(470, 600, 0.9, "cross", arms="brush", brush="#1f1a2e", flip=True),
])

# 3. Midnight: the painting glows and calls her
pics["03"] = scene([bedroom("#2b2a5a"),
    window_frame(420, 120, 140, 130, sky("night", "w3") + moon(490, 180, 24, "happy")),
    easel(220, 560, 1.15, picture("tangle"), glow=True, cid="e3"),
    sparkles([(120, 220), (300, 190), (340, 300), (90, 330)], "#fff3a8", 3),
    word(220, 140, "Help!", "#fff3a8", 46),
    m(430, 595, 0.95, "surprised", arms="cheeks"),
])

# 4. Inside the painting: lumpy sun, Hasi with wonky ears
pics["04"] = scene(meadow(gid="m4") + [
    lumpy_sun(150, 160, 56, "happy"),
    butterfly(450, 220, 0.9, "#ff9a3d"), butterfly(520, 300, 0.7, "#9b6ef3", flip=True),
    bunny(430, 560, 1.2, ear_flop=True),
    m(220, 595, 1.05, "amazed", arms="up"),
])

# 5. Grrrr-ummm! The tangly black monster. Can you guess?
pics["05"] = scene(meadow(gid="m5") + [
    lumpy_sun(110, 150, 44, "surprised"),
    flower(540, 470, 2.2, PAINT["pink"]),
    butterfly(520, 390, 0.6, "#ffd23f"), butterfly(560, 410, 0.6, "#9b6ef3", flip=True),
    scribble(350, 560, 1.3, "cross", cid="s5"),
    word(360, 250, "Grrrr-ummm!", "#ffffff", 42, "#1f1a2e"),
    bunny(170, 570, 0.8, ear_flop=True),
    m(90, 600, 0.9, "scared", arms="cheeks"),
])

# 6. "It's MY scribble!"
pics["06"] = scene(meadow(gid="m6") + [
    scribble(420, 560, 1.3, "cross", cid="s6"),
    word(280, 200, "It's mine...", "#ffffff", 40, "#9a2a3a"),
    m(200, 595, 1.05, "shy", arms="down"),
])

# 7. Splish-splash! The grey puddle spreads. Oh no!
pics["07"] = scene(meadow(grey=0.8, gid="m7") + [
    water_cloud(350, 200, 1.1),
    '<ellipse cx="380" cy="530" rx="200" ry="50" fill="#5d606c" opacity="0.9"/>',
    '<path d="M240,520 q30,-30 60,0 q30,-30 60,0" fill="none" stroke="#9a9dab" stroke-width="4"/>',
    scribble(400, 540, 1.0, "scared", cid="s7"),
    word(160, 170, "Oh no!", "#ffffff", 48, "#3a3d4a"),
    m(140, 600, 0.95, "worried", arms="cheeks"),
])

# 8. The Scribble is crying: "Nobody wants me."
pics["08"] = scene(meadow(grey=0.6, gid="m8") + [
    '<ellipse cx="380" cy="540" rx="190" ry="40" fill="#5d606c" opacity="0.8"/>',
    scribble(400, 560, 1.25, "sad", cid="s8"),
    m(170, 600, 1.0, "sad", arms="hold"),
])

# 9. Deep breath. "You're just not finished yet."
pics["09"] = scene(meadow(grey=0.6, gid="m9") + [
    '<ellipse cx="400" cy="540" rx="190" ry="40" fill="#5d606c" opacity="0.8"/>',
    paintbox(420, 300, 0.9),
    scribble(420, 560, 1.1, "surprised", cid="s9"),
    word(170, 180, "In... out...", "#ffffff", 40, "#3a2a5e"),
    m(170, 600, 1.0, "determined", arms="brush", brush="#ef5350"),
])

# 10. Swish, red! Swoosh, yellow! The rainbow scribble
pics["10"] = scene(meadow(grey=0.3, gid="m10") + [
    stroke("M330,200 C400,160 470,240 560,190", "#ffd23f", 20, 0.8),
    stroke("M320,250 C400,220 470,290 570,250", "#ef5350", 20, 0.8),
    scribble(420, 560, 1.3, "happy", colors=RAINBOW, feet=True, cid="s10"),
    word(260, 160, "Swish! Swoosh!", "#ffffff", 42, "#3a2a5e"),
    m(170, 600, 1.0, "joy", arms="brush", brush="#3f7be8"),
])

# 11. "I'm a rainbow caterpillar!" The meadow is bright again
pics["11"] = scene(meadow(gid="m11") + [
    lumpy_sun(480, 150, 56, "laugh"),
    scribble(380, 560, 1.2, "laugh", colors=RAINBOW, feet=True, cid="s11"),
    bunny(540, 520, 0.9, ear_flop=True),
    '<path d="M528,410 l-6,-12 M552,410 l6,-12" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
    butterfly(260, 260, 0.8, "#ff9a3d"),
    m(160, 600, 1.0, "laugh", arms="up"),
])

# 12. Back in bed; the rainbow caterpillar smiles from the easel
pics["12"] = scene([bedroom("#2b2a5a"),
    window_frame(250, 70, 150, 130, sky("night", "w12") + moon(320, 130, 24, "sleepy")),
    easel(110, 470, 0.95, picture("rainbow"), cid="e12"),
    mehar_in_bed(390, 470, 0.85, blanket="#ff9ab8"),
    zzz(470, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
