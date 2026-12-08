"""Draws the pictures for "मेहर और गुब्बारों का शहर" (Mehar aur gubbaaron ka shahar). Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "romper"   # her pink striped summer romper with pigtails: a sunny afternoon up in the sky
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"
GAPPU = "#3f7be8"
PHOOL = "#ff7fb6"


def m(x, y, s, mood, **kw):
    kw.setdefault("hair", "pigtails")
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#5a2a6a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def with_gappu(x, y, s, mood, gmood="happy", bs=0.8, **kw):
    """Mehar (arms up) holding Gappu's string in her raised right hand."""
    hx, hy = x + 46 * s, y - 148 * s
    return (balloon_friend(hx - 2 * bs, hy - 178 * bs, bs, GAPPU, gmood, **kw.pop("gkw", {}))
            + m(x, y, s, mood, arms="up", **kw))


def town(gid, ground=480):
    return [sky("day", gid), '<rect width="600" height="600" fill="#ffe6f3" opacity="0.25"/>',
            puff_cloud(90, 90, 0.4, "happy", cid=gid + "a"), puff_cloud(520, 60, 0.35, "sleepy", cid=gid + "b"),
            cloud_land(ground, gid=gid + "-land")]


def houses(y=490):
    return (balloon_house(70, y, 0.7, "#ffd23f") + balloon_house(530, y, 0.75, "#4cbf6b", "#3a6a2a")
            + balloon_house(170, y - 10, 0.5, "#9b6ef3"))


def crowd(points):
    cols = ("#ef5350", "#ffd23f", "#4cbf6b", "#9b6ef3", "#ff9a3d")
    return "".join(balloon_friend(px, py, ps, cols[i % len(cols)], md, string=True)
                   for i, (px, py, ps, md) in enumerate(points))


pics = {}

pics["cover"] = scene(town("c0") + [
    rainbow(300, 470, 260, 14, 0.8),
    houses(),
    word(300, 110, "गुब्बारों का शहर", "#fff3a8", 54),
    with_gappu(300, 560, 0.85, "joy", "laugh", 0.85, gkw={"patch": True}),
])

# 1. A blue balloon with a face floats into the garden; phurr! up she goes
pics["01"] = scene([sky("day", "s1"), hill("#6cbf5a", 500, 40, "#8fd27a"),
    tree(80, 520, 0.9), flower(520, 560, 1.0, "#ff7fb6"), flower(470, 575, 0.8, "#ffd23f"),
    '<ellipse cx="300" cy="580" rx="50" ry="8" fill="#00000022"/>',
    word(450, 150, "फुर्र!", "#ffffff", 64),
    with_gappu(300, 520, 0.9, "surprised", "laugh", 0.85),
])

# 2. Above the clouds: Balloon Town! houses, friends, a rainbow far away
pics["02"] = scene(town("s2") + [
    rainbow(470, 470, 120, 9, 0.85),
    houses(),
    crowd([(250, 180, 0.4, "happy"), (380, 140, 0.35, "laugh")]),
    balloon_friend(450, 300, 0.85, GAPPU, "happy"),
    word(450, 160, "हवा-दौड़!", "#fff3a8", 40),
    m(300, 570, 0.9, "amazed", arms="cheeks"),
])

# 3. The race begins: ek, do, teen... udo! Mehar tugs Gappu hard
pics["03"] = scene(town("s3") + [
    balloon_friend(100, 280, 1.1, PHOOL, "laugh"),
    crowd([(250, 200, 0.45, "laugh"), (360, 150, 0.45, "happy"), (500, 220, 0.45, "laugh")]),
    word(300, 80, "एक, दो, तीन... उड़ो!", "#fff3a8", 40),
    '<g stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.8"><path d="M200,440 H260 M190,470 H250"/></g>',
    with_gappu(360, 560, 0.85, "determined", "surprised", 0.75),
])

# 4. Too fast past the pointy tower... chubh! sssss
pics["04"] = scene(town("s4") + [
    pointy_tower(330, 500, 1.1),
    balloon_friend(400, 190, 0.8, GAPPU, "scared", leak=True, string=False),
    '<path d="M402,236 q-40,120 -183,198" fill="none" stroke="#6a5a4a" stroke-width="2.4"/>',
    word(150, 140, "चुभ!", "#ffffff", 64),
    m(180, 560, 0.85, "worried", arms="up"),
])

