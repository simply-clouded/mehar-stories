"""Draws the pictures for "Mehar and the Dragon's Treasure". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "teddy"   # her black satin suit with the teddy patches: a night-time adventure
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
PIP = "#5cc46a"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#3a1f4a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def gold_brush(x, y, angle=0, s=1):
    """Mehar's golden paintbrush (bristles up), held at (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({angle}) scale({s})">'
            '<rect x="-5" y="-74" width="10" height="68" rx="5" fill="#ffd23f" stroke="#c9861a" stroke-width="2"/>'
            '<rect x="-7" y="-86" width="14" height="14" rx="2" fill="#e8e2c8"/>'
            '<path d="M-7,-86 Q0,-116 7,-86 Z" fill="#3f7be8"/>'
            '<circle cx="0" cy="-40" r="12" fill="#fff6c8" opacity="0.35"/></g>')


def speed(x, y, n=3, color="#ffffff"):
    return "".join(f'<path d="M{x},{y + i*22} h-{60 - i*10}" stroke="{color}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>' for i in range(n))


def hall(gid="hall"):
    """Inside Pip's castle: a round stone hall with a window full of stars."""
    stones = "".join(f'<rect x="{x + (20 if r % 2 else 0)}" y="{60 + r*70}" width="72" height="58" rx="10" fill="#5a4f8e" opacity="0.55"/>'
                     for r in range(6) for x in range(-30, 620, 84))
    return (f'<rect width="{W}" height="{H}" fill="#3e356e"/>' + stones
            + '<path d="M240,40 h120 v130 a60,60 0 0 1 -120,0 Z" fill="#1b1a46" transform="translate(0 0)"/>'
            + star(270, 90, 6) + star(330, 70, 5) + star(310, 140, 4)
            + '<rect y="480" width="600" height="120" fill="#6a5a8a"/><rect y="474" width="600" height="10" fill="#00000030"/>')


def torch(x, y, lit=True):
    out = f'<rect x="{x - 6}" y="{y}" width="12" height="40" rx="4" fill="#8a5a36"/>'
    if lit:
        out += (f'<circle cx="{x}" cy="{y - 10}" r="26" fill="#ffd23f" opacity="0.25"/>'
                f'<path d="M{x},{y - 30} C{x + 14},{y - 14} {x + 10},{y} {x},{y} C{x - 10},{y} {x - 14},{y - 14} {x},{y - 30} Z" fill="#ff9a3d"/>'
                f'<path d="M{x},{y - 18} C{x + 6},{y - 8} {x + 5},{y} {x},{y} C{x - 5},{y} {x - 6},{y - 8} {x},{y - 18} Z" fill="#ffd23f"/>')
    else:
        out += f'<rect x="{x - 9}" y="{y - 6}" width="18" height="8" rx="3" fill="#5e3a22"/>'
    return out


def night_hill(gid):
    return [sky("night", gid), hill("#2f5f6b", 500, 50, back="#264f5c")]


def tears(x, y):
    return "".join(f'<path d="M{x + dx},{y + dy} q-6,12 0,16 q6,-4 0,-16 Z" fill="#c9d6ea" opacity="0.9"/>' for dx, dy in ((0, 0), (14, 26), (-8, 40)))


def framed_picture(x, y, s=1):
    """Mehar's painting of Pip and his friends, in a gold frame, centred at (x, y)."""
    inner = ('<rect x="-110" y="-80" width="220" height="160" fill="#2b2a6a"/>'
             '<rect x="-110" y="30" width="220" height="50" fill="#3f9a55"/>'
             + moon(70, -40, 22, glow=False)
             + g(dragon(0, 0, 0.42, "laugh"), -20, 74)
             + bunny(-80, 74, 0.38) + g(lion(0, 0, 0.3, "happy"), 60, 78)
             + star(-70, -50, 6) + star(0, -60, 5))
    return g('<rect x="-124" y="-94" width="248" height="188" rx="8" fill="#ffd23f" stroke="#c9861a" stroke-width="5"/>'
             '<clipPath id="pic11"><rect x="-110" y="-80" width="220" height="160"/></clipPath>'
             f'<g clip-path="url(#pic11)">{inner}</g>', x, y, s)


