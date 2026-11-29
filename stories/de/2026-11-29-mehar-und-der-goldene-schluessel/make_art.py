"""Zeichnet die Bilder für "Mehar und der goldene Schlüssel". Start: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "teddy"   # her black satin suit with teddy patches, just right for a toy shop
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    kw.setdefault("hair", "bun")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffd23f", size=46):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="#2a2440" stroke-width="6" paint-order="stroke">{text}</text>')


def clock(x, y, s=1, hour=12):
    import math as _m
    a = _m.radians(hour * 30 - 90)
    return g(f'<rect x="-34" y="-40" width="68" height="110" rx="12" fill="#8a5a3c"/>'
             f'<circle cx="0" cy="0" r="28" fill="#fff8e6" stroke="#d49a12" stroke-width="4"/>'
             f'<path d="M0,0 L0,-20 M0,0 L{14*_m.cos(a):.1f},{14*_m.sin(a):.1f}" stroke="#2a2440" stroke-width="3.5" stroke-linecap="round"/>'
             f'<path d="M0,30 L0,52" stroke="#ffd23f" stroke-width="3"/><circle cx="0" cy="56" r="7" fill="#ffd23f"/>', x, y, s)


def blocks(x, y, s=1, tumble=False):
    cols = ["#ef5350", "#4cbf6b", "#3f7be8", "#ffd23f", "#9b6ef3"]
    out = "".join(f'<rect x="{-20 + (i % 2) * 6 + (i * 14 if tumble else 0)}" y="{-40 * (i + 1) + (i * 26 if tumble else 0)}" width="40" height="40" rx="4" fill="{c}" transform="rotate({i * 12 if tumble else 0} 0 {-40 * i})"/>' for i, c in enumerate(cols))
    return g(out, x, y, s)


def heart(x, y, s=1, color="#ff7fb6"):
    return g(f'<path d="M0,10 C-22,-6 -16,-24 -6,-24 C-2,-24 0,-20 0,-18 C0,-20 2,-24 6,-24 C16,-24 22,-6 0,10 Z" fill="{color}"/>', x, y, s)


pics = {}

pics["cover"] = scene(toy_shop() + [
    '<rect x="300" y="440" width="170" height="16" rx="6" fill="#a8774a"/><rect x="318" y="456" width="12" height="110" fill="#8a5a3c"/><rect x="440" y="456" width="12" height="110" fill="#8a5a3c"/>',
    music_box(385, 440, 0.85, notes=True),
    teddy_bear(100, 570, 0.85, "laugh", pocket=True),
    jack_in_box(535, 575, 0.6, "happy"),
    m(225, 595, 1.0, "joy", arms="up"),
])

# 1. Bong! Die Toys wake up
pics["01"] = scene(toy_shop() + [
    clock(520, 200, 1.1, 12),
    word(300, 320, "BONG! BONG!", "#ffd23f", 48),
    teddy_bear(150, 520, 0.9, "surprised", pocket=True),
    jack_in_box(470, 520, 0.6, popped=False),
    m(330, 590, 1.05, "amazed", arms="cheeks"),
])

# 2. Die Spieluhr ist still
pics["02"] = scene(toy_shop() + [
    music_box(330, 450, 1.25, dancing=False, key=False, mood="sad"),
    teddy_bear(520, 560, 0.7, "happy", pocket=True),
    m(130, 590, 1.0, "worried", arms="hold"),
    word(330, 190, "...", "#ffffff", 60),
])

# 3. "Das war bestimmt Hops!"
pics["03"] = scene(toy_shop() + [
    teddy_bear(160, 560, 1.0, "happy", pocket=True, arms="up"),
    jack_in_box(420, 560, 1.0, "blush"),
    word(420, 220, "BOING!", "#ff7fb6", 44),
    m(300, 590, 0.75, "surprised", arms="down"),
])

# 4. Erst suchen, dann beschuldigen
pics["04"] = scene(toy_shop() + [
    owl(530, 228, 0.75),
    jack_in_box(130, 560, 0.85, "sad"),
    m(330, 590, 1.1, "thinking", arms="hips"),
])

# 5. Sie suchen überall; Brummi hält die Pfote auf der Tasche
pics["05"] = scene(toy_shop() + [
    blocks(90, 560, 0.9, tumble=True),
    '<rect x="160" y="520" width="90" height="40" rx="8" fill="#ff9ec4"/><rect x="160" y="506" width="26" height="20" rx="6" fill="#ffffff"/>',
    teddy_bear(470, 560, 1.0, "sorry", pocket=True, arms="pocket"),
    word(300, 320, "Klick, klack!", "#9fd8ff", 40),
    m(300, 590, 0.95, "curious", arms="point"),
])

# 6. Was ist in der Tasche?
pics["06"] = scene([sky("night", "sky-6"), '<rect width="600" height="600" fill="#2b2050"/>',
    '<circle cx="300" cy="320" r="220" fill="#ffd23f" opacity="0.08"/>',
    teddy_bear(300, 600, 2.4, "sorry", pocket=True, glint=True, arms="down"),
    word(470, 180, "?", "#ffd23f", 90),
])

# 7. Brummi gibt den Schlüssel zurück
pics["07"] = scene(toy_shop() + [
    teddy_bear(380, 560, 1.1, "sad", pocket=True),
    gold_key(330, 470, 1.0, -20),
    m(150, 590, 1.0, "surprised", arms="cheeks"),
])

# 8. Mehar kniet sich zu Brummi
pics["08"] = scene(toy_shop() + [
    jack_in_box(520, 560, 0.6, "sad"),
    teddy_bear(360, 560, 0.9, "sorry", pocket=True),
    m(200, 590, 1.0, "happy", arms="hold"),
    heart(280, 380, 1.4),
])

# 9. "Es tut mir leid"
pics["09"] = scene(toy_shop() + [
    teddy_bear(200, 560, 0.95, "sorry", pocket=True),
    jack_in_box(420, 560, 0.95, "laugh"),
    heart(310, 300, 1.6), word(420, 220, "BOING!", "#ff7fb6", 40),
    m(530, 590, 0.65, "shy", arms="down"),
])

# 10. Pling, plang, plong! Alle tanzen
pics["10"] = scene(toy_shop() + [
    music_box(300, 360, 0.75, notes=True),
    teddy_bear(150, 570, 0.85, "laugh", pocket=True, arms="up"),
    jack_in_box(470, 570, 0.75, "laugh"),
    m(310, 590, 0.95, "laugh", arms="up"),
    word(300, 170, "Pling, plang, plong!", "#9fd8ff", 38),
])

# 11. Wieder zu Hause, ein kleiner Teddy auf dem Kissen
pics["11"] = scene([bedroom(), window_frame(380, 70, 180, 160, sky("night", "w11") + moon(470, 140, 34, "sleepy")),
    mehar_in_bed(260, 460, 1.0, blanket="#7f8cff", friend=teddy_bear(-30, -14, 0.38, "happy")),
    zzz(130, 300), clock(530, 360, 0.8, 1),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
