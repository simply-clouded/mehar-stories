"""Zeichnet die Bilder zu "Mehar auf dem Schneckenplaneten". Start: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "astronaut"   # her white space suit for a trip to another planet
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
STARS = [(40, 60), (120, 140), (210, 50), (300, 110), (380, 40), (470, 130), (560, 70), (80, 260), (530, 250), (250, 220)]


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "space")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#2c1a4a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def space(gid, dark=False):
    p = [sky("night", gid)]
    if dark:
        p.append(f'<rect width="{W}" height="{H}" fill="#0a0a24" opacity="0.45"/>')
    p.append("".join(star(x, y, 5 if i % 3 else 8) for i, (x, y) in enumerate(STARS)))
    return p


def lotti(x, y, s=1, mood="happy", flip=False):
    return snail(x, y, s, shell="#ff8fb1", mood=mood, flip=flip)


def sign(x, y):
    return g('<rect x="-6" y="-120" width="12" height="120" fill="#8a5a36"/>'
             '<rect x="-90" y="-170" width="180" height="70" rx="12" fill="#fff6e0" stroke="#8a5a36" stroke-width="5"/>'
             f'<text x="0" y="-142" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="22" fill="#5b2a86">Planet Gemach</text>'
             f'<text x="0" y="-114" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="20" fill="#e2445c">Bitte langsam!</text>', x, y)


def notes(points):
    return "".join(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="34" fill="#fff3a8">♪</text>' for x, y in points)


pics = {}

pics["cover"] = scene(space("cv") + [
    ringed_planet(470, 130, 36),
    planet_ground(470),
    star_flower(420, 560, 0.95, open_=True),
    lotti(500, 590, 0.6, "laugh", flip=True),
    m(190, 595, 1.1, "joy", arms="wave"),
])

# 1. Immer in Eile. Eine Rakete vor dem Fenster
pics["01"] = scene([bedroom("#2b2a5a"),
    window_frame(330, 110, 230, 230, sky("night", "w1") + star(380, 160, 6) + star(520, 150, 8) + rocket(450, 320, 0.7, mood="happy")),
    word(445, 410, "Einsteigen!", "#fff3a8", 38),
    mehar(170, 595, 1.05, mood="surprised", outfit="pyjama", arms="cheeks"),
])

# 2. WUSCH! Planet Gemach: "Bitte langsam!"
pics["02"] = scene(space("s2") + [
    ringed_planet(120, 140, 30, "#7fc0ee", "#d8f1ff"),
    planet_ground(470),
    rocket(470, 560, 0.85, mood="happy"),
    sign(290, 520),
    word(470, 170, "WUSCH!", "#fff3a8", 50),
    m(110, 600, 0.95, "laugh", arms="hips"),
])

# 3. Schnecken so groß wie Ponys! Lotti
pics["03"] = scene(space("s3") + [
    planet_ground(470),
    snail(520, 470, 0.4, shell="#7fc0ee", flip=True), snail(430, 480, 0.35, shell="#ffd23f", flip=True),
    lotti(420, 590, 1.05, "happy", flip=True),
    m(150, 600, 1.0, "amazed", arms="up"),
])

# 4. "Langsam, langsam, Schritt für Schritt..." Mehar trippelt ungeduldig
pics["04"] = scene(space("s4") + [
    planet_ground(470),
    snail(330, 570, 0.5, shell="#7fc0ee", mood="laugh"), snail(80, 580, 0.45, shell="#ffd23f", mood="laugh"),
    lotti(220, 590, 0.6, "laugh"),
    notes([(110, 380), (250, 350), (380, 390)]),
    word(300, 230, "Langsam, langsam...", "#fff3a8", 36),
    m(500, 600, 0.95, "cross", arms="hips", flip=True),
])

# 5. Hopp, hopp, hopp! Große Mondsprünge
pics["05"] = scene(space("s5") + [
    planet_ground(500, bump=30),
    '<path d="M60,520 q60,-120 120,-30 q60,-140 130,-40" fill="none" stroke="#ffffff" stroke-width="5" stroke-dasharray="6 14" stroke-linecap="round" opacity="0.7"/>',
    rock(120, 560, 0.5), rock(260, 540, 0.4),
    '<circle cx="560" cy="520" r="5" fill="#ff8fb1"/><circle cx="580" cy="524" r="4" fill="#ffd23f"/><circle cx="545" cy="526" r="4" fill="#7fc0ee"/>',
    word(210, 190, "Hopp, hopp, hopp!", "#fff3a8", 38),
    m(400, 450, 1.0, "joy", arms="up"),
])

# 6. Oh weh! Alle Hügel sehen gleich aus
pics["06"] = scene(space("s6", dark=True) + [
    '<path d="M0,420 Q100,360 200,420 T400,420 T600,420 V600 H0 Z" fill="#5e3a92"/>',
    planet_ground(480, "#6f44a8", "#563388", 30),
    word(300, 200, "Wo seid ihr?", "#ffffff", 42, "#2c1a4a"),
    m(300, 600, 1.05, "scared", arms="cheeks"),
])

# 7. Eine Silberspur glitzert. Was glaubst du?
pics["07"] = scene(space("s7", dark=True) + [
    planet_ground(470, "#6f44a8", "#563388"),
    silver_trail("M600,450 C480,470 420,520 300,520 C200,520 160,560 120,600", 12),
    sparkles([(480, 462), (380, 512), (250, 524), (170, 560)], "#ffffff", 3),
    notes([(470, 360), (540, 320)]),
    word(320, 220, "?", "#fff3a8", 80),
    m(150, 560, 0.95, "curious", arms="point"),
])

# 8. Die Spur führt zu Lotti
pics["08"] = scene(space("s8") + [
    planet_ground(470),
    silver_trail("M600,560 C540,560 500,580 440,590", 12),
    snail(520, 520, 0.4, shell="#7fc0ee", flip=True),
    lotti(400, 590, 0.95, "happy", flip=True),
    m(140, 600, 1.0, "shy", arms="down"),
])

# 9. Die Sternblume ist fest zu
pics["09"] = scene(space("s9") + [
    moon(500, 140, 40, "sleepy"),
    planet_ground(480),
    star_flower(300, 580, 1.05, open_=False),
    lotti(520, 600, 0.5, "happy", flip=True),
    word(300, 200, "Psst!", "#ffffff", 44),
    m(130, 600, 0.95, "thinking", arms="hold"),
])

# 10. Warten... und dann: pling, pling, PLING!
pics["10"] = scene(space("s10") + [
    moon(500, 140, 40, "happy"),
    planet_ground(480),
    star_flower(300, 580, 1.05, open_=True, glow=False),
    lotti(520, 600, 0.5, "surprised", flip=True),
    word(300, 210, "pling, pling, PLING!", "#fff3a8", 36),
    m(130, 600, 0.95, "happy", arms="hold"),
])

# 11. Die Sternblume leuchtet. Oooh!
pics["11"] = scene(space("s11") + [
    planet_ground(480),
    star_flower(330, 580, 1.15, open_=True),
    sparkles([(220, 200), (450, 190), (330, 120), (260, 300), (420, 300)], "#fff3a8", 4),
    snail(520, 600, 0.45, shell="#7fc0ee", mood="laugh", flip=True), lotti(470, 600, 0.55, "laugh", flip=True),
    m(130, 600, 1.0, "amazed", arms="cheeks"),
])

# 12. Zu Hause im Bett. Langsam, langsam...
pics["12"] = scene([bedroom("#2b2a5a"),
    window_frame(330, 70, 220, 170, sky("night", "w12") + moon(470, 130, 28, "sleepy") + star(380, 120, 6)),
    mehar_in_bed(300, 470, 0.95, blanket="#9b6ef3"),
    zzz(400, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
