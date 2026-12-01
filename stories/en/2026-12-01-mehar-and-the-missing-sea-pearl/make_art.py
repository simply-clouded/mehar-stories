"""Draws the pictures for "Mehar and the Missing Sea Pearl". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "romper"   # her pink striped summer romper and pigtails, for a splashy trip under the sea
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, helmet=True, **kw):
    """Mehar under the sea, with a magic bubble around her head so she can breathe."""
    kw.setdefault("hair", "pigtails")
    out = mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)
    if helmet:
        out += (f'<circle cx="{x}" cy="{y - 168*s:.0f}" r="{74*s:.0f}" fill="#e6fbff" fill-opacity="0.16" stroke="#e6fbff" stroke-width="3"/>'
                f'<path d="M{x - 46*s:.0f},{y - 196*s:.0f} q{14*s:.0f},{-26*s:.0f} {40*s:.0f},{-30*s:.0f}" fill="none" stroke="#ffffff" stroke-width="{5*s:.1f}" stroke-linecap="round" opacity="0.8"/>')
    return out


def word(x, y, text, color="#ffffff", size=46, edge="#14508a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def granny(x, y, s=1, mouth="closed", eyes="open"):
    return tortoise(x, y, s, mouth=mouth, eyes=eyes, blush=True)


def stand(x, y, s=1, lit=False):
    """The shell stand where the Moon Pearl sits."""
    return g('<path d="M-30,0 L-18,-60 H18 L30,0 Z" fill="#f2d7b0" stroke="#d9b98a" stroke-width="3"/>'
             '<path d="M-40,-60 Q0,-40 40,-60 Q0,-90 -40,-60 Z" fill="#ffb3c7"/>'
             + (pearl(0, -74, 16) if lit else ""), x, y, s)


def ink_spots(points):
    return "".join(f'<ellipse cx="{px}" cy="{py}" rx="{9 - i*0.4:.1f}" ry="5" fill="#7d48b8"/>' for i, (px, py) in enumerate(points))


def town(dark=0.0, lit=True):
    return [shell_house(470, 480, 0.75, "#ffb37a", lit), shell_house(560, 470, 0.5, "#9fd6ff", lit),
            coral(380, 500, 0.7, "#ff7f8f"), seaweed(40, 520, 0.9), seaweed(560, 540, 0.7, "#2f9a5a")]


school = lambda: "".join(fish(fx, fy, fs, c, flip=fl) for fx, fy, fs, c, fl in
                         ((90, 120, 0.6, "#ff9a3d", False), (150, 160, 0.5, "#ffd23f", False), (480, 110, 0.6, "#ff7fb6", True), (540, 160, 0.5, "#7fe0c0", True)))

pics = {}

pics["cover"] = scene([under_sea("sea-c")] + town() + [
    stand(300, 330, 0.9, lit=True),
    octopus(140, 480, 0.75, "happy", arms="up"),
    crab(520, 560, 0.55, "happy", claws="up"),
    school(),
    m(320, 590, 1.0, "joy", arms="wave"),
    bubbles([(240, 200, 10), (260, 160, 6), (380, 230, 8), (400, 190, 5)]),
])

# 1. A giant bubble: SPLOOSH!
pics["01"] = scene([under_sea("sea-1")] + town() + [
    '<path d="M0,0 H600 V40 Q450,70 300,40 T0,40 Z" fill="#ffffff" opacity="0.5"/>',
    f'<circle cx="290" cy="330" r="160" fill="#e6fbff" fill-opacity="0.15" stroke="#ffffff" stroke-width="5"/>',
    '<path d="M190,260 q30,-60 90,-70" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.7"/>',
    mehar(290, 450, 1.0, mood="joy", outfit=OUTFIT, hair="pigtails", arms="up"),
    bubbles([(110, 120, 14), (480, 150, 18), (500, 220, 8), (90, 200, 8)]),
    word(300, 140, "SPLOOSH!", size=54),
    school(),
])

# 2. The Moon Pearl is gone
pics["02"] = scene([under_sea("sea-2", dark=0.45)] + town(lit=False) + [
    stand(300, 470, 1.0, lit=False),
    word(300, 340, "?", "#ffe680", 70),
    granny(110, 520, 0.9, mouth="open"),
    fish(470, 220, 0.6, "#ff9a3d", "scared", flip=True), fish(520, 280, 0.5, "#ffd23f", "scared", flip=True),
    m(440, 600, 0.95, "worried", arms="cheeks"),
])

# 3. Ollie, very, very busy
pics["03"] = scene([under_sea("sea-3", dark=0.3)] + town(lit=False) + [
    rock(150, 520, 0.9),
    octopus(200, 360, 0.95, "sly", arms="up"),
    '<path d="M110,280 q-30,10 -50,-6 M120,320 q-40,6 -60,-14" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.6"/>',
    m(430, 600, 1.0, "curious", arms="down"),
    bubbles([(260, 200, 8), (280, 170, 5)]),
])

# 4. Poor Mr Pinch
pics["04"] = scene([under_sea("sea-4", dark=0.3)] + town(lit=False) + [
    crab(300, 520, 1.1, "sad"),
    fish(120, 220, 0.8, "#ff9a3d", "scared"), fish(180, 300, 0.6, "#ffd23f", "scared"),
    fish(480, 220, 0.8, "#ff7fb6", "scared", flip=True), fish(430, 300, 0.6, "#7fe0c0", "scared", flip=True),
    word(150, 150, "Psst...", "#ffffff", 32), word(460, 150, "Psst...", "#ffffff", 32),
    m(110, 600, 0.85, "worried", arms="down"),
])

# 5. Wait, no clues yet!
pics["05"] = scene([under_sea("sea-5", dark=0.3)] + town(lit=False) + [
    crab(470, 560, 0.7, "sad"),
    octopus(110, 470, 0.7, "worried"),
    m(290, 600, 1.1, "thinking", arms="down"),
])

# 6. A trail of ink spots: can you guess?
pics["06"] = scene([under_sea("sea-6", dark=0.3),
    cave(470, 520, 0.9, color="#6a7aa8", dark="#1b2450"),
    seaweed(40, 520, 0.9),
    ink_spots([(150, 560), (210, 545), (270, 556), (330, 540), (390, 548), (440, 530)]),
    word(470, 300, "?", "#ffe680", 90),
    m(130, 600, 0.95, "surprised", arms="point"),
])

# 7. "It was me."
pics["07"] = scene([under_sea("sea-7", dark=0.35),
    cave(300, 520, 1.6, color="#6a7aa8", dark="#1b2450"),
    octopus(330, 500, 0.9, "sad"),
    m(130, 600, 0.95, "sad", arms="down"),
])

# 8. Brave truth, and sorry
pics["08"] = scene([under_sea("sea-8", dark=0.25)] + town(lit=False) + [
    octopus(250, 520, 0.8, "shy", arms="hug"),
    crab(430, 560, 0.8, "happy", claws="up"),
    word(430, 300, "Sorry!", "#ffe680", 40),
    m(130, 600, 0.95, "happy", arms="hold"),
])

# 9. Clammy is fast asleep
pics["09"] = scene([under_sea("sea-9", dark=0.25),
    seaweed(40, 520, 0.9), coral(560, 520, 0.8),
    clam(300, 520, 1.3, mood="asleep"),
    zzz(390, 300),
    word(300, 180, "Knock, knock!", "#ffffff", 42),
    octopus(500, 470, 0.6, "worried"),
    m(110, 600, 0.9, "determined", arms="up"),
])

# 10. Everybody, tickle!
pics["10"] = scene([under_sea("sea-10")] + [
    seaweed(40, 520, 0.9), coral(560, 520, 0.8),
    clam(300, 510, 1.2, mood="laugh"),
    octopus(450, 470, 0.7, "laugh", arms="up"),
    crab(180, 560, 0.6, "happy", claws="up"),
    word(300, 180, "HA-HA-HA!", "#ffe680", 50),
    m(80, 600, 0.85, "laugh", arms="up"),
])

# 11. Coral Town glows again
pics["11"] = scene([under_sea("sea-11")] + town() + [
    stand(300, 400, 0.9, lit=True),
    granny(110, 520, 0.8),
    octopus(380, 520, 0.6, "happy", arms="up"), pearl(440, 440, 9),
    crab(530, 570, 0.5, "happy", claws="up"),
    school(),
    m(250, 600, 0.95, "proud", arms="wave"),
])

# 12. Home in bed
pics["12"] = scene([bedroom("#2f4f7f"),
    window_frame(360, 70, 200, 160, sky("night", "w12") + moon(470, 140, 30, "sleepy")),
    '<rect x="40" y="380" width="90" height="90" rx="6" fill="#8a5a3c"/>',
    shell_house(85, 380, 0.35, "#ffb37a", True),
    '<circle cx="85" cy="355" r="40" fill="#ffe38a" opacity="0.18"/>',
    mehar_in_bed(330, 460, 0.95, blanket="#7fc8e8"),
    zzz(420, 320),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
