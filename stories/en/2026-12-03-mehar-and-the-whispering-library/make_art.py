"""Draws the pictures for "Mehar and the Whispering Library". Run: python3 make_art.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from storyart import *  # noqa

OUTFIT = "sweater"   # her cosy grey jumper with the lace band: just right for a library
FONT = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, Arial, sans-serif"


def m(x, y, s, mood, **kw):
    return mehar(x, y, s, mood=mood, outfit=OUTFIT, **kw)


def word(x, y, text, color="#fff3a8", size=44, edge="#3a1f4a"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="800" '
            f'font-size="{size}" fill="{color}" stroke="{edge}" stroke-width="6" paint-order="stroke">{text}</text>')


def hoot(x, y, s=1, wings="down", eyes="open"):
    """Mrs Hoot: the owl with little round reading glasses."""
    return (owl(x, y, s, wings=wings, eyes=eyes)
            + g('<circle cx="-14" cy="-52" r="15" fill="none" stroke="#3a2a1a" stroke-width="3"/>'
                '<circle cx="14" cy="-52" r="15" fill="none" stroke="#3a2a1a" stroke-width="3"/>'
                '<path d="M-1,-54 h2" stroke="#3a2a1a" stroke-width="3"/>', x, y, s))


def pip(x, y, s=0.5, mood="happy", fire=False, flip=False):
    return dragon(x, y, s, mood, fire=fire, flip=flip)


def library(faces=None):
    """The Whispering Library: purple walls, tall shelves, a round window with the moon."""
    return [f'<rect width="{W}" height="{H}" fill="#3a2a5e"/>',
            '<circle cx="300" cy="120" r="70" fill="#1b1d4a"/><circle cx="300" cy="120" r="70" fill="none" stroke="#c89a5a" stroke-width="10"/>',
            moon(318, 108, 24, "happy"),
            bookshelf(100, 520, 0.95, faces=faces), bookshelf(500, 520, 0.95, faces=faces),
            '<rect y="500" width="600" height="100" fill="#6b4a36"/><rect y="494" width="600" height="10" fill="#00000033"/>',
            '<ellipse cx="300" cy="560" rx="190" ry="30" fill="#b04a5a" opacity="0.8"/>']


def tea_table(x, y):
    return g('<rect x="-90" y="-80" width="180" height="16" rx="6" fill="#b07a48"/>'
             '<rect x="-80" y="-64" width="12" height="64" fill="#8a5a36"/><rect x="68" y="-64" width="12" height="64" fill="#8a5a36"/>'
             '<path d="M40,-80 v-26 h30 v26 Z" fill="#ffffff"/><path d="M70,-100 q14,4 0,16" fill="none" stroke="#ffffff" stroke-width="4"/>'
             '<path d="M48,-112 q-6,-10 2,-18 M60,-112 q-6,-10 2,-18" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.6"/>', x, y)


def letters(points, color="#2c2250"):
    return "".join(f'<text x="{x}" y="{y}" font-family="{FONT}" font-weight="800" font-size="{sz}" fill="{color}" '
                   f'transform="rotate({a} {x} {y})">{c}</text>' for x, y, c, sz, a in points)


pics = {}

pics["cover"] = scene(library(faces=["happy", "laugh", "asleep", "happy", "surprised"]) + [
    book(190, 250, 0.8, "#4cbf6b", open_=True, flap=True), book(430, 230, 0.7, "#ff9a3d", open_=True),
    hoot(110, 470, 0.9),
    pip(400, 590, 0.6, "happy"),
    m(250, 595, 1.05, "happy", arms="wave"),
])

# 1. Rrrrip! The torn page, hidden
pics["01"] = scene([bedroom("#e8d6b8", "#a8774a"),
    window_frame(380, 150, 160, 140, sky("day", "w1")),
    tea_table(150, 560),
    story_book(150, 470, 0.45, cover="#3f7be8"),
    loose_page(390, 420, 0.8, angle=-14),
    word(170, 230, "Rrrrip!", "#ffffff", 50, "#7a3a2a"),
    m(300, 595, 1.05, "worried", arms="hold"),
])

# 2. The book glows and pulls her in
pics["02"] = scene([bedroom("#2b2a5a"),
    window_frame(400, 140, 150, 140, sky("night", "w2") + moon(480, 200, 24, "happy")),
    '<path d="M300,470 C220,380 380,330 300,250 C240,190 330,150 380,170" fill="none" stroke="#fff3a8" stroke-width="10" stroke-linecap="round" opacity="0.5"/>',
    sparkles([(260, 300), (340, 240), (300, 200), (390, 180), (230, 380)], "#fff3a8", 3),
    story_book(300, 500, 0.75, glow=True),
    word(150, 230, "Psst!", "#fff3a8", 50),
    m(130, 595, 0.95, "surprised", arms="cheeks"),
])

# 3. The Whispering Library and Mrs Hoot
pics["03"] = scene(library(faces=["happy", "laugh", "surprised", "happy", "asleep", "laugh"]) + [
    book(190, 240, 1.0, "#e2445c", open_=True, flap=True), book(420, 270, 0.85, "#2bb3b1", open_=True),
    word(300, 330, "psss-psss", "#fff3a8", 34),
    hoot(470, 470, 1.0),
    m(250, 595, 1.0, "amazed", arms="up"),
])

# 4. Pip's book has a big dark hole. Can you guess?
pics["04"] = scene([f'<rect width="{W}" height="{H}" fill="#3a2a5e"/>',
    bookshelf(520, 520, 0.8),
    '<rect x="40" y="430" width="420" height="22" rx="8" fill="#b07a48"/><rect x="60" y="452" width="18" height="148" fill="#8a5a36"/><rect x="420" y="452" width="18" height="148" fill="#8a5a36"/>',
    story_book(250, 380, 0.95, hole=True),
    word(380, 220, "?", "#fff3a8", 90),
    m(120, 600, 0.85, "curious", arms="point"),
])

# 5. "Maybe a mouse nibbled it..."
pics["05"] = scene(library(faces=["surprised"]) + [
    hoot(470, 470, 1.0),
    word(300, 330, "...?", "#ffffff", 48),
    m(250, 595, 1.0, "thinking", arms="hold"),
])

# 6. The hole grows! Words slide in
pics["06"] = scene([f'<rect width="{W}" height="{H}" fill="#2a1f48"/>',
    story_book(300, 400, 1.2, hole=True),
    '<circle cx="390" cy="400" r="70" fill="#1b1640" opacity="0.6"/>',
    letters([(220, 300, "a", 40, -20), (280, 270, "b", 36, 15), (330, 320, "c", 34, -30), (470, 300, "d", 38, 25), (440, 250, "e", 30, -10)], "#fff3a8"),
    word(300, 200, "Help!", "#ffffff", 50, "#7a2a3a"),
    m(110, 600, 0.85, "scared", arms="cheeks"),
])

# 7. "It was me. I'm sorry."
pics["07"] = scene(library() + [
    hoot(480, 470, 1.0),
    '<rect x="50" y="250" width="200" height="70" rx="30" fill="#ffffff"/><path d="M200,310 L250,380 L228,306 Z" fill="#ffffff"/>',
    word(150, 297, "I'm sorry.", "#e2445c", 34, "#ffffff"),
    m(270, 595, 1.05, "shy", arms="down"),
])

# 8. Flap-flap-flap! The books clap
pics["08"] = scene(library(faces=["laugh", "happy"]) + [
    book(140, 220, 0.7, "#ffd23f", open_=True, flap=True), book(300, 260, 0.75, "#e2445c", open_=True, flap=True),
    book(470, 220, 0.7, "#4cbf6b", open_=True, flap=True),
    word(300, 340, "flap-flap-flap!", "#fff3a8", 36),
    hoot(480, 470, 1.0, wings="up"),
    m(240, 595, 1.0, "happy", arms="hips"),
])

# 9. The page flies back like a butterfly
pics["09"] = scene(library() + [
    '<path d="M560,140 C460,180 420,260 350,270" fill="none" stroke="#fff3a8" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>',
    loose_page(330, 280, 0.75, angle=12, glow=True),
    sparkles([(380, 230), (290, 240), (360, 330), (440, 200)], "#fff3a8", 3),
    m(210, 595, 1.05, "determined", arms="up"),
])

# 10. Swish! Out flies Pip
pics["10"] = scene(library() + [
    story_book(400, 520, 0.7, glow=True),
    sparkles([(360, 420), (450, 400), (400, 360), (330, 380)], "#fff3a8", 3),
    '<circle cx="420" cy="280" r="20" fill="#ffffff" opacity="0.8"/><circle cx="450" cy="262" r="14" fill="#ffffff" opacity="0.8"/>',
    pip(330, 380, 0.75, "laugh"),
    word(470, 200, "Swish!", "#fff3a8", 46),
    m(150, 600, 0.95, "joy", arms="up"),
])

# 11. Back home, hugging the book, asleep
pics["11"] = scene([bedroom("#2b2a5a"),
    window_frame(360, 70, 200, 160, sky("night", "w11") + moon(470, 140, 30, "sleepy")),
    mehar_in_bed(330, 460, 0.95, blanket="#8a7fd8",
                 friend='<g transform="translate(-50 -30) rotate(-12)"><rect x="-30" y="-24" width="60" height="44" rx="5" fill="#3f7be8"/>'
                        '<rect x="-26" y="-20" width="52" height="36" rx="3" fill="#4f8cf0"/><circle cx="0" cy="-2" r="11" fill="#5cc46a"/>'
                        '<circle cx="-4" cy="-4" r="2" fill="#1d3a1a"/><circle cx="4" cy="-4" r="2" fill="#1d3a1a"/></g>'),
    zzz(430, 320),
])

for name, svg in pics.items():
    with open(os.path.join(HERE, f"{name}.svg"), "w") as f:
        f.write(svg)
print("drew", ", ".join(pics))