pics = {}

pics["cover"] = scene([sky("night", "s0"), moon(480, 100, 56),
    star(80, 70, 7), star(200, 120, 5), star(560, 220, 5),
    hill("#2f5f6b", 510, 50, back="#264f5c"),
    castle(470, 470, 0.5, wall="#cfc6f0", roof="#5cc46a"),
    treasure_heap(300, 590, 0.9),
    dragon(390, 470, 0.75, "laugh", color=PIP),
    word(300, 210, "The Dragon's Treasure", "#ffd23f", 40),
    m(150, 595, 1.0, "joy", arms="wave"),
])

# 1. Painting the moon; WHOOSH, a little dragon snatches the brush
pics["01"] = scene([bedroom("#3b3770", "#5a4636"),
    window_frame(330, 70, 230, 210, sky("night", "w1") + moon(470, 150, 40) + star(380, 110, 5) + star(530, 240, 4)),
    easel(110, 560, 0.85, inside='<rect x="-100" y="-300" width="200" height="160" fill="#1b2a6a"/>'
          '<circle cx="0" cy="-220" r="46" fill="#fff3c4"/><path d="M-100,-300 L-40,-140" stroke="#fff3c4" stroke-width="0"/>', cid="e1"),
    dragon(420, 330, 0.55, "laugh", color=PIP),
    gold_brush(486, 262, 70, 0.8),
    speed(320, 220),
    word(450, 440, "WHOOSH!", "#ffffff", 46),
    m(290, 595, 1.0, "surprised", arms="cheeks"),
])

# 2. Sliding down a moonbeam to the castle on the hill
pics["02"] = scene(night_hill("s2") + [moon(110, 110, 60),
    star(300, 60, 6), star(420, 110, 5), star(560, 60, 6), star(230, 160, 4),
    moonbeam(140, 150, 470, 470, 40, 200),
    castle(470, 500, 0.62, wall="#cfc6f0", roof="#5cc46a"),
    '<g transform="rotate(28 280 330)">' + m(280, 400, 0.8, "joy", arms="up") + '</g>',
    word(220, 520, "Wheeee!", "#fff3a8", 46),
])

# 3. A mountain of shiny things, and the dragon on top: MINE!
pics["03"] = scene([hall("h3"), torch(60, 220), torch(540, 220),
    treasure_heap(380, 560, 1.15, top=gold_brush(70, -150, 20, 0.8)),
    dragon(330, 380, 0.62, "proud", color=PIP),
    word(400, 170, "MINE!", "#ffd23f", 56),
    m(120, 595, 1.0, "amazed", arms="cheeks"),
])

# 4. "That's MY brush!" Hands on hips; the dragon hugs his heap
pics["04"] = scene([hall("h4"), torch(60, 220), torch(540, 220),
    treasure_heap(400, 570, 1.1, top=gold_brush(70, -150, 20, 0.8)),
    dragon(360, 400, 0.62, "cross", color=PIP),
    word(400, 200, "Mine, mine, mine!", "#ffffff", 34),
    m(130, 595, 1.05, "cross", arms="hips"),
])

# 5. Climbing the heap... CRASH! A big bell rolls at the little dragon
pics["05"] = scene([hall("h5"), torch(60, 220), torch(540, 220),
    treasure_heap(330, 580, 1.0, spill=True),
    dragon(470, 560, 0.5, "surprised", color=PIP, flip=True),
    brass_bell(360, 560, 1.1, angle=-30),
    '<path d="M270,520 h-40 M276,540 h-50 M270,560 h-40" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>',
    word(300, 180, "CRASH!", "#ffffff", 56, "#9a2a3a"),
    m(250, 450, 0.85, "scared", arms="up"),
])

# 6. Mehar pulls him away in time; smoky tears. Can you guess why?
pics["06"] = scene([hall("h6"), torch(60, 220), torch(540, 220),
    treasure_heap(470, 600, 0.6, spill=True),
    brass_bell(540, 590, 0.9, angle=20),
    word(470, 400, "Clang-a-lang!", "#ffd23f", 34),
    dragon(300, 590, 0.75, "sad", color=PIP),
    '<circle cx="410" cy="440" r="14" fill="#c9c9d6" opacity="0.6"/><circle cx="430" cy="410" r="10" fill="#c9c9d6" opacity="0.45"/>',
    word(300, 170, "?", "#ffffff", 70),
    m(130, 595, 1.0, "worried", arms="hold"),
])

