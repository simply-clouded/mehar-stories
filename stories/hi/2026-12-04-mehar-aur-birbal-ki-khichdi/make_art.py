"""Draws the pictures for "मेहर और बीरबल की खिचड़ी". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "kurta"   # her red festive kurta, just right for the emperor's court
FONT = "&apos;Baloo 2&apos;, &apos;Noto Sans Devanagari&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#ffd23f", size=46, edge="#3a2a20"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def gangu(x, y, s=1, mood="happy", arms="down"):
    """Gangu the hard-working washerman: grey turban, plain kurta."""
    return man(x, y, s, mood=mood, arms=arms, turban="#9aa3b5", top="#e8e0d0", dhoti="#f4efe6",
               sash="#7a8aa0", skin="#b97f58", mustache=True)


def court(time="day", gid="ct"):
    """The palace garden: sky, the palace behind, a green lawn."""
    kind = {"day": "day", "night": "night", "dawn": "dusk"}[time]
    return [sky(kind, gid),
            palace(300, 430, 0.95, lit=time != "day", lamp=time == "night"),
            f'<rect y="430" width="600" height="170" fill="{"#4f9a5a" if time == "day" else "#2f5a4a"}"/>',
            f'<rect y="430" width="600" height="8" fill="#00000022"/>']


def cold_pond(x, y, rx=170, ry=46):
    return pond(x, y, rx, ry)


def in_water(x, y, rx, ry):
    """The front half of the pond water, drawn over someone standing in it."""
    return (f'<path d="M{x - rx},{y} A{rx},{ry} 0 0 0 {x + rx},{y} Z" fill="#3f8fd0"/>'
            f'<path d="M{x - rx*0.6:.0f},{y + 8} q20,-10 40,0 q20,-10 40,0 M{x + 10},{y + 22} q20,-10 40,0" fill="none" stroke="#7fc0ee" stroke-width="4" stroke-linecap="round"/>')


def shiver(x, y):
    return (f'<path d="M{x - 70},{y} l-10,-6 M{x - 72},{y + 18} l-12,0 M{x + 70},{y} l10,-6 M{x + 72},{y + 18} l12,0" '
            'stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')


def khichdi_tree(pot_steam=False):
    """The tall tree with Birbal's handi hanging from a high branch, and a tiny fire far below."""
    return [tree(470, 540, 2.3, "#3f9a55"),
            '<path d="M470,340 C420,300 360,290 300,286" fill="none" stroke="#7a5236" stroke-width="16" stroke-linecap="round"/>',
            handi(310, 380, 0.7, steam=pot_steam, rope=90),
            campfire(310, 560, 0.7, small=True)]


pics = {}

pics["cover"] = scene(court(gid="cv") + khichdi_tree() + [
    birbal(470, 600, 0.75, "wink", arms="point"),
    m(170, 600, 1.05, "laugh", arms="wave"),
])

# 1. An old book glows. फ़र्र्र!
pics["01"] = scene([bedroom("#2b2a5a"),
    window_frame(380, 90, 180, 150, sky("night", "w1") + moon(470, 150, 26, "happy")),
    magic_book(320, 520, 1.0, glow=True, title="अकबर-बीरबल"),
    word(300, 230, "फुर्र!", "#ffd23f", 56),
    m(130, 600, 0.95, "amazed", arms="up"),
])

# 2. The emperor's challenge: a night in the cold pond. ब्र्र्र!
pics["02"] = scene(court(gid="s2") + [
    cold_pond(330, 520, 150, 36),
    akbar(470, 520, 0.8, "happy", arms="point"),
    word(230, 200, "ब्रर्र!", "#d8f1ff", 54, "#2a3a6a"),
    m(120, 600, 0.95, "surprised", arms="cheeks"),
])

# 3. Gangu steps forward; Mehar holds his hand
pics["03"] = scene(court(gid="s3") + [
    gangu(380, 590, 0.95, "shy"),
    akbar(530, 480, 0.55, "surprised"),
    m(240, 600, 1.0, "determined", arms="hold"),
])

