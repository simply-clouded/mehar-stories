"""Draws the pictures for "Mehar and the Bug Circus". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "kurta_green"   # her green kurta with gold dots: a garden evening
HAIR = "pigtails"
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, hair=HAIR, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#3a1f4a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def notes(points, color="#ffffff"):
    return "".join(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="7" ry="5.5" fill="{color}" transform="rotate(-20)"/>'
                   f'<path d="M6,-2 V-28 l12,5" fill="none" stroke="{color}" stroke-width="3"/></g>' for x, y in points)


def pollen(points):
    return sparkles(points, "#ffd23f", 4) + sparkles([(x + 9, y - 7) for x, y in points], "#fff3a8", 2.5)


def big_leaf(x, y, s=1, angle=0):
    return g(f'<g transform="rotate({angle})"><path d="M-120,0 Q0,-90 120,0 Q0,90 -120,0 Z" fill="#3f9a55"/>'
             '<path d="M-120,0 H110" stroke="#2f7a45" stroke-width="5"/>'
             + "".join(f'<path d="M{dx},0 l26,{sy * 34}" stroke="#2f7a45" stroke-width="3"/>' for dx in (-70, -20, 30) for sy in (-1, 1))
             + '</g>', x, y, s)


def crowd(y=600):
    """A row of little bug fans at the bottom of the ring."""
    return (ant(40, y, 0.9) + ant(90, y + 6, 0.8, flip=True) + ladybird(540, y + 10, 0.6)
            + ant(500, y + 4, 0.85, flip=True))


def hanging(x, rope_y, s, mood):
    """Mehar hanging from the rope by both hands, her arms stretched up above her head."""
    feet = rope_y + 236 * s
    skin = MEHAR["skin"]
    arms = "".join(f'<path d="M{x + sx * 44 * s:.0f},{feet - 146 * s:.0f} L{x + sx * 26 * s:.0f},{rope_y + 4:.0f}" stroke="{skin}" stroke-width="{10 * s:.1f}" stroke-linecap="round"/>'
                   f'<circle cx="{x + sx * 26 * s:.0f}" cy="{rope_y + 2:.0f}" r="{7.5 * s:.1f}" fill="{skin}"/>' for sx in (-1, 1))
    return m(x, feet, s, mood, arms="up") + arms


def ring(gid, lights=((300, 520, 220),)):
    return big_top(gid) + "".join(spotlight(x, y, w) for x, y, w in lights)


pics = {}

pics["cover"] = scene([ring("bt0", ((300, 330, 160), (180, 560, 200))),
    tightrope(60, 540, 330, ground=520),
    caterpillar(330, 330, 0.8, "laugh"),
    word(300, 110, "Bug Circus!", "#ffd23f", 52, "#3a1f4a"),
    ladybird(460, 580, 1.0, "laugh", hat=True, flip=True),
    m(200, 595, 1.05, "joy", arms="wave"),
])

# 1. Tiny music under the rose bush
pics["01"] = scene([sky("dusk", "s1"), hill("#3f9a55", 470, 40, back="#2f8445"),
    star(80, 70, 6), star(200, 40, 5), star(520, 60, 6),
    rose_bush(430, 500, 1.05),
    circus_tent(420, 520, 0.42),
    '<rect x="470" y="470" width="80" height="44" rx="10" fill="#ff9ab8" transform="rotate(8 510 492)"/>',
    '<text x="510" y="500" text-anchor="middle" font-family="&apos;Baloo 2&apos;, Arial, sans-serif" font-weight="800" font-size="14" fill="#7a1f3a" transform="rotate(8 510 492)">BUG CIRCUS!</text>',
    notes([(360, 400), (400, 360), (330, 330)]),
    word(260, 170, "Tiddly-pom!", "#ffffff", 42),
    m(170, 590, 1.05, "curious", arms="point"),
])

# 2. Madame Dot bows; pollen; pop! Mehar shrinks
pics["02"] = scene([sky("dusk", "s2"),
    '<rect y="430" width="600" height="170" fill="#4cbf6b"/>',
    "".join(f'<path d="M{x},440 q6,-50 14,-90 q4,40 4,90 Z" fill="#3f9a55"/>' for x in range(-10, 620, 46)),
    circus_tent(470, 470, 0.9),
    ladybird(380, 590, 1.6, "happy", hat=True, flip=True),
    pollen([(140, 300), (190, 260), (230, 320), (110, 380), (250, 400), (170, 230)]),
    word(170, 180, "Pop!", "#ffd23f", 54),
    m(170, 590, 0.95, "surprised", arms="cheeks"),
])

# 3. Inside the tent: juggling ants, a looping bee, glow-worm spotlights
pics["03"] = scene([ring("bt3", ((140, 540, 160), (430, 540, 180))),
    '<path d="M330,220 c60,-80 160,-40 120,30 c-30,50 -110,20 -80,-30" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="6 10" opacity="0.8"/>',
    bee(470, 200, 1.4),
    ant(400, 560, 1.4, holding=crumbs([(-24, -10), (0, -40), (24, -16)], 8)),
    ant(500, 570, 1.3, holding=crumbs([(-18, -30), (14, -6)], 8), flip=True),
    glow_worm(60, 590, 0.8), glow_worm(560, 596, 0.8, flip=True),
    word(300, 90, "Hooray!", "#ffd23f", 48),
    m(170, 590, 1.05, "joy", arms="up"),
])

# 4. "Our star is missing!" Can you guess where Bibi was?
pics["04"] = scene([ring("bt4", ((300, 330, 140),)),
    tightrope(80, 520, 300, ground=520),
    word(300, 260, "?", "#ffffff", 70, "#3a1f4a"),
    big_leaf(560, 520, 0.6, -30),
    '<circle cx="530" cy="500" r="8" fill="#c8f59a"/><circle cx="520" cy="498" r="2" fill="#24402a"/>',
    ladybird(400, 590, 1.3, "worried", hat=True, flip=True),
    m(190, 595, 1.05, "thinking", arms="hips"),
])

# 5. Bibi curled up under a leaf, shaking
pics["05"] = scene([f'<rect width="{W}" height="{H}" fill="#2b2a5a"/>',
    '<rect y="470" width="600" height="130" fill="#3a3366"/>',
    glow_worm(500, 130, 0.7, "happy", flip=True),
    big_leaf(380, 380, 1.4, -12),
    caterpillar(390, 520, 1.2, "scared", curled=True),
    '<path d="M330,470 l-12,-6 M332,450 l-14,-2 M450,470 l12,-6 M448,450 l14,-2" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.7"/>',
    m(160, 595, 1.05, "worried", arms="hold"),
])

# 6. "I felt like that on my first day at swimming."
pics["06"] = scene([f'<rect width="{W}" height="{H}" fill="#2b2a5a"/>',
    '<rect y="470" width="600" height="130" fill="#3a3366"/>',
    '<circle cx="190" cy="140" r="90" fill="#ffffff" opacity="0.92"/><circle cx="210" cy="250" r="14" fill="#ffffff" opacity="0.92"/><circle cx="220" cy="280" r="8" fill="#ffffff" opacity="0.92"/>',
    '<g><clipPath id="pool6"><circle cx="190" cy="140" r="80"/></clipPath><g clip-path="url(#pool6)">'
    '<rect x="100" y="140" width="180" height="100" fill="#5aa8e0"/>'
    '<path d="M100,140 q20,-10 40,0 t40,0 t40,0 t40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="4"/>'
    + g(mehar_head(hair=HAIR, **MOODS["worried"]), 190, 230, 0.6) + '</g></g>',
    big_leaf(420, 470, 1.1, -8),
    caterpillar(400, 560, 1.2, "surprised"),
    m(170, 595, 1.05, "shy", arms="cheeks"),
])

# 7. Wobble, wobble, WHOOPS! Mehar hangs from the rope
pics["07"] = scene([ring("bt7", ((300, 540, 260),)),
    '<path d="M30,560 Q300,500 570,560" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="4 8" opacity="0.7"/>',
    tightrope(40, 560, 160, sag=12, ground=520),
    word(300, 110, "WHOOPS!", "#ffffff", 50, "#9a2a3a"),
    hanging(300, 168, 0.95, "scared"),
    crowd(),
])

# 8. Bibi forgets to be scared and hurries along the rope
pics["08"] = scene([ring("bt8", ((300, 540, 260),)),
    tightrope(40, 560, 160, sag=12, ground=520),
    caterpillar(460, 170, 0.8, "happy", flip=True),
    word(470, 70, "I'm coming!", "#ffd23f", 38),
    hanging(300, 168, 0.95, "worried"),
    crowd(),
])

# 9. Back up... and Bibi is in the middle of the tightrope!
pics["09"] = scene([ring("bt9", ((300, 540, 260),)),
    spotlight(320, 290, 120),
    tightrope(40, 560, 290, sag=6, ground=520),
    caterpillar(330, 300, 0.8, "surprised"),
    m(140, 296, 0.95, "amazed", arms="cheeks"),
    word(360, 170, "!", "#ffffff", 70),
    crowd(),
])

# 10. "That's what brave means!" One step, two steps...
pics["10"] = scene([ring("bt10", ((300, 540, 260),)),
    spotlight(320, 290, 220),
    tightrope(40, 560, 290, sag=6, ground=520),
    m(250, 296, 0.95, "laugh", arms="wave"),
    caterpillar(380, 300, 0.8, "proud"),
    word(300, 70, "One step, two steps...", "#ffd23f", 36),
    crowd(),
])

# 11. The whole circus cheers; crumb confetti; a bow and a twirl
pics["11"] = scene([ring("bt11", ((200, 540, 200), (420, 540, 200))),
    crumbs([(80, 120), (160, 80), (260, 140), (350, 70), (440, 130), (520, 90), (120, 230), (480, 240), (300, 210)], 7),
    word(300, 330, "Clap-clap-clap!", "#ffffff", 40),
    caterpillar(400, 560, 1.2, "laugh"),
    ladybird(540, 590, 0.9, "laugh", hat=True, flip=True),
    ant(60, 600, 1.0, holding=crumbs([(0, -10)], 8)),
    m(200, 595, 1.05, "proud", arms="up"),
])

# 12. Back in bed; a tiny spotlight under the rose bush
pics["12"] = scene([bedroom("#2b2a5a"),
    window_frame(70, 70, 210, 170, sky("night", "w12") + star(120, 100, 6) + star(240, 120, 5)
                 + rose_bush(170, 260, 0.45) + spotlight(170, 236, 40, "#fff3a8")),
    mehar_in_bed(370, 470, 0.85, blanket="#9be08a"),
    zzz(450, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