# 7. "I'm Pip. I thought treasure would bring someone to play with me."
pics["07"] = scene([sky("night", "s7"), hill("#2f5f6b", 470, 30, back="#264f5c"),
    moon(500, 100, 46, mood="sad"), star(100, 80, 5), star(300, 50, 4),
    castle(300, 470, 0.45, wall="#cfc6f0", roof="#5cc46a", lit=False),
    '<circle cx="460" cy="290" r="70" fill="#ffffff" opacity="0.9"/><circle cx="410" cy="390" r="14" fill="#ffffff" opacity="0.9"/><circle cx="395" cy="430" r="8" fill="#ffffff" opacity="0.9"/>',
    dragon(450, 335, 0.3, "sad", color=PIP),
    dragon(330, 590, 0.75, "sad", color=PIP),
    m(130, 595, 1.0, "sad", arms="down"),
])

# 8. "Treasure doesn't bring friends. Sharing does!"
pics["08"] = scene([hall("h8"), torch(60, 220), torch(540, 220, lit=False),
    treasure_heap(480, 600, 0.55),
    dragon(330, 590, 0.75, "surprised", color=PIP),
    word(300, 150, "All of it?", "#ffffff", 42),
    '<path d="M240,300 c0,-20 30,-20 30,0 c0,-20 30,-20 30,0 c0,24 -30,40 -30,48 c0,-8 -30,-24 -30,-48 Z" fill="#ff7fa0"/>',
    m(140, 595, 1.0, "thinking", arms="hold"),
])

# 9. Giving back: a bell for Hasi, a crown for Raja Singh
pics["09"] = scene([sky("night", "s9"), moon(510, 90, 42), star(80, 60, 5), star(260, 40, 5),
    hill("#2f6b4f", 470, 40, back="#2a5e47"),
    lion(440, 590, 0.75, "happy", crown=True),
    bunny(240, 580, 0.9),
    brass_bell(290, 470, 0.5, color="#dfe6f2", shade="#9aa7bd"),
    dragon(120, 360, 0.5, "happy", color=PIP),
    word(330, 220, "Thank you, Pip!", "#ffd23f", 40),
    m(90, 595, 0.85, "happy", arms="wave"),
])

# 10. Chanda Mama's star; hide-and-seek; Pip lights the lanterns. Poof!
pics["10"] = scene([sky("night", "s10"), moon(470, 120, 60), star(390, 70, 12, face=True),
    hill("#2f5f6b", 500, 40, back="#264f5c"),
    castle(300, 510, 0.55, wall="#cfc6f0", roof="#5cc46a"),
    lantern(140, 380, 1.0), lantern(460, 400, 1.0),
    dragon(210, 520, 0.55, "happy", fire=True, color=PIP),
    word(400, 300, "Poof!", "#ffd23f", 40),
    bunny(420, 590, 0.8, ear_flop=True),
    m(100, 595, 0.85, "laugh", arms="up"),
])

# 11. Mehar's painting: "THIS is my treasure now."
pics["11"] = scene([hall("h11"), torch(60, 220), torch(540, 220),
    framed_picture(300, 230, 1.0),
    dragon(380, 590, 0.7, "proud", color=PIP),
    word(400, 420, "My treasure!", "#ffd23f", 38),
    m(140, 595, 1.0, "proud", arms="wave", holding=gold_brush(0, 10, 25, 0.8)),
])

# 12. Home in bed; far away a little dragon snores under his picture
pics["12"] = scene([bedroom("#2e2a5e", "#4a3a30"),
    window_frame(330, 70, 230, 210, sky("night", "w12") + moon(500, 130, 34, mood="sleepy")
                 + hill("#2f5f6b", 260, 20) + castle(420, 262, 0.18, wall="#cfc6f0", roof="#5cc46a")),
    gold_brush(110, 300, -20, 0.9),
    mehar_in_bed(260, 470, 1.0),
    zzz(400, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
