#!/usr/bin/env python3
"""Draws Mehar's wardrobe and faces on two reference sheets, so a story writer can pick
an outfit and moods at a glance. Run: python3 tools/wardrobe_sheet.py [out_dir]
Writes wardrobe.svg and moods.svg (default: the current folder). Not published."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storyart import *  # noqa

out = sys.argv[1] if len(sys.argv) > 1 else "."
LOOKS = [  # outfit, hair, hat, mood, arms, extra
    ("dress", "bob", None, "happy", "wave", {}),
    ("kurta", "sprout", None, "cheeky", "up", {}),
    ("kurta_green", "bun", "flower", "shy", "hold", {}),
    ("coat", "bob", "bobble", "amazed", "cheeks", {}),
    ("sweater", "bob", None, "curious", "point", {}),
    ("romper", "pigtails", None, "cross", "hips", {}),
    ("gown", "headband", "tiara", "joy", "up", {"holding": wand()}),
    ("teddy", "bob", None, "thinking", "down", {}),
    ("pyjama", "bob", None, "sleepy", "down", {"holding": lantern()}),
    ("raincoat", "bob", None, "laugh", "up", {}),
    ("explorer", "bob", "sunhat", "determined", "hips", {}),
    ("astronaut", "bob", "space", "surprised", "wave", {"cape": None}),
]
cols, cw, ch = 6, 200, 300
parts = [f'<rect width="{cols*cw}" height="{2*ch}" fill="#fbf4ea"/>']
for i, (o, hair, hat, mood, arms, extra) in enumerate(LOOKS):
    x, y = (i % cols) * cw + cw // 2, (i // cols) * ch + ch - 40
    parts.append(mehar(x, y, 1.0, outfit=o, hair=hair, hat=hat, mood=mood, arms=arms, **extra))
    parts.append(f'<text x="{x}" y="{y+28}" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#5a4636">'
                 f'{o} · {mood}</text>')
svg = scene(parts).replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"',
                           f'viewBox="0 0 {cols*cw} {2*ch}" width="{cols*cw}" height="{2*ch}"')
open(os.path.join(out, "wardrobe.svg"), "w").write(svg)

moods = list(MOODS)
cols, cw, ch = 6, 170, 190
rows = (len(moods) + cols - 1) // cols
parts = [f'<rect width="{cols*cw}" height="{rows*ch}" fill="#fbf4ea"/>']
for i, m in enumerate(moods):
    x, y = (i % cols) * cw + cw // 2, (i // cols) * ch
    parts.append(g(mehar_head(**MOODS[m]), x, y + 262, 1.1))
    parts.append(f'<text x="{x}" y="{y+ch-16}" text-anchor="middle" font-family="sans-serif" font-size="16" fill="#5a4636">{m}</text>')
svg = scene(parts).replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"',
                           f'viewBox="0 0 {cols*cw} {rows*ch}" width="{cols*cw}" height="{rows*ch}"')
open(os.path.join(out, "moods.svg"), "w").write(svg)
print("wrote wardrobe.svg and moods.svg in", out)
