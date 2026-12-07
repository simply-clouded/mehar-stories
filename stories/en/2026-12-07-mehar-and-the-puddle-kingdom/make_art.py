"""Draws the pictures for "Mehar and the Puddle Kingdom". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "raincoat"   # her yellow raincoat and red wellies: a rainy-day puddle adventure
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#1f4a3f"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def splash(x, y, s=1, color="#bfe3ff"):
    return g("".join(f'<ellipse cx="{dx}" cy="{dy}" rx="7" ry="11" fill="{color}" transform="rotate({a} {dx} {dy})"/>'
                     for dx, dy, a in ((-60, -30, -40), (-34, -50, -20), (0, -58, 0), (34, -50, 20), (60, -30, 40))), x, y, s)


def rainy_street(gid):
    return [sky("grey", gid), '<rect y="430" width="600" height="170" fill="#6b7a5a"/>',
            '<rect y="430" width="600" height="12" fill="#5a6a4a"/>',
            tree(70, 440, 0.9), tree(540, 440, 0.8),
            rain([(60, 90), (160, 150), (260, 80), (360, 140), (460, 70), (540, 160), (110, 250), (330, 260), (500, 280), (220, 330)], 6)]


def frogs_row(y, n=5, x0=60, dx=110, moods=None, s=0.55):
    moods = moods or ["happy"] * n
    return "".join(frog(x0 + i * dx, y, s, moods[i % len(moods)]) for i in range(n))


def worried_frogs(y):
    return frogs_row(y, 3, 360, 90, ["sad"], 0.5)


def tears(x, y):
    return "".join(f'<path d="M{x + dx},{y + dy} q-6,12 0,16 q6,-4 0,-16 Z" fill="#9fd0ff"/>' for dx, dy in ((0, 0), (-14, 24)))


def bubble(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e6fbff" fill-opacity="0.22" stroke="#e6fbff" stroke-width="4"/>'
            f'<ellipse cx="{x - r*0.45:.0f}" cy="{y - r*0.5:.0f}" rx="{r*0.18:.0f}" ry="{r*0.1:.0f}" fill="#ffffff" transform="rotate(-35 {x - r*0.45:.0f} {y - r*0.5:.0f})"/>')


pics = {}

pics["cover"] = scene([puddle_world("c0"),
    lily_pad(470, 560, 1.2, bloom=True), frog_queen(470, 555, 0.9),
    rain_drum(300, 500, 0.8),
    toad(130, 560, 0.75, "happy"),
    bubbles([(80, 160, 12), (520, 200, 16), (440, 120, 8)]),
    word(300, 210, "The Puddle Kingdom", "#fff3a8", 44),
    m(300, 600, 0.85, "joy", arms="up"),
])

# 1. Jumping in puddles; SPLOOSH, she falls through the shiny one
pics["01"] = scene(rainy_street("s1") + [
    puddle(130, 520, 80, 18), puddle(310, 545, 150, 34),
    splash(310, 540, 1.3),
    word(310, 210, "SPLOOSH!", "#ffffff", 56),
    m(310, 520, 0.95, "surprised", arms="up"),
])

# 2. Landing on a lily pad in a green glowing world; Plip says welcome
pics["02"] = scene([puddle_world("p2"),
    bubbles([(100, 130, 10), (500, 160, 14), (300, 100, 8)]),
    lily_pad(200, 560, 1.6), frogs_row(470, 3, 380, 80, ["happy"], 0.5),
    lily_pad(460, 560, 0.8), frog(460, 556, 0.75, "happy", croak=True),
    word(410, 360, "Welcome!", "#fff3a8", 40),
    m(200, 560, 0.95, "amazed", arms="cheeks"),
])

# 3. The Rain Drum: nobody may touch it, ever!
pics["03"] = scene([puddle_world("p3"),
    rain_drum(380, 500, 1.05),
    frog(150, 560, 0.7, "happy"),
    word(380, 220, "BOOM-BOOM!", "#ffffff", 44),
    m(560 - 60, 600, 0.8, "curious", arms="point", flip=True),
])

# 4. Tap... BOING! BOING! ...RRRIP! a crack
pics["04"] = scene([puddle_world("p4"),
    rain_drum(300, 520, 1.1, cracked=True),
    word(300, 170, "BOING! RRRIP!", "#ffffff", 50, "#6a2a3a"),
    '<path d="M180,250 q-20,20 0,40 M420,250 q20,20 0,40" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>',
    m(300, 360, 0.75, "cheeky", arms="up"),
])

# 5. Hiding in the reeds; grumpy Grumbel stomps up beside the broken drum
pics["05"] = scene([puddle_world("p5"),
    rain_drum(400, 520, 0.95, cracked=True),
    toad(250, 570, 0.9, "grumpy"),
    m(90, 600, 0.9, "scared", arms="cheeks"),
    "".join(f'<path d="M{rx},600 Q{rx + 6},450 {rx + 12},{h}" fill="none" stroke="#3f9a55" stroke-width="12" stroke-linecap="round"/>'
            for rx, h in ((30, 380), (70, 400), (110, 370), (150, 410))),
])

# 6. "Who broke my Rain Drum?" Everyone stares at Grumbel; tears
pics["06"] = scene([puddle_world("p6"),
    rain_drum(470, 500, 0.6, cracked=True),
    lily_pad(450, 570, 1.0), frog_queen(450, 565, 0.95, "sad"),
    toad(270, 570, 0.9, "sad"),
    frog(380, 470, 0.45, "sad"), frog(530, 470, 0.45, "sad"),
    word(330, 190, "Who broke it?", "#ffffff", 42),
    m(90, 600, 0.85, "worried", arms="hold"),
])

# 7. Mehar steps out: "It was me. I'm sorry."
pics["07"] = scene([puddle_world("p7"),
    rain_drum(500, 470, 0.5, cracked=True),
    lily_pad(480, 580, 0.9), frog_queen(480, 575, 0.9, "happy"),
    toad(330, 580, 0.75, "surprised"),
    frog(410, 470, 0.4, "happy", croak=True), frog(560, 500, 0.4, "happy", croak=True),
    word(300, 180, "It was me. I'm sorry.", "#fff3a8", 38),
    m(150, 600, 1.0, "determined", arms="down"),
])

# 8. The Queen smiles... but no drum means no rain
pics["08"] = scene([puddle_world("p8"),
    '<path d="M0,40 Q75,26 150,40 T300,40 T450,40 T600,40 V0 H0 Z" fill="#e8c27a" opacity="0.9"/>',
    lily_pad(400, 570, 1.4), frog_queen(400, 565, 1.4, "sad"),
    word(400, 300, "No rain?", "#ffffff", 40),
    m(150, 600, 0.95, "surprised", arms="cheeks"),
])

# 9. Stomping her red wellies: clomp, clomp... much too quiet
pics["09"] = scene([puddle_world("p9"),
    rain_drum(470, 500, 0.6, cracked=True),
    toad(470, 590, 0.6, "grumpy"),
    word(270, 200, "clomp... clomp...", "#ffffff", 32),
    '<circle cx="380" cy="300" r="30" fill="#ffffff" opacity="0.9"/><text x="380" y="315" text-anchor="middle" font-family="' + FONT + '" font-weight="800" font-size="40" fill="#2f8a7a">?</text>',
    m(250, 600, 1.05, "thinking", arms="hips"),
])

# 10. Grumbel's huge BRRRUM, every frog joins in: Ribbit-BOOM!
pics["10"] = scene([puddle_world("p10"),
    toad(300, 560, 1.4, "happy", croak=True),
    frog(480, 590, 0.55, "happy", croak=True), frog(550, 480, 0.45, "happy", croak=True),
    frog(440, 470, 0.4, "happy", croak=True),
    music_notes([(170, 260), (420, 240), (300, 200), (520, 320)], "#fff3a8"),
    word(300, 160, "Ribbit-BOOM!", "#ffffff", 50),
    m(95, 600, 0.8, "laugh", arms="up"),
])

# 11. Up above: rain! The Queen gives Grumbel a medal; a hug
pics["11"] = scene([puddle_world("p11"),
    rain([(80, 90), (180, 70), (300, 100), (420, 80), (520, 110), (240, 150), (470, 160)], 9, "#e6fbff"),
    lily_pad(470, 570, 1.0), frog_queen(470, 565, 0.9, "happy"),
    toad(260, 580, 0.9, "happy"),
    medal(260, 510, 0.9),
    word(300, 240, "Pitter, patter, PLOP!", "#fff3a8", 38),
    m(130, 600, 0.9, "joy", arms="hold"),
])

# 12. Home in bed, rain on the window: ribbit-boom, pitter-pat
pics["12"] = scene([bedroom("#3b3770", "#5a4636"),
    window_frame(330, 70, 230, 210, sky("grey", "w12")
                 + rain([(370, 110), (430, 150), (500, 100), (530, 190), (400, 220), (470, 250)], 6)),
    mehar_in_bed(260, 470, 1.0, friend=frog(150, -26, 0.35, "happy")),
    zzz(400, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
