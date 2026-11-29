"""Draws the pictures for "Mehar and the Shy Snow Cloud". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "coat"   # navy puffer and snow boots, with her red bobble hat
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
DOTS = [(40, 40), (150, 100), (240, 30), (350, 120), (430, 40), (520, 180), (60, 180), (560, 60)]
FLAKES = [(60, 150), (140, 230), (220, 170), (320, 220), (400, 150), (480, 240), (550, 170), (90, 330), (260, 300), (430, 320), (520, 360)]
WONKY = ("star", "heart", "bunny", "moon")


def m(x, y, s, mood, **kw):
    kw.setdefault("hat", "bobble")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#3f7be8", size=48):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="#ffffff" stroke-width="6" paint-order="stroke">{text}</text>')


def village(gid, snowing=False, kinds=WONKY):
    out = [sky("dusk", gid), sparkles(DOTS, "#ffffff", 1.8), hill("#dfe9f8", 440, 50, back="#c9d6ea"),
           cottage(90, 450, 0.8), cottage(510, 440, 0.7, wall="#f6d9b0", roof="#5a8ad8"), cottage(300, 420, 0.55, roof="#4cbf6b"),
           snow_ground(470)]
    if snowing:
        out.append(snowfall(FLAKES, kinds, 9))
    return out


def lantern_glow(x, y):
    return f'<circle cx="{x}" cy="{y}" r="90" fill="#ffd23f" opacity="0.15"/>'


pics = {}

pics["cover"] = scene(village("sky-c", True) + [
    snow_cloud(430, 210, 0.9, "happy", cid="fc"),
    snowman(120, 560, 0.75, "happy", mayor=True),
    m(300, 580, 1.15, "joy", arms="up"),
])

# 1. Into the snow globe
pics["01"] = scene([bedroom("#3b3770"), window_frame(380, 70, 180, 160, sky("night", "w1") + moon(470, 140, 34, "happy")),
    '<rect x="40" y="440" width="300" height="30" rx="6" fill="#a8774a"/>',
    snow_globe(190, 440, 1.25, inside=sky("dusk", "g1") + cottage(0, -40, 0.4) + snowfall([(-30, -120), (20, -100), (40, -140)], ("star",), 6)),
    '<path d="M190,330 m-110,0 a110,110 0 1 0 220,0" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="4 14" opacity="0.7"/>',
    sparkles([(70, 250), (310, 240), (100, 180), (290, 170), (190, 150)], "#fff3a8", 4),
    m(450, 590, 1.05, "amazed", arms="cheeks"),
])

# 2. Pom the mayor is melting
pics["02"] = scene(village("sky-2") + [
    snowman(200, 580, 1.05, "sad", mayor=True, melting=True),
    snowman(80, 560, 0.5, "sad", scarf="#4cbf6b", melting=True),
    m(430, 590, 1.05, "worried", arms="hold"),
    word(300, 160, "Drip... drip...", "#5a8ad8", 40),
])

# 3. Up Pine Hill to the cave
pics["03"] = scene([sky("night", "sky-3"), sparkles(DOTS, "#ffffff", 1.8), moon(500, 140, 40, "sleepy"),
    hill("#dfe9f8", 430, 70, back="#c9d6ea"), cave(380, 450, 1.0),
    tree(80, 460, 0.8, "#2f6b4f"), tree(150, 470, 0.6, "#3f7b5f"),
    snowfall([(130, 520), (180, 500), (230, 480), (270, 470)], ("lumpy",), 7, "#e8f2ff"),
    snow_ground(500),
    word(330, 200, "BOO-HOO-HOO!", "#ffffff", 44),
    m(160, 590, 0.95, "scared", arms="hold", holding=lantern()),
])

# 4. Who is in the cave?
pics["04"] = scene([sky("night", "sky-4"), '<rect width="600" height="600" fill="#2a2f5a"/>',
    '<path d="M0,600 V200 C80,80 520,80 600,200 V600 Z" fill="#3b4470"/>',
    '<ellipse cx="420" cy="330" rx="120" ry="80" fill="#1f2448"/>',
    '<circle cx="390" cy="320" r="8" fill="#ffffff"/><circle cx="440" cy="320" r="8" fill="#ffffff"/>',
    lantern_glow(200, 400),
    '<rect y="500" width="600" height="100" fill="#c9d6ea"/>',
    word(420, 200, "?", "#ffd23f", 80),
    m(200, 590, 1.1, "determined", arms="point", holding=lantern()),
])

# 5. It is Flurry, the snow cloud
pics["05"] = scene([sky("night", "sky-5"), '<rect width="600" height="600" fill="#3b4470"/>',
    '<ellipse cx="300" cy="560" rx="320" ry="80" fill="#c9d6ea"/>',
    lantern_glow(170, 420),
    snow_cloud(400, 300, 1.15, "sad", cid="f5"),
    snowflake(350, 470, 12, "#ffffff", "lumpy"),
    m(170, 590, 1.05, "surprised", arms="down", holding=lantern()),
])

# 6. The first plan fails
pics["06"] = scene([sky("night", "sky-6"), '<rect width="600" height="600" fill="#3b4470"/>',
    '<ellipse cx="300" cy="560" rx="320" ry="80" fill="#c9d6ea"/>',
    snow_cloud(420, 250, 1.0, "sad", cid="f6"),
    snowflake(420, 380, 14, "#ffffff", "lumpy"),
    word(420, 150, "plop.", "#c9d6ea", 36),
    m(190, 590, 1.05, "thinking", arms="down"),
])

# 7. A bunny-shaped snowflake
pics["07"] = scene([sky("night", "sky-7"), '<rect width="600" height="600" fill="#3b4470"/>',
    '<circle cx="300" cy="300" r="190" fill="#ffffff" opacity="0.08"/>',
    '<circle cx="390" cy="250" r="84" fill="#eaf3ff" stroke="#9fd8ff" stroke-width="5"/>',
    snowflake(360, 230, 30, "#7fb3ff", "star"), snowflake(420, 228, 22, "#ff9ec4", "heart"), snowflake(390, 290, 26, "#9b6ef3", "bunny"),
    '<path d="M330,320 L280,400" stroke="#9fd8ff" stroke-width="5"/>',
    snow_cloud(520, 470, 0.55, "shy", cid="f7"),
    m(220, 590, 1.1, "amazed", arms="wave"),
])

# 8. Back down the hill, holding hands
pics["08"] = scene(village("sky-8") + [
    snowman(520, 560, 0.55, "sad", scarf="#9b6ef3", melting=True),
    snowman(80, 560, 0.5, "sorry", scarf="#ffd23f", hat=False, melting=True),
    snow_cloud(370, 330, 0.75, "shy", cid="f8"),
    m(260, 590, 1.0, "happy", arms="hold"),
    word(450, 180, "drip, drip, drop!", "#5a8ad8", 34),
])

# 9. The snow children say sorry
pics["09"] = scene(village("sky-9") + [
    snowman(110, 570, 0.6, "sorry", scarf="#4cbf6b", hat=False),
    snowman(220, 580, 0.55, "sorry", scarf="#ff7fb6"),
    snow_cloud(450, 250, 0.85, "shy", cid="f9"),
    m(420, 590, 0.95, "proud", arms="up"),
    snowflake(330, 260, 20, "#9b6ef3", "bunny"),
    word(260, 190, "Ooooh!", "#ffffff", 44),
])

# 10. Wonky, wonderful snow
pics["10"] = scene(village("sky-10", True) + [
    snowfall([(110, 300), (200, 380), (340, 330), (470, 390), (560, 300), (250, 250)], WONKY, 12),
    snow_cloud(300, 190, 1.05, "proud", cid="f10"),
    snowman(90, 570, 0.6, "happy", scarf="#4cbf6b", hat=False),
    snowman(520, 570, 0.7, "happy", mayor=True),
    m(300, 590, 1.05, "cheeky", arms="wave"),
])

# 11. Home in bed, the globe glowing
pics["11"] = scene([bedroom(), window_frame(380, 70, 180, 160, sky("night", "w11") + moon(470, 140, 34, "sleepy")),
    '<rect x="420" y="380" width="160" height="16" rx="6" fill="#a8774a"/>',
    snow_globe(500, 380, 0.6, inside=sky("dusk", "g11") + cottage(0, -40, 0.4) + snowfall([(-30, -120), (20, -100), (40, -140), (-10, -80)], WONKY, 6)),
    '<circle cx="500" cy="326" r="70" fill="#fff3c4" opacity="0.15"/>',
    mehar_in_bed(240, 460, 1.0, blanket="#7f8cff"),
    zzz(140, 300),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