# 4. All night in the cold water, looking at the far-away lamp
pics["04"] = scene([sky("night", "s4"),
    star(60, 160, 6), star(150, 220, 5), star(560, 300, 6),
    palace(470, 300, 0.45, lit=False, lamp=True),
    '<rect y="300" width="600" height="300" fill="#2f5a4a"/>',
    '<circle cx="560" cy="140" r="40" fill="#ffd23f" opacity="0.25"/>',
    '<path d="M555,150 L370,290" stroke="#ffd23f" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round" opacity="0.7"/>',
    cold_pond(350, 470, 200, 60),
    gangu(350, 520, 0.85, "tired"),
    in_water(350, 470, 200, 60),
    m(110, 600, 0.95, "worried", arms="down", holding=lantern(0, 0, 0.8)),
])

# 5. Morning! "How did you get through the night?"
pics["05"] = scene(court(gid="s5") + [
    gangu(340, 590, 0.9, "tired"), shiver(340, 380),
    akbar(500, 520, 0.7, "happy", arms="point"),
    m(130, 600, 0.95, "curious", arms="down"),
])

# 6. "No reward!" "That's not fair!"
pics["06"] = scene(court(gid="s6") + [
    akbar(470, 540, 0.8, "sly", arms="hips"),
    gangu(300, 580, 0.75, "tired"),
    word(300, 190, "नाइंसाफ़ी!", "#ffffff", 46, "#9a2a3a"),
    m(120, 600, 1.0, "cross", arms="hips"),
])

# 7. Birbal smiles: "Let's cook khichdi!" Can you guess?
pics["07"] = scene(court(gid="s7") + [
    birbal(400, 590, 0.95, "wink", arms="wave"),
    handi(540, 590, 0.6),
    word(200, 210, "खिचड़ी?", "#ffd23f", 50),
    m(170, 600, 1.0, "thinking", arms="hold"),
])

# 8. The pot high on the branch, the tiny fire far below
pics["08"] = scene([sky("day", "s8"), '<rect y="440" width="600" height="160" fill="#4f9a5a"/>'] + khichdi_tree() + [
    birbal(140, 590, 0.7, "laugh", arms="point"),
    word(310, 200, "?", "#ffffff", 70, "#3a2a20"),
    m(525, 600, 0.8, "laugh", arms="cheeks", flip=True),
])

# 9. The emperor comes himself: "How will this ever cook?"
pics["09"] = scene([sky("day", "s9"), '<rect y="440" width="600" height="160" fill="#4f9a5a"/>'] + khichdi_tree() + [
    akbar(140, 590, 0.75, "surprised", arms="point"),
    m(525, 600, 0.8, "happy", arms="hold", flip=True),
])

# 10. "Just like the far-away lamp warmed Gangu!" Will he be angry?
pics["10"] = scene([sky("day", "s10"), '<rect y="440" width="600" height="160" fill="#4f9a5a"/>'] + khichdi_tree() + [
    akbar(110, 590, 0.75, "surprised"),
    m(520, 600, 0.85, "worried", arms="point", flip=True),
    word(170, 190, "...", "#ffffff", 56),
])

# 11. Ha ha ha! The reward and a warm shawl for Gangu
pics["11"] = scene(court(gid="s11") + [
    akbar(470, 540, 0.75, "laugh", arms="wave"),
    gangu(300, 590, 0.8, "laugh", arms="hold"),
    '<rect x="250" y="452" width="100" height="34" rx="8" fill="#e2445c"/><path d="M250,466 H350" stroke="#ffd23f" stroke-width="4"/>',
    gold_coins(330, 600, 0.6),
    word(330, 200, "हा हा हा!", "#ffd23f", 48),
    m(120, 600, 1.0, "joy", arms="up"),
])

# 12. Home, snug under the quilt, fast asleep
pics["12"] = scene([bedroom("#2b2a5a"),
    window_frame(360, 70, 200, 160, sky("night", "w12") + moon(460, 140, 30, "sleepy")),
    mehar_in_bed(320, 470, 0.95, blanket="#e2445c"),
    diya(130, 440, 0.9),
    zzz(420, 330),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
