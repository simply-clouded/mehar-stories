"""Draws the pictures for "Mehar und die Bremer Stadtmusikanten". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "sweater"   # her grey jumper with the lace band: a cool autumn walk in a fairy tale
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#3a2a1a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def autumn(gid, kind="dusk"):
    return [sky(kind, gid), hill("#7a9a4a", 470, 50, back="#9aa65a"),
            '<path d="M240,600 Q290,520 330,470 L370,470 Q360,520 420,600 Z" fill="#c9a46a"/>',
            tree(70, 470, 0.9, "#e8873a"), tree(540, 460, 0.8, "#d4a03a"),
            leaf(150, 200, 0.9, "#e8873a", 30), leaf(470, 260, 0.8, "#d4a03a", -20), leaf(380, 150, 0.7, "#c0504a", 60)]


def dark_wood(gid):
    return [sky("night", gid), forest(dark=True), '<rect y="520" width="600" height="80" fill="#2b3a2a"/>']


def robber_house(x, y, s=1, faces=True):
    """The robbers' cottage in the wood, with three robber faces at the bright window."""
    win = ""
    if faces:
        win = "".join(f'<circle cx="{x + dx*s:.0f}" cy="{y - 52*s:.0f}" r="{9*s:.0f}" fill="#e8b48a"/>'
                      f'<rect x="{x + dx*s - 9*s:.0f}" y="{y - 56*s:.0f}" width="{18*s:.0f}" height="{5*s:.0f}" fill="#1d1a24"/>'
                      f'<path d="M{x + dx*s - 9*s:.0f},{y - 58*s:.0f} a{9*s:.0f},{9*s:.0f} 0 0 1 {18*s:.0f},0 Z" fill="#d42f3c"/>' for dx in (-28, 0, 28))
    return cottage(x, y, s, wall="#c9a27a", roof="#7a4a3a", snow=False, lit=True) + win


def tower(x, y, s=1, mood="happy", tilt=0):
    """Donkey, dog, cat and rooster stacked up, the donkey's hooves at (x, y)."""
    inner = (donkey(0, 0, 0.9, mood) + dog(10, -136, 0.72, mood)
             + cat(14, -192, 0.7, mood) + rooster(6, -292, 0.7, mood))
    return g(f'<g transform="rotate({tilt})">{inner}</g>', x, y, s)


def cake(x, y, s=1):
    return g('<rect x="-40" y="-40" width="80" height="40" rx="6" fill="#f2c99a"/><rect x="-40" y="-40" width="80" height="12" rx="6" fill="#ff8fb1"/>'
             '<circle cx="0" cy="-48" r="8" fill="#ef5350"/>', x, y, s)


def table(x, y, s=1):
    return g('<rect x="-120" y="-90" width="240" height="18" rx="4" fill="#a8774a"/>'
             '<rect x="-110" y="-72" width="14" height="72" fill="#8a5a36"/><rect x="96" y="-72" width="14" height="72" fill="#8a5a36"/>', x, y, s)


def room(gid):
    return ['<rect width="600" height="600" fill="#6a4a3a"/>',
            "".join(f'<rect x="0" y="{y}" width="600" height="4" fill="#5a3a2a"/>' for y in range(60, 480, 60)),
            '<rect x="380" y="110" width="150" height="130" fill="#1b2a5a" stroke="#c9a27a" stroke-width="10"/>',
            '<path d="M455,110 V240 M380,175 H530" stroke="#c9a27a" stroke-width="6"/>',
            '<rect y="480" width="600" height="120" fill="#8a6446"/>']


pics = {}

pics["cover"] = scene(dark_wood("c0") + [moon(500, 110, 44),
    robber_house(505, 545, 1.1),
    tower(250, 590, 0.9, "sing"),
    music_notes([(380, 200), (420, 170), (150, 220)], "#fff3a8"),
    word(300, 145, "Die Bremer Stadtmusikanten", "#fff3a8", 36),
    m(90, 595, 0.85, "joy", arms="up"),
])

# 1. HUI! The wind turns the pages, Mehar is on a country path; an old donkey trots by
pics["01"] = scene(autumn("s1") + [
    magic_book(110, 300, 0.6, title="Märchen"),
    '<path d="M150,280 q60,-40 120,-10" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>',
    word(300, 190, "HUI!", "#ffffff", 56),
    donkey(430, 590, 0.75, "happy"),
    m(200, 595, 0.95, "surprised", arms="cheeks"),
])

# 2. "To Bremen! I can still sing: I-AAA!" Mehar giggles
pics["02"] = scene(autumn("s2") + [
    donkey(400, 590, 0.9, "sing"),
    music_notes([(480, 230), (530, 200), (430, 180)], "#ffffff"),
    word(290, 180, "I-AAA!", "#fff3a8", 54),
    m(140, 595, 1.0, "laugh", arms="cheeks"),
])

# 3. A tired dog, a sad cat, a rooster with a drooping comb: "Too old!"
pics["03"] = scene(autumn("s3", "grey") + [
    dog(110, 580, 0.85, "sad"), cat(270, 590, 0.85, "sad"), rooster(380, 590, 0.9, "sad"),
    word(300, 200, "Zu alt?", "#ffffff", 46),
    m(510, 600, 0.9, "sad", arms="down"),
])

