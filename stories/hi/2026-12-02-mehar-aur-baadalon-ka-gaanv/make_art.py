"""Draws the pictures for "मेहर और बादलों का गाँव" (Mehar aur baadalon ka gaanv). Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "raincoat"   # her yellow raincoat and red wellies: she is off to find the lost rain
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffffff", size=44, edge="#3a5a9a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def bhola(x, y, s=0.8, mood="happy", pink=False, cid="bh"):
    return puff_cloud(x, y, s, mood, color="#ffd9e8" if pink else "#ffffff", shade="#f6bfd6" if pink else "#dfe8f7", cid=cid)


def daadi(x, y, s=1.1, mood="worried"):
    """Badal-daadi: a big old cloud with round glasses and a little bun."""
    return (puff_cloud(x, y, s, mood, color="#f4f6fb", shade="#d6deec", cid="daadi")
            + g('<circle cx="0" cy="-70" r="22" fill="#f4f6fb"/>'
                '<circle cx="-22" cy="-2" r="13" fill="none" stroke="#7a5a8a" stroke-width="3"/><circle cx="22" cy="-2" r="13" fill="none" stroke="#7a5a8a" stroke-width="3"/>'
                '<path d="M-9,-2 h18" stroke="#7a5a8a" stroke-width="3"/>', x, y, s))


def village(gid, kind="day"):
    return [sky(kind, gid), cloud_land(470), cloud_house(80, 440, 0.8, "#9fd6ff"), cloud_house(525, 450, 0.7, "#ffc2d6")]


def dry_land(y=470):
    return (hill("#c9a46a", y, 40, back="#b8925a")
            + "".join(f'<path d="M{cx},{y + 50} l14,10 l-6,14 M{cx + 60},{y + 80} l-12,8 l8,12" fill="none" stroke="#8a6a3a" stroke-width="3" stroke-linecap="round"/>'
                      for cx in (60, 240, 420)))


def sun(x, y, r=40, hot=False):
    rays = "".join(f'<path d="M{x + (r + 8)*math.cos(a):.0f},{y + (r + 8)*math.sin(a):.0f} L{x + (r + 24)*math.cos(a):.0f},{y + (r + 24)*math.sin(a):.0f}" stroke="#ffb020" stroke-width="6" stroke-linecap="round"/>'
                   for a in [i * math.pi / 5 for i in range(10)])
    face = (f'<circle cx="{x - r*0.3:.0f}" cy="{y - r*0.1:.0f}" r="{r*0.08:.1f}" fill="#8a4a10"/><circle cx="{x + r*0.3:.0f}" cy="{y - r*0.1:.0f}" r="{r*0.08:.1f}" fill="#8a4a10"/>'
            f'<path d="M{x - r*0.3:.0f},{y + r*0.25:.0f} Q{x},{y + r*0.5:.0f} {x + r*0.3:.0f},{y + r*0.25:.0f}" fill="none" stroke="#8a4a10" stroke-width="3" stroke-linecap="round"/>')
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd23f"/>' + face


pics = {}

pics["cover"] = scene(village("gc") + [
    rain([(330, 300), (360, 340), (300, 360), (390, 300), (420, 350)], 7),
    bhola(360, 220, 0.85, "laugh", pink=True, cid="bhc"),
    kite(510, 190, 0.7),
    m(220, 590, 1.05, "joy", arms="wave"),
])

# 1. Hot, dry land; the kite lifts Mehar up: frrr!
pics["01"] = scene([sky("day", "g1"), sun(90, 160, 40, True), dry_land(470),
    peacock(480, 560, 0.8, mood="sad", flip=True),
    kite(420, 150, 0.9, string=(314, 238)),
    '<path d="M120,260 q40,-14 80,0 M110,300 q40,-14 90,0" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.8"/>',
    word(130, 360, "फ़र्र्र!", "#ffffff", 46),
    m(270, 380, 0.95, "amazed", arms="up"),
])

# 2. The cloud village: the rain is lost
pics["02"] = scene(village("g2") + [
    daadi(370, 300, 1.15, "worried"),
    word(370, 170, "?", "#3a5a9a", 60, "#ffffff"),
    m(160, 590, 1.05, "worried", arms="cheeks"),
])

# 3. A trail of shiny drops: tap, tap, tap!
pics["03"] = scene(village("g3") + [
    rain([(250, 560), (320, 545), (390, 550), (450, 530), (500, 510)], 9, "#5aa8e0"),
    sparkles([(250, 535), (390, 525), (500, 485)], "#ffffff", 3),
    word(400, 250, "टप, टप, टप!", "#5aa8e0", 42, "#ffffff"),
    m(150, 600, 1.05, "curious", arms="point"),
])

# 4. Bhola and the big jar: can you guess why?
pics["04"] = scene([sky("day", "g4"), cloud_land(470), cloud_house(450, 440, 1.2, "#ffc2d6", lit=True),
    drop_jar(420, 560, 0.85),
    bhola(290, 400, 0.75, "shy", cid="bh4"),
    word(300, 210, "?", "#3a5a9a", 70, "#ffffff"),
    m(130, 600, 1.0, "surprised", arms="cheeks"),
])

# 5. "Thief!" ... Bhola cries
pics["05"] = scene(village("g5") + [
    drop_jar(400, 570, 0.8),
    bhola(410, 410, 0.75, "sad", cid="bh5"),
    rain([(360, 470, ), (460, 470)], 5, "#7fb3ff"),
    word(200, 220, "चोर!", "#ffffff", 46, "#c0504a"),
    m(170, 600, 1.05, "cross", arms="hips"),
])

# 6. Sorry, Bhola
pics["06"] = scene(village("g6") + [
    drop_jar(470, 570, 0.7),
    bhola(380, 400, 0.75, "surprised", cid="bh6"),
    word(230, 220, "सॉरी, भोला", "#ffffff", 38, "#7a5a8a"),
    m(200, 600, 1.05, "shy", arms="down"),
])

# 7. Raindrops never get lost: river, sea, sun, steam, cloud
pics["07"] = scene([sky("day", "g7"), sun(90, 180, 36),
    hill("#6cc070", 470, 30),
    '<path d="M0,560 Q150,520 300,560 T600,540 V600 H0 Z" fill="#3f8fd0"/>',
    '<path d="M60,480 C140,500 200,520 260,550" fill="none" stroke="#3f8fd0" stroke-width="18" stroke-linecap="round"/>',
    "".join(f'<path d="M{sx},540 q-14,-30 0,-60 q14,-30 0,-60" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/>' for sx in (400, 450, 500)),
    '<path d="M450,400 L450,330" stroke="#ffffff" stroke-width="5" opacity="0.8"/><path d="M438,340 L450,318 L462,340 Z" fill="#ffffff" opacity="0.9"/>',
    bhola(450, 240, 0.7, "surprised", cid="bh7"),
    word(450, 160, "सच?", "#3a5a9a", 40, "#ffffff"),
    m(200, 470, 0.85, "thinking", arms="point"),
])

# 8. The jar slips off the edge!
pics["08"] = scene([sky("day", "g8"),
    '<path d="M0,380 Q80,340 160,380 Q240,340 330,390 L340,600 H0 Z" fill="#ffffff"/>',
    '<path d="M330,390 Q350,500 330,600" fill="none" stroke="#dfe8f7" stroke-width="10"/>',
    g(drop_jar(0, 0, 0.7), 450, 470, 1, 'transform="translate(450 470) rotate(35)"') if False else
    f'<g transform="translate(460 470) rotate(35)">{drop_jar(0, 0, 0.7)}</g>',
    '<path d="M400,360 q-10,-20 0,-40 M520,380 q14,-14 10,-36" fill="none" stroke="#3a5a9a" stroke-width="4" stroke-linecap="round"/>',
    bhola(300, 240, 0.6, "worried", cid="bh8"),
    word(460, 250, "अरे, रुको!", "#ffffff", 40, "#c0504a"),
    m(130, 560, 0.95, "scared", arms="cheeks"),
])

# 9. The kite string saves the jar
pics["09"] = scene([sky("day", "g9"),
    '<path d="M0,380 Q80,340 160,380 Q240,340 330,390 L340,600 H0 Z" fill="#ffffff"/>',
    f'<g transform="translate(450 480) rotate(15)">{drop_jar(0, 0, 0.7)}</g>',
    '<path d="M190,430 C280,380 380,400 430,430" fill="none" stroke="#c0504a" stroke-width="4"/>',
    '<ellipse cx="450" cy="430" rx="50" ry="12" fill="none" stroke="#c0504a" stroke-width="4"/>',
    kite(250, 230, 0.6),
    bhola(330, 300, 0.55, "worried", cid="bh9"),
    word(300, 170, "धीरे-धीरे!", "#ffffff", 40),
    m(150, 560, 0.95, "determined", arms="point"),
])

# 10. Chham-chham-chham! The rain comes, the peacocks dance
pics["10"] = scene([sky("day", "g10"),
    hill("#4fa65a", 480, 40, back="#6cc070"),
    '<ellipse cx="200" cy="560" rx="80" ry="16" fill="#7fc0ee"/>',
    rain([(x, y) for x in range(300, 580, 40) for y in (300, 370, 440) if (x // 40 + y // 70) % 2 == 0], 7),
    peacock(470, 590, 0.9, dance=True),
    '<path d="M0,250 Q70,200 140,250 Q210,200 260,250 L260,300 H0 Z" fill="#ffffff"/>',
    m(120, 260, 0.6, "joy", arms="up"),
    bhola(430, 200, 0.85, "laugh", pink=True, cid="bh10"),
    word(300, 380, "छम-छम-छम!", "#ffffff", 40),
    '<path d="M170,540 q-10,-20 -24,-24 M230,540 q10,-20 24,-24" stroke="#7fc0ee" stroke-width="5" stroke-linecap="round" fill="none"/>',
])

# 11. Down the rainbow, home to bed
pics["11"] = scene([bedroom("#3b4f7f"),
    window_frame(360, 70, 200, 160, sky("dusk", "w11") + cloud(460, 220, 0.4, "happy", rainbow=True, cid="rb11")
                 + rain([(390, 110), (420, 150), (520, 120), (500, 180)], 5)),
    mehar_in_bed(330, 460, 0.95, blanket="#ffd23f"),
    zzz(420, 320),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
