"""Draws the pictures for "मेहर और डरपोक जुगनू". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "pyjama"   # her blue star pyjamas: a night-time adventure that starts at bedtime
FONT = "&apos;Baloo 2&apos;, &apos;Noto Sans Devanagari&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#e8ff7a", size=44, edge="#1f1c40"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def dark_room():
    return [bedroom("#1f1c40", "#2a2230"), '<rect width="600" height="600" fill="#0b0a20" opacity="0.35"/>']


def night_jungle(gid):
    return [sky("night", gid), forest(dark=True), '<rect y="520" width="600" height="80" fill="#1f3a2a"/>',
            star(80, 60, 4), star(300, 40, 5), star(520, 70, 4)]


def bush(x, y, s=1, color="#1c3a2a"):
    return g("".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="{color}"/>' for bx, by, r in
                     ((-90, -40, 50), (-30, -80, 66), (50, -70, 60), (100, -30, 44), (0, -30, 60))), x, y, s)


def jungle_river():
    return ('<path d="M360,600 Q400,520 500,470 Q560,446 600,440 V600 Z" fill="#2f6fb0"/>'
            '<path d="M450,560 q15,-6 30,0 q15,6 30,0 M520,500 q12,-5 24,0" fill="none" stroke="#7fc0ee" stroke-width="3" stroke-linecap="round" opacity="0.7"/>'
            '<path d="M350,600 Q390,516 492,464" fill="none" stroke="#7a5a3a" stroke-width="10" stroke-linecap="round"/>')


def turned(svg, x):
    """Mirror a picture left-right around the line x."""
    return f'<g transform="translate({2*x} 0) scale(-1 1)">{svg}</g>'


pics = {}

pics["cover"] = scene(night_jungle("c0") + [moon(500, 110, 40, mood="sleepy"),
    elephant(430, 590, 0.75),
    frog(560, 595, 0.4, "happy", croak=True),
    jugnu(230, 330, 1.4, True, "laugh"),
    word(300, 190, "डरपोक जुगनू", "#e8ff7a", 48),
    m(160, 595, 0.95, "joy", arms="up"),
])

# 1. A dark room, Mehar can't sleep; tak-tak at the window: a firefly with no light
pics["01"] = scene(dark_room() + [
    window_frame(330, 70, 230, 210, sky("night", "w1") + moon(510, 120, 26, mood="sleepy") + star(380, 110, 4) + star(520, 200, 3)),
    jugnu(440, 290, 0.8, False, "sad"),
    word(440, 370, "टक-टक!", "#ffffff", 40),
    m(170, 595, 1.0, "scared", arms="cheeks"),
])

# 2. "I'm Timtim. I'm scared of the dark." "Me too," says Mehar softly
pics["02"] = scene(dark_room() + [
    window_frame(330, 70, 230, 210, sky("night", "w2") + moon(510, 120, 26, mood="sleepy") + star(380, 110, 4)),
    jugnu(400, 380, 1.8, False, "scared"),
    m(160, 595, 1.0, "shy", arms="hold"),
])

# 3. Far away in the jungle: "Mehar! Anybody there?" Moti is lost
pics["03"] = scene(dark_room() + [
    window_frame(250, 70, 320, 260, sky("night", "w3") + forest(dark=True)
                 + elephant(410, 320, 0.35) + star(300, 110, 4)),
    word(410, 400, "मेहर! कोई है?", "#ffffff", 38),
    jugnu(130, 330, 0.7, False, "surprised"),
    m(150, 595, 1.0, "surprised", arms="point"),
])

# 4. Into the dark jungle together, Timtim on her palm: "together, fear is half"
pics["04"] = scene(night_jungle("s4") + [
    jugnu(108, 444, 0.6, False, "scared"),
    word(380, 220, "हम साथ हैं!", "#e8ff7a", 44),
    m(170, 595, 1.0, "determined", arms="hold"),
])

# 5. Glowing eyes in the bushes! Can you guess whose?
pics["05"] = scene(night_jungle("s5") + [
    bush(420, 560, 1.4),
    g(eyes_in_dark([(x / 1.8, y / 1.8) for x, y in ((340, 470), (420, 440), (500, 480), (460, 520), (380, 520))]), 0, 0, 1.8),
    word(420, 220, "किसकी आँखें?", "#ffffff", 42),
    m(140, 595, 1.0, "scared", arms="cheeks"),
])

# 6. Tarr-tarr! Just the frog brothers, singing as they do every night
pics["06"] = scene(night_jungle("s6") + [
    bush(420, 580, 1.2),
    frog(330, 560, 0.7, "happy", croak=True), frog(440, 500, 0.7, "happy"), frog(530, 570, 0.7, "happy", croak=True),
    jugnu(240, 330, 0.7, False, "surprised"),
    word(420, 220, "टर्र-टर्र!", "#e8ff7a", 48),
    m(140, 595, 1.0, "laugh", arms="up"),
])

# 7. By the river, Moti heads straight for the slippery bank! "Stop, Moti!"
pics["07"] = scene(night_jungle("s7") + [
    jungle_river(),
    elephant(360, 520, 0.7),
    jugnu(140, 330, 0.6, False, "scared"),
    word(300, 200, "रुको, मोती!", "#ffffff", 46),
    m(110, 595, 0.95, "worried", arms="up"),
])

# 8. Timtim forgets his fear and flies: cham-cham-chamaacham! His light comes on
pics["08"] = scene(night_jungle("s8") + [
    '<circle cx="330" cy="330" r="160" fill="#e8ff7a" opacity="0.10"/>',
    sparkles([(220, 260), (440, 250), (260, 420), (420, 420), (330, 210)], "#e8ff7a", 4),
    jugnu(330, 330, 2.2, True, "surprised"),
    word(330, 170, "चम-चम-चमाचम!", "#e8ff7a", 44),
    jungle_river(),
    m(110, 595, 0.95, "amazed", arms="cheeks"),
])

# 9. "This way, Moti!" He turns back onto the soft grass. Phew!
pics["09"] = scene(night_jungle("s9") + [
    jungle_river(),
    '<circle cx="230" cy="340" r="90" fill="#e8ff7a" opacity="0.12"/>',
    turned(elephant(300, 590, 0.75), 300),
    jugnu(170, 340, 1.0, True, "happy", flip=True),
    word(320, 200, "फ़ू!", "#ffffff", 50),
    m(500, 595, 0.85, "happy", arms="wave"),
])

# 10. "How did your light come on?" Timtim is surprised himself
pics["10"] = scene(night_jungle("s10") + [
    '<circle cx="400" cy="360" r="110" fill="#e8ff7a" opacity="0.12"/>',
    jugnu(400, 360, 1.8, True, "laugh", flip=True),
    elephant(480, 600, 0.45),
    word(400, 200, "कैसे?", "#ffffff", 46),
    m(160, 595, 1.0, "curious", arms="hold"),
])

# 11. Riding home on Moti; Timtim lights the way, the frogs sing along
pics["11"] = scene(night_jungle("s11") + [moon(500, 100, 36),
    elephant(300, 590, 0.95, rider=mehar(-10, -118, 0.8, legs=False, mood="joy", outfit=OUTFIT, arms="wave")),
    jugnu(500, 360, 0.9, True, "laugh"),
    '<path d="M480,370 Q430,400 380,380" fill="none" stroke="#e8ff7a" stroke-width="3" stroke-dasharray="4 8" stroke-linecap="round" opacity="0.7"/>',
    frog(80, 595, 0.5, "happy", croak=True), frog(560, 595, 0.5, "happy", croak=True),
    word(300, 180, "टर्र-टर्र, चम-चम!", "#e8ff7a", 40),
])

# 12. Home: Timtim sits on the window, a little night-light. Good night, Mehar
pics["12"] = scene([bedroom("#2e2a5e", "#4a3a30"),
    window_frame(330, 70, 230, 210, sky("night", "w12") + moon(500, 130, 34, mood="sleepy") + star(380, 110, 4)),
    '<circle cx="445" cy="282" r="60" fill="#e8ff7a" opacity="0.15"/>',
    jugnu(445, 270, 0.7, True, "sleepy"),
    mehar_in_bed(260, 470, 1.0),
    zzz(400, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