# 4. "Together we're a band!" A rather wonky rehearsal
pics["04"] = scene(autumn("s4") + [
    donkey(230, 590, 0.6, "sing"), dog(375, 590, 0.55, "sing"), cat(465, 590, 0.6, "sing"), rooster(540, 590, 0.65, "sing"),
    music_notes([(120, 280), (260, 250), (380, 300), (500, 260)], "#ffffff"),
    word(300, 180, "I-A! Wau! Miau! Kikeriki!", "#fff3a8", 34),
    m(80, 600, 0.8, "cheeky", arms="up"),
])

# 5. A house with bright windows in the dark wood; the rooster peeks in
pics["05"] = scene(dark_wood("s5") + [moon(520, 110, 36),
    robber_house(380, 560, 1.6),
    rooster(380, 400, 0.6, "surprised"),
    word(380, 200, "Drei Räuber!", "#fff3a8", 40),
    donkey(130, 600, 0.5, "surprised"),
    m(110, 600, 0.85, "worried", arms="hold"),
])

# 6. "I have an idea! All together, on three." Can you guess?
pics["06"] = scene(dark_wood("s6") + [
    robber_house(500, 540, 0.9),
    donkey(320, 600, 0.6, "sad", flip=True), dog(430, 600, 0.5, "sad", flip=True), cat(230, 600, 0.55, "sad"),
    rooster(330, 440, 0.5, "happy", flip=True),
    '<circle cx="150" cy="270" r="34" fill="#fff3a8"/><path d="M140,302 h20 v12 h-20 Z" fill="#c9c9d6"/>'
    '<path d="M150,222 v-16 M110,236 l-10,-10 M190,236 l10,-10" stroke="#fff3a8" stroke-width="4" stroke-linecap="round"/>',
    word(300, 180, "Auf drei!", "#ffffff", 44),
    m(120, 600, 0.9, "thinking", arms="hips"),
])

# 7. The tower: wobble, wobble... nearly tumbling! Mehar holds the donkey tight
pics["07"] = scene(dark_wood("s7") + [
    robber_house(510, 560, 0.9),
    tower(310, 590, 1.0, "surprised", tilt=-6),
    word(300, 160, "Wackel, wackel...", "#ffffff", 40),
    m(170, 600, 0.9, "scared", arms="hold"),
])

# 8. "One, two, THREE!" The windows rattle
pics["08"] = scene(dark_wood("s8") + [
    robber_house(480, 560, 1.2),
    tower(250, 590, 1.0, "sing"),
    music_notes([(370, 220), (420, 260), (160, 230), (120, 300)], "#fff3a8"),
    word(300, 150, "KIKERIKIII!", "#ffffff", 50, "#7a2a2a"),
    m(90, 600, 0.75, "laugh", arms="up"),
])

# 9. The robbers run off into the wood; nobody hurt, only the cake left behind
pics["09"] = scene(dark_wood("s9") + [
    robber_house(150, 560, 1.0, faces=False),
    robber(350, 590, 0.6, "scared"), robber(450, 580, 0.55, "scared", shirt="#5a3a4a"), robber(540, 570, 0.5, "scared", shirt="#3a4a5a"),
    word(380, 200, "Hilfe! Ein Monster!", "#ffffff", 38),
    m(230, 600, 0.8, "surprised", arms="cheeks"),
])

# 10. Inside: a sack of things the robbers took. "We'll give them back!"
pics["10"] = scene(room("r10") + [
    table(400, 560, 1.0), cake(380, 470, 0.9),
    loot_sack(210, 560, 1.0),
    cat(490, 590, 0.6, "happy"), dog(560, 560, 0.5, "happy", flip=True),
    word(300, 170, "Zurück ins Dorf!", "#fff3a8", 42),
    m(90, 600, 0.95, "determined", arms="point"),
])

# 11. The village party: the band plays and everybody dances
pics["11"] = scene([sky("day", "s11"), hill("#7a9a4a", 470, 40, back="#9aa65a"),
    bunting(20, 580, 230, 40),
    man(500, 590, 0.6, "laugh", arms="wave", turban="#3f7be8", mustache=False),
    loot_sack(560, 590, 0.4),
    donkey(190, 590, 0.6, "sing"), dog(330, 590, 0.5, "sing"), cat(400, 590, 0.5, "sing"), rooster(310, 450, 0.5, "sing"),
    music_notes([(200, 300), (330, 330), (450, 290)], "#ffffff"),
    word(300, 180, "Genau richtig!", "#fff3a8", 44),
    m(70, 600, 0.75, "joy", arms="wave"),
])

# 12. The fairy-tale book snaps shut; Mehar in bed: "I-A", she yawns
pics["12"] = scene([bedroom("#3b3770", "#5a4636"),
    window_frame(330, 70, 230, 210, sky("night", "w12") + moon(470, 140, 34, mood="sleepy")
                 + robber_house(420, 270, 0.4, faces=False)),
    magic_book(110, 330, 0.5, glow=False, title="Märchen"),
    mehar_in_bed(260, 470, 1.0),
    zzz(400, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