# 5. Little Gappu lands with a dhap; Phoolmati mausi asks what happened
pics["05"] = scene(town("s5") + [
    houses(),
    balloon_friend(300, 450, 0.75, GAPPU, "sad", small=0.6, string=False),
    balloon_friend(460, 240, 1.1, PHOOL, "surprised"),
    word(460, 100, "यह कैसे हुआ?", "#ffffff", 36),
    '<circle cx="190" cy="300" r="30" fill="#ffffff" opacity="0.9"/>'
    f'<text x="190" y="315" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="40" fill="#9b6ef3">?</text>',
    m(150, 570, 0.9, "shy", arms="hold"),
])

# 6. "It wasn't the wind. It was me. Sorry, Gappu."
pics["06"] = scene(town("s6") + [
    balloon_friend(400, 460, 0.9, GAPPU, "sad", small=0.6, string=False),
    balloon_friend(510, 230, 0.8, PHOOL, "happy"),
    word(300, 120, "सॉरी, गप्पू।", "#fff3a8", 48),
    m(200, 570, 1.0, "sad", arms="down"),
])

# 7. A gold star sticker on the hole, then phoon! phoon! phoon!
pics["07"] = scene(town("s7") + [
    balloon_friend(400, 400, 1.0, GAPPU, "surprised", patch=True, small=0.8, string=False),
    '<g fill="#ffffff" opacity="0.85"><circle cx="300" cy="360" r="10"/><circle cx="325" cy="370" r="7"/><circle cx="345" cy="380" r="5"/></g>',
    word(400, 170, "फूँ! फूँ! फूँ!", "#ffffff", 46),
    m(210, 570, 1.0, "determined", arms="hold"),
])

# 8. Round again! "A star on my tummy!" ...but the others are at the rainbow
pics["08"] = scene(town("s8") + [
    rainbow(500, 480, 140, 10, 0.9),
    crowd([(450, 300, 0.3, "laugh"), (520, 290, 0.3, "happy"), (580, 320, 0.3, "laugh")]),
    balloon_friend(330, 260, 1.1, GAPPU, "laugh", patch=True),
    word(300, 90, "वाह, मेरे पेट पर तारा!", "#fff3a8", 36),
    m(150, 570, 0.95, "laugh", arms="up"),
])

# 9. Slowly, singing, string held gently: last to arrive, but everyone claps
pics["09"] = scene(town("s9") + [
    rainbow(430, 480, 200, 12, 0.9),
    crowd([(360, 200, 0.4, "laugh"), (460, 180, 0.4, "laugh"), (540, 240, 0.4, "happy")]),
    music_notes([(120, 160), (260, 120), (200, 230)], "#9b6ef3"),
    word(200, 80, "गोल-मटोल, हवा में डोल!", "#fff3a8", 34),
    with_gappu(200, 500, 0.85, "happy", "laugh", 0.8, gkw={"patch": True}),
])

# 10. Phoolmati mausi hangs a shining medal on Mehar: best friend's prize
pics["10"] = scene(town("s10") + [
    rainbow(300, 480, 280, 12, 0.6),
    balloon_friend(470, 250, 1.1, PHOOL, "laugh"),
    balloon_friend(110, 230, 0.8, GAPPU, "laugh", patch=True),
    word(300, 90, "सबसे अच्छी दोस्त!", "#fff3a8", 42),
    m(290, 570, 1.0, "proud", arms="hips"),
    medal(290, 470, 0.8),
])

# 11. Down the rainbow slide, into bed; Gappu smiles at the window
pics["11"] = scene([bedroom("#3b3770", "#5a4636"),
    window_frame(330, 70, 230, 210, sky("dusk", "w11") + rainbow(445, 260, 100, 8, 0.6)
                 + balloon_friend(445, 150, 0.6, GAPPU, "sleepy", patch=True, string=False)),
    mehar_in_bed(260, 470, 1.0),
    zzz(400, 380),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
