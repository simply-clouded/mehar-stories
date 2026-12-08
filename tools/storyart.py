"""Reusable SVG pieces for Mehar's bedtime stories.

Every illustration is a plain SVG built from these pieces, so Mehar, the moon and
her animal friends look the same from one night's story to the next.

    from storyart import *
    svg = scene([sky("night"), moon(450, 120, 60, mood="happy"), mehar(300, 520)])
    open("01.svg", "w").write(svg)

Mehar's look lives in MEHAR below (skin, hair, outfit). Change it there once and
every new picture follows.
"""

import math

W, H = 600, 600  # every picture is a square; the page puts the words underneath

# Mehar's look, drawn from her family's reference photos (the photos themselves are
# never stored in this repository): a round face with rosy cheeks and a wide smile,
# big dark eyes, a chin-length dark-brown bob lighter at the tips with a long
# side-swept fringe and a pearl clip. Her clothes change from story to story (see
# _outfit and OUTFITS below; the red pinafore is the default) and so does her face
# (see MOODS).
MEHAR = {
    "skin": "#f1c6a3",
    "skin_shade": "#d9a07c",
    "cheek": "#ff8a8a",
    "hair": "#2a1810",
    "hair_tips": "#5b3a26",   # her bob turns lighter brown at the ends
    "hair_shine": "#7a5238",
    "iris": "#3a2216",
    "lash": "#1d120c",
    "tie": "#ff8fb1",
    "dress": "#d42f3c",       # red pinafore
    "dress_dark": "#9e1f2b",
    "button": "#ffffff",
    "blouse": "#fffdf7",      # white puff-sleeve blouse with a round collar
    "blouse_line": "#e3d9c8",
    "tights": "#fbf7f1",
    "shoes": "#b81f2e",
    "pyjama": "#9fb8ff",
}

PAINT = {
    "blue": "#3f7be8",
    "yellow": "#ffd23f",
    "green": "#4cbf6b",
    "red": "#ef5350",
    "purple": "#9b6ef3",
    "orange": "#ff9a3d",
    "pink": "#ff7fb6",
}


def scene(parts, bg=None):
    body = "\n".join(parts)
    bgrect = f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}" role="img">\n{bgrect}\n{body}\n</svg>\n')


def g(inner, x=0, y=0, s=1, extra=""):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" {extra}>{inner}</g>'


# ---------------------------------------------------------------- skies and ground

SKIES = {
    "night": ("#16194a", "#3b3f8f"),
    "grey": ("#4b4d5c", "#7a7c8a"),
    "dusk": ("#2b2f7a", "#c86fa6"),
    "day": ("#7fc8ff", "#d8f1ff"),
    "painted": ("#1b3fa8", "#4f8cf0"),
}


def sky(kind="night", gid=None):
    top, bottom = SKIES[kind]
    gid = gid or f"sky-{kind}"
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/>'
            f'</linearGradient></defs><rect width="{W}" height="{H}" fill="url(#{gid})"/>')


def hill(color="#2f6b4f", y=470, bump=60, back=None):
    out = []
    if back:
        out.append(f'<path d="M0,{y-30} Q150,{y-30-bump} 330,{y-20} T600,{y-40} V600 H0 Z" fill="{back}"/>')
    out.append(f'<path d="M0,{y} Q200,{y-bump} 380,{y+5} T600,{y-10} V600 H0 Z" fill="{color}"/>')
    return "".join(out)


def star_path(cx, cy, r, points=5, inner=0.45):
    pts = []
    for i in range(points * 2):
        a = math.pi / points * i - math.pi / 2
        rr = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def star(cx, cy, r=10, color="#ffe680", face=False):
    out = f'<path d="{star_path(cx, cy, r)}" fill="{color}" stroke="{color}" stroke-width="{r*0.25:.1f}" stroke-linejoin="round"/>'
    if face:
        out += (f'<circle cx="{cx-r*0.22:.1f}" cy="{cy-r*0.05:.1f}" r="{r*0.08:.1f}" fill="#4a3a10"/>'
                f'<circle cx="{cx+r*0.22:.1f}" cy="{cy-r*0.05:.1f}" r="{r*0.08:.1f}" fill="#4a3a10"/>'
                f'<path d="M{cx-r*0.18:.1f},{cy+r*0.15:.1f} Q{cx:.1f},{cy+r*0.32:.1f} {cx+r*0.18:.1f},{cy+r*0.15:.1f}" '
                f'fill="none" stroke="#4a3a10" stroke-width="{r*0.07:.1f}" stroke-linecap="round"/>')
    return out


def sparkles(points, color="#ffffff", r=2.2):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" opacity="0.8"/>' for x, y in points)


def stroke(d, color, width=46, opacity=0.95):
    """A thick, round paint stroke."""
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"/>')


def zzz(x, y, color="#ffffff"):
    return "".join(
        f'<text x="{x + i*22}" y="{y - i*26}" font-family="Baloo 2, Arial Rounded MT Bold, sans-serif" '
        f'font-weight="700" font-size="{22 + i*8}" fill="{color}" opacity="{0.9 - i*0.2}">z</text>'
        for i in range(3))


# ---------------------------------------------------------------- the moon

def moon(cx, cy, r=70, mood="happy", glow=True, grey=False):
    face = "#c3c5cf" if grey else "#ffe9a8"
    crater = "#a9abb6" if grey else "#f5d27a"
    ink = "#55586a" if grey else "#6b4b16"
    out = []
    if glow and not grey:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*1.7:.0f}" fill="#fff3c4" opacity="0.12"/>'
                   f'<circle cx="{cx}" cy="{cy}" r="{r*1.3:.0f}" fill="#fff3c4" opacity="0.18"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{face}"/>')
    out.append(f'<circle cx="{cx+r*0.45:.0f}" cy="{cy-r*0.4:.0f}" r="{r*0.14:.0f}" fill="{crater}"/>'
               f'<circle cx="{cx-r*0.5:.0f}" cy="{cy+r*0.45:.0f}" r="{r*0.1:.0f}" fill="{crater}"/>'
               f'<circle cx="{cx+r*0.15:.0f}" cy="{cy+r*0.62:.0f}" r="{r*0.07:.0f}" fill="{crater}"/>')
    ex, ey = r * 0.3, cy - r * 0.08
    if mood == "sleepy":
        for sx in (-1, 1):
            out.append(f'<path d="M{cx+sx*ex-r*0.12:.1f},{ey:.1f} Q{cx+sx*ex:.1f},{ey+r*0.1:.1f} {cx+sx*ex+r*0.12:.1f},{ey:.1f}" '
                       f'fill="none" stroke="{ink}" stroke-width="{r*0.05:.1f}" stroke-linecap="round"/>')
    else:
        for sx in (-1, 1):
            out.append(f'<ellipse cx="{cx+sx*ex:.1f}" cy="{ey:.1f}" rx="{r*0.07:.1f}" ry="{r*0.1:.1f}" fill="{ink}"/>')
    my = cy + r * 0.28
    if mood == "sad":
        out.append(f'<path d="M{cx-r*0.2:.1f},{my+r*0.08:.1f} Q{cx:.1f},{my-r*0.08:.1f} {cx+r*0.2:.1f},{my+r*0.08:.1f}" '
                   f'fill="none" stroke="{ink}" stroke-width="{r*0.05:.1f}" stroke-linecap="round"/>')
    else:
        big = 0.3 if mood == "happy" else 0.18
        out.append(f'<path d="M{cx-r*0.24:.1f},{my-r*0.05:.1f} Q{cx:.1f},{my+r*big:.1f} {cx+r*0.24:.1f},{my-r*0.05:.1f}" '
                   f'fill="none" stroke="{ink}" stroke-width="{r*0.05:.1f}" stroke-linecap="round"/>')
        if not grey:
            out.append(f'<circle cx="{cx-r*0.5:.1f}" cy="{my-r*0.08:.1f}" r="{r*0.1:.1f}" fill="#ffad8a" opacity="0.6"/>'
                       f'<circle cx="{cx+r*0.5:.1f}" cy="{my-r*0.08:.1f}" r="{r*0.1:.1f}" fill="#ffad8a" opacity="0.6"/>')
    return "".join(out)


# ---------------------------------------------------------------- Mehar

def _defs_mehar():
    c = MEHAR
    return (f'<defs><linearGradient id="mehar-hair" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c["hair"]}"/><stop offset="0.7" stop-color="{c["hair"]}"/>'
            f'<stop offset="1" stop-color="{c["hair_tips"]}"/></linearGradient></defs>')


def _eye(x, kind, c):
    """One eye centred at (x, -148). kind: open | happy | closed | wide | squeeze | down."""
    ink = c["lash"]
    side = 1 if x > 0 else -1
    if kind == "closed":
        return (f'<path d="M{x-7},-148 Q{x},-141 {x+7},-148" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
                f'<path d="M{x+6},-147 l3,1.5 M{x-6},-147 l-3,1.5" stroke="{ink}" stroke-width="1.6" stroke-linecap="round"/>')
    if kind == "happy":
        return (f'<path d="M{x-7.5},-145 Q{x},-155 {x+7.5},-145" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                f'<path d="M{x+7},-147 l3,-2" stroke="{ink}" stroke-width="1.6" stroke-linecap="round"/>')
    if kind == "squeeze":   # scrunched-up laughing eyes, > <
        tip, back = (x + 5, x - 5) if side < 0 else (x - 5, x + 5)
        return (f'<path d="M{back},-154 L{tip},-148 L{back},-142" fill="none" stroke="{ink}" stroke-width="3" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == "wide":      # big round surprised eyes
        return (f'<ellipse cx="{x}" cy="-149" rx="8.2" ry="9.6" fill="#ffffff"/>'
                f'<ellipse cx="{x+0.4}" cy="-148.4" rx="5.4" ry="6.4" fill="{c["iris"]}"/>'
                f'<circle cx="{x+0.4}" cy="-148.2" r="2.8" fill="#120a06"/>'
                f'<circle cx="{x+2.4}" cy="-151.4" r="2.1" fill="#fff"/>'
                f'<circle cx="{x-1.6}" cy="-145.4" r="1" fill="#fff" opacity="0.85"/>'
                f'<path d="M{x-9},-150.5 Q{x},-163 {x+9},-150.5" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
                f'<path d="M{x+side*8.5},-153 l{side*3.4},-2.8" stroke="{ink}" stroke-width="1.6" stroke-linecap="round"/>')
    eye = (f'<ellipse cx="{x}" cy="-148" rx="7.2" ry="8" fill="#ffffff"/>'
           f'<ellipse cx="{x+0.6}" cy="-147.4" rx="5.6" ry="6.6" fill="{c["iris"]}"/>'
           f'<circle cx="{x+0.6}" cy="-147.2" r="3.1" fill="#120a06"/>'
           f'<circle cx="{x+2.6}" cy="-150.2" r="2" fill="#fff"/>'
           f'<circle cx="{x-1.6}" cy="-144.6" r="0.9" fill="#fff" opacity="0.8"/>')
    if kind == "down":      # heavy lids, looking down: sad, sleepy or thinking hard
        return (eye.replace('cy="-147.4"', 'cy="-145.6"').replace('cy="-147.2"', 'cy="-145"')
                .replace('cy="-150.2"', 'cy="-147.6"')
                + f'<path d="M{x-8.5},-157 L{x+8.5},-157 L{x+8.5},-148.5 Q{x},-152.5 {x-8.5},-148.5 Z" fill="{c["skin"]}"/>'
                f'<path d="M{x-8},-148.5 Q{x},-152.5 {x+8},-148.5" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
                f'<path d="M{x+side*7.5},-149.5 l{side*3},-1" stroke="{ink}" stroke-width="1.6" stroke-linecap="round"/>')
    return (eye + f'<path d="M{x-8},-148.5 Q{x},-158.5 {x+8},-148.5" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M{x+side*7.5},-150 l{side*3.2},-2.4" stroke="{ink}" stroke-width="1.6" stroke-linecap="round"/>')


# Her faces. Each mood is just a handy bundle of eyes, mouth, brows and extras; pass
# eyes=/mouth=/brows= yourself to mix your own. A story should show several of them.
MOODS = {
    "happy":      dict(eyes="open", mouth="smile"),
    "joy":        dict(eyes="happy", mouth="open", blush=True),
    "laugh":      dict(eyes="squeeze", mouth="grin", blush=True),
    "cheeky":     dict(eyes="wink", mouth="tongue"),            # the tongue-out giggle
    "surprised":  dict(eyes="wide", mouth="oh", brows="up"),
    "amazed":     dict(eyes="wide", mouth="open", brows="up", sparkle=True),
    "curious":    dict(eyes="open", mouth="hmm", brows="up", look=3),
    "thinking":   dict(eyes="down", mouth="hmm", brows="up", look=4, think=True),
    "worried":    dict(eyes="open", mouth="wobbly", brows="worried"),
    "scared":     dict(eyes="wide", mouth="wobbly", brows="worried", sweat=True),
    "sad":        dict(eyes="down", mouth="frown", brows="worried", tear=True),
    "cross":      dict(eyes="open", mouth="pout", brows="cross", blush=True),
    "determined": dict(eyes="open", mouth="brave", brows="cross"),
    "shy":        dict(eyes="happy", mouth="soft", blush=True, look=-3),   # the sideways smile
    "proud":      dict(eyes="happy", mouth="smile", brows="up", blush=True),
    "sleepy":     dict(eyes="down", mouth="yawn"),
    "asleep":     dict(eyes="closed", mouth="soft"),
}


def _brow(ex, kind, c):
    """Her one visible brow (the fringe covers the other)."""
    a, m, b = {"soft": (-162, -165.5, -162), "up": (-168, -172, -168),
               "worried": (-167, -166, -161.5), "cross": (-158.5, -162.5, -164)}.get(kind, (-162, -165.5, -162))
    return (f'<path d="M{ex-6},{a} Q{ex},{m} {ex+6},{b}" fill="none" stroke="{c["hair"]}" '
            f'stroke-width="2" stroke-linecap="round" opacity="0.85"/>')


def _hat(kind, c):
    if kind == "crown":
        return ('<path d="M-22,-186 L-24,-210 L-12,-198 L0,-216 L12,-198 L24,-210 L22,-186 Z" fill="#ffd23f" stroke="#d9a520" stroke-width="2"/>'
                '<circle cx="0" cy="-196" r="3.5" fill="#ef5350"/><circle cx="-14" cy="-192" r="2.4" fill="#3f7be8"/><circle cx="14" cy="-192" r="2.4" fill="#4cbf6b"/>')
    if kind == "tiara":
        return ('<path d="M-30,-180 Q0,-196 30,-180" fill="none" stroke="#e8e3f5" stroke-width="4" stroke-linecap="round"/>'
                f'<path d="{star_path(0, -198, 8)}" fill="#fff3a8" stroke="#e6c84a" stroke-width="1.2"/>'
                '<circle cx="-15" cy="-188" r="2.6" fill="#ff9ec4"/><circle cx="15" cy="-188" r="2.6" fill="#9fd8ff"/>')
    if kind == "bobble":   # woolly hat for snowy worlds
        return ('<path d="M-46,-162 C-48,-206 48,-206 46,-162 Z" fill="#e2445c"/>'
                '<rect x="-49" y="-170" width="98" height="14" rx="7" fill="#ffffff"/>'
                '<path d="M-30,-190 l8,10 M-12,-198 l6,12 M8,-198 l-4,12 M26,-190 l-8,10" stroke="#c0304a" stroke-width="3" stroke-linecap="round"/>'
                '<circle cx="0" cy="-206" r="11" fill="#ffffff"/>')
    if kind == "sunhat":   # straw explorer hat
        return ('<ellipse cx="0" cy="-178" rx="64" ry="12" fill="#e9c66f" stroke="#c9a24a" stroke-width="2"/>'
                '<path d="M-34,-180 C-34,-212 34,-212 34,-180 Z" fill="#f0d27e" stroke="#c9a24a" stroke-width="2"/>'
                '<rect x="-34" y="-190" width="68" height="8" fill="#4cbf6b"/>')
    if kind == "flower":   # a flower tucked over her ear
        return ''.join(f'<circle cx="{44 + 7*math.cos(a)}" cy="{-168 + 7*math.sin(a)}" r="5.5" fill="#ff7fb6"/>'
                       for a in (0, 1.26, 2.51, 3.77, 5.03)) + '<circle cx="44" cy="-168" r="3.6" fill="#ffd23f"/>'
    return ""


def mehar_head(eyes="open", mouth="smile", look=0, hair="bob", brows="soft", blush=False,
               tear=False, sweat=False, sparkle=False, think=False, hat=None):
    """Mehar's head, centred near (0, -150).

    Drawn from her family's photos: a round face with full rosy cheeks and a wide
    smile, big dark eyes with lashes, and a chin-length bob in dark brown that turns
    lighter at the tips, parted on one side with a long fringe swept across, and a
    pearl-white hair clip.

    eyes:  open | happy | closed | wide | squeeze | down | wink
    mouth: smile | soft | open | oh | yawn | grin | tongue | hmm | frown | wobbly | pout | brave
    brows: soft | up | worried | cross
    hair:  bob | bun (top bun with a white bow) | sprout (the tied-up "palm tree") |
           pigtails (two little bunches with pink bows) | headband (white frilly band)
    hat:   None | crown | tiara | bobble | sunhat | flower | space (a glass astronaut helmet)
    extras: blush, tear, sweat (a worried drop), sparkle (wonder), think (a little
           thought bubble).
    """
    c = MEHAR
    hc = "url(#mehar-hair)"
    ex = 14 + look
    p = [_defs_mehar()]
    if hair == "bun":
        p.append(f'<circle cx="2" cy="-196" r="12" fill="{c["hair"]}"/>'
                 f'<path d="M-8,-188 l-9,-6 l1,12 z M10,-188 l9,-6 l-1,12 z" fill="#ffffff" stroke="#e6dccb" stroke-width="1"/>'
                 f'<circle cx="1" cy="-187" r="3.5" fill="#ffffff" stroke="#e6dccb" stroke-width="1"/>')
    elif hair == "sprout":
        p.append(f'<path d="M0,-188 C-3,-198 -10,-203 -16,-208 M0,-188 C-1,-200 -1,-208 2,-216 M0,-188 C3,-199 9,-204 16,-206" '
                 f'fill="none" stroke="{c["hair"]}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="-189" rx="7" ry="4.5" fill="{c["tie"]}"/>')
    elif hair == "pigtails":
        for sx in (-1, 1):
            p.append(f'<path d="M{sx*24},-188 C{sx*28},-198 {sx*34},-203 {sx*41},-204 M{sx*24},-188 C{sx*31},-193 {sx*38},-193 {sx*44},-190 '
                     f'M{sx*24},-188 C{sx*24},-198 {sx*27},-205 {sx*31},-210" fill="none" stroke="{c["hair"]}" stroke-width="6" stroke-linecap="round"/>'
                     f'<path d="M{sx*24},-188 l{sx*-10},-8 l0,14 z M{sx*24},-188 l{sx*10},-9 l1,14 z" fill="#ff9ec4" stroke="#f27aa6" stroke-width="1"/>'
                     f'<circle cx="{sx*24}" cy="-188" r="3.6" fill="#ff9ec4" stroke="#f27aa6" stroke-width="1"/>')
    p += [
        # the bob behind the face, ends flicking out at the chin
        f'<path d="M-46,-148 C-50,-198 50,-202 46,-148 C46,-130 48,-118 55,-109 C45,-104 37,-108 33,-114 L-33,-114 '
        f'C-37,-108 -45,-104 -55,-109 C-48,-118 -46,-130 -46,-148 Z" fill="{hc}"/>',
        # face
        f'<path d="M-34,-156 C-34,-188 34,-188 34,-156 C36,-128 22,-111 0,-110 C-22,-111 -36,-128 -34,-156 Z" fill="{c["skin"]}"/>',
        f'<path d="M-30,-130 C-24,-116 -12,-111 0,-110 C12,-111 24,-116 30,-130 C22,-118 12,-114 0,-114 C-12,-114 -22,-118 -30,-130 Z" fill="{c["skin_shade"]}" opacity="0.35"/>',
        # locks falling in front of the cheeks
        f'<path d="M-46,-150 C-45,-130 -44,-117 -55,-109 C-43,-104 -34,-112 -31,-124 C-29,-138 -31,-150 -35,-162 Z" fill="{hc}"/>',
        f'<path d="M46,-150 C45,-130 44,-117 55,-109 C43,-104 34,-112 31,-124 C29,-138 31,-150 35,-162 Z" fill="{hc}"/>',
        # long side-swept fringe from a parting on her left
        f'<path d="M12,-192 C-12,-194 -40,-184 -42,-150 C-36,-158 -26,-163 -14,-162 C0,-163 9,-170 13,-179 '
        f'C18,-170 28,-163 38,-155 C39,-176 29,-191 12,-192 Z" fill="{c["hair"]}"/>',
        # shine on the hair
        f'<path d="M-26,-184 C-36,-176 -42,-162 -43,-146 M28,-186 C38,-176 43,-160 43,-140 M4,-189 C-8,-186 -20,-178 -28,-168" '
        f'fill="none" stroke="{c["hair_shine"]}" stroke-width="2.2" stroke-linecap="round" opacity="0.55"/>',
        # pearl hair clip
        f'<rect x="16" y="-184" width="24" height="7" rx="3.5" fill="#fffaf0" stroke="#e2d6c2" stroke-width="1" transform="rotate(28 28 -180)"/>'
        if hair == "bob" and hat not in ("bobble", "sunhat") else "",
        # white frilly headband, like the one from her baby photos
        ('<path d="M-44,-160 C-40,-200 40,-200 44,-160" fill="none" stroke="#e8e0d4" stroke-width="10" stroke-linecap="round"/>'
         '<path d="M-44,-160 C-40,-200 40,-200 44,-160" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-dasharray="3 4"/>'
         '<circle cx="-30" cy="-186" r="5" fill="#ffffff" stroke="#e8e0d4"/><circle cx="-38" cy="-178" r="4" fill="#ffffff" stroke="#e8e0d4"/>')
        if hair == "headband" else "",
        # cheeks, brows, nose
        f'<ellipse cx="-21" cy="-131" rx="{10 if blush else 8.5}" ry="{7.5 if blush else 6.5}" fill="{c["cheek"]}" opacity="{0.7 if blush else 0.45}"/>',
        f'<ellipse cx="21" cy="-131" rx="{10 if blush else 8.5}" ry="{7.5 if blush else 6.5}" fill="{c["cheek"]}" opacity="{0.7 if blush else 0.45}"/>',
        _brow(ex, brows, c),
        f'<path d="M-2.6,-136.5 Q0,-133.8 2.6,-136.5" fill="none" stroke="{c["skin_shade"]}" stroke-width="2.4" stroke-linecap="round"/>',
    ]
    if eyes == "wink":
        p += [_eye(-ex, "happy", c), _eye(ex, "open", c)]
    else:
        p += [_eye(-ex, eyes, c), _eye(ex, eyes, c)]
    if mouth == "smile":   # her wide, toothy smile
        p.append('<path d="M-12.5,-127 Q0,-109 12.5,-127 Q0,-123.5 -12.5,-127 Z" fill="#7a2f2a"/>'
                 '<path d="M-8.5,-125.6 Q0,-123.4 8.5,-125.6 L7.5,-122.6 Q0,-121.2 -7.5,-122.6 Z" fill="#fff"/>'
                 '<path d="M-5.5,-116.8 Q0,-114.6 5.5,-116.8" fill="none" stroke="#ff8d8d" stroke-width="2.6" stroke-linecap="round"/>')
    elif mouth == "soft":
        p.append('<path d="M-8,-126 Q0,-119 8,-126" fill="none" stroke="#6a2f22" stroke-width="2.6" stroke-linecap="round"/>')
    elif mouth == "open":
        p.append('<path d="M-10,-128 Q0,-108 10,-128 Z" fill="#7a2f2a"/><ellipse cx="0" cy="-116" rx="5" ry="3" fill="#ff8d8d"/>')
    elif mouth == "yawn":
        p.append('<ellipse cx="0" cy="-122" rx="5.5" ry="7" fill="#7a2f2a"/>')
    elif mouth == "oh":
        p.append('<circle cx="0" cy="-123" r="4" fill="#7a2f2a"/>')
    elif mouth == "grin":    # a big laugh
        p.append('<path d="M-15,-129 Q0,-102 15,-129 Q0,-125 -15,-129 Z" fill="#7a2f2a"/>'
                 '<path d="M-10.5,-127.6 Q0,-125 10.5,-127.6 L9.5,-123.8 Q0,-122.2 -9.5,-123.8 Z" fill="#fff"/>'
                 '<ellipse cx="0" cy="-113.5" rx="6.5" ry="3.6" fill="#ff8d8d"/>')
    elif mouth == "tongue":  # cheeky, tongue poking out
        p.append('<path d="M-11,-126 Q0,-117 11,-126" fill="none" stroke="#6a2f22" stroke-width="2.6" stroke-linecap="round"/>'
                 '<path d="M-6,-122 Q-6,-110 0,-110 Q6,-110 6,-122 Z" fill="#ff7f8a" stroke="#d65a66" stroke-width="1.2"/>'
                 '<path d="M0,-120 L0,-114" stroke="#d65a66" stroke-width="1.2" stroke-linecap="round"/>')
    elif mouth == "hmm":     # a little sideways mouth
        p.append('<path d="M-2,-123 Q4,-121 9,-126" fill="none" stroke="#6a2f22" stroke-width="2.6" stroke-linecap="round"/>')
    elif mouth == "frown":
        p.append('<path d="M-8,-119 Q0,-127 8,-119" fill="none" stroke="#6a2f22" stroke-width="2.6" stroke-linecap="round"/>')
    elif mouth == "wobbly":
        p.append('<path d="M-10,-122 q2.5,-3 5,0 t5,0 t5,0 t5,0" fill="none" stroke="#6a2f22" stroke-width="2.4" stroke-linecap="round"/>')
    elif mouth == "pout":
        p.append('<ellipse cx="0" cy="-121" rx="5" ry="3.6" fill="#d9636b"/><path d="M-3,-121.5 L3,-121.5" stroke="#9c3b40" stroke-width="1.2"/>')
    elif mouth == "brave":   # lips pressed, one corner up: "I can do this"
        p.append('<path d="M-9,-123 Q0,-120 10,-127" fill="none" stroke="#6a2f22" stroke-width="2.8" stroke-linecap="round"/>')
    if tear:
        p.append(f'<path d="M{ex+3},-139 Q{ex-1},-131 {ex+3},-128 Q{ex+7},-131 {ex+3},-139 Z" fill="#8fd3ff" stroke="#5fb6ee" stroke-width="1"/>')
    if sweat:
        p.append('<path d="M40,-176 Q34,-166 40,-162 Q46,-166 40,-176 Z" fill="#8fd3ff" stroke="#5fb6ee" stroke-width="1"/>')
    if sparkle:
        p += [f'<path d="{star_path(-58, -182, 7, 4, 0.35)}" fill="#ffe680"/>',
              f'<path d="{star_path(60, -176, 9, 4, 0.35)}" fill="#ffe680"/>',
              f'<path d="{star_path(52, -206, 5, 4, 0.35)}" fill="#ffffff"/>']
    if think:
        p.append('<circle cx="46" cy="-196" r="4" fill="#ffffff" opacity="0.9"/><circle cx="56" cy="-210" r="6" fill="#ffffff" opacity="0.9"/>'
                 '<ellipse cx="76" cy="-232" rx="18" ry="13" fill="#ffffff" opacity="0.9"/>'
                 '<text x="76" y="-226" font-size="18" text-anchor="middle" font-family="sans-serif" fill="#6a5acd">?</text>')
    if hat == "space":   # glass helmet goes over everything
        p.append('<circle cx="0" cy="-152" r="66" fill="#bfe6ff" opacity="0.22" stroke="#e6f6ff" stroke-width="5"/>'
                 '<path d="M-44,-190 Q-30,-208 -8,-212" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
    else:
        p.append(_hat(hat, c))
    return "".join(p)


def _arm(x1, y1, x2, y2, sleeve, edge=None, long=False, hand=None, cuff=None):
    c = MEHAR
    reach = 0.86 if long else 0.38
    mx, my = x1 + (x2 - x1) * reach, y1 + (y2 - y1) * reach
    out = (f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c["skin"]}" stroke-width="10" stroke-linecap="round"/>'
           f'<circle cx="{x2}" cy="{y2}" r="6.5" fill="{hand or c["skin"]}"/>')
    if sleeve:
        out += (f'<path d="M{x1},{y1} L{mx:.1f},{my:.1f}" stroke="{edge or c["blouse_line"]}" stroke-width="{14 if long else 17}" stroke-linecap="round"/>'
                f'<path d="M{x1},{y1} L{mx:.1f},{my:.1f}" stroke="{sleeve}" stroke-width="{12 if long else 15}" stroke-linecap="round"/>')
        if cuff:
            out += f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="6.5" fill="{cuff}"/>'
    return out


def paintbrush(x, y, angle=-35, tip=PAINT["blue"], s=1):
    """A brush held at (x, y), rotated `angle` degrees (0 = bristles straight up)."""
    return (f'<g transform="translate({x} {y}) rotate({angle}) scale({s})">'
            f'<rect x="-4" y="-70" width="8" height="64" rx="4" fill="#c98a4b"/>'
            f'<rect x="-6" y="-80" width="12" height="14" rx="2" fill="#b8bcc8"/>'
            f'<path d="M-6,-80 Q0,-108 6,-80 Z" fill="{tip}"/></g>')


def _legs(leg, shoe, boots=False, bare=False, edge=None):
    c = MEHAR
    fill = c["skin"] if bare else leg
    line = f' stroke="{edge}" stroke-width="1.2"' if edge else ""
    tall = (f'<rect x="-18" y="-24" width="14" height="22" rx="4" fill="{shoe}"/>'
            f'<rect x="4" y="-24" width="14" height="22" rx="4" fill="{shoe}"/>') if boots else ""
    return (f'<rect x="-16" y="-46" width="10" height="42" rx="5" fill="{fill}"{line}/>'
            f'<rect x="6" y="-46" width="10" height="42" rx="5" fill="{fill}"{line}/>' + tall +
            f'<path d="M-24,-2 Q-24,-12 -11,-12 Q0,-12 -1,-2 Z" fill="{shoe}"/>'
            f'<path d="M24,-2 Q24,-12 11,-12 Q0,-12 1,-2 Z" fill="{shoe}"/>')


# Her wardrobe. The first few are clothes from her family's photos; the rest are for
# imaginary worlds. Each entry: legs, body (drawn over the legs), sleeve colour, sleeve
# edge, long sleeves or not, and an optional cuff/glove colour.
def _outfit(name):
    c = MEHAR
    if name == "pyjama":
        stars = "".join(f'<path d="{star_path(dx, dy, 4)}" fill="#ffe680"/>'
                        for dx, dy in ((-14, -60), (12, -78), (18, -52), (-6, -92), (-20, -82), (4, -56)))
        return dict(legs=f'<rect x="-18" y="-46" width="14" height="42" rx="6" fill="{c["pyjama"]}"/>'
                         f'<rect x="4" y="-46" width="14" height="42" rx="6" fill="{c["pyjama"]}"/>'
                         f'<ellipse cx="-11" cy="-3" rx="10" ry="6" fill="{c["skin"]}"/><ellipse cx="11" cy="-3" rx="10" ry="6" fill="{c["skin"]}"/>',
                    body=f'<path d="M-21,-108 Q0,-113 21,-108 L34,-42 Q0,-36 -34,-42 Z" fill="{c["pyjama"]}"/>' + stars,
                    sleeve=c["pyjama"], edge=c["blouse_line"], long=False)
    if name in ("kurta", "kurta_green"):
        # festive kurta: red with white-and-gold print, or green with gold dots
        red = name == "kurta"
        base, dark, trim = ("#c62839", "#8f1c2a", "#fff3d6") if red else ("#2f7d3a", "#1f5a29", "#e8c45a")
        dot_style = 'r="2.6" fill="#f6e7c4" stroke="#e8b04a" stroke-width="1"' if red else 'r="1.6" fill="#e8c45a"'
        dots = "".join(f'<circle cx="{dx}" cy="{dy}" {dot_style}/>'
                       for dx, dy in ((-10, -90), (10, -88), (-22, -66), (0, -70), (22, -64), (-30, -44), (-10, -46), (12, -44), (32, -42)))
        return dict(legs=_legs(base, "#e0b040"),
                    body=f'<path d="M-21,-108 Q0,-113 21,-108 L26,-80 L48,-30 Q0,-20 -48,-30 L-26,-80 Z" fill="{base}"/>'
                         f'<path d="M-26,-80 Q0,-74 26,-80" fill="none" stroke="{trim}" stroke-width="3"/>'
                         f'<path d="M-48,-30 Q0,-20 48,-30" fill="none" stroke="{trim}" stroke-width="4"/>'
                         f'<path d="M-46,-35 Q0,-26 46,-35" fill="none" stroke="{dark}" stroke-width="1.5" stroke-dasharray="3 3"/>'
                         f'<path d="M-9,-109 Q0,-98 9,-109" fill="none" stroke="{trim}" stroke-width="3"/>' + dots,
                    sleeve=base, edge=dark, long=True, cuff=trim)
    if name == "coat":       # navy puffer coat and blue snow boots
        quilt = "".join(f'<path d="M{-30 - i*3},{-92 + i*16} Q0,{-86 + i*16} {30 + i*3},{-92 + i*16}" fill="none" stroke="#16214d" stroke-width="2"/>' for i in range(4))
        return dict(legs=_legs("#2a1f2e", "#2f6fe0", boots=True),
                    body=f'<path d="M-24,-110 Q0,-116 24,-110 L38,-42 Q0,-34 -38,-42 Z" fill="#22336f"/>' + quilt +
                         '<path d="M0,-110 L0,-38" stroke="#16214d" stroke-width="2.5"/>'
                         '<path d="M-24,-112 Q0,-100 24,-112 L22,-104 Q0,-94 -22,-104 Z" fill="#3a4c8c"/>',
                    sleeve="#22336f", edge="#16214d", long=True)
    if name == "sweater":    # grey knit jumper with a white lace band and a bow
        return dict(legs=_legs("#9da2aa", "#f4f1ea", edge="#868b93"),
                    body='<path d="M-21,-108 Q0,-113 21,-108 L34,-42 Q0,-36 -34,-42 Z" fill="#aab0b8"/>'
                         '<path d="M-28,-60 L30,-92" stroke="#ffffff" stroke-width="7" stroke-dasharray="4 2"/>'
                         '<path d="M-33,-46 Q0,-40 33,-46" fill="none" stroke="#ffffff" stroke-width="5" stroke-dasharray="4 2"/>'
                         '<path d="M2,-76 l-7,-4 v8 z M2,-76 l7,-4 v8 z" fill="#ffffff"/>'
                         '<path d="M-8,-109 Q0,-103 8,-109" fill="none" stroke="#8d939b" stroke-width="3"/>',
                    sleeve="#aab0b8", edge="#8d939b", long=True)
    if name == "romper":     # pink summer romper with white straps
        return dict(legs=_legs(c["skin"], "#ff8fb1", bare=True),
                    body=f'<path d="M-20,-106 Q0,-110 20,-106 L30,-46 L4,-42 L0,-50 L-4,-42 L-30,-46 Z" fill="#f7b8c6"/>'
                         + "".join(f'<path d="M{-24 - i},{-96 + i*10} L{24 + i},{-96 + i*10}" stroke="#fbd3dc" stroke-width="3"/>' for i in range(5))
                         + '<path d="M-14,-106 L-16,-118 M14,-106 L16,-118" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
                         '<path d="M-6,-104 l-6,-4 v8 z M-6,-104 l5,-4 v8 z" fill="#ffffff"/>',
                    sleeve=None, long=False)
    if name == "gown":       # white tulle princess gown with a band of roses
        roses = "".join(f'<circle cx="{dx}" cy="-78" r="5" fill="#ffffff" stroke="#e8e0d4" stroke-width="1.4"/>'
                        f'<path d="M{dx-2},-79 q2,-3 4,0" fill="none" stroke="#e8e0d4" stroke-width="1"/>' for dx in (-20, -10, 0, 10, 20))
        return dict(legs='<path d="M-20,-2 Q-20,-10 -9,-10 Q0,-10 -1,-2 Z M20,-2 Q20,-10 9,-10 Q0,-10 1,-2 Z" fill="#f2d7e0"/>',
                    body='<path d="M-24,-80 C-50,-50 -66,-20 -62,-6 Q0,6 62,-6 C66,-20 50,-50 24,-80 Z" fill="#fbf6f2" stroke="#ece3da" stroke-width="2"/>'
                         '<path d="M-40,-30 Q-30,-50 -16,-60 M40,-30 Q30,-50 16,-60 M0,-8 L0,-60" stroke="#ece3da" stroke-width="1.6" fill="none"/>'
                         '<path d="M-20,-108 Q0,-113 20,-108 L24,-78 L-24,-78 Z" fill="#fffdfa" stroke="#ece3da" stroke-width="1.4"/>' + roses
                         + "".join(f'<circle cx="{dx}" cy="{dy}" r="1.6" fill="#ffd6e6"/>' for dx, dy in ((-34, -30), (-14, -40), (20, -24), (40, -16), (6, -50), (-46, -14))),
                    sleeve="#fffdfa", edge="#ece3da", long=False, puff=True)
    if name == "teddy":      # black satin suit with white piping and teddy patches
        return dict(legs=_legs("#23252e", "#f4f1ea"),
                    body='<path d="M-21,-108 Q0,-113 21,-108 L32,-42 Q0,-36 -32,-42 Z" fill="#23252e"/>'
                         '<path d="M-14,-109 L0,-88 L14,-109 M0,-88 L0,-40 M-31,-44 Q0,-38 31,-44" fill="none" stroke="#ffffff" stroke-width="2"/>'
                         '<circle cx="-14" cy="-66" r="7" fill="#c9905a"/><circle cx="-19" cy="-72" r="3" fill="#c9905a"/><circle cx="-9" cy="-72" r="3" fill="#c9905a"/>'
                         '<circle cx="15" cy="-56" r="6" fill="#d9b48a"/><circle cx="11" cy="-61" r="2.6" fill="#d9b48a"/><circle cx="19" cy="-61" r="2.6" fill="#d9b48a"/>',
                    sleeve="#23252e", edge="#ffffff", long=True)
    if name == "raincoat":   # yellow raincoat and red wellies, for puddles and storms
        return dict(legs=_legs(c["tights"], "#e2333f", boots=True, edge=c["blouse_line"]),
                    body='<path d="M-22,-110 Q0,-115 22,-110 L38,-40 Q0,-32 -38,-40 Z" fill="#ffc928"/>'
                         '<path d="M0,-108 L0,-38" stroke="#e0a800" stroke-width="2"/>'
                         '<circle cx="-6" cy="-90" r="2.6" fill="#e0a800"/><circle cx="-6" cy="-72" r="2.6" fill="#e0a800"/><circle cx="-6" cy="-54" r="2.6" fill="#e0a800"/>'
                         '<rect x="12" y="-66" width="16" height="10" rx="2" fill="#f0b800"/>',
                    sleeve="#ffc928", edge="#e0a800", long=True)
    if name == "explorer":   # khaki explorer tunic, satchel and brown boots
        return dict(legs=_legs("#5d7d3a", "#7a4a26", boots=True),
                    body='<path d="M-21,-108 Q0,-113 21,-108 L32,-44 Q0,-38 -32,-44 Z" fill="#cfae6c"/>'
                         '<path d="M-8,-109 L0,-98 L8,-109" fill="none" stroke="#a7864a" stroke-width="2.4"/>'
                         '<rect x="-24" y="-82" width="14" height="12" rx="2" fill="#bf9c5a"/><rect x="10" y="-82" width="14" height="12" rx="2" fill="#bf9c5a"/>'
                         '<path d="M-18,-108 L26,-52" stroke="#7a4a26" stroke-width="5"/>'
                         '<rect x="18" y="-58" width="22" height="18" rx="4" fill="#8a5a33"/><rect x="18" y="-58" width="22" height="7" rx="3" fill="#6e4426"/>',
                    sleeve="#cfae6c", edge="#a7864a", long=False)
    if name == "astronaut":  # white space suit with orange patches
        return dict(legs=_legs("#f2f4fa", "#b9c0cf", boots=True, edge="#c9cfdc"),
                    body='<path d="M-24,-110 Q0,-116 24,-110 L34,-42 Q0,-34 -34,-42 Z" fill="#f2f4fa" stroke="#c9cfdc" stroke-width="2"/>'
                         '<rect x="-14" y="-92" width="28" height="18" rx="4" fill="#cfd6e4"/>'
                         '<circle cx="-6" cy="-83" r="3" fill="#ef5350"/><circle cx="4" cy="-83" r="3" fill="#4cbf6b"/>'
                         '<rect x="-28" y="-60" width="56" height="7" fill="#ff9a3d"/>',
                    sleeve="#f2f4fa", edge="#c9cfdc", long=True, hand="#b9c0cf")
    # "dress": the red pinafore over a white Peter Pan collar blouse
    return dict(legs=f'<rect x="-16" y="-46" width="10" height="42" rx="5" fill="{c["tights"]}" stroke="{c["blouse_line"]}" stroke-width="1.2"/>'
                     f'<rect x="6" y="-46" width="10" height="42" rx="5" fill="{c["tights"]}" stroke="{c["blouse_line"]}" stroke-width="1.2"/>'
                     f'<path d="M-24,-2 Q-24,-12 -11,-12 Q0,-12 -1,-2 Z" fill="{c["shoes"]}"/>'
                     f'<path d="M24,-2 Q24,-12 11,-12 Q0,-12 1,-2 Z" fill="{c["shoes"]}"/>'
                     f'<path d="M-16,-11 L-6,-11 M6,-11 L16,-11" stroke="{c["shoes"]}" stroke-width="2.4"/>',
                body=f'<path d="M-21,-108 Q0,-113 21,-108 L28,-96 L-28,-96 Z" fill="{c["blouse"]}"/>'
                     f'<path d="M-18,-100 Q0,-104 18,-100 L44,-40 Q0,-30 -44,-40 Z" fill="{c["dress"]}"/>'
                     f'<path d="M-42,-44 Q0,-34 42,-44" fill="none" stroke="{c["dress_dark"]}" stroke-width="3"/>'
                     f'<path d="M-30,-70 Q0,-64 30,-70" fill="none" stroke="{c["dress_dark"]}" stroke-width="1.5" opacity="0.6"/>'
                     f'<path d="M0,-108 C-6,-109 -19,-110 -21,-103 C-18,-94 -7,-95 0,-102 Z" fill="{c["blouse"]}" stroke="{c["blouse_line"]}" stroke-width="1.2"/>'
                     f'<path d="M0,-108 C6,-109 19,-110 21,-103 C18,-94 7,-95 0,-102 Z" fill="{c["blouse"]}" stroke="{c["blouse_line"]}" stroke-width="1.2"/>'
                     f'<path d="M0,-98 l-7,-4 v9 z M0,-98 l7,-4 v9 z" fill="{c["dress_dark"]}"/><circle cx="0" cy="-98" r="2.4" fill="{c["dress_dark"]}"/>'
                     f'<circle cx="-12" cy="-84" r="2.2" fill="{c["button"]}"/><circle cx="12" cy="-84" r="2.2" fill="{c["button"]}"/>',
                sleeve=c["blouse"], edge=c["blouse_line"], long=False)


OUTFITS = ("dress", "kurta", "kurta_green", "coat", "sweater", "romper", "gown", "teddy",
           "pyjama", "raincoat", "explorer", "astronaut")


def mehar(x, y, s=1, arms="down", eyes=None, mouth=None, outfit="dress",
          brush=None, look=None, flip=False, hair="bob", legs=True, mood=None,
          brows=None, hat=None, cape=None, blush=None, holding=None):
    """Mehar standing, feet at (x, y). About 215*s pixels tall.

    mood:   happy | joy | laugh | cheeky | surprised | amazed | curious | thinking |
            worried | scared | sad | cross | determined | shy | proud | sleepy | asleep
            (see MOODS; eyes=/mouth=/brows=/look= override parts of it)
    arms:   down | wave | up | brush | hold (left hand out, to hold a friend's paw) |
            hips (hands on hips) | cheeks (hands on cheeks: oh no! / wow!) | point
    outfit: dress (red pinafore, white collar) | kurta (red festive) | kurta_green |
            coat (navy puffer, snow boots) | sweater (grey lace jumper) | romper (pink) |
            gown (white princess tulle) | teddy (black satin suit) | pyjama |
            raincoat | explorer | astronaut
    hair:   bob | bun | sprout | pigtails | headband
    hat:    crown | tiara | bobble | sunhat | flower | space
    cape:   a colour for a little cape behind her (brave or magical moments)
    holding: extra svg drawn at her right hand (a lantern, a flower, a wand...)
    legs=False hides the legs (for riding Moti, sitting behind things).
    """
    c = MEHAR
    face = dict(MOODS.get(mood or "happy", MOODS["happy"]))
    for k, v in (("eyes", eyes), ("mouth", mouth), ("brows", brows), ("look", look), ("blush", blush)):
        if v is not None:
            face[k] = v
    if hat is not None:
        face["hat"] = hat
    o = _outfit(outfit)
    p = []
    if cape:
        p.append(f'<path d="M-20,-106 C-44,-80 -56,-30 -52,-8 Q0,0 52,-8 C56,-30 44,-80 20,-106 Z" fill="{cape}"/>'
                 f'<path d="M-52,-8 Q0,0 52,-8" fill="none" stroke="#000" stroke-opacity="0.18" stroke-width="3"/>')
    if legs:
        p.append(o["legs"])
    left = {"down": (-34, -62), "wave": (-36, -64), "up": (-46, -148), "brush": (-34, -62), "hold": (-58, -74),
            "hips": (-38, -74), "cheeks": (-24, -126), "point": (-34, -62)}[arms]
    right = {"down": (34, -62), "wave": (46, -146), "up": (46, -148), "brush": (52, -110), "hold": (34, -62),
             "hips": (38, -74), "cheeks": (24, -126), "point": (70, -118)}[arms]
    p.append(o["body"])
    if o.get("puff"):
        p.append(f'<circle cx="-23" cy="-102" r="10" fill="{o["sleeve"]}" stroke="{o["edge"]}" stroke-width="1.4"/>'
                 f'<circle cx="23" cy="-102" r="10" fill="{o["sleeve"]}" stroke="{o["edge"]}" stroke-width="1.4"/>')
    arm_kw = dict(edge=o.get("edge"), long=o.get("long"), hand=o.get("hand"), cuff=o.get("cuff"))
    if arms == "hips":   # elbows out, hands back on the waist
        for sx in (-1, 1):
            p.append(_arm(sx * 21, -100, sx * 44, -84, o["sleeve"], **{**arm_kw, "long": True, "cuff": None}))
            p.append(f'<path d="M{sx*44},-84 L{sx*26},-72" stroke="{c["skin"]}" stroke-width="10" stroke-linecap="round"/>'
                     f'<circle cx="{sx*26}" cy="-72" r="6.5" fill="{o.get("hand") or c["skin"]}"/>')
    elif arms != "cheeks":
        p.append(_arm(-21, -100, *left, o["sleeve"], **arm_kw))
        p.append(_arm(21, -100, *right, o["sleeve"], **arm_kw))
    p.append(f'<rect x="-6" y="-116" width="12" height="10" rx="4" fill="{c["skin"]}"/>')
    p.append(mehar_head(**face, hair=hair))
    if arms == "cheeks":  # arms drawn last so the hands sit on her cheeks
        for sx in (-1, 1):
            p.append(f'<path d="M{sx*21},-100 Q{sx*40},-96 {sx*30},-124" fill="none" stroke="{c["skin"]}" stroke-width="10" stroke-linecap="round"/>')
            if o["sleeve"]:
                p.append(f'<path d="M{sx*21},-100 Q{sx*30},-99 {sx*34},-106" fill="none" stroke="{o["sleeve"]}" stroke-width="13" stroke-linecap="round"/>')
            p.append(f'<ellipse cx="{sx*29}" cy="-127" rx="7" ry="8" fill="{o.get("hand") or c["skin"]}"/>')
    if arms == "point":
        p.append(f'<path d="M70,-118 l10,-5" stroke="{o.get("hand") or c["skin"]}" stroke-width="4.5" stroke-linecap="round"/>')
    if arms == "brush" or brush:
        hx, hy = right
        p.append(paintbrush(hx, hy + 6, angle=30, tip=brush or PAINT["blue"]))
    if holding:
        hx, hy = right
        p.append(g(holding, hx, hy))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def lantern(x=0, y=0, s=1, color="#ffd23f"):
    """A little glowing lantern hanging from a hand at (x, y); good for mehar(holding=lantern())."""
    return g(f'<circle cx="0" cy="26" r="26" fill="{color}" opacity="0.25"/>'
             f'<path d="M0,0 L0,10" stroke="#6b4a2b" stroke-width="2"/>'
             f'<rect x="-9" y="10" width="18" height="26" rx="5" fill="{color}" stroke="#b5832a" stroke-width="2"/>'
             f'<rect x="-11" y="8" width="22" height="5" rx="2" fill="#b5832a"/>', x, y, s)


def wand(x=0, y=0, s=1, color="#ffe680"):
    """A star wand held at (x, y)."""
    return g(f'<path d="M0,0 L14,-40" stroke="#c98a4b" stroke-width="4" stroke-linecap="round"/>'
             f'<path d="{star_path(15, -46, 11)}" fill="{color}" stroke="#e6c84a" stroke-width="1.4"/>'
             + sparkles([(30, -58), (2, -60), (28, -34)]), x, y, s)


def mehar_in_bed(x, y, s=1, blanket="#7f8cff", eyes="closed", friend=None):
    """Mehar tucked into bed; (x, y) is the middle of the mattress top.
    friend: extra svg (in bed coordinates) drawn on the blanket, e.g. a sleeping bunny."""
    inner = (
        f'<rect x="-190" y="-10" width="380" height="80" rx="16" fill="#8a5a3c"/>'
        f'<rect x="-200" y="-130" width="26" height="200" rx="10" fill="#8a5a3c"/>'
        f'<rect x="-182" y="-24" width="364" height="34" rx="14" fill="#f3efe6"/>'
        f'<ellipse cx="-110" cy="-30" rx="70" ry="30" fill="#ffffff"/>'
        + g(mehar_head(eyes, "soft"), -110, 92, 0.95)
        + f'<path d="M-150,-14 Q-40,-60 180,-24 L180,30 L-150,30 Z" fill="{blanket}"/>'
        + "".join(f'<path d="{star_path(-60 + i*55, 0 - (i % 2) * 14, 7)}" fill="#ffe680"/>' for i in range(5))
        + (friend or "")
    )
    return g(inner, x, y, s)


def owl(x, y, s=1, wings="down", holding=None, eyes="open"):
    body, belly, wing = "#9a6b47", "#e8c9a0", "#7d5536"
    p = [
        f'<path d="M-30,-58 L-22,-84 L-10,-64 Z" fill="{body}"/>',
        f'<path d="M30,-58 L22,-84 L10,-64 Z" fill="{body}"/>',
        f'<ellipse cx="0" cy="-36" rx="36" ry="42" fill="{body}"/>',
        f'<ellipse cx="0" cy="-22" rx="22" ry="24" fill="{belly}"/>',
    ]
    if wings == "up":
        p.append(f'<path d="M-32,-40 Q-80,-80 -70,-20 Q-50,-30 -32,-20 Z" fill="{wing}"/>'
                 f'<path d="M32,-40 Q80,-80 70,-20 Q50,-30 32,-20 Z" fill="{wing}"/>')
    else:
        p.append(f'<ellipse cx="-33" cy="-30" rx="10" ry="24" fill="{wing}"/>'
                 f'<ellipse cx="33" cy="-30" rx="10" ry="24" fill="{wing}"/>')
    for sx in (-1, 1):
        p.append(f'<circle cx="{sx*14}" cy="-52" r="13" fill="#fff8e6"/>')
        if eyes == "closed":
            p.append(f'<path d="M{sx*14-7},-52 Q{sx*14},-46 {sx*14+7},-52" fill="none" stroke="#2a1b14" stroke-width="2.5" stroke-linecap="round"/>')
        else:
            p.append(f'<circle cx="{sx*14}" cy="-51" r="6.5" fill="#2a1b14"/><circle cx="{sx*14+2}" cy="-53" r="2" fill="#fff"/>')
    p.append('<path d="M-6,-42 L6,-42 L0,-32 Z" fill="#f2a33a"/>')
    p.append('<path d="M-14,4 l-4,6 M-10,4 l0,7 M10,4 l0,7 M14,4 l4,6" stroke="#f2a33a" stroke-width="3" stroke-linecap="round"/>')
    if holding:
        p.append(paintbrush(-8, 4, angle=-70, tip=holding, s=0.8))
    return g("".join(p), x, y, s)


def bunny(x, y, s=1, eyes="open", ear_flop=False):
    fur, inner = "#f6f2ee", "#ffb3c7"
    lean = 18 if ear_flop else 0
    p = [
        f'<ellipse cx="-14" cy="-108" rx="10" ry="34" fill="{fur}" transform="rotate({-8 - lean} -14 -80)"/>',
        f'<ellipse cx="-14" cy="-108" rx="5" ry="24" fill="{inner}" transform="rotate({-8 - lean} -14 -80)"/>',
        f'<ellipse cx="14" cy="-108" rx="10" ry="34" fill="{fur}" transform="rotate(8 14 -80)"/>',
        f'<ellipse cx="14" cy="-108" rx="5" ry="24" fill="{inner}" transform="rotate(8 14 -80)"/>',
        f'<ellipse cx="0" cy="-26" rx="32" ry="30" fill="{fur}"/>',
        f'<circle cx="30" cy="-14" r="10" fill="#ffffff"/>',
        f'<circle cx="0" cy="-66" r="27" fill="{fur}"/>',
        f'<ellipse cx="-14" cy="-2" rx="12" ry="7" fill="{fur}"/><ellipse cx="14" cy="-2" rx="12" ry="7" fill="{fur}"/>',
        f'<circle cx="-15" cy="-58" r="5" fill="{inner}" opacity="0.6"/><circle cx="15" cy="-58" r="5" fill="{inner}" opacity="0.6"/>',
        '<path d="M-3,-62 L3,-62 L0,-58 Z" fill="#ff7fa0"/>',
        '<path d="M0,-58 Q-5,-52 -8,-55 M0,-58 Q5,-52 8,-55" fill="none" stroke="#7a5a5a" stroke-width="1.8" stroke-linecap="round"/>',
    ]
    for sx in (-1, 1):
        if eyes == "closed":
            p.append(f'<path d="M{sx*10-5},-70 Q{sx*10},-66 {sx*10+5},-70" fill="none" stroke="#2a1b14" stroke-width="2.2" stroke-linecap="round"/>')
        else:
            p.append(f'<circle cx="{sx*10}" cy="-70" r="4" fill="#2a1b14"/><circle cx="{sx*10+1.4}" cy="-71.5" r="1.3" fill="#fff"/>')
    return g("".join(p), x, y, s)


def tree(x, y, s=1, color="#4cbf6b", trunk="#7a5236", grey=False):
    if grey:
        color, trunk = "#8c8f99", "#6d6f78"
    shade = "#000000"
    inner = (f'<rect x="-9" y="-70" width="18" height="70" rx="6" fill="{trunk}"/>'
             f'<circle cx="0" cy="-118" r="46" fill="{color}"/>'
             f'<circle cx="-34" cy="-90" r="32" fill="{color}"/>'
             f'<circle cx="34" cy="-90" r="32" fill="{color}"/>'
             f'<circle cx="12" cy="-80" r="26" fill="{shade}" opacity="0.08"/>')
    return g(inner, x, y, s)


def flower(x, y, s=1, petal=PAINT["pink"], center="#ffd23f"):
    petals = "".join(f'<circle cx="{10*math.cos(a):.1f}" cy="{-40 + 10*math.sin(a):.1f}" r="8" fill="{petal}"/>'
                     for a in [i * math.pi * 2 / 5 for i in range(5)])
    return g(f'<path d="M0,0 Q4,-20 0,-38" stroke="#3f9a55" stroke-width="4" fill="none"/>'
             f'<ellipse cx="7" cy="-16" rx="8" ry="4" fill="#3f9a55" transform="rotate(-30 7 -16)"/>'
             + petals + f'<circle cx="0" cy="-40" r="6" fill="{center}"/>', x, y, s)


def window_frame(x, y, w, h, inside, frame="#f3d9a8"):
    """A bedroom window at (x, y) showing `inside` (svg drawn in 600x600 space, clipped)."""
    cid = f"win{x}{y}"
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{inside}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="{frame}" stroke-width="14"/>'
            f'<line x1="{x + w/2}" y1="{y}" x2="{x + w/2}" y2="{y+h}" stroke="{frame}" stroke-width="10"/>'
            f'<line x1="{x}" y1="{y + h/2}" x2="{x+w}" y2="{y + h/2}" stroke="{frame}" stroke-width="10"/>'
            f'<rect x="{x-20}" y="{y+h}" width="{w+40}" height="16" rx="6" fill="{frame}"/>')


def bedroom(wall="#3b3770", floor="#5a4636"):
    return (f'<rect width="{W}" height="{H}" fill="{wall}"/>'
            f'<rect y="470" width="{W}" height="130" fill="{floor}"/>'
            f'<rect y="462" width="{W}" height="12" fill="#00000022"/>')


# ---------------------------------------------------------------- more friends

def elephant(x, y, s=1, rider=None, trunk="up", eyes="open", blanket="#d42f3c"):
    """Moti the elephant, facing right, feet at (x, y). About 230*s wide.
    rider: an svg drawn on his back (place it at about (-10, -150) in his space,
    e.g. mehar(-10, -118, 0.8, legs=False)); the saddle cloth covers its lower half."""
    skin, dark, inner = "#9fabc8", "#8592b2", "#f3b6c6"
    p = [
        f'<path d="M-92,-80 q-16,10 -12,30" fill="none" stroke="{dark}" stroke-width="5" stroke-linecap="round"/>',
        f'<rect x="-70" y="-60" width="30" height="60" rx="12" fill="{dark}"/><rect x="30" y="-60" width="30" height="60" rx="12" fill="{dark}"/>',
        f'<ellipse cx="0" cy="-90" rx="95" ry="62" fill="{skin}"/>',
        f'<rect x="-48" y="-56" width="30" height="56" rx="12" fill="{skin}"/><rect x="50" y="-56" width="30" height="56" rx="12" fill="{skin}"/>',
        f'<path d="M-48,-8 h30 M50,-8 h30" stroke="#ffffff" stroke-width="3" stroke-dasharray="4 5" opacity="0.7"/>',
    ]
    if rider:
        p.append(rider)
    p += [
        f'<path d="M-60,-148 Q-10,-160 40,-148 L46,-108 Q-10,-96 -66,-108 Z" fill="{blanket}"/>',
        f'<path d="M-66,-108 Q-10,-96 46,-108" fill="none" stroke="#ffd36b" stroke-width="5" stroke-dasharray="3 6" stroke-linecap="round"/>',
        f'<circle cx="-10" cy="-130" r="6" fill="#ffd36b"/>',
        # head, ear, trunk
        f'<circle cx="92" cy="-122" r="52" fill="{skin}"/>',
        f'<ellipse cx="62" cy="-118" rx="34" ry="44" fill="{dark}"/><ellipse cx="64" cy="-116" rx="22" ry="31" fill="{inner}" opacity="0.8"/>',
    ]
    if trunk == "up":
        p.append(f'<path d="M128,-104 C150,-80 160,-60 170,-90 C176,-110 168,-124 156,-128" fill="none" stroke="{skin}" stroke-width="24" stroke-linecap="round"/>')
    else:
        p.append(f'<path d="M128,-104 C146,-80 150,-50 142,-26" fill="none" stroke="{skin}" stroke-width="24" stroke-linecap="round"/>')
    p.append(f'<path d="M120,-92 q12,6 16,18" fill="none" stroke="#fffdf4" stroke-width="7" stroke-linecap="round"/>')
    if eyes == "closed":
        p.append('<path d="M100,-134 q7,6 14,0" fill="none" stroke="#2a2440" stroke-width="3" stroke-linecap="round"/>')
    else:
        p.append('<ellipse cx="106" cy="-134" rx="5.5" ry="7" fill="#2a2440"/><circle cx="108" cy="-136.5" r="2" fill="#fff"/>')
    p.append('<ellipse cx="114" cy="-112" rx="8" ry="5" fill="#ff9aa8" opacity="0.5"/>')
    p.append('<path d="M70,-170 q4,-14 12,-4 q6,-12 10,2" fill="none" stroke="#8592b2" stroke-width="3" stroke-linecap="round"/>')
    return g("".join(p), x, y, s)


def cloud(x, y, s=1, mood="sad", rainbow=False, cid="cl"):
    """Badal the cloud, centred at (x, y). About 260*s wide."""
    blobs = [(-80, 0, 50), (-30, -30, 62), (40, -26, 58), (90, 4, 46), (0, 18, 60), (-50, 26, 44), (60, 28, 44)]
    shape = "".join(f'<circle cx="{bx}" cy="{by}" r="{r}"/>' for bx, by, r in blobs)
    p = [f'<defs><clipPath id="{cid}">{shape}</clipPath></defs>']
    if rainbow:
        bands = ["#ef5350", "#ff9a3d", "#ffd23f", "#4cbf6b", "#3f7be8", "#9b6ef3"]
        p.append(f'<g clip-path="url(#{cid})">' + "".join(
            f'<rect x="-140" y="{-95 + i*33}" width="280" height="34" fill="{b}"/>' for i, b in enumerate(bands)) + '</g>')
        p.append(f'<g clip-path="url(#{cid})"><ellipse cx="-30" cy="-60" rx="90" ry="30" fill="#ffffff" opacity="0.25"/></g>')
    else:
        p.append(f'<g fill="#9a9db0">{shape}</g><g clip-path="url(#{cid})"><ellipse cx="0" cy="70" rx="160" ry="40" fill="#7f8297"/></g>')
    ink = "#2c2250"
    if mood == "sad":
        p.append(f'<path d="M-38,-6 q8,-6 16,0 M22,-6 q8,-6 16,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14,26 q14,-12 28,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 + "".join(f'<path d="M{dx},{dy} q-6,10 0,14 q6,-4 0,-14 Z" fill="#7fb3ff"/>' for dx, dy in ((-30, 10), (30, 12), (-60, 70), (-10, 90), (40, 80), (80, 64), (10, 120))))
    else:
        p.append(f'<path d="M-38,-6 q8,-8 16,0 M22,-6 q8,-8 16,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-18,14 Q0,40 18,14 Z" fill="{ink}"/><ellipse cx="0" cy="26" rx="6" ry="4" fill="#ff8d8d"/>'
                 f'<ellipse cx="-50" cy="12" rx="10" ry="6" fill="#ff8fb1" opacity="0.7"/><ellipse cx="50" cy="12" rx="10" ry="6" fill="#ff8fb1" opacity="0.7"/>')
    return g("".join(p), x, y, s)


def firefly(x, y, s=1):
    return g('<circle r="22" fill="#e8ff7a" opacity="0.18"/><circle r="12" fill="#e8ff7a" opacity="0.35"/>'
             '<ellipse cx="-5" cy="-7" rx="6" ry="4" fill="#ffffff" opacity="0.7" transform="rotate(-30 -5 -7)"/>'
             '<ellipse cx="5" cy="-7" rx="6" ry="4" fill="#ffffff" opacity="0.7" transform="rotate(30 5 -7)"/>'
             '<ellipse cx="0" cy="0" rx="5" ry="7" fill="#f6ff9e"/><circle cx="0" cy="-7" r="3.5" fill="#3a3550"/>',
             x, y, s)


def number_tag(x, y, n, color="#ffffff"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Baloo 2, Arial Rounded MT Bold, sans-serif" '
            f'font-weight="800" font-size="28" fill="{color}">{n}</text>')


def paintbox(x, y, s=1, open_=True):
    pans = ["#ef5350", "#ff9a3d", "#ffd23f", "#4cbf6b", "#3f7be8", "#9b6ef3"]
    lid = '<rect x="-60" y="-70" width="120" height="44" rx="8" fill="#2f6fd0"/><text x="0" y="-41" text-anchor="middle" font-family="Baloo 2, sans-serif" font-weight="800" font-size="18" fill="#fff">PAINTS</text>' if open_ else ""
    return g(lid + '<rect x="-62" y="-26" width="124" height="34" rx="8" fill="#ffffff" stroke="#d8d2c4" stroke-width="2"/>'
             + "".join(f'<ellipse cx="{-50 + i*20}" cy="-9" rx="8" ry="6" fill="{c}"/>' for i, c in enumerate(pans)), x, y, s)


def moonbeam(x1, y1, x2, y2, w1=30, w2=140):
    return (f'<defs><linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3c4" stop-opacity="0.75"/>'
            f'<stop offset="1" stop-color="#fff3c4" stop-opacity="0.15"/></linearGradient></defs>'
            f'<path d="M{x1-w1/2},{y1} L{x1+w1/2},{y1} L{x2+w2/2},{y2} L{x2-w2/2},{y2} Z" fill="url(#beam)"/>')


def forest(dark=True):
    trunk = "#2b2440" if dark else "#7a5236"
    leaf = "#24305a" if dark else "#3f9a55"
    leaf2 = "#1c2549" if dark else "#2f8a4c"
    return (tree(40, 470, 1.2, leaf2, trunk) + tree(170, 440, 0.9, leaf, trunk) + tree(450, 450, 1.0, leaf, trunk)
            + tree(575, 480, 1.25, leaf2, trunk) + f'<rect y="460" width="600" height="140" fill="{"#1b2140" if dark else "#3fa45e"}"/>')


def eyes_in_dark(points):
    return "".join(f'<ellipse cx="{x-6}" cy="{y}" rx="3.5" ry="5" fill="#ffe680"/><ellipse cx="{x+6}" cy="{y}" rx="3.5" ry="5" fill="#ffe680"/>' for x, y in points)


# ---------------------------------------------------------------- Panchatantra jungle

def lion(x, y, s=1, mood="proud", crown=True, wet=False, mouth=None, eyes="open"):
    """Raja Singh the lion, sitting and facing us, base at (x, y). About 230*s tall.
    mood: proud | roar | angry | sorry | happy"""
    fur, mane, mane2, belly = "#f2b24c", "#c9651f", "#a94f15", "#fbd79a"
    if wet:
        mane, mane2, fur = "#a5622a", "#8a4c1b", "#d9a14a"
    p = [
        f'<path d="M60,-20 C110,-20 110,-80 90,-90" fill="none" stroke="{fur}" stroke-width="10" stroke-linecap="round"/>'
        f'<circle cx="90" cy="-92" r="10" fill="{mane2}"/>',
        f'<ellipse cx="0" cy="-60" rx="62" ry="64" fill="{fur}"/>',
        f'<ellipse cx="0" cy="-48" rx="36" ry="46" fill="{belly}"/>',
        f'<ellipse cx="-34" cy="-6" rx="22" ry="12" fill="{fur}"/><ellipse cx="34" cy="-6" rx="22" ry="12" fill="{fur}"/>',
        f'<path d="M-42,-4 v-6 M-34,-2 v-7 M-26,-4 v-6 M26,-4 v-6 M34,-2 v-7 M42,-4 v-6" stroke="{mane2}" stroke-width="2" stroke-linecap="round"/>',
    ]
    # mane: a ring of soft spikes
    import math as _m
    spikes = []
    for i in range(18):
        a = i / 18 * 2 * _m.pi
        r1 = 62 if not wet else 52
        spikes.append(f'<ellipse cx="{r1*_m.cos(a):.1f}" cy="{-150 + r1*_m.sin(a):.1f}" rx="{24 if not wet else 16}" ry="{16 if not wet else 22}" '
                      f'transform="rotate({a*180/_m.pi:.0f} {r1*_m.cos(a):.1f} {-150 + r1*_m.sin(a):.1f})" fill="{mane if i % 2 else mane2}"/>')
    p.append("".join(spikes))
    p.append(f'<circle cx="0" cy="-150" r="56" fill="{mane}"/>')
    p.append(f'<circle cx="-34" cy="-186" r="12" fill="{fur}"/><circle cx="34" cy="-186" r="12" fill="{fur}"/>'
             f'<circle cx="-34" cy="-186" r="6" fill="#e58a6a"/><circle cx="34" cy="-186" r="6" fill="#e58a6a"/>')
    p.append(f'<ellipse cx="0" cy="-146" rx="42" ry="40" fill="{fur}"/>')
    p.append(f'<ellipse cx="0" cy="-128" rx="22" ry="15" fill="{belly}"/>')
    ink = "#3a2410"
    # brows & eyes
    if mood in ("angry", "roar"):
        p.append(f'<path d="M-26,-168 L-8,-160 M26,-168 L8,-160" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>')
    elif mood == "sorry":
        p.append(f'<path d="M-24,-162 L-8,-168 M24,-162 L8,-168" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>')
    if eyes == "closed" or mood == "happy":
        p.append(f'<path d="M-24,-152 q8,-8 16,0 M8,-152 q8,-8 16,0" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>')
    else:
        p.append(f'<ellipse cx="-16" cy="-152" rx="6" ry="7.5" fill="{ink}"/><ellipse cx="16" cy="-152" rx="6" ry="7.5" fill="{ink}"/>'
                 f'<circle cx="-14" cy="-155" r="2" fill="#fff"/><circle cx="18" cy="-155" r="2" fill="#fff"/>')
    p.append(f'<path d="M-9,-138 Q0,-130 9,-138 Q0,-142 -9,-138 Z" fill="#5a2f1c"/>')
    m = mouth or {"roar": "roar", "angry": "frown", "sorry": "frown", "happy": "smile", "proud": "smirk"}[mood]
    if m == "roar":
        p.append(f'<path d="M-20,-126 Q0,-88 20,-126 Q0,-120 -20,-126 Z" fill="#6a1f1a"/>'
                 f'<path d="M-15,-124 l4,9 l4,-8 M15,-124 l-4,9 l-4,-8" fill="#fff"/>'
                 f'<ellipse cx="0" cy="-104" rx="8" ry="5" fill="#ff8d8d"/>')
    elif m == "frown":
        p.append(f'<path d="M-12,-118 Q0,-126 12,-118" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    elif m == "smile":
        p.append(f'<path d="M-14,-124 Q0,-108 14,-124" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    else:
        p.append(f'<path d="M-12,-122 Q0,-116 14,-126" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    p.append(f'<path d="M-30,-128 l-18,-4 M-30,-122 l-18,2 M30,-128 l18,-4 M30,-122 l18,2" stroke="{ink}" stroke-width="1.5" opacity="0.5"/>')
    if crown:
        p.append('<path d="M-26,-196 L-26,-222 L-13,-208 L0,-228 L13,-208 L26,-222 L26,-196 Z" fill="#ffd23f" stroke="#d49a12" stroke-width="2"/>'
                 '<circle cx="0" cy="-206" r="4" fill="#ef5350"/>')
    if wet:
        p.append("".join(f'<path d="M{dx},{dy} q-5,8 0,11 q5,-3 0,-11 Z" fill="#7fb3ff"/>' for dx, dy in ((-50, -170), (52, -150), (-40, -110), (44, -96), (0, -88))))
    return g("".join(p), x, y, s)


def well(x, y, s=1, inside=None, roof=True):
    """An old stone well, base centre at (x, y). About 240*s wide.
    inside: svg drawn in the water opening, in well space centred on (0, -150)."""
    stone, dark, rim = "#9c8f84", "#7c6f65", "#b8aca1"
    p = [f'<rect x="-110" y="-150" width="220" height="150" fill="{stone}"/>']
    for row in range(5):
        off = 0 if row % 2 else 27
        for col in range(-5, 5):
            p.append(f'<rect x="{-110 + off + col*55 + 55}" y="{-148 + row*30}" width="51" height="26" rx="5" fill="{dark if (row+col) % 3 == 0 else stone}" stroke="{dark}" stroke-width="2"/>')
    p.append(f'<defs><clipPath id="wellclip"><rect x="-110" y="-160" width="220" height="160"/></clipPath></defs>')
    p = [f'<g clip-path="url(#wellclip)">' + "".join(p) + '</g>']
    p.append(f'<ellipse cx="0" cy="-150" rx="122" ry="34" fill="{rim}"/>')
    p.append(f'<ellipse cx="0" cy="-150" rx="100" ry="24" fill="#1c2a4a"/>')
    if inside:
        p.append(f'<defs><clipPath id="wellwater"><ellipse cx="0" cy="-150" rx="100" ry="24"/></clipPath></defs><g clip-path="url(#wellwater)">{inside}</g>')
    if roof:
        p.append('<path d="M-120,-150 V-290 M120,-150 V-290" stroke="#7a5236" stroke-width="12" stroke-linecap="round"/>'
             '<path d="M-130,-290 L0,-330 L130,-290 Z" fill="#a0522d"/>'
             '<path d="M-110,-270 H110" stroke="#7a5236" stroke-width="8"/>'
             '<path d="M0,-270 V-200" stroke="#c8b48a" stroke-width="3"/><rect x="-14" y="-200" width="28" height="22" rx="4" fill="#8a5a3c"/>')
    return g("".join(p), x, y, s)


def magic_book(x, y, s=1, glow=True, title="पंचतंत्र"):
    p = []
    if glow:
        p.append('<circle cx="0" cy="-40" r="120" fill="#ffe680" opacity="0.15"/><circle cx="0" cy="-40" r="70" fill="#ffe680" opacity="0.25"/>')
        p.append("".join(f'<path d="{star_path(dx, dy, r)}" fill="#ffe680"/>' for dx, dy, r in ((-70, -120, 9), (60, -140, 11), (0, -170, 8), (-100, -60, 6), (100, -80, 7))))
        p.append('<path d="M-40,-40 C-60,-90 -20,-120 -30,-160 M40,-40 C70,-80 30,-120 50,-170" fill="none" stroke="#ffe680" stroke-width="5" stroke-linecap="round" opacity="0.6"/>')
    p.append('<path d="M0,-30 C-30,-44 -70,-44 -100,-34 L-100,20 C-70,10 -30,10 0,24 Z" fill="#fff8e6" stroke="#c9b48a" stroke-width="2"/>'
             '<path d="M0,-30 C30,-44 70,-44 100,-34 L100,20 C70,10 30,10 0,24 Z" fill="#fff3d6" stroke="#c9b48a" stroke-width="2"/>'
             '<path d="M-100,20 C-70,10 -30,10 0,24 C30,10 70,10 100,20 L100,28 C70,18 30,18 0,32 C-30,18 -70,18 -100,28 Z" fill="#8b2c2c"/>')
    p.append('<path d="M-80,-20 h60 M-80,-8 h55 M-80,4 h60 M20,-20 h60 M25,-8 h55 M20,4 h50" stroke="#c9b48a" stroke-width="3" stroke-linecap="round"/>')
    if title:
        p.append(f'<text x="-50" y="-22" text-anchor="middle" font-family="Baloo 2, sans-serif" font-weight="800" font-size="18" fill="#8b2c2c">{title}</text>')
    return g("".join(p), x, y, s)


def jungle(time="dusk", gid="jg"):
    """A Panchatantra jungle: banana leaves, a rock, warm sky."""
    out = [sky(time, gid)]
    out.append({"dusk": '<circle cx="480" cy="150" r="55" fill="#ffb35c"/>', "day": '<circle cx="480" cy="120" r="50" fill="#ffe38a"/>'}.get(time, ""))
    out.append(tree(60, 470, 1.25, "#2f8a4c") + tree(560, 470, 1.15, "#3f9a55"))
    for bx, flip_ in ((120, 1), (500, -1)):
        out.append(f'<g transform="translate({bx} 470) scale({flip_} 1)"><path d="M0,0 C-10,-80 -30,-140 -80,-180 C-30,-170 10,-120 10,0 Z" fill="#4cbf6b"/>'
                   f'<path d="M0,0 C20,-90 60,-130 110,-150 C60,-120 30,-70 14,0 Z" fill="#3fa45e"/></g>')
    out.append('<rect y="460" width="600" height="140" fill="#6aa84f"/><path d="M0,470 Q300,440 600,470 V480 H0 Z" fill="#5a9a42"/>')
    return out


def rock(x, y, s=1):
    return g('<path d="M-120,0 C-120,-80 -60,-120 0,-120 C70,-120 120,-70 120,0 Z" fill="#8d8b9a"/>'
             '<path d="M-90,-20 C-80,-70 -40,-95 10,-95" fill="none" stroke="#a9a7b6" stroke-width="10" stroke-linecap="round"/>', x, y, s)


# ---------------------------------------------------------------- river, pond and field friends

def river(y=420, color="#3f8fd0", light="#7fc0ee"):
    """A wide river from the waterline y down to the bottom of the picture."""
    waves = "".join(f'<path d="M{x},{yy} q15,-6 30,0 q15,6 30,0" fill="none" stroke="{light}" stroke-width="3" '
                    f'stroke-linecap="round" opacity="0.7"/>' for x, yy in ((60, y + 50), (360, y + 40), (220, y + 100), (480, y + 120), (100, y + 150)))
    return (f'<rect y="{y}" width="{W}" height="{H - y}" fill="{color}"/>'
            f'<path d="M0,{y} Q75,{y - 8} 150,{y} T300,{y} T450,{y} T600,{y} V{y + 10} H0 Z" fill="{light}"/>' + waves)


def water_over(x1, x2, y, color="#3f8fd0", light="#7fc0ee"):
    """A strip of river water drawn in front of a swimmer, from y down to the bottom, between x1 and x2."""
    return (f'<path d="M{x1},{y} Q{(x1 + x2) / 2:.0f},{y - 10} {x2},{y} V600 H{x1} Z" fill="{color}"/>'
            f'<path d="M{x1 + 10},{y + 2} Q{(x1 + x2) / 2:.0f},{y - 8} {x2 - 10},{y + 2}" fill="none" stroke="{light}" stroke-width="5" stroke-linecap="round"/>')


def fruit_tree(x, y, s=1, color="#3f9a55", trunk="#7a5236", fruit="#5b2a86"):
    """A big jamun tree with purple fruit, trunk base at (x, y). About 300*s tall."""
    dots = ((-60, -230), (-20, -270), (30, -250), (70, -215), (-80, -180), (10, -200), (50, -170), (-40, -150), (90, -260), (-100, -230))
    inner = (f'<path d="M-18,0 C-16,-60 -14,-120 -10,-160 L10,-160 C14,-120 16,-60 18,0 Z" fill="{trunk}"/>'
             f'<circle cx="0" cy="-230" r="80" fill="{color}"/><circle cx="-80" cy="-190" r="60" fill="{color}"/>'
             f'<circle cx="80" cy="-195" r="62" fill="{color}"/>'
             + "".join(f'<circle cx="{dx}" cy="{dy}" r="8" fill="{fruit}"/><circle cx="{dx - 2}" cy="{dy - 3}" r="2.4" fill="#fff" opacity="0.5"/>' for dx, dy in dots))
    return g(inner, x, y, s)


def jamun(x, y, s=1, fruit="#5b2a86"):
    return g(f'<ellipse cx="0" cy="0" rx="8" ry="10" fill="{fruit}"/><circle cx="-2" cy="-4" r="2.6" fill="#fff" opacity="0.5"/>'
             f'<path d="M0,-10 l3,-6" stroke="#3f7a3a" stroke-width="2" stroke-linecap="round"/>', x, y, s)


def monkey(x, y, s=1, mood="happy", arms="down", eyes="open", flip=False):
    """Chiku the monkey, standing, feet at (x, y). About 170*s tall.
    mood: happy | scared | laugh | cross | sad | cheeky;  arms: down | up | hold (right hand out, holding a jamun)."""
    fur, dark, face = "#8a5a36", "#6e4426", "#f3d3a8"
    ink = "#2a1b14"
    p = [f'<path d="M22,-34 C80,-30 80,-100 44,-100 C24,-100 26,-76 42,-78" fill="none" stroke="{fur}" stroke-width="9" stroke-linecap="round"/>',
         f'<path d="M-12,-40 Q-22,-20 -18,-6 M12,-40 Q22,-20 18,-6" stroke="{fur}" stroke-width="13" stroke-linecap="round" fill="none"/>',
         f'<ellipse cx="-22" cy="-4" rx="12" ry="6" fill="{face}"/><ellipse cx="22" cy="-4" rx="12" ry="6" fill="{face}"/>',
         f'<ellipse cx="0" cy="-58" rx="30" ry="34" fill="{fur}"/>',
         f'<ellipse cx="0" cy="-52" rx="18" ry="22" fill="{face}"/>']
    hands = {"down": ((-36, -40), (36, -40)), "up": ((-44, -132), (44, -132)), "hold": ((-36, -40), (54, -76))}[arms]
    for sx, (hx, hy) in zip((-1, 1), hands):
        p.append(f'<path d="M{sx*22},-80 Q{sx*34 + (hx - sx*22)*0.3:.0f},{(hy - 80)/2:.0f} {hx},{hy}" stroke="{fur}" stroke-width="11" stroke-linecap="round" fill="none"/>'
                 f'<circle cx="{hx}" cy="{hy}" r="7" fill="{face}"/>')
    if arms == "hold":
        p.append(jamun(hands[1][0] + 4, hands[1][1] - 10, 1.1))
    # head
    p.append(f'<circle cx="-38" cy="-122" r="14" fill="{fur}"/><circle cx="-38" cy="-122" r="8" fill="{face}"/>'
             f'<circle cx="38" cy="-122" r="14" fill="{fur}"/><circle cx="38" cy="-122" r="8" fill="{face}"/>'
             f'<circle cx="0" cy="-120" r="35" fill="{fur}"/>'
             f'<path d="M-6,-154 q4,-12 10,-4 q4,-10 10,0" fill="none" stroke="{fur}" stroke-width="5" stroke-linecap="round"/>'
             f'<circle cx="-12" cy="-124" r="14" fill="{face}"/><circle cx="12" cy="-124" r="14" fill="{face}"/>'
             f'<ellipse cx="0" cy="-104" rx="22" ry="16" fill="{face}"/>')
    for sx in (-1, 1):
        ex = sx * 12
        if eyes == "closed" or mood == "laugh":
            p.append(f'<path d="M{ex - 6},-124 Q{ex},-131 {ex + 6},-124" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
        elif mood == "scared":
            p.append(f'<circle cx="{ex}" cy="-125" r="7" fill="#fff"/><circle cx="{ex}" cy="-124" r="3" fill="{ink}"/>')
        else:
            p.append(f'<ellipse cx="{ex}" cy="-125" rx="4.5" ry="5.5" fill="{ink}"/><circle cx="{ex + 1.6}" cy="-127" r="1.6" fill="#fff"/>')
    if mood == "scared":
        p.append(f'<path d="M-20,-140 L-6,-136 M20,-140 L6,-136" stroke="{dark}" stroke-width="3" stroke-linecap="round"/>')
    elif mood == "cross":
        p.append(f'<path d="M-21,-141 L-5,-134 M21,-141 L5,-134" stroke="{ink}" stroke-width="3.4" stroke-linecap="round"/>')
    elif mood == "sad":
        p.append(f'<path d="M-20,-134 L-6,-140 M20,-134 L6,-140" stroke="{dark}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-12,-118 q-4,8 0,11 q4,-3 0,-11 Z" fill="#9cc7ff"/>')
    p.append(f'<circle cx="-3" cy="-110" r="1.8" fill="{ink}"/><circle cx="3" cy="-110" r="1.8" fill="{ink}"/>')
    if mood == "scared":
        p.append(f'<ellipse cx="0" cy="-99" rx="5" ry="6" fill="#6a2a1a"/>')
    elif mood == "cross":
        p.append(f'<path d="M-10,-98 Q0,-106 10,-98" fill="none" stroke="{ink}" stroke-width="2.8" stroke-linecap="round"/>')
    elif mood == "sad":
        p.append(f'<path d="M-9,-97 Q0,-104 9,-97" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    elif mood == "cheeky":
        p.append(f'<path d="M-10,-102 Q0,-94 10,-102" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
                 f'<path d="M-5,-100 Q-5,-88 0,-88 Q5,-88 5,-100 Z" fill="#ff7f8f"/>')
    elif mood == "laugh":
        p.append(f'<path d="M-11,-103 Q0,-86 11,-103 Z" fill="#6a2a1a"/><ellipse cx="0" cy="-95" rx="5" ry="3" fill="#ff8d8d"/>')
    else:
        p.append(f'<path d="M-10,-102 Q0,-92 10,-102" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="-22" cy="-108" rx="5" ry="3.5" fill="#ff9a8a" opacity="0.6"/><ellipse cx="22" cy="-108" rx="5" ry="3.5" fill="#ff9a8a" opacity="0.6"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def crocodile(x, y, s=1, mood="sly", mouth="closed", rider=None, flip=False):
    """Magar the crocodile, facing right; (x, y) is the middle of his belly line (put the
    waterline here when he swims). About 330*s long.
    mood: sly | sorry | happy;  mouth: closed | open | smile.
    rider: svg drawn on his back (stand riders at about (-20, -40) in his space)."""
    skin, dark, belly = "#4f9a4a", "#3b7c3a", "#cde59a"
    ink = "#1f3a1c"
    p = [f'<path d="M-90,-26 C-140,-30 -170,-20 -205,-44 C-180,-4 -130,8 -90,6 Z" fill="{skin}"/>',
         f'<ellipse cx="-50" cy="8" rx="16" ry="10" fill="{dark}"/><ellipse cx="50" cy="8" rx="16" ry="10" fill="{dark}"/>',
         f'<ellipse cx="0" cy="-16" rx="104" ry="32" fill="{skin}"/>',
         f'<path d="M-92,-2 Q0,22 92,-2 Q0,10 -92,-2 Z" fill="{belly}"/>']
    for i in range(8):
        bx = -84 + i * 22
        by = -16 - 32 * math.sqrt(max(0, 1 - (bx / 104) ** 2))
        p.append(f'<path d="M{bx - 8},{by + 4:.1f} L{bx},{by - 8:.1f} L{bx + 8},{by + 4:.1f} Z" fill="{dark}"/>')
    for bx in (-150, -125):
        p.append(f'<path d="M{bx - 6},{-28 + (bx + 150) * 0.1:.1f} l6,-9 l6,9 Z" fill="{dark}"/>')
    if rider:
        p.append(rider)
    # head and snout
    p.append(f'<ellipse cx="110" cy="-22" rx="38" ry="26" fill="{skin}"/>')
    if mouth == "open":
        p.append(f'<g transform="rotate(-18 112 -20)"><rect x="112" y="-44" width="104" height="26" rx="13" fill="{skin}"/>'
                 + "".join(f'<path d="M{130 + i*14},-18 l5,8 l5,-8 Z" fill="#fff"/>' for i in range(6))
                 + f'<circle cx="204" cy="-38" r="2.5" fill="{ink}"/></g>'
                 f'<path d="M112,-14 L214,-6 Q220,8 206,10 L112,6 Z" fill="#c94a4a"/>'
                 f'<rect x="112" y="-2" width="104" height="18" rx="9" fill="{skin}"/>'
                 + "".join(f'<path d="M{132 + i*14},-2 l5,-8 l5,8 Z" fill="#fff"/>' for i in range(6)))
    else:
        p.append(f'<rect x="112" y="-38" width="104" height="30" rx="15" fill="{skin}"/>'
                 f'<path d="M120,-12 L210,-12" stroke="{ink}" stroke-width="2.5" stroke-linecap="round"/>'
                 + "".join(f'<path d="M{132 + i*15},-12 l5,7 l5,-7 Z" fill="#fff"/>' for i in range(5))
                 + f'<circle cx="204" cy="-30" r="2.5" fill="{ink}"/><circle cx="196" cy="-31" r="2.5" fill="{ink}"/>')
        if mouth == "smile":
            p.append(f'<path d="M180,-12 Q200,-12 212,-24" fill="none" stroke="{ink}" stroke-width="2.5" stroke-linecap="round"/>')
    # eye bump
    p.append(f'<circle cx="104" cy="-46" r="17" fill="{skin}"/><circle cx="105" cy="-48" r="11" fill="#fffbe6"/>')
    if mood == "happy":
        p.append(f'<path d="M97,-48 Q105,-56 113,-48" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    else:
        p.append(f'<ellipse cx="107" cy="-47" rx="3.2" ry="7" fill="{ink}"/>')
    if mood == "sly":
        p.append(f'<path d="M93,-52 Q105,-62 117,-52 L117,-49 Q105,-57 93,-49 Z" fill="{dark}"/>')
    if mood == "sorry":
        p.append(f'<path d="M94,-62 L114,-58" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M100,-34 q-5,9 0,12 q5,-3 0,-12 Z" fill="#7fb3ff"/>')
    p.append(f'<ellipse cx="136" cy="-18" rx="9" ry="5" fill="#ff9aa8" opacity="0.45"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def _hexes(cx, cy, rx, ry, color):
    out = []
    for hx, hy in ((0, 0), (-0.5, 0.25), (0.5, 0.25), (-0.28, -0.45), (0.28, -0.45)):
        px, py, r = cx + hx * rx, cy + hy * ry, min(rx, ry) * 0.24
        pts = " ".join(f"{px + r*math.cos(a*math.pi/3):.1f},{py + r*math.sin(a*math.pi/3):.1f}" for a in range(6))
        out.append(f'<polygon points="{pts}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>')
    return "".join(out)


def tortoise(x, y, s=1, mouth="closed", pose="walk", eyes="open", blush=False):
    """Plappi the tortoise, a chatterbox.
    pose="walk": side view facing right, feet at (x, y). About 160*s long.
    pose="hang": hanging from a stick by her mouth; (x, y) is where her mouth holds
    the stick (draw the stick after her). mouth: closed | open | talk."""
    shell, shell2, rim, skin, ink = "#7cb342", "#5d8f30", "#c9a64a", "#b9d68a", "#2a3a1a"
    p = []
    if pose == "hang":
        p.append(f'<path d="M-30,96 l-16,22 M30,96 l16,22 M-36,52 l-22,8 M36,52 l22,8" stroke="{skin}" stroke-width="15" stroke-linecap="round"/>')
        p.append(f'<path d="M0,110 l-6,14 l12,0 Z" fill="{skin}"/>')
        p.append(f'<rect x="-9" y="8" width="18" height="34" rx="8" fill="{skin}"/>')
        p.append(f'<ellipse cx="0" cy="76" rx="48" ry="44" fill="{shell}"/>' + _hexes(0, 76, 48, 44, shell2)
                 + f'<ellipse cx="0" cy="76" rx="48" ry="44" fill="none" stroke="{rim}" stroke-width="6"/>')
        p.append(f'<circle cx="0" cy="14" r="18" fill="{skin}"/>')
        for sx in (-1, 1):
            if eyes == "closed":
                p.append(f'<path d="M{sx*7 - 4},14 q4,4 8,0" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>')
            else:
                p.append(f'<circle cx="{sx*7}" cy="13" r="3.4" fill="{ink}"/><circle cx="{sx*7 + 1}" cy="12" r="1.1" fill="#fff"/>')
        if mouth == "open":
            p.append(f'<ellipse cx="0" cy="26" rx="7" ry="6" fill="#7a2a2a"/>')
        else:
            p.append(f'<path d="M-6,3 Q0,7 6,3" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
        if blush:
            p.append(f'<ellipse cx="-12" cy="20" rx="4" ry="2.6" fill="#ff8a8a" opacity="0.7"/><ellipse cx="12" cy="20" rx="4" ry="2.6" fill="#ff8a8a" opacity="0.7"/>')
        return g("".join(p), x, y, s)
    p.append(f'<path d="M-62,-14 l-16,6 l14,6 Z" fill="{skin}"/>')
    for lx in (-44, -20, 20, 44):
        p.append(f'<rect x="{lx - 9}" y="-26" width="18" height="26" rx="8" fill="{skin}"/>')
    p.append(f'<path d="M46,-30 C58,-44 66,-50 78,-50" fill="none" stroke="{skin}" stroke-width="18" stroke-linecap="round"/>')
    p.append(f'<circle cx="84" cy="-52" r="18" fill="{skin}"/>')
    if eyes == "closed":
        p.append(f'<path d="M84,-58 q5,4 10,0" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="89" cy="-58" r="3.6" fill="{ink}"/><circle cx="90.4" cy="-59.4" r="1.2" fill="#fff"/>')
    if mouth in ("open", "talk"):
        p.append(f'<path d="M88,-44 Q96,-46 102,-50 Q98,-38 88,-40 Z" fill="#7a2a2a"/>')
    else:
        p.append(f'<path d="M88,-44 Q96,-44 101,-49" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="80" cy="-46" rx="4" ry="2.6" fill="#ff8a8a" opacity="{0.8 if blush else 0.4}"/>')
    p.append(f'<path d="M-64,-20 C-64,-96 64,-96 64,-20 Z" fill="{shell}"/>' + _hexes(0, -50, 56, 36, shell2)
             + f'<rect x="-68" y="-26" width="136" height="12" rx="6" fill="{rim}"/>')
    if mouth == "talk":
        p.append(''.join(f'<path d="M{110 + i*8},{-64 - i*6} q6,4 0,10" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>' for i in range(2)))
    return g("".join(p), x, y, s)


def goose(x, y, s=1, pose="fly", flip=False, eyes="open", feet=False):
    """A wild goose (Gisi or Gusti), facing right. (x, y) is the tip of her beak.
    pose: fly | stand (standing feet at about (-90, 80) from the beak).
    feet=True (flying): her feet hang down and grip at (-96, 62) from the beak, so two
    geese can carry the two ends of a stick between them."""
    white, grey, beak, ink = "#fbfaf6", "#d9d6cc", "#ff9a3d", "#2a2440"
    p = []
    if pose == "fly" and feet:
        p.append(f'<path d="M-100,44 L-98,60 M-90,44 L-94,60" stroke="{beak}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-106,58 q10,10 20,0" fill="none" stroke="{beak}" stroke-width="5" stroke-linecap="round"/>')
    if pose == "fly":
        p.append(f'<path d="M-100,18 C-120,-30 -150,-60 -196,-70 C-168,-34 -146,-4 -116,24 Z" fill="{grey}"/>')
    else:
        p.append(f'<path d="M-96,44 v34 M-84,44 v34" stroke="{beak}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-104,80 h14 M-92,80 h14" stroke="{beak}" stroke-width="6" stroke-linecap="round"/>')
    p.append(f'<path d="M-24,-2 C-40,4 -54,10 -66,24" fill="none" stroke="{white}" stroke-width="18" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="-96" cy="30" rx="44" ry="22" fill="{white}"/>'
             f'<path d="M-136,26 l-18,-6 l6,14 Z" fill="{white}"/>')
    if pose == "fly":
        p.append(f'<path d="M-70,24 C-80,-24 -100,-70 -150,-96 C-130,-50 -116,-6 -112,28 Z" fill="{white}" stroke="{grey}" stroke-width="2"/>')
    else:
        p.append(f'<path d="M-120,28 Q-96,6 -70,26 Q-96,44 -120,28 Z" fill="{grey}"/>')
    p.append(f'<circle cx="-24" cy="-6" r="15" fill="{white}"/>')
    p.append(f'<path d="M-12,-12 L0,0 L-12,4 Z" fill="{beak}"/>')
    if eyes == "closed":
        p.append(f'<path d="M-30,-10 q4,3 8,0" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="-25" cy="-10" r="3" fill="{ink}"/><circle cx="-24" cy="-11" r="1" fill="#fff"/>')
    p.append(f'<ellipse cx="-30" cy="-1" rx="4" ry="2.4" fill="#ff9aa8" opacity="0.6"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def stick(x1, y1, x2, y2, w=8):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#8a5a2c" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{x1}" y1="{y1 - w*0.2:.1f}" x2="{x2}" y2="{y2 - w*0.2:.1f}" stroke="#b07a42" stroke-width="{w*0.3:.1f}" stroke-linecap="round"/>')


def pond(x, y, rx=160, ry=40, dry=False):
    """A pond centred at (x, y). dry=True draws cracked, dried-up mud."""
    if dry:
        cracks = "".join(f'<path d="M{x + dx},{y + dy} l{a},{b} l{c},{d}" fill="none" stroke="#7a5a3a" stroke-width="3" stroke-linecap="round"/>'
                         for dx, dy, a, b, c, d in ((-90, -10, 20, 8, 14, -6), (-20, -20, 10, 14, 18, 4), (40, -6, 22, 10, 10, 12), (-60, 14, 16, -8, 20, 6), (90, 10, -14, -10, -10, 8)))
        return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#b98a5a"/>'
                f'<ellipse cx="{x}" cy="{y + 2}" rx="{rx * 0.82:.0f}" ry="{ry * 0.7:.0f}" fill="#a87a4a"/>'
                f'<ellipse cx="{x + 20}" cy="{y + 4}" rx="{rx * 0.18:.0f}" ry="{ry * 0.16:.0f}" fill="#6fa0c8"/>' + cracks)
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#3f8fd0"/>'
            f'<ellipse cx="{x - rx*0.2:.0f}" cy="{y - ry*0.25:.0f}" rx="{rx * 0.5:.0f}" ry="{ry * 0.25:.0f}" fill="#7fc0ee" opacity="0.6"/>'
            f'<ellipse cx="{x + rx*0.5:.0f}" cy="{y + ry*0.2:.0f}" rx="22" ry="8" fill="#4cbf6b"/>'
            f'<circle cx="{x + rx*0.5 + 6:.0f}" cy="{y + ry*0.2 - 6:.0f}" r="6" fill="#ff8fb1"/>')


def haystack(x, y, s=1):
    """A soft golden haystack, base centre at (x, y). About 200*s wide."""
    return g('<path d="M-100,0 C-100,-90 -50,-130 0,-130 C50,-130 100,-90 100,0 Z" fill="#f2c94c"/>'
             '<path d="M-70,-20 q10,-50 30,-80 M-30,-10 q4,-60 14,-100 M20,-10 q-2,-60 -6,-104 M60,-16 q-8,-50 -24,-86" fill="none" stroke="#d9a92a" stroke-width="5" stroke-linecap="round"/>'
             '<path d="M-100,0 l-10,-10 M-80,0 l-6,-16 M90,0 l12,-12 M100,0 l8,-6" stroke="#d9a92a" stroke-width="4" stroke-linecap="round"/>', x, y, s)


def mouse(x, y, s=1, mood="happy", flip=False, crown=False, eyes="open"):
    """A little mouse, facing right, feet at (x, y). About 110*s long (draw them big
    enough to see). mood: happy | sad | chew (teeth out).  crown=True for Chuchu, the mouse king."""
    fur, belly, pink, ink = "#a9a4b8", "#d8d4e2", "#ffb3c7", "#2a2440"
    p = [f'<path d="M-30,-14 C-60,-10 -64,-40 -86,-34" fill="none" stroke="{pink}" stroke-width="4" stroke-linecap="round"/>',
         f'<ellipse cx="-14" cy="-2" rx="9" ry="5" fill="{pink}"/><ellipse cx="14" cy="-2" rx="9" ry="5" fill="{pink}"/>',
         f'<ellipse cx="-2" cy="-24" rx="34" ry="24" fill="{fur}"/><ellipse cx="2" cy="-18" rx="20" ry="13" fill="{belly}"/>',
         f'<circle cx="16" cy="-62" r="16" fill="{fur}"/><circle cx="16" cy="-62" r="9" fill="{pink}"/>',
         f'<path d="M14,-50 C30,-58 46,-46 56,-38 C44,-28 26,-24 14,-28 Z" fill="{fur}"/>',
         f'<circle cx="26" cy="-40" r="20" fill="{fur}"/>',
         f'<circle cx="57" cy="-38" r="4.5" fill="#ff7fa0"/>',
         f'<path d="M48,-34 l16,-4 M48,-32 l16,4 M46,-30 l12,8" stroke="{ink}" stroke-width="1.2" opacity="0.6"/>']
    if eyes == "closed" or mood == "happy" and eyes == "happy":
        p.append(f'<path d="M30,-46 q4,-4 8,0" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="34" cy="-46" r="4" fill="{ink}"/><circle cx="35.4" cy="-47.4" r="1.4" fill="#fff"/>')
    if mood == "sad":
        p.append(f'<path d="M28,-54 l10,3" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>'
                 f'<path d="M36,-38 q-4,7 0,9 q4,-2 0,-9 Z" fill="#7fb3ff"/>'
                 f'<path d="M40,-28 Q46,-31 50,-28" fill="none" stroke="{ink}" stroke-width="1.8" stroke-linecap="round"/>')
    elif mood == "chew":
        p.append(f'<rect x="46" y="-31" width="5" height="8" rx="1.5" fill="#fff" stroke="{ink}" stroke-width="0.8"/>'
                 f'<rect x="51" y="-31" width="5" height="8" rx="1.5" fill="#fff" stroke="{ink}" stroke-width="0.8"/>')
    else:
        p.append(f'<path d="M40,-30 Q46,-25 52,-30" fill="none" stroke="{ink}" stroke-width="1.8" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="30" cy="-34" rx="4" ry="2.6" fill="#ff8a8a" opacity="0.6"/>')
    p.append(f'<path d="M4,-26 q8,10 18,8" fill="none" stroke="{fur}" stroke-width="7" stroke-linecap="round"/>')
    if crown:
        p.append('<path d="M14,-58 L14,-72 L21,-65 L28,-76 L35,-65 L42,-72 L42,-58 Z" fill="#ffd23f" stroke="#d49a12" stroke-width="1.5"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def net(x, y, w, h, pid="net", torn=False, color="#c8a46a"):
    """A hunter's rope net thrown over something: a dome, base centre at (x, y),
    w wide and h tall. torn=True cuts holes in it (the mice have been chewing)."""
    pat = (f'<defs><pattern id="{pid}" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           f'<path d="M0,0 H26 M0,0 V26" stroke="{color}" stroke-width="4" fill="none"/></pattern></defs>')
    dome = f'M{x - w/2},{y} C{x - w/2},{y - h*1.3:.0f} {x + w/2},{y - h*1.3:.0f} {x + w/2},{y} Z'
    holes = ""
    if torn:
        holes = "".join(f' M{x + dx - r},{y + dy} a{r},{r*0.8:.0f} 0 1,0 {2*r},0 a{r},{r*0.8:.0f} 0 1,0 {-2*r},0 Z'
                        for dx, dy, r in ((-w*0.2, -h*0.5, 34), (w*0.22, -h*0.35, 30), (0, -h*0.8, 26)))
    knots = "".join(f'<circle cx="{x - w/2 + i * w/8:.0f}" cy="{y}" r="5" fill="{color}"/>' for i in range(9))
    return (pat + f'<path d="{dome}{holes}" fill="url(#{pid})" fill-rule="evenodd"/>'
            f'<path d="{dome}" fill="none" stroke="{color}" stroke-width="6"/>' + knots)


def rope_heap(x, y, s=1, color="#c8a46a"):
    """Bits of chewed-up net lying on the ground, centred at (x, y)."""
    return g("".join(f'<path d="M{dx},0 q14,-18 28,-4 q10,10 22,-8" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"/>' for dx in (-90, -40, 10, 50))
             + '<path d="M-70,-10 l12,-14 M30,-16 l10,10" stroke="#c8a46a" stroke-width="5" stroke-linecap="round"/>', x, y, s)


# ---------------------------------------------------------------- more Panchatantra friends

def jackal(x, y, s=1, fur="#c98a4b", mood="happy", crown=False, flip=False, drips=False):
    """Neelu the jackal, sitting and facing right-ish, feet at (x, y). About 190*s tall.
    fur: "#c98a4b" (his own colour) or "#3a4fc8" (dyed blue). mood: happy | proud | scared | sorry."""
    light = "#f3dcb8" if fur == "#c98a4b" else "#8fa0ef"
    ink = "#2a1b14"
    p = [f'<path d="M-30,-20 C-80,-20 -90,-60 -70,-80 C-66,-50 -50,-36 -26,-36 Z" fill="{fur}"/>'
         f'<path d="M-74,-74 C-70,-60 -66,-56 -58,-52" stroke="{light}" stroke-width="8" stroke-linecap="round" fill="none"/>',
         f'<ellipse cx="0" cy="-50" rx="34" ry="46" fill="{fur}"/><ellipse cx="10" cy="-46" rx="16" ry="30" fill="{light}"/>',
         f'<rect x="-14" y="-40" width="12" height="40" rx="6" fill="{fur}"/><rect x="14" y="-40" width="12" height="40" rx="6" fill="{fur}"/>',
         f'<ellipse cx="-6" cy="-2" rx="11" ry="5" fill="{fur}"/><ellipse cx="22" cy="-2" rx="11" ry="5" fill="{fur}"/>',
         # head
         f'<path d="M-14,-150 L-6,-196 L12,-160 Z" fill="{fur}"/><path d="M-8,-156 L-5,-182 L6,-160 Z" fill="{light}"/>',
         f'<path d="M14,-152 L30,-194 L38,-150 Z" fill="{fur}"/><path d="M20,-154 L29,-180 L33,-154 Z" fill="{light}"/>',
         f'<ellipse cx="12" cy="-124" rx="34" ry="30" fill="{fur}"/>',
         f'<path d="M30,-132 C50,-128 66,-118 70,-110 C60,-100 40,-100 26,-104 Z" fill="{fur}"/>',
         f'<path d="M28,-110 C44,-104 58,-104 68,-108 C60,-96 40,-94 26,-100 Z" fill="{light}"/>',
         f'<circle cx="70" cy="-112" r="5" fill="{ink}"/>',
         f'<ellipse cx="0" cy="-110" rx="16" ry="12" fill="{light}"/>']
    if mood == "scared":
        p.append(f'<circle cx="22" cy="-132" r="6" fill="#fff"/><circle cx="23" cy="-131" r="2.6" fill="{ink}"/>'
                 f'<ellipse cx="52" cy="-100" rx="4" ry="4" fill="#6a2a1a"/>')
    elif mood in ("happy", "proud"):
        if mood == "proud":
            p.append(f'<path d="M15,-134 Q22,-138 29,-134" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
        else:
            p.append(f'<ellipse cx="22" cy="-133" rx="4" ry="5" fill="{ink}"/><circle cx="23.5" cy="-135" r="1.4" fill="#fff"/>')
        p.append(f'<path d="M40,-102 Q52,-96 62,-104" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    else:  # sorry
        p.append(f'<path d="M16,-132 q6,5 12,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
                 f'<path d="M14,-144 L28,-140" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
                 f'<path d="M44,-100 Q52,-104 60,-100" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="10" cy="-116" rx="5" ry="3" fill="#ff8a8a" opacity="0.5"/>')
    if crown:
        p.append('<path d="M-6,-150 L-6,-174 L5,-162 L14,-180 L23,-162 L34,-174 L34,-150 Z" fill="#ffd23f" stroke="#d49a12" stroke-width="2"/>')
    if drips:
        p.append("".join(f'<path d="M{dx},{dy} q-5,8 0,11 q5,-3 0,-11 Z" fill="#6f84ff"/>' for dx, dy in ((-30, -70), (36, -60), (-10, -20), (60, -90), (0, -170))))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def dye_vat(x, y, s=1, color="#3a4fc8", splash=False):
    """A big clay tub of indigo dye, base centre at (x, y). About 200*s wide."""
    p = [f'<path d="M-90,-110 L90,-110 L76,0 L-76,0 Z" fill="#b8643a"/>',
         f'<path d="M-80,-70 H80 M-78,-40 H78" stroke="#9a4f2c" stroke-width="4"/>',
         f'<ellipse cx="0" cy="-110" rx="96" ry="20" fill="#d07a4a"/><ellipse cx="0" cy="-110" rx="80" ry="13" fill="{color}"/>']
    if splash:
        p.append("".join(f'<path d="M{dx},{dy} q-8,14 0,18 q8,-4 0,-18 Z" fill="{color}"/>' for dx, dy in ((-60, -150), (-20, -180), (30, -175), (70, -145), (0, -200))))
    return g("".join(p), x, y, s)


def crow(x, y, s=1, flip=False, holding=None, wings="down", mood="happy"):
    """Kalu the crow, facing right, feet at (x, y). About 110*s tall.
    holding: svg drawn at the beak tip (about (58, -78)). wings: down | up."""
    body, dark, beak, ink = "#3b3f52", "#272a38", "#f2b13a", "#ffffff"
    p = [f'<path d="M-34,-40 L-66,-30 L-60,-46 Z" fill="{dark}"/>',
         f'<path d="M-4,-6 v6 M8,-6 v6" stroke="{beak}" stroke-width="4" stroke-linecap="round"/>',
         f'<path d="M-10,0 h10 M2,0 h12" stroke="{beak}" stroke-width="4" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="-38" rx="38" ry="30" fill="{body}"/>',
         f'<circle cx="26" cy="-72" r="24" fill="{body}"/>',
         f'<path d="M44,-80 L64,-74 L44,-66 Z" fill="{beak}"/>']
    if wings == "up":
        p.append(f'<path d="M-6,-50 C-30,-110 -70,-110 -90,-96 C-60,-80 -40,-60 -14,-30 Z" fill="{dark}"/>')
    else:
        p.append(f'<path d="M-30,-48 C-10,-60 20,-50 22,-30 C0,-20 -24,-24 -30,-48 Z" fill="{dark}"/>')
    if mood == "sad":
        p.append(f'<circle cx="32" cy="-78" r="7" fill="{ink}"/><circle cx="33" cy="-76" r="3.4" fill="#111"/>'
                 f'<path d="M24,-90 L38,-86" stroke="#111" stroke-width="2.4" stroke-linecap="round"/>'
                 f'<path d="M30,-66 q-4,8 0,10 q4,-2 0,-10 Z" fill="#7fb3ff"/>')
    else:
        p.append(f'<circle cx="32" cy="-78" r="7" fill="{ink}"/><circle cx="34" cy="-78" r="3.4" fill="#111"/><circle cx="35" cy="-80" r="1.2" fill="#fff"/>')
    p.append(f'<ellipse cx="30" cy="-62" rx="5" ry="3" fill="#ff8fb1" opacity="0.6"/>')
    if holding:
        p.append(g(holding, 60, -74))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def snake(x, y, s=1, mood="sly", flip=False):
    """Sarpu the snake, coiled, base at (x, y), head up and facing right. About 140*s tall.
    mood: sly | scared | sorry."""
    skin, belly, spot, ink = "#5aa84a", "#d6e99a", "#3f8a36", "#1f3a1c"
    p = [f'<ellipse cx="0" cy="-14" rx="70" ry="18" fill="{skin}"/>',
         f'<ellipse cx="0" cy="-40" rx="54" ry="16" fill="{skin}"/><ellipse cx="0" cy="-40" rx="54" ry="6" fill="{belly}" opacity="0.5"/>',
         f'<path d="M30,-44 C50,-70 40,-100 30,-112" fill="none" stroke="{skin}" stroke-width="26" stroke-linecap="round"/>',
         f'<ellipse cx="34" cy="-124" rx="26" ry="20" fill="{skin}"/>',
         f'<path d="M-70,-14 q-20,-4 -24,-14" fill="none" stroke="{skin}" stroke-width="10" stroke-linecap="round"/>']
    p += [f'<circle cx="{dx}" cy="{dy}" r="5" fill="{spot}"/>' for dx, dy in ((-40, -14), (0, -10), (40, -16), (-24, -40), (16, -42), (40, -80))]
    if mood == "scared":
        p.append(f'<circle cx="40" cy="-130" r="6.5" fill="#fff"/><circle cx="41" cy="-129" r="2.6" fill="{ink}"/>'
                 f'<ellipse cx="54" cy="-114" rx="4" ry="5" fill="#7a2a2a"/>')
    elif mood == "sorry":
        p.append(f'<path d="M34,-130 q6,5 12,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
                 f'<path d="M48,-114 q6,-4 10,0" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>')
    else:
        p.append(f'<ellipse cx="42" cy="-130" rx="5" ry="6" fill="#fff8c4"/><ellipse cx="43" cy="-130" rx="1.8" ry="5" fill="{ink}"/>'
                 f'<path d="M35,-138 Q42,-142 50,-136" stroke="{spot}" stroke-width="5" stroke-linecap="round" fill="none"/>'
                 f'<path d="M46,-114 Q54,-110 60,-118" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
                 f'<path d="M60,-118 l10,2 m-10,-2 l8,6" stroke="#e5484d" stroke-width="2" stroke-linecap="round"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def necklace(x, y, s=1):
    """A sparkly pearl necklace with a red jewel, hanging from (x, y)."""
    pearls = "".join(f'<circle cx="{28*math.sin(a):.1f}" cy="{30 - 30*math.cos(a):.1f}" r="4.5" fill="#fffdf2" stroke="#d8cfae" stroke-width="1"/>'
                     for a in [i * math.pi / 7 - math.pi / 2 for i in range(8)])
    return g(pearls + '<path d="M0,54 l-9,10 l9,12 l9,-12 Z" fill="#e5484d"/><path d="M-12,40 l-6,-4 M12,40 l6,-4 M0,82 v6" stroke="#ffe680" stroke-width="2" stroke-linecap="round"/>', x, y, s)


def heron(x, y, s=1, mood="sly", flip=False, eyes="open", holding=None):
    """Bagla the heron, a tall white bird standing on one leg, facing right, foot at (x, y).
    About 260*s tall. mood: sly | sorry | happy.  holding: svg drawn at the beak tip."""
    white, grey, beak, leg, ink = "#fbfaf6", "#cfd4dc", "#f2b13a", "#e0912a", "#2a2440"
    p = [f'<path d="M0,0 V-90 M0,-60 L-16,-76 L-6,-90" fill="none" stroke="{leg}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="M-6,0 h16" stroke="{leg}" stroke-width="5" stroke-linecap="round"/>',
         f'<ellipse cx="-10" cy="-120" rx="48" ry="32" fill="{white}"/>',
         f'<path d="M-50,-126 C-70,-120 -80,-108 -84,-96 C-66,-102 -50,-104 -40,-110 Z" fill="{grey}"/>',
         f'<path d="M-40,-126 C-10,-140 20,-132 30,-112 C0,-104 -24,-108 -40,-126 Z" fill="{grey}"/>',
         f'<path d="M24,-136 C34,-170 14,-190 22,-214" fill="none" stroke="{white}" stroke-width="16" stroke-linecap="round"/>',
         f'<circle cx="28" cy="-222" r="18" fill="{white}"/>',
         f'<path d="M14,-232 C4,-240 -8,-238 -16,-242" stroke="{grey}" stroke-width="4" stroke-linecap="round" fill="none"/>',
         f'<path d="M42,-228 L96,-218 L42,-212 Z" fill="{beak}"/>']
    if eyes == "closed" or mood == "happy":
        p.append(f'<path d="M26,-226 q5,-5 10,0" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="32" cy="-226" r="4" fill="{ink}"/><circle cx="33.4" cy="-227.4" r="1.3" fill="#fff"/>')
    if mood == "sly":
        p.append(f'<path d="M24,-234 L40,-230" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    elif mood == "sorry":
        p.append(f'<path d="M24,-230 L38,-236" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
                 f'<path d="M28,-212 q-4,8 0,10 q4,-2 0,-10 Z" fill="#7fb3ff"/>')
    p.append(f'<ellipse cx="22" cy="-216" rx="5" ry="3" fill="#ff9aa8" opacity="0.5"/>')
    if holding:
        p.append(g(holding, 96, -218))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def crab(x, y, s=1, mood="happy", claws="down", flip=False):
    """Kekdu the crab, facing us, feet at (x, y). About 150*s wide. claws: down | up | pinch.
    mood: happy | angry | sad."""
    shell, dark, ink = "#ef6a4a", "#c94a30", "#2a1b14"
    p = [''.join(f'<path d="M{sx*30},-20 l{sx*26},{-6 + i*10} l{sx*8},{14}" fill="none" stroke="{dark}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
                 for sx in (-1, 1) for i in range(3))]
    cl = {"down": ((-62, -40), (62, -40)), "up": ((-56, -100), (56, -100)), "pinch": ((-62, -40), (40, -110))}[claws]
    for sx, (cx, cy) in zip((-1, 1), cl):
        p.append(f'<path d="M{sx*34},-34 Q{(sx*34 + cx)/2 + sx*10:.0f},{(cy - 34)/2 - 10:.0f} {cx},{cy + 10}" fill="none" stroke="{shell}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M{cx - 14},{cy + 8} C{cx - 20},{cy - 16} {cx + 20},{cy - 16} {cx + 14},{cy + 8} L{cx},{cy - 2} Z" fill="{shell}"/>')
    p.append(f'<ellipse cx="0" cy="-30" rx="46" ry="30" fill="{shell}"/><ellipse cx="0" cy="-22" rx="30" ry="12" fill="#ff9a7a" opacity="0.6"/>')
    p.append(f'<path d="M-12,-56 v-16 M12,-56 v-16" stroke="{shell}" stroke-width="5"/>')
    p.append(f'<circle cx="-12" cy="-76" r="9" fill="#fff"/><circle cx="12" cy="-76" r="9" fill="#fff"/>'
             f'<circle cx="-11" cy="-75" r="4" fill="{ink}"/><circle cx="13" cy="-75" r="4" fill="{ink}"/>')
    if mood == "angry":
        p.append(f'<path d="M-22,-88 L-4,-82 M22,-88 L4,-82" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-10,-24 Q0,-30 10,-24" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    elif mood == "sad":
        p.append(f'<path d="M-22,-84 L-4,-90 M22,-84 L4,-90" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-10,-24 Q0,-30 10,-24" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
                 '<path d="M-20,-66 q-5,10 0,13 q5,-3 0,-13 Z" fill="#9cdcff"/>')
    else:
        p.append(f'<path d="M-12,-30 Q0,-18 12,-30" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    p.append('<ellipse cx="-26" cy="-32" rx="6" ry="3.5" fill="#ffc4b0" opacity="0.7"/><ellipse cx="26" cy="-32" rx="6" ry="3.5" fill="#ffc4b0" opacity="0.7"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def fish(x, y, s=1, color="#ff9a3d", mood="happy", flip=False):
    """A little fish facing right, centred at (x, y). About 70*s long. mood: happy | scared."""
    ink = "#2a2440"
    p = [f'<path d="M-24,0 L-44,-16 L-40,0 L-44,16 Z" fill="{color}"/>',
         f'<ellipse cx="0" cy="0" rx="28" ry="18" fill="{color}"/>',
         f'<path d="M-6,-16 Q4,-28 14,-14" fill="{color}"/>',
         f'<path d="M-4,-14 Q-10,0 -4,14" fill="none" stroke="#ffffff" stroke-width="2.4" opacity="0.6"/>']
    if mood == "scared":
        p.append(f'<circle cx="12" cy="-4" r="6" fill="#fff"/><circle cx="13" cy="-4" r="2.4" fill="{ink}"/><ellipse cx="24" cy="6" rx="3" ry="3.5" fill="{ink}"/>')
    else:
        p.append(f'<circle cx="12" cy="-4" r="4" fill="{ink}"/><circle cx="13.4" cy="-5.4" r="1.3" fill="#fff"/>'
                 f'<path d="M18,6 Q22,9 26,5" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


# ---------------------------------------------------------------- small friends of the lake and the forest (2026-11-28)

def sparrow(x, y, s=1, flip=False, wings="down", mood="happy"):
    """Chiri the sparrow, a little brown bird facing right, feet at (x, y). About 80*s tall.
    wings: down | up.  mood: happy | sad | cross."""
    body, belly, cap, wing, beak, ink = "#b07a4a", "#f2dcc0", "#7a4a2a", "#8a5a34", "#4a3a2a", "#2a1b14"
    p = [f'<path d="M-26,-30 L-54,-40 L-50,-24 Z" fill="{wing}"/>',
         f'<path d="M-4,-6 v6 M6,-6 v6" stroke="{beak}" stroke-width="3" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="-28" rx="28" ry="22" fill="{body}"/><ellipse cx="6" cy="-22" rx="18" ry="14" fill="{belly}"/>',
         f'<circle cx="20" cy="-54" r="18" fill="{body}"/>',
         f'<path d="M4,-62 C10,-76 30,-76 36,-62 C26,-66 14,-66 4,-62 Z" fill="{cap}"/>',
         f'<ellipse cx="24" cy="-46" rx="10" ry="6" fill="{belly}"/>',
         f'<path d="M36,-58 L48,-53 L36,-48 Z" fill="{beak}"/>']
    if wings == "up":
        p.append(f'<path d="M-6,-38 C-20,-80 -50,-86 -64,-74 C-44,-62 -30,-48 -12,-24 Z" fill="{wing}"/>')
    else:
        p.append(f'<path d="M-24,-34 C-8,-44 14,-38 14,-22 C-2,-14 -20,-18 -24,-34 Z" fill="{wing}"/>')
    p.append(f'<circle cx="25" cy="-58" r="3.4" fill="{ink}"/><circle cx="26" cy="-59" r="1.1" fill="#fff"/>')
    if mood == "sad":
        p.append(f'<path d="M19,-66 L30,-63" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>'
                 f'<path d="M25,-50 q-3,6 0,8 q3,-2 0,-8 Z" fill="#7fb3ff"/>')
    elif mood == "cross":
        p.append(f'<path d="M18,-63 L31,-66" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="18" cy="-48" rx="4" ry="2.4" fill="#ff8fb1" opacity="0.6"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def woodpecker(x, y, s=1, flip=False, pecking=False):
    """Tok-Tok the woodpecker, clinging to a tree trunk on its left, facing right; feet at (x, y).
    About 120*s tall. pecking=True leans the head forward with little 'tok' lines."""
    body, belly, red, beak, ink = "#2f3142", "#f4f1ea", "#e5484d", "#9a9aa8", "#2a1b14"
    lean = 12 if pecking else 0
    p = [f'<path d="M-10,0 L-22,24 L-2,8 Z" fill="{body}"/>',
         f'<ellipse cx="0" cy="-40" rx="20" ry="38" fill="{body}"/><ellipse cx="8" cy="-36" rx="10" ry="26" fill="{belly}"/>',
         f'<path d="M-14,-56 l6,4 M-14,-44 l6,4 M-14,-32 l6,4" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>',
         f'<path d="M-2,0 l-6,6 M4,0 l-2,8" stroke="{beak}" stroke-width="3" stroke-linecap="round"/>',
         f'<g transform="rotate({lean} 0 -76)"><circle cx="6" cy="-84" r="16" fill="{body}"/>'
         f'<path d="M-8,-92 C-6,-110 14,-112 20,-96 C10,-100 0,-98 -8,-92 Z" fill="{red}"/>'
         f'<ellipse cx="10" cy="-80" rx="8" ry="5" fill="{belly}"/>'
         f'<path d="M20,-88 L46,-84 L20,-80 Z" fill="{beak}"/>'
         f'<circle cx="12" cy="-88" r="3.2" fill="#ffffff"/><circle cx="13" cy="-88" r="1.8" fill="{ink}"/></g>']
    if pecking:
        p.append(''.join(f'<path d="M{52 + i*6},{-96 + i*12} l10,-4" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>' for i in range(3)))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def frog(x, y, s=1, mood="happy", croak=False):
    """Dadu the frog, sitting and facing us, feet at (x, y). About 110*s wide.
    croak=True puffs up his throat."""
    skin, dark, belly, ink = "#5cb85c", "#3f9a45", "#d7f0a8", "#1f3a1a"
    p = [f'<ellipse cx="-36" cy="-8" rx="24" ry="12" fill="{dark}"/><ellipse cx="36" cy="-8" rx="24" ry="12" fill="{dark}"/>',
         f'<path d="M-54,0 l-10,0 M-50,0 l-6,6 M54,0 l10,0 M50,0 l6,6" stroke="{dark}" stroke-width="5" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="-30" rx="44" ry="30" fill="{skin}"/><ellipse cx="0" cy="-20" rx="28" ry="18" fill="{belly}"/>',
         f'<path d="M-16,-6 l-8,6 M16,-6 l8,6" stroke="{skin}" stroke-width="8" stroke-linecap="round"/>',
         f'<circle cx="-20" cy="-58" r="14" fill="{skin}"/><circle cx="20" cy="-58" r="14" fill="{skin}"/>',
         f'<circle cx="-20" cy="-60" r="8" fill="#ffffff"/><circle cx="20" cy="-60" r="8" fill="#ffffff"/>',
         f'<circle cx="-19" cy="-60" r="4.2" fill="{ink}"/><circle cx="21" cy="-60" r="4.2" fill="{ink}"/>',
         f'<circle cx="-18" cy="-62" r="1.4" fill="#fff"/><circle cx="22" cy="-62" r="1.4" fill="#fff"/>']
    if croak:
        p.append(f'<ellipse cx="0" cy="-26" rx="20" ry="16" fill="#ffe680" opacity="0.9"/>'
                 f'<ellipse cx="0" cy="-42" rx="10" ry="6" fill="#7a2a2a"/>')
    elif mood == "sad":
        p.append(f'<path d="M-12,-36 Q0,-44 12,-36" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    else:
        p.append(f'<path d="M-18,-42 Q0,-28 18,-42" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="-30" cy="-38" rx="6" ry="3.5" fill="#ff8fb1" opacity="0.6"/><ellipse cx="30" cy="-38" rx="6" ry="3.5" fill="#ff8fb1" opacity="0.6"/>')
    return g("".join(p), x, y, s)


def bee(x, y, s=1, flip=False):
    """Bunbun the bee, centred at (x, y), facing right. About 50*s long."""
    ink = "#2a2440"
    inner = (f'<ellipse cx="-6" cy="-16" rx="12" ry="9" fill="#ffffff" opacity="0.8" transform="rotate(-25 -6 -16)"/>'
             f'<ellipse cx="6" cy="-18" rx="12" ry="9" fill="#ffffff" opacity="0.8" transform="rotate(20 6 -18)"/>'
             f'<ellipse cx="0" cy="0" rx="20" ry="14" fill="#ffd23f"/>'
             f'<path d="M-8,-13 v26 M4,-14 v28" stroke="{ink}" stroke-width="5"/>'
             f'<path d="M-20,0 l-8,0" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
             f'<circle cx="15" cy="-3" r="2.6" fill="{ink}"/><path d="M12,4 q4,3 7,0" fill="none" stroke="{ink}" stroke-width="1.6" stroke-linecap="round"/>'
             f'<path d="M14,-12 q4,-10 10,-10 M10,-13 q0,-10 4,-14" fill="none" stroke="{ink}" stroke-width="1.6" stroke-linecap="round"/>')
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def nest(x, y, s=1, eggs=3, egg="#cfe8ff"):
    """A twiggy nest, base centre at (x, y), with `eggs` speckled eggs peeping out. About 110*s wide."""
    eg = "".join(f'<ellipse cx="{(i - (eggs - 1) / 2) * 22:.0f}" cy="-26" rx="11" ry="14" fill="{egg}" stroke="#a9c4dc" stroke-width="1.2"/>'
                 f'<circle cx="{(i - (eggs - 1) / 2) * 22 - 3:.0f}" cy="-30" r="1.6" fill="#8aa6c0"/>' for i in range(eggs))
    twigs = "".join(f'<path d="M{a},{b} q30,{c} 60,0" fill="none" stroke="#7a5236" stroke-width="3" stroke-linecap="round"/>'
                    for a, b, c in ((-56, -16, 8), (-30, -8, 6), (-10, -18, 8), (-50, -4, 6)))
    return g(eg + '<path d="M-56,-20 Q-50,6 0,6 Q50,6 56,-20 Q0,-6 -56,-20 Z" fill="#a8774a"/>' + twigs, x, y, s)


def mud_pit(x, y, rx=150, ry=36):
    """A gloopy mud hole centred at (x, y), with bubbles."""
    bubbles = "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="none" stroke="#a07a52" stroke-width="2.5"/>'
                      for dx, dy, r in ((-rx*0.5, -4, 7), (rx*0.2, 6, 5), (rx*0.6, -8, 6), (-rx*0.1, -12, 4)))
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#7a5236"/>'
            f'<ellipse cx="{x - rx*0.15:.0f}" cy="{y - ry*0.2:.0f}" rx="{rx*0.6:.0f}" ry="{ry*0.4:.0f}" fill="#8f6640"/>' + bubbles)


def moon_in_water(x, y, r=40, wobble=False):
    """The moon's reflection floating in a lake, centred at (x, y).
    wobble=True breaks it into shaky strips, as when the water is stirred."""
    if not wobble:
        return (f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.4:.0f}" ry="{r * 0.6:.0f}" fill="#fff3c4" opacity="0.25"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.42:.0f}" fill="#ffe9a8"/>'
                f'<path d="M{x - r*0.7:.0f},{y + r*0.12:.0f} q{r*0.35:.0f},-6 {r*0.7:.0f},0" fill="none" stroke="#f5d27a" stroke-width="3" stroke-linecap="round"/>')
    out = []
    for i, (dx, w) in enumerate(((-18, 0.9), (14, 1.0), (-10, 0.8), (20, 0.7), (-4, 0.55))):
        out.append(f'<rect x="{x + dx - r*w:.0f}" y="{y - r*0.45 + i*r*0.2:.0f}" width="{2*r*w:.0f}" height="{r*0.12:.0f}" rx="{r*0.06:.0f}" fill="#ffe9a8" opacity="{0.95 - i*0.12:.2f}"/>')
    out.append("".join(f'<ellipse cx="{x}" cy="{y}" rx="{r*k:.0f}" ry="{r*k*0.3:.0f}" fill="none" stroke="#bfe0ff" stroke-width="2.5" opacity="{0.8 - k*0.2:.2f}"/>' for k in (1.4, 2.0, 2.6)))
    return "".join(out)


def deer(x, y, s=1, pose="stand", eyes="open", mood="happy", flip=False):
    """Chitru the spotted deer, facing right, feet at (x, y). About 210*s tall standing.
    pose: stand | lie (lying flat on her side, 'playing dead': use eyes="closed")."""
    fur, dark, belly, spot, ink = "#d9944e", "#b9773a", "#f7e2c4", "#fff6e6", "#2a1b14"
    p = []
    if pose == "lie":
        p.append(f'<path d="M-40,-8 l-30,8 M-20,-6 l-26,14 M40,-8 l34,6 M56,-10 l30,12" stroke="{dark}" stroke-width="9" stroke-linecap="round"/>')
        p.append(f'<ellipse cx="0" cy="-30" rx="80" ry="34" fill="{fur}"/><ellipse cx="0" cy="-16" rx="60" ry="14" fill="{belly}"/>')
        p.append("".join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="{spot}"/>' for dx, dy in ((-40, -44), (-14, -52), (14, -46), (40, -50), (-26, -32), (24, -34))))
        p.append(f'<path d="M-80,-36 l-14,-10 l4,14 Z" fill="{belly}"/>')
        hx, hy = 98, -18
        p.append(f'<path d="M70,-36 C84,-30 90,-24 {hx - 10},{hy}" fill="none" stroke="{fur}" stroke-width="22" stroke-linecap="round"/>')
        p.append(f'<ellipse cx="{hx}" cy="{hy}" rx="30" ry="18" fill="{fur}"/><ellipse cx="{hx + 26}" cy="{hy + 4}" rx="7" ry="5" fill="{ink}"/>')
        p.append(f'<ellipse cx="{hx - 18}" cy="{hy - 20}" rx="7" ry="16" fill="{fur}" transform="rotate(-60 {hx - 18} {hy - 20})"/>')
        p.append(f'<path d="M{hx - 6},{hy - 14} l-16,-20 l-10,4 M{hx - 16},{hy - 26} l-4,-12" fill="none" stroke="#8a5a2c" stroke-width="4" stroke-linecap="round"/>')
        p.append(f'<path d="M{hx},{hy - 6} q6,4 12,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>' if eyes == "closed"
                 else f'<circle cx="{hx + 4}" cy="{hy - 6}" r="4" fill="{ink}"/>')
    else:
        for lx, c in ((-50, dark), (-30, fur), (36, dark), (56, fur)):
            p.append(f'<path d="M{lx},-70 L{lx - 2},-6" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
                     f'<path d="M{lx - 8},-2 h12" stroke="#4a3020" stroke-width="6" stroke-linecap="round"/>')
        p.append(f'<path d="M-70,-104 l-12,-14 l2,18 Z" fill="{belly}"/>')
        p.append(f'<ellipse cx="0" cy="-92" rx="76" ry="34" fill="{fur}"/><ellipse cx="4" cy="-74" rx="54" ry="12" fill="{belly}"/>')
        p.append("".join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="{spot}"/>' for dx, dy in ((-40, -104), (-14, -112), (14, -106), (40, -110), (-26, -90), (24, -92), (0, -96))))
        p.append(f'<path d="M50,-110 C62,-140 70,-156 78,-170" fill="none" stroke="{fur}" stroke-width="26" stroke-linecap="round"/>')
        hx, hy = 92, -176
        p.append(f'<path d="M{hx - 14},{hy - 20} l-10,-30 l-12,-6 M{hx - 18},{hy - 38} l8,-14 M{hx + 2},{hy - 22} l4,-30 l12,-8 M{hx + 4},{hy - 40} l-10,-12" fill="none" stroke="#8a5a2c" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>')
        p.append(f'<ellipse cx="{hx - 26}" cy="{hy - 10}" rx="8" ry="18" fill="{fur}" transform="rotate(-55 {hx - 26} {hy - 10})"/>'
                 f'<ellipse cx="{hx - 26}" cy="{hy - 10}" rx="4" ry="11" fill="#ffb3c7" transform="rotate(-55 {hx - 26} {hy - 10})"/>')
        p.append(f'<ellipse cx="{hx}" cy="{hy}" rx="22" ry="20" fill="{fur}"/><ellipse cx="{hx + 20}" cy="{hy + 8}" rx="16" ry="12" fill="{fur}"/>'
                 f'<ellipse cx="{hx + 22}" cy="{hy + 12}" rx="10" ry="7" fill="{belly}"/><ellipse cx="{hx + 33}" cy="{hy + 6}" rx="5" ry="4" fill="{ink}"/>')
        if eyes == "closed":
            p.append(f'<path d="M{hx},{hy - 4} q6,5 12,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
        else:
            p.append(f'<circle cx="{hx + 6}" cy="{hy - 4}" r="5" fill="{ink}"/><circle cx="{hx + 8}" cy="{hy - 6}" r="1.6" fill="#fff"/>'
                     f'<path d="M{hx},{hy - 12} l3,-3 M{hx + 6},{hy - 13} l1,-4 M{hx + 12},{hy - 11} l3,-3" stroke="{ink}" stroke-width="1.6" stroke-linecap="round"/>')
        if mood == "sad":
            p.append(f'<path d="M{hx + 6},{hy + 4} q-4,8 0,10 q4,-2 0,-10 Z" fill="#7fb3ff"/>')
        p.append(f'<ellipse cx="{hx + 6}" cy="{hy + 8}" rx="5" ry="3" fill="#ff8fb1" opacity="0.6"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def hunter_shadow(x, y, s=1, bag=False, flip=False, color="#2b2440"):
    """A hunter drawn only as a dark, faceless shadow (so he stays mysterious, not scary),
    walking right, feet at (x, y). About 300*s tall. bag=True: a sack hangs from a pole on his shoulder."""
    p = [f'<path d="M-24,-130 L-40,0 L-24,0 L-6,-90 L10,0 L26,0 L18,-130 Z" fill="{color}"/>',
         f'<path d="M-34,-230 Q0,-240 30,-226 L34,-120 Q0,-110 -36,-120 Z" fill="{color}"/>',
         f'<path d="M-30,-216 L-56,-150 M30,-216 L50,-160" stroke="{color}" stroke-width="18" stroke-linecap="round"/>',
         f'<circle cx="0" cy="-262" r="28" fill="{color}"/>',
         f'<path d="M-50,-270 Q0,-282 50,-270 L36,-280 Q30,-312 0,-312 Q-30,-312 -36,-280 Z" fill="{color}"/>']
    if bag:
        p.append(f'<path d="M-90,-250 L60,-206" stroke="#6b4a2e" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-82,-246 C-110,-220 -110,-170 -78,-160 C-50,-170 -52,-220 -74,-244 Z" fill="#a8774a"/>'
                 f'<path d="M-88,-236 q10,8 20,0" fill="none" stroke="#6b4a2e" stroke-width="4" stroke-linecap="round"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


# ---------------------------------------------------------------- snow-globe village (2026-11-29)

def snowflake(x, y, r=10, color="#ffffff", kind="star"):
    """One snowflake. kind: star (six arms) | heart | bunny | moon | lumpy (Flurry's odd ones)."""
    if kind == "heart":
        return g(f'<path d="M0,6 C-12,-2 -10,-12 -4,-12 C-1,-12 0,-9 0,-8 C0,-9 1,-12 4,-12 C10,-12 12,-2 0,6 Z" fill="{color}"/>', x, y, r / 10)
    if kind == "bunny":
        return g(f'<ellipse cx="-3" cy="-11" rx="2.4" ry="6" fill="{color}"/><ellipse cx="3" cy="-11" rx="2.4" ry="6" fill="{color}"/>'
                 f'<circle cx="0" cy="-2" r="5" fill="{color}"/><ellipse cx="0" cy="7" rx="6.5" ry="5.5" fill="{color}"/>', x, y, r / 10)
    if kind == "moon":
        return g(f'<path d="M3,-9 A10,10 0 1 0 3,9 A7,7 0 1 1 3,-9 Z" fill="{color}"/>', x, y, r / 10)
    if kind == "lumpy":
        return g(f'<path d="M-7,-6 C-4,-12 5,-10 6,-5 C12,-3 10,5 5,6 C3,11 -5,10 -6,5 C-12,3 -11,-4 -7,-6 Z" fill="{color}"/>', x, y, r / 10)
    arms = "".join(f'<path d="M0,0 L{r*math.cos(a):.1f},{r*math.sin(a):.1f}" stroke="{color}" stroke-width="{r*0.22:.1f}" stroke-linecap="round"/>'
                   for a in [i * math.pi / 3 for i in range(6)])
    return f'<g transform="translate({x} {y})">{arms}<circle r="{r*0.25:.1f}" fill="{color}"/></g>'


def snowfall(points, kinds=("star",), r=8, color="#ffffff"):
    """Many snowflakes at (x, y) points, cycling through kinds."""
    return "".join(snowflake(x, y, r, color, kinds[i % len(kinds)]) for i, (x, y) in enumerate(points))


def snow_ground(y=470, color="#f4f8ff", shade="#d6e2f5"):
    return (f'<path d="M0,{y} Q150,{y-30} 300,{y-6} T600,{y-12} V600 H0 Z" fill="{color}"/>'
            f'<path d="M0,{y+40} Q200,{y+20} 420,{y+44} T600,{y+36}" fill="none" stroke="{shade}" stroke-width="6" stroke-linecap="round"/>')


def snowman(x, y, s=1, mood="happy", scarf="#e2445c", hat=True, melting=False, mayor=False, flip=False):
    """A snow-globe villager, base at (x, y). About 200*s tall.
    mood: happy | sad | sorry | surprised. melting=True makes him droopy with drips.
    mayor=True gives a tall top hat with a gold band (Pom, the snowman mayor)."""
    snow, shade, ink = "#ffffff", "#d6e2f5", "#2a2440"
    p = []
    if melting:
        p.append(f'<ellipse cx="0" cy="-4" rx="78" ry="14" fill="#bcd6f5" opacity="0.8"/>')
    p.append(f'<ellipse cx="0" cy="-52" rx="{62 if melting else 56}" ry="{48 if melting else 54}" fill="{snow}"/>'
             f'<ellipse cx="14" cy="-38" rx="34" ry="26" fill="{shade}" opacity="0.6"/>'
             f'<circle cx="0" cy="-128" r="38" fill="{snow}"/>'
             f'<circle cx="0" cy="-186" r="30" fill="{snow}"/>')
    for by in (-140, -118):
        p.append(f'<circle cx="0" cy="{by}" r="4.5" fill="{ink}"/>')
    p.append(f'<path d="M-32,-130 L-78,-158 M-62,-148 l-6,-14 M32,-130 L78,-{170 if mood == "surprised" else 152} M64,-148 l8,-12" '
             f'stroke="#7a5236" stroke-width="5" stroke-linecap="round" fill="none"/>')
    p.append(f'<path d="M-28,-162 Q0,-150 28,-162 L28,-152 Q0,-140 -28,-152 Z" fill="{scarf}"/>'
             f'<path d="M14,-152 l6,34 l12,-2 l-6,-32 Z" fill="{scarf}"/>')
    ey = -192
    if mood == "happy":
        p.append(f'<path d="M-15,{ey} q5,-6 10,0 M5,{ey} q5,-6 10,0" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="-10" cy="{ey}" r="{5 if mood == "surprised" else 4}" fill="{ink}"/><circle cx="10" cy="{ey}" r="{5 if mood == "surprised" else 4}" fill="{ink}"/>')
    if mood in ("sad", "sorry"):
        p.append(f'<path d="M-18,{ey-8} l10,-5 M18,{ey-8} l-10,-5" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    p.append(f'<path d="M0,{ey+4} L24,{ey+10} L0,{ey+12} Z" fill="#ff9a3d"/>')
    mouth = {"happy": f'<path d="M-12,{ey+18} Q0,{ey+28} 12,{ey+18}" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>',
             "sad": f'<path d="M-10,{ey+24} Q0,{ey+16} 10,{ey+24}" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>',
             "sorry": f'<path d="M-8,{ey+22} Q0,{ey+18} 8,{ey+22}" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>',
             "surprised": f'<ellipse cx="0" cy="{ey+21}" rx="5" ry="6" fill="{ink}"/>'}[mood]
    p.append(mouth)
    p.append(f'<ellipse cx="-18" cy="{ey+12}" rx="6" ry="3.5" fill="#ff9ab0" opacity="0.6"/><ellipse cx="18" cy="{ey+12}" rx="6" ry="3.5" fill="#ff9ab0" opacity="0.6"/>')
    if hat and mayor:
        p.append('<rect x="-30" y="-216" width="60" height="8" rx="3" fill="#2a2440"/><rect x="-20" y="-256" width="40" height="42" rx="4" fill="#2a2440"/>'
                 '<rect x="-20" y="-226" width="40" height="7" fill="#ffd23f"/>')
    elif hat:
        p.append(f'<path d="M-26,-206 C-26,-236 26,-236 26,-206 Z" fill="{scarf}"/><circle cx="0" cy="-236" r="7" fill="#ffffff"/>')
    if melting:
        p.append("".join(f'<path d="M{dx},{dy} q-5,9 0,12 q5,-3 0,-12 Z" fill="#9cc7ff"/>' for dx, dy in ((-50, -30), (44, -20), (-26, -100), (30, -110))))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def snow_cloud(x, y, s=1, mood="shy", cid="flurry", hands=True):
    """Flurry, the little snow cloud, centred at (x, y). About 200*s wide.
    mood: sad (crying) | shy | happy | proud."""
    blobs = [(-60, 4, 38), (-24, -22, 48), (30, -18, 44), (66, 8, 34), (0, 16, 46), (-36, 24, 32), (44, 24, 32)]
    shape = "".join(f'<circle cx="{bx}" cy="{by}" r="{r}"/>' for bx, by, r in blobs)
    ink = "#3a3f7a"
    p = [f'<defs><clipPath id="{cid}">{shape}</clipPath></defs>',
         f'<g fill="#ffffff">{shape}</g>',
         f'<g clip-path="url(#{cid})"><ellipse cx="0" cy="62" rx="120" ry="30" fill="#dde8fb"/><ellipse cx="-30" cy="-44" rx="50" ry="16" fill="#ffffff"/></g>']
    if hands:
        p.append('<circle cx="-92" cy="20" r="12" fill="#ffffff"/><circle cx="92" cy="20" r="12" fill="#ffffff"/>')
    if mood == "sad":
        p.append(f'<path d="M-30,-4 q8,6 16,0 M14,-4 q8,6 16,0" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-10,22 q10,-8 20,0" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>'
                 + "".join(f'<path d="M{dx},{dy} q-5,9 0,12 q5,-3 0,-12 Z" fill="#9cc7ff"/>' for dx, dy in ((-24, 6), (24, 6), (-30, 64), (30, 70))))
    elif mood == "shy":
        p.append(f'<circle cx="-18" cy="-2" r="5" fill="{ink}"/><circle cx="16" cy="-2" r="5" fill="{ink}"/>'
                 f'<circle cx="-16" cy="-4" r="1.6" fill="#fff"/><circle cx="18" cy="-4" r="1.6" fill="#fff"/>'
                 f'<path d="M-6,20 q6,4 12,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<ellipse cx="-36" cy="12" rx="9" ry="5" fill="#ff9ec4" opacity="0.8"/><ellipse cx="34" cy="12" rx="9" ry="5" fill="#ff9ec4" opacity="0.8"/>')
    else:
        p.append(f'<path d="M-30,-2 q8,-8 16,0 M14,-2 q8,-8 16,0" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-14,14 Q0,{36 if mood == "proud" else 30} 14,14 Z" fill="{ink}"/><ellipse cx="0" cy="24" rx="5" ry="3" fill="#ff8d8d"/>'
                 f'<ellipse cx="-38" cy="12" rx="9" ry="5" fill="#ff9ec4" opacity="0.8"/><ellipse cx="36" cy="12" rx="9" ry="5" fill="#ff9ec4" opacity="0.8"/>')
    return g("".join(p), x, y, s)


def cottage(x, y, s=1, wall="#f2c99a", roof="#c0504a", snow=True, lit=True):
    """A gingerbread cottage, base centre at (x, y). About 150*s wide."""
    win = "#ffe38a" if lit else "#6d7aa8"
    p = [f'<rect x="-60" y="-90" width="120" height="90" rx="6" fill="{wall}"/>',
         f'<path d="M-76,-86 L0,-150 L76,-86 Z" fill="{roof}" stroke="#ffffff" stroke-width="5" stroke-linejoin="round" stroke-dasharray="10 6"/>',
         f'<rect x="-14" y="-46" width="28" height="46" rx="12" fill="#8a5a3c"/>',
         f'<rect x="-48" y="-70" width="24" height="24" rx="4" fill="{win}"/><rect x="24" y="-70" width="24" height="24" rx="4" fill="{win}"/>',
         '<circle cx="-36" cy="-58" r="2" fill="#ef5350"/><circle cx="36" cy="-58" r="2" fill="#4cbf6b"/>']
    if snow:
        p.append('<path d="M-70,-90 Q-40,-100 -20,-120 Q0,-146 20,-120 Q40,-100 70,-90 Q74,-80 60,-84 Q30,-92 0,-130 Q-30,-92 -60,-84 Q-74,-80 -70,-90 Z" fill="#ffffff"/>')
    return g("".join(p), x, y, s)


def snow_globe(x, y, s=1, inside=""):
    """A snow globe on a wooden base, base centre at (x, y). About 160*s wide.
    inside: svg drawn in globe space (centre (0, -90), radius 70)."""
    cid = f"globe{int(x)}{int(y)}"
    return g(f'<defs><clipPath id="{cid}"><circle cx="0" cy="-90" r="70"/></clipPath></defs>'
             f'<circle cx="0" cy="-90" r="70" fill="#cfe3ff" opacity="0.55"/>'
             f'<g clip-path="url(#{cid})">{inside}</g>'
             f'<path d="M-46,-50 A70,70 0 0 1 -60,-128" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.7"/>'
             f'<circle cx="0" cy="-90" r="70" fill="none" stroke="#e8f2ff" stroke-width="3"/>'
             f'<path d="M-60,-28 L60,-28 L72,0 L-72,0 Z" fill="#8a5a3c"/><rect x="-74" y="-6" width="148" height="10" rx="4" fill="#6b4630"/>', x, y, s)


def cave(x, y, s=1, color="#c9d6ea", dark="#3b4470"):
    """A snowy hill-top cave, base centre at (x, y). About 300*s wide."""
    return g(f'<path d="M-150,0 C-150,-150 -60,-200 0,-200 C70,-200 150,-140 150,0 Z" fill="{color}"/>'
             f'<path d="M-60,0 C-60,-90 60,-90 60,0 Z" fill="{dark}"/>'
             f'<path d="M-130,-60 C-120,-120 -80,-170 -20,-184" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>', x, y, s)


# ---------------------------------------------------------------- midnight toy shop (2026-11-29)

def teddy_bear(x, y, s=1, mood="happy", pocket=False, glint=False, flip=False, arms="down"):
    """Brummi the teddy bear, sitting, base at (x, y). About 170*s tall.
    mood: happy | sorry (ears down, eyes looking away) | sad | surprised | laugh.
    pocket=True gives him a blue tummy pocket; glint=True shows a gold key peeping out.
    arms: down | pocket (paw clamped over the pocket) | up."""
    fur, light, ink = "#c98a52", "#f0c99a", "#2a1b14"
    p = [f'<circle cx="-44" cy="-148" r="20" fill="{fur}"/><circle cx="44" cy="-148" r="20" fill="{fur}"/>'
         f'<circle cx="-44" cy="-148" r="10" fill="{light}"/><circle cx="44" cy="-148" r="10" fill="{light}"/>',
         f'<ellipse cx="-34" cy="-10" rx="24" ry="18" fill="{fur}"/><ellipse cx="34" cy="-10" rx="24" ry="18" fill="{fur}"/>'
         f'<ellipse cx="-34" cy="-6" rx="12" ry="9" fill="{light}"/><ellipse cx="34" cy="-6" rx="12" ry="9" fill="{light}"/>',
         f'<ellipse cx="0" cy="-50" rx="50" ry="52" fill="{fur}"/><ellipse cx="0" cy="-42" rx="32" ry="34" fill="{light}"/>']
    if pocket:
        p.append('<path d="M-20,-56 L20,-56 L18,-24 Q0,-18 -18,-24 Z" fill="#5a8ad8" stroke="#3f6cb8" stroke-width="2"/>')
        if glint:
            p.append('<circle cx="6" cy="-62" r="7" fill="none" stroke="#ffd23f" stroke-width="4"/><path d="M6,-55 L6,-48" stroke="#ffd23f" stroke-width="4"/>'
                     + sparkles([(20, -72), (-6, -76)], "#fff3a8", 2.4))
    arm_pos = {"down": ((-52, -60, -60, -24), (52, -60, 60, -24)),
               "pocket": ((-48, -64, -12, -40), (48, -64, 12, -40)),
               "up": ((-48, -70, -78, -120), (48, -70, 78, -120))}[arms]
    for x1, y1, x2, y2 in arm_pos:
        p.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{fur}" stroke-width="26" stroke-linecap="round"/>')
    p.append(f'<circle cx="0" cy="-130" r="44" fill="{fur}"/><ellipse cx="0" cy="-114" rx="20" ry="15" fill="{light}"/>'
             f'<ellipse cx="0" cy="-122" rx="7" ry="5" fill="{ink}"/>')
    if mood == "sorry" or mood == "sad":
        p.append(f'<path d="M-24,-140 q6,5 12,0 M12,-140 q6,5 12,0" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-8,-104 q8,-5 16,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
        if mood == "sad":
            p.append('<path d="M-20,-134 q-5,9 0,12 q5,-3 0,-12 Z" fill="#9cc7ff"/>')
    elif mood == "surprised":
        p.append(f'<circle cx="-17" cy="-142" r="6" fill="{ink}"/><circle cx="17" cy="-142" r="6" fill="{ink}"/>'
                 f'<ellipse cx="0" cy="-103" rx="5" ry="6" fill="{ink}"/>')
    elif mood == "laugh":
        p.append(f'<path d="M-24,-142 q6,-7 12,0 M12,-142 q6,-7 12,0" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-10,-108 Q0,-94 10,-108 Z" fill="{ink}"/>')
    else:
        p.append(f'<circle cx="-17" cy="-142" r="5" fill="{ink}"/><circle cx="17" cy="-142" r="5" fill="{ink}"/>'
                 f'<circle cx="-15" cy="-144" r="1.6" fill="#fff"/><circle cx="19" cy="-144" r="1.6" fill="#fff"/>'
                 f'<path d="M-8,-108 Q0,-102 8,-108" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    p.append('<path d="M-30,-160 l-4,-6 M30,-160 l4,-6" stroke="#a96d3d" stroke-width="2" stroke-linecap="round"/>'
             '<path d="M-18,-170 Q0,-180 18,-170" fill="none" stroke="#a96d3d" stroke-width="2" stroke-dasharray="3 3"/>'
             '<path d="M-30,-118 l-12,0 M30,-118 l12,0" stroke="#ff9ab0" stroke-width="5" stroke-linecap="round" opacity="0.6"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def gold_key(x, y, s=1, angle=0):
    """The music box's golden key, centre at (x, y). About 60*s long."""
    return g(f'<g transform="rotate({angle})"><circle cx="-18" cy="0" r="12" fill="none" stroke="#ffd23f" stroke-width="7"/>'
             f'<path d="M-6,0 L28,0 M18,0 L18,10 M26,0 L26,8" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/>'
             f'<circle cx="-18" cy="0" r="12" fill="none" stroke="#d49a12" stroke-width="1.5"/></g>'
             + sparkles([(-30, -14), (30, -12)], "#fff3a8", 2.2), x, y, s)


def music_box(x, y, s=1, dancing=True, key=True, notes=False, mood="happy"):
    """The music box with Tanzi the ballerina on top, base centre at (x, y). About 160*s wide.
    dancing=False: Tanzi stands still. key=False: the key hole is empty. notes=True: music floats up.
    mood: happy | sad (Tanzi cries)."""
    ink = "#2a2440"
    p = ['<rect x="-80" y="-70" width="160" height="70" rx="10" fill="#e75a8a"/>',
         '<rect x="-80" y="-70" width="160" height="14" rx="6" fill="#c43f6f"/>',
         '<path d="M-60,-40 Q-40,-56 -20,-40 T20,-40 T60,-40" fill="none" stroke="#ffd23f" stroke-width="4"/>',
         '<circle cx="0" cy="-24" r="6" fill="#ffd23f"/>',
         '<ellipse cx="0" cy="-72" rx="40" ry="8" fill="#ffe38a"/>']
    if key:
        p.append(g(gold_key(0, 0, 0.7, 0), 100, -36, 1))
    else:
        p.append('<rect x="78" y="-42" width="8" height="12" rx="2" fill="#2a2440"/>')
    lean = -8 if dancing else 0
    p.append(f'<g transform="rotate({lean} 0 -76)">'
             '<path d="M-3,-76 L-3,-104 M3,-76 L3,-104" stroke="#f1c6a3" stroke-width="4" stroke-linecap="round"/>'
             '<path d="M0,-102 C-34,-104 -36,-92 0,-96 C36,-92 34,-104 0,-102 Z" fill="#ffd1e3"/>'
             '<path d="M-26,-102 Q0,-90 26,-102 L0,-112 Z" fill="#ff9ec4"/>'
             '<path d="M-6,-110 L6,-110 L5,-136 L-5,-136 Z" fill="#ff7fb6"/>'
             + ('<path d="M-5,-132 Q-20,-152 -12,-162 M5,-132 Q20,-152 12,-162" fill="none" stroke="#f1c6a3" stroke-width="3.5" stroke-linecap="round"/>' if dancing
                else '<path d="M-5,-132 Q-14,-120 -12,-112 M5,-132 Q14,-120 12,-112" fill="none" stroke="#f1c6a3" stroke-width="3.5" stroke-linecap="round"/>')
             + '<circle cx="0" cy="-146" r="10" fill="#f1c6a3"/><circle cx="0" cy="-156" r="6" fill="#5b3a26"/>'
             + (f'<path d="M-5,-146 q2,2 4,0 M2,-146 q2,2 4,0" fill="none" stroke="{ink}" stroke-width="1.6"/><path d="M-3,-141 q3,2 6,0" fill="none" stroke="{ink}" stroke-width="1.4"/>' if mood == "happy"
                else f'<circle cx="-3.5" cy="-146" r="1.5" fill="{ink}"/><circle cx="3.5" cy="-146" r="1.5" fill="{ink}"/><path d="M-3,-140 q3,-2 6,0" fill="none" stroke="{ink}" stroke-width="1.4"/><path d="M-6,-144 q-2,4 0,5 q2,-1 0,-5 Z" fill="#9cc7ff"/>')
             + '</g>')
    if notes:
        for nx, ny, c in ((-90, -140, "#ffd23f"), (80, -170, "#9fd8ff"), (-50, -200, "#ff9ec4"), (110, -110, "#b9f0a0")):
            p.append(f'<g transform="translate({nx} {ny})"><ellipse cx="0" cy="0" rx="8" ry="6" fill="{c}" transform="rotate(-20)"/>'
                     f'<path d="M7,-2 L7,-30 L18,-24" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round"/></g>')
    return g("".join(p), x, y, s)


def jack_in_box(x, y, s=1, mood="happy", popped=True):
    """Hops, the jack-in-the-box, base centre at (x, y). About 200*s tall when popped.
    mood: happy | sad | blush (red-cheeked, when everyone stares) | laugh."""
    ink = "#2a2440"
    p = ['<rect x="-50" y="-90" width="100" height="90" rx="6" fill="#3f7be8"/>',
         '<path d="M-50,-90 L50,0 M50,-90 L-50,0" stroke="#ffd23f" stroke-width="5" opacity="0.6"/>',
         '<rect x="-50" y="-90" width="100" height="90" rx="6" fill="none" stroke="#2f5fc0" stroke-width="4"/>']
    if not popped:
        p.append('<rect x="-54" y="-100" width="108" height="14" rx="5" fill="#2f5fc0"/>')
        return g("".join(p), x, y, s)
    p.append('<path d="M-54,-92 L-90,-150 L-76,-156 L-40,-96 Z" fill="#2f5fc0"/>')
    p.append('<path d="M0,-92 q-18,-8 0,-16 q18,-8 0,-16 q-18,-8 0,-16 q18,-8 0,-16" fill="none" stroke="#9aa0b0" stroke-width="6"/>')
    face = "#ffe0c8"
    cheek = "#ff6f6f" if mood == "blush" else "#ff9ab0"
    p.append(f'<path d="M-26,-150 L26,-150 L18,-170 L-18,-170 Z" fill="#ef5350"/>'
             f'<circle cx="0" cy="-192" r="30" fill="{face}"/>'
             f'<path d="M-30,-204 L-46,-240 L-14,-218 L0,-250 L14,-218 L46,-240 L30,-204 Z" fill="#9b6ef3"/>'
             f'<circle cx="-46" cy="-240" r="6" fill="#ffd23f"/><circle cx="0" cy="-250" r="6" fill="#ffd23f"/><circle cx="46" cy="-240" r="6" fill="#ffd23f"/>'
             f'<circle cx="0" cy="-186" r="7" fill="#ef5350"/>'
             f'<ellipse cx="-18" cy="-180" rx="8" ry="5" fill="{cheek}" opacity="{0.95 if mood == "blush" else 0.6}"/><ellipse cx="18" cy="-180" rx="8" ry="5" fill="{cheek}" opacity="{0.95 if mood == "blush" else 0.6}"/>')
    if mood == "sad" or mood == "blush":
        p.append(f'<circle cx="-11" cy="-198" r="3.5" fill="{ink}"/><circle cx="11" cy="-198" r="3.5" fill="{ink}"/>'
                 f'<path d="M-18,-204 l8,-4 M18,-204 l-8,-4" stroke="{ink}" stroke-width="2.5" stroke-linecap="round"/>'
                 f'<path d="M-8,-172 q8,-5 16,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    else:
        p.append(f'<path d="M-16,-198 q5,-6 10,0 M6,-198 q5,-6 10,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-12,-176 Q0,-160 12,-176 Z" fill="{ink}"/>')
    return g("".join(p), x, y, s)


def toy_shop(wall="#4a3a78", shelf="#a8774a", floor="#6b4a36"):
    """The inside of a toy shop at midnight: wooden shelves with blocks and balls, a round
    window with the moon. Returns a list of svg parts."""
    out = [f'<rect width="600" height="600" fill="{wall}"/>',
           '<circle cx="300" cy="110" r="64" fill="#2b2f7a"/><circle cx="300" cy="110" r="64" fill="none" stroke="#e3c58c" stroke-width="10"/>'
           '<circle cx="318" cy="96" r="26" fill="#ffe9a8"/>',
           f'<rect y="470" width="600" height="130" fill="{floor}"/><rect y="462" width="600" height="10" fill="#00000030"/>']
    for sy in (230, 360):
        out.append(f'<rect x="0" y="{sy}" width="150" height="12" fill="{shelf}"/><rect x="450" y="{sy}" width="150" height="12" fill="{shelf}"/>')
    out.append('<rect x="20" y="196" width="34" height="34" rx="4" fill="#ef5350"/><text x="37" y="222" text-anchor="middle" font-family="Arial, sans-serif" font-weight="800" font-size="22" fill="#fff">A</text>'
               '<rect x="58" y="196" width="34" height="34" rx="4" fill="#4cbf6b"/><text x="75" y="222" text-anchor="middle" font-family="Arial, sans-serif" font-weight="800" font-size="22" fill="#fff">B</text>'
               '<circle cx="120" cy="212" r="18" fill="#ffd23f"/><path d="M102,212 H138" stroke="#ef5350" stroke-width="5"/>'
               '<rect x="470" y="318" width="34" height="42" rx="4" fill="#9b6ef3"/><circle cx="487" cy="310" r="12" fill="#f1c6a3"/>'
               '<circle cx="540" cy="340" r="20" fill="#3f7be8"/><circle cx="540" cy="340" r="8" fill="#ffd23f"/>'
               '<rect x="20" y="320" width="100" height="40" rx="6" fill="#c0504a"/><circle cx="40" cy="362" r="10" fill="#2a2440"/><circle cx="100" cy="362" r="10" fill="#2a2440"/>')
    return out


# ---------------------------------------------------------------- the great race (2026-11-29)

def flag(x, y, s=1, color="#ef5350", wave=True):
    """A little race flag on a stick, base at (x, y); about 120*s tall."""
    cloth = f'<path d="M0,-120 Q24,-{128 if wave else 120} 46,-114 Q36,-100 46,-86 Q24,-{80 if wave else 86} 0,-88 Z" fill="{color}"/>'
    return g(f'<path d="M0,0 L0,-122" stroke="#8a5a3c" stroke-width="5" stroke-linecap="round"/>{cloth}', x, y, s)


def finish_line(x1, x2, y, color="#ef5350"):
    """A ribbon across the path between two posts at x1 and x2, at height y (posts stand on y+80)."""
    return (f'<path d="M{x1},{y+80} L{x1},{y-10} M{x2},{y+80} L{x2},{y-10}" stroke="#8a5a3c" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{x1},{y} Q{(x1+x2)/2},{y+24} {x2},{y}" fill="none" stroke="{color}" stroke-width="8"/>'
            + "".join(f'<path d="M{x1 + (x2-x1)*t:.0f},{y + 24*4*t*(1-t):.0f} l-6,14 l12,0 Z" fill="{c}"/>'
                      for t, c in ((0.2, "#ffd23f"), (0.4, "#4cbf6b"), (0.6, "#3f7be8"), (0.8, "#ff7fb6"))))


def garland(x, y, s=1):
    """A marigold garland (a prize), hanging from (x, y)."""
    beads = "".join(f'<circle cx="{44*math.sin(a):.1f}" cy="{50*(1-math.cos(a)):.1f}" r="8" fill="{"#ff9a3d" if i % 2 else "#ffd23f"}"/>'
                    for i, a in enumerate([j * math.pi / 7 - math.pi for j in range(15)]))
    return g(beads, x, y, s)


def race_path(y=500, color="#d9b98a"):
    """A sandy race path winding up to a hill."""
    return (f'<path d="M-20,{y+100} C120,{y+40} 260,{y+20} 330,{y-40} C380,{y-80} 460,{y-90} 620,{y-120} L620,{y-90} C480,{y-60} 420,{y-40} 380,{y} '
            f'C320,{y+60} 200,{y+90} 60,{y+130} Z" fill="{color}"/>')


# ---------------------------------------------------------------- the moonbeam train (2026-11-30)

def dream_bubble(x, y, r=22, kind="pancake"):
    """A shiny dream bubble with a little picture inside, centred at (x, y).
    kind: pancake | puppy | wings | heart | star"""
    k = r / 22
    glyph = {
        "pancake": '<ellipse cx="0" cy="8" rx="12" ry="4" fill="#d99a4e"/><ellipse cx="0" cy="3" rx="12" ry="4" fill="#e8b06a"/>'
                   '<ellipse cx="0" cy="-2" rx="12" ry="4" fill="#f2c27e"/><rect x="-3" y="-8" width="6" height="5" rx="1" fill="#ffe680"/>',
        "puppy": '<path d="M-11,-8 Q-16,4 -9,6 Z M11,-8 Q16,4 9,6 Z" fill="#8a5a36"/><circle cx="0" cy="0" r="9" fill="#d9a066"/>'
                 '<circle cx="-3.5" cy="-2" r="1.6" fill="#2a1b14"/><circle cx="3.5" cy="-2" r="1.6" fill="#2a1b14"/><ellipse cx="0" cy="3" rx="2.6" ry="2" fill="#2a1b14"/>',
        "wings": '<path d="M0,2 C-6,-10 -18,-10 -16,-2 C-18,4 -8,6 0,2 Z M0,2 C6,-10 18,-10 16,-2 C18,4 8,6 0,2 Z" fill="#ffffff"/>',
        "heart": '<path d="M0,9 C-14,0 -12,-11 -5,-11 C-2,-11 0,-8 0,-6 C0,-8 2,-11 5,-11 C12,-11 14,0 0,9 Z" fill="#ff7fb6"/>',
        "star": f'<path d="{star_path(0, 0, 11)}" fill="#ffe680"/>',
    }[kind]
    return g('<circle r="22" fill="#e9e2ff" opacity="0.35" stroke="#ffffff" stroke-width="2"/>' + glyph
             + '<path d="M-14,-8 Q-12,-16 -4,-18" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.8"/>', x, y, k)


def star_friend(x, y, s=1, mood="happy", cap=True):
    """Pip, a little star with a train-driver's cap, centred at (x, y). About 110*s wide.
    mood: happy | laugh | scared | sad | proud | sleepy"""
    ink = "#4a3a10"
    p = [f'<circle r="70" fill="#ffe680" opacity="0.15"/>',
         f'<path d="{star_path(0, 0, 55, inner=0.5)}" fill="#ffd23f" stroke="#ffd23f" stroke-width="12" stroke-linejoin="round"/>',
         f'<path d="{star_path(0, 2, 40, inner=0.5)}" fill="#ffe680"/>']
    if mood in ("happy", "proud"):
        p.append(f'<ellipse cx="-11" cy="-4" rx="4" ry="5" fill="{ink}"/><ellipse cx="11" cy="-4" rx="4" ry="5" fill="{ink}"/>'
                 '<circle cx="-9.5" cy="-6" r="1.5" fill="#fff"/><circle cx="12.5" cy="-6" r="1.5" fill="#fff"/>'
                 f'<path d="M-9,8 Q0,{18 if mood == "proud" else 15} 9,8" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    elif mood == "laugh":
        p.append(f'<path d="M-15,-4 q4,-6 8,0 M7,-4 q4,-6 8,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-10,6 Q0,22 10,6 Z" fill="#8a3a2a"/><ellipse cx="0" cy="13" rx="4" ry="2.4" fill="#ff8d8d"/>')
    elif mood == "scared":
        p.append(f'<circle cx="-11" cy="-4" r="6.5" fill="#fff"/><circle cx="11" cy="-4" r="6.5" fill="#fff"/>'
                 f'<circle cx="-11" cy="-3" r="3" fill="{ink}"/><circle cx="11" cy="-3" r="3" fill="{ink}"/>'
                 f'<path d="M-8,13 q2,-4 4,0 q2,4 4,0 q2,-4 4,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
                 '<path d="M-72,-10 q-8,10 0,20 M-84,-16 q-10,16 0,32 M72,-10 q8,10 0,20 M84,-16 q10,16 0,32" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.7"/>'
                 '<path d="M26,-14 q-4,8 0,10 q4,-2 0,-10 Z" fill="#9cc7ff"/>')
    elif mood == "sad":
        p.append(f'<path d="M-15,-2 q4,4 8,0 M7,-2 q4,4 8,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-8,14 Q0,7 8,14" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 '<path d="M-12,4 q-5,9 0,12 q5,-3 0,-12 Z M12,4 q-5,9 0,12 q5,-3 0,-12 Z" fill="#9cc7ff"/>')
    else:  # sleepy
        p.append(f'<path d="M-15,-3 q4,4 8,0 M7,-3 q4,4 8,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="11" rx="3.5" ry="4" fill="#8a3a2a"/>')
    p.append('<ellipse cx="-20" cy="8" rx="6" ry="3.5" fill="#ff9a8a" opacity="0.6"/><ellipse cx="20" cy="8" rx="6" ry="3.5" fill="#ff9a8a" opacity="0.6"/>')
    if cap:
        p.append('<path d="M-17,-40 Q-16,-62 2,-62 Q18,-60 17,-40 Z" fill="#2f3f8f"/>'
                 '<rect x="-17" y="-44" width="34" height="6" fill="#ffd23f"/>'
                 '<path d="M-17,-38 Q-30,-38 -32,-33 L-12,-36 Z" fill="#1f2a66"/>'
                 f'<path d="{star_path(0, -52, 5)}" fill="#ffd23f"/>')
    return g("".join(p), x, y, s)


def glow_worm(x, y, s=1, mood="happy", flip=False):
    """A little glowing worm, facing right, resting on (x, y). About 70*s long.
    mood: happy | laugh | asleep"""
    ink = "#1f3a1a"
    p = ['<ellipse cx="0" cy="-12" rx="52" ry="30" fill="#c8ff6a" opacity="0.22"/>']
    for i, (bx, r) in enumerate(((-26, 9), (-14, 11), (0, 12))):
        p.append(f'<circle cx="{bx}" cy="-{r}" r="{r}" fill="{"#e8ff7a" if i == 0 else "#a6e05a"}"/>')
    p.append('<circle cx="18" cy="-18" r="15" fill="#a6e05a"/><path d="M14,-32 q-2,-10 -8,-12 M22,-32 q2,-10 8,-12" fill="none" stroke="#6aa83a" stroke-width="2.4" stroke-linecap="round"/>'
             '<circle cx="6" cy="-44" r="3" fill="#e8ff7a"/><circle cx="30" cy="-44" r="3" fill="#e8ff7a"/>')
    if mood == "asleep":
        p.append(f'<path d="M12,-19 q3,3 6,0 M21,-19 q3,3 6,0" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="14" cy="-20" r="2.6" fill="{ink}"/><circle cx="24" cy="-20" r="2.6" fill="{ink}"/>')
        p.append(f'<path d="M13,-12 Q19,{-4 if mood == "laugh" else -8} 25,-12{" Z" if mood == "laugh" else ""}" fill="{"#2a5a1a" if mood == "laugh" else "none"}" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    p.append('<ellipse cx="10" cy="-13" rx="3.5" ry="2" fill="#ff9a8a" opacity="0.6"/><ellipse cx="29" cy="-13" rx="3.5" ry="2" fill="#ff9a8a" opacity="0.6"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def moon_train(x, y, s=1, driver=None, bubbles=("puppy", "pancake", "wings", "heart"), lit=True):
    """The Moonbeam Train: a silver engine (facing right) pulling two carriages.
    (x, y) is the middle of the track under it. About 470*s long.
    driver: svg drawn in the cab window, in train space, around (70, -95).
    bubbles: up to four dream_bubble kinds shown in the carriage windows ("" or None = empty)."""
    silver, shade, trim, gold = "#e3e9f7", "#aab6d6", "#7f8cff", "#ffd23f"
    win = "#fff3c4" if lit else "#3b4470"
    p = []
    # carriages
    for cx in (-200, -60):
        p.append(f'<rect x="{cx-60}" y="-96" width="120" height="74" rx="14" fill="{silver}"/>'
                 f'<rect x="{cx-66}" y="-104" width="132" height="14" rx="7" fill="{trim}"/>'
                 f'<rect x="{cx-60}" y="-36" width="120" height="10" fill="{shade}"/>'
                 f'<rect x="{cx-48}" y="-84" width="40" height="36" rx="8" fill="{win}"/><rect x="{cx+8}" y="-84" width="40" height="36" rx="8" fill="{win}"/>')
    p.append(f'<path d="M-140,-34 L-120,-34 M0,-34 L22,-34" stroke="{shade}" stroke-width="6"/>')
    # engine
    p.append(f'<rect x="20" y="-80" width="190" height="58" rx="26" fill="{silver}"/>'
             f'<rect x="20" y="-150" width="90" height="128" rx="14" fill="{silver}"/>'
             f'<rect x="12" y="-160" width="106" height="16" rx="8" fill="{trim}"/>'
             f'<rect x="38" y="-130" width="56" height="44" rx="10" fill="{win}"/>'
             f'<rect x="150" y="-124" width="26" height="46" rx="6" fill="{shade}"/><rect x="144" y="-132" width="38" height="12" rx="6" fill="{trim}"/>'
             f'<circle cx="208" cy="-52" r="14" fill="{gold}"/><circle cx="208" cy="-52" r="24" fill="{gold}" opacity="0.25"/>'
             f'<path d="M136,-60 a16,16 0 1 0 0,-1 Z" fill="none"/>'
             f'<path d="M128,-66 a14,14 0 1 0 14,-14 a10,10 0 1 1 -14,14 Z" fill="{gold}"/>'
             f'<rect x="20" y="-36" width="190" height="10" fill="{shade}"/>'
             f'<path d="M210,-24 L236,-4 L200,-4 Z" fill="{trim}"/>')
    if driver:
        p.append(driver)
    p.append(f'<rect x="20" y="-90" width="90" height="10" fill="{silver}"/>')  # sill in front of the driver
    # wheels
    for wx in (-236, -164, -96, -24, 50, 110, 170):
        p.append(f'<circle cx="{wx}" cy="-14" r="15" fill="#5a5f8f"/><circle cx="{wx}" cy="-14" r="6" fill="{gold}"/>')
    if bubbles:
        spots = ((-224, -66), (-176, -66), (-84, -66), (-36, -66))
        for (bx, by), kind in zip(spots, bubbles):
            if kind:
                p.append(dream_bubble(bx, by, 15, kind))
    return g("".join(p), x, y, s)


def moon_track(y=520, x1=-20, x2=620, color="#fff3c4"):
    """A glowing moonbeam railway along y."""
    ties = "".join(f'<rect x="{x}" y="{y-2}" width="8" height="16" rx="2" fill="{color}" opacity="0.6"/>' for x in range(x1 + 10, x2, 34))
    return (f'<rect x="{x1}" y="{y-10}" width="{x2-x1}" height="26" fill="{color}" opacity="0.18"/>' + ties
            + f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="5" rx="2" fill="{color}"/>')


def tunnel(x, y, s=1, color="#5a5d9e", dark="#0e1030", rim="#8a8ccc"):
    """A big rocky tunnel mouth in a cloud cliff, base centre at (x, y). About 380*s wide."""
    return g(f'<path d="M-190,0 C-200,-200 -100,-300 0,-300 C110,-300 200,-200 190,0 Z" fill="{color}"/>'
             f'<path d="M-110,0 C-110,-180 110,-180 110,0 Z" fill="{rim}"/>'
             f'<path d="M-92,0 C-92,-158 92,-158 92,0 Z" fill="{dark}"/>'
             + "".join(f'<rect x="{bx}" y="{by}" width="34" height="18" rx="6" fill="{rim}" opacity="0.45"/>'
                       for bx, by in ((-160, -150), (-150, -90), (120, -140), (130, -70), (-60, -250), (30, -240))), x, y, s)


# ---------------------------------------------------------------- sweet porridge (2026-11-30)

def magic_pot(x, y, s=1, cooking=False, overflow=False, mood=None):
    """A little blue enamel magic pot full of porridge, base centre at (x, y). About 160*s wide.
    cooking: bubbles and steam; overflow: porridge spilling down; mood: None | happy | sleepy (a face)."""
    pot, dark, por, por2 = "#3f7be8", "#2f5fc0", "#f6e2b3", "#e8c98a"
    p = [f'<path d="M-50,-4 L-58,8 M50,-4 L58,8 M0,0 L0,10" stroke="{dark}" stroke-width="8" stroke-linecap="round"/>',
         f'<path d="M-92,-80 q-24,4 -20,24 M92,-80 q24,4 20,24" fill="none" stroke="{dark}" stroke-width="9" stroke-linecap="round"/>',
         f'<path d="M-90,-96 C-100,-30 -60,0 0,0 C60,0 100,-30 90,-96 Z" fill="{pot}"/>',
         f'<ellipse cx="0" cy="-96" rx="94" ry="20" fill="{dark}"/>',
         f'<ellipse cx="0" cy="-98" rx="84" ry="15" fill="{por}"/>',
         ''.join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="#ffffff" opacity="0.9"/>' for dx, dy in ((-60, -60), (-30, -30), (20, -50), (55, -26), (64, -70), (-8, -74)))]
    if overflow:
        p.append(f'<path d="M-90,-104 C-110,-120 -60,-150 0,-140 C60,-150 110,-120 90,-104 C96,-70 84,-50 80,-40 C74,-30 70,-60 66,-80 '
                 f'C50,-70 40,-90 30,-90 C24,-60 16,-50 12,-60 C8,-80 -20,-84 -40,-86 C-46,-60 -56,-50 -60,-66 C-66,-84 -80,-90 -84,-80 C-90,-60 -98,-70 -90,-104 Z" fill="{por}"/>'
                 f'<path d="M-60,-130 Q0,-146 60,-130" fill="none" stroke="{por2}" stroke-width="5" stroke-linecap="round"/>')
    if cooking or overflow:
        p.append(''.join(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="{por}" stroke="{por2}" stroke-width="2.5"/>'
                         for bx, by, br in ((-30, -112, 9), (20, -118, 12), (52, -106, 7), (-6, -130, 6)))
                 + '<path d="M-30,-140 q-12,-20 0,-40 q12,-20 0,-40 M20,-150 q-12,-20 0,-40 q12,-20 0,-40" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.55"/>')
    if mood:
        ink = "#1b2a5a"
        if mood == "sleepy":
            p.append(f'<path d="M-30,-50 q8,6 16,0 M14,-50 q8,6 16,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>')
        else:
            p.append(f'<ellipse cx="-22" cy="-52" rx="6" ry="7" fill="{ink}"/><ellipse cx="22" cy="-52" rx="6" ry="7" fill="{ink}"/>'
                     '<circle cx="-20" cy="-55" r="2" fill="#fff"/><circle cx="24" cy="-55" r="2" fill="#fff"/>')
        p.append(f'<path d="M-12,-34 Q0,-24 12,-34" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 '<ellipse cx="-42" cy="-36" rx="9" ry="5" fill="#ff9ec4" opacity="0.8"/><ellipse cx="42" cy="-36" rx="9" ry="5" fill="#ff9ec4" opacity="0.8"/>')
    return g("".join(p), x, y, s)


def porridge_flood(y=440, color="#f6e2b3", shade="#e8c98a"):
    """Sweet porridge filling the picture from y down, with lumpy waves and bubbles."""
    top = f"M0,{y} " + " ".join(f"Q{x + 25},{y - 22 if (x // 50) % 2 else y + 8} {x + 50},{y}" for x in range(0, 600, 50))
    bubbles = "".join(f'<circle cx="{bx}" cy="{y + dy}" r="{r}" fill="{color}" stroke="{shade}" stroke-width="2.5"/>'
                      for bx, dy, r in ((70, 40, 9), (190, 80, 6), (330, 50, 11), (470, 90, 7), (540, 30, 8), (260, 130, 7)))
    return (f'<path d="{top} V600 H0 Z" fill="{color}"/>'
            f'<path d="{top}" fill="none" stroke="{shade}" stroke-width="6" stroke-linecap="round"/>' + bubbles)


def spoon(x, y, s=1, angle=-30, color="#c89058"):
    """A wooden spoon, handle end at (x, y), bowl up. About 120*s long."""
    return g(f'<g transform="rotate({angle})"><rect x="-5" y="-90" width="10" height="90" rx="5" fill="{color}"/>'
             f'<ellipse cx="0" cy="-108" rx="18" ry="24" fill="{color}"/><ellipse cx="0" cy="-110" rx="12" ry="17" fill="#a8774a"/></g>', x, y, s)


# ---------------------------------------------------------------- the magic mango tree (2026-11-30)

def butterfly(x, y, s=1, color="#ffd23f", flip=False):
    """A little golden butterfly, centred at (x, y). About 70*s wide."""
    inner = (f'<circle r="36" fill="{color}" opacity="0.15"/>'
             f'<path d="M0,0 C-10,-34 -40,-34 -34,-6 C-32,4 -12,4 0,0 Z M0,0 C10,-34 40,-34 34,-6 C32,4 12,4 0,0 Z" fill="{color}"/>'
             f'<path d="M0,2 C-8,22 -26,24 -24,10 C-22,4 -10,2 0,2 Z M0,2 C8,22 26,24 24,10 C22,4 10,2 0,2 Z" fill="#ff9a3d"/>'
             '<circle cx="-20" cy="-14" r="4" fill="#ffffff" opacity="0.8"/><circle cx="20" cy="-14" r="4" fill="#ffffff" opacity="0.8"/>'
             '<rect x="-3" y="-14" width="6" height="28" rx="3" fill="#5a3a1a"/>'
             '<path d="M-1,-14 q-6,-12 -12,-14 M1,-14 q6,-12 12,-14" fill="none" stroke="#5a3a1a" stroke-width="2" stroke-linecap="round"/>')
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def mango(x, y, s=1, color="#ffc02e", blush="#ff7a3d", leaf=True):
    """A mango, centred at (x, y). About 34*s tall. color="#9bc94a" for a small sour green one."""
    return g((f'<path d="M2,-16 q14,-10 22,-4 q-10,8 -22,4 Z" fill="#3f9a55"/>' if leaf else "")
             + f'<path d="M0,-16 C16,-16 18,8 6,16 C-6,22 -16,10 -14,-2 C-12,-12 -8,-16 0,-16 Z" fill="{color}"/>'
             + f'<ellipse cx="6" cy="4" rx="7" ry="9" fill="{blush}" opacity="0.35"/><ellipse cx="-6" cy="-6" rx="3" ry="5" fill="#ffffff" opacity="0.45"/>', x, y, s)


def mango_tree(x, y, s=1, mood="happy", fruit="gold"):
    """The magic mango tree with a kind face on its trunk, trunk base at (x, y). About 380*s tall.
    mood: happy | sad (droopy, pale leaves);  fruit: gold | sour (few small green ones) | none"""
    sad = mood == "sad"
    leaf, leaf2 = ("#a8b85a", "#8fa04a") if sad else ("#3f9a55", "#2f8445")
    trunk, ink = "#8a5a36", "#3a2414"
    p = [f'<path d="M-30,0 C-26,-80 -22,-140 -16,-190 L16,-190 C22,-140 26,-80 30,0 Z" fill="{trunk}"/>',
         f'<path d="M-30,0 q-20,4 -34,10 M30,0 q20,4 34,10" stroke="{trunk}" stroke-width="12" stroke-linecap="round"/>']
    blobs = ((0, -290, 96), (-100, -240, 74), (100, -240, 76), (-60, -330, 60), (60, -330, 62), (-130, -180, 50), (130, -180, 52), (0, -210, 70))
    if sad:
        blobs = tuple((bx, by + 26, r * 0.94) for bx, by, r in blobs)
    p.append("".join(f'<circle cx="{bx}" cy="{by}" r="{r:.0f}" fill="{leaf}"/>' for bx, by, r in blobs))
    p.append("".join(f'<ellipse cx="{bx}" cy="{by}" rx="16" ry="7" fill="{leaf2}" transform="rotate({rot} {bx} {by})"/>'
                     for bx, by, rot in ((-80, -280, -20), (40, -300, 30), (110, -220, -40), (-120, -200, 40), (-20, -230, 10), (70, -260, -10))))
    if sad:
        p.append("".join(f'<path d="M{bx},{by} q-4,14 2,24" fill="none" stroke="{leaf2}" stroke-width="6" stroke-linecap="round"/>'
                         for bx, by in ((-150, -150), (-90, -170), (150, -150), (90, -165), (0, -150))))
    spots = ((-70, -250), (-20, -300), (40, -270), (90, -215), (-110, -200), (10, -220), (70, -320), (-60, -330), (130, -260), (-140, -250), (40, -190))
    if fruit == "gold":
        p.append("".join(mango(fx, fy, 1.0) for fx, fy in spots))
    elif fruit == "sour":
        p.append("".join(mango(fx, fy, 0.6, "#9bc94a", "#6a9a2a", leaf=False) for fx, fy in spots[::3]))
    # face on the trunk
    if sad:
        p.append(f'<path d="M-14,-120 q5,4 10,0 M4,-120 q5,4 10,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-8,-98 Q0,-104 8,-98" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    else:
        p.append(f'<path d="M-14,-118 q5,-5 10,0 M4,-118 q5,-5 10,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-9,-104 Q0,-94 9,-104" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 '<ellipse cx="-16" cy="-106" rx="5" ry="3" fill="#ff9a8a" opacity="0.55"/><ellipse cx="16" cy="-106" rx="5" ry="3" fill="#ff9a8a" opacity="0.55"/>')
    return g("".join(p), x, y, s)


def fence(x1, x2, y, h=120, color="#b07a48", dark="#8a5a36"):
    """A tall wooden picket fence from x1 to x2 standing on y."""
    pickets = "".join(f'<path d="M{x},{y} V{y-h+12} L{x+11},{y-h} L{x+22},{y-h+12} V{y} Z" fill="{color}" stroke="{dark}" stroke-width="2"/>'
                      for x in range(int(x1), int(x2) - 18, 30))
    rails = f'<rect x="{x1}" y="{y-h*0.75:.0f}" width="{x2-x1}" height="12" rx="4" fill="{dark}"/><rect x="{x1}" y="{y-h*0.3:.0f}" width="{x2-x1}" height="12" rx="4" fill="{dark}"/>'
    return rails + pickets


# ---------------------------------------------------------------- under the sea (2026-12-01)

def under_sea(gid="sea", floor=500, dark=0.0):
    """Underwater background: blue water with light rays and a sandy floor at y=floor.
    dark (0-1) dims it for night."""
    p = [f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fb6d8"/>'
         f'<stop offset="1" stop-color="#14508a"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#{gid})"/>',
         '<path d="M60,0 L130,0 L260,520 L170,520 Z M300,0 L340,0 L420,520 L360,520 Z M470,0 L530,0 L560,520 L480,520 Z" fill="#ffffff" opacity="0.07"/>',
         f'<path d="M0,{floor} Q150,{floor-24} 300,{floor-6} T600,{floor-14} V600 H0 Z" fill="#e8cf96"/>',
         f'<path d="M0,{floor+30} Q160,{floor+14} 320,{floor+34} T600,{floor+26} V600 H0 Z" fill="#d9bb7c"/>']
    p.append("".join(f'<ellipse cx="{sx}" cy="{floor + sy}" rx="7" ry="3" fill="#c9a866"/>' for sx, sy in ((80, 40), (230, 60), (400, 46), (520, 70), (330, 80))))
    if dark:
        p.append(f'<rect width="{W}" height="{H}" fill="#0a1640" opacity="{dark}"/>')
    return "".join(p)


def seaweed(x, y, s=1, color="#3fae6a", strands=3):
    """A clump of wavy seaweed rooted at (x, y). About 160*s tall."""
    p = []
    for i in range(strands):
        dx = (i - (strands - 1) / 2) * 16
        h = 150 - abs(dx) * 1.5
        p.append(f'<path d="M{dx},0 C{dx-24},{-h*0.25:.0f} {dx+24},{-h*0.45:.0f} {dx},{-h*0.6:.0f} S{dx-22},{-h*0.85:.0f} {dx+4},{-h:.0f}" '
                 f'fill="none" stroke="{color}" stroke-width="12" stroke-linecap="round"/>')
    return g("".join(p), x, y, s)


def coral(x, y, s=1, color="#ff7f8f"):
    """A branching coral rooted at (x, y). About 130*s tall."""
    d = ("M0,0 L0,-60 M0,-60 L-30,-100 M-30,-100 L-40,-130 M-30,-100 L-12,-124 "
         "M0,-60 L28,-92 M28,-92 L24,-126 M28,-92 L52,-110 M0,-30 L-36,-56 M-36,-56 L-50,-80")
    tips = ((-40, -130), (-12, -124), (24, -126), (52, -110), (-50, -80))
    return g(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
             + "".join(f'<circle cx="{tx}" cy="{ty}" r="9" fill="{color}"/>' for tx, ty in tips), x, y, s)


def bubbles(points, color="#e6fbff"):
    """Air bubbles: points is a list of (x, y, r)."""
    return "".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="{color}" fill-opacity="0.25" stroke="{color}" stroke-width="2"/>'
                   f'<circle cx="{bx - r*0.35:.1f}" cy="{by - r*0.35:.1f}" r="{max(1.5, r*0.22):.1f}" fill="#ffffff"/>' for bx, by, r in points)


def pearl(x, y, r=14, glow=True):
    """A shining pearl centred at (x, y)."""
    out = f'<circle cx="{x}" cy="{y}" r="{r*3}" fill="#fff6c8" opacity="0.25"/><circle cx="{x}" cy="{y}" r="{r*1.8:.0f}" fill="#fff6c8" opacity="0.35"/>' if glow else ""
    return out + (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f6f1ff" stroke="#d7cde8" stroke-width="2"/>'
                  f'<circle cx="{x - r*0.35:.1f}" cy="{y - r*0.35:.1f}" r="{r*0.3:.1f}" fill="#ffffff"/>')


def octopus(x, y, s=1, mood="happy", color="#a66be0", arms="down", flip=False):
    """Ollie, a little octopus, tentacle tips at (x, y). About 160*s tall.
    mood: happy | laugh | worried | sad | shy | sly. arms: down | up (two arms waving) | hug."""
    dark, ink = "#7d48b8", "#2a1840"
    p = []
    tips = [(-70, -6), (-50, 4), (-28, 8), (-8, 10), (10, 10), (30, 8), (52, 4), (72, -6)]
    if arms == "up":
        tips[0] = (-96, -120)
        tips[7] = (96, -120)
    elif arms == "hug":
        tips[0] = (-40, -110)
        tips[7] = (40, -110)
    for i, (tx, ty) in enumerate(tips):
        sx = -36 + i * 10.3
        cx, cy = (sx + tx) / 2 + (14 if i % 2 else -14), (-70 + ty) / 2
        p.append(f'<path d="M{sx:.0f},-70 Q{cx:.0f},{cy:.0f} {tx},{ty}" fill="none" stroke="{color}" stroke-width="15" stroke-linecap="round"/>')
        p.append(f'<circle cx="{(sx + tx) / 2 + (6 if i % 2 else -6):.0f}" cy="{(-70 + ty) / 2 + 8:.0f}" r="3" fill="#f3d6ff"/>')
    p.append(f'<ellipse cx="0" cy="-104" rx="52" ry="54" fill="{color}"/>'
             f'<ellipse cx="0" cy="-68" rx="46" ry="16" fill="{color}"/>'
             f'<ellipse cx="-20" cy="-136" rx="12" ry="8" fill="#ffffff" opacity="0.35"/>'
             f'<circle cx="26" cy="-130" r="5" fill="{dark}"/><circle cx="36" cy="-114" r="3.5" fill="{dark}"/>')
    ey = -98
    if mood == "laugh":
        p.append(f'<path d="M-24,{ey} q7,-9 14,0 M10,{ey} q7,-9 14,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14,-80 Q0,-60 14,-80 Z" fill="#7a2a4a"/>')
    elif mood == "shy":
        p.append(f'<path d="M-24,{ey} q7,6 14,0 M10,{ey} q7,6 14,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-6,-78 Q0,-74 6,-78" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    elif mood == "sly":
        p.append(f'<ellipse cx="-17" cy="{ey}" rx="8" ry="5" fill="{ink}"/><ellipse cx="17" cy="{ey}" rx="8" ry="5" fill="{ink}"/>'
                 f'<path d="M-26,{ey-8} L-8,{ey-4} M26,{ey-8} L8,{ey-4}" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-10,-80 Q2,-74 12,-84" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="-17" cy="{ey}" r="11" fill="#fff"/><circle cx="17" cy="{ey}" r="11" fill="#fff"/>'
                 f'<circle cx="-15" cy="{ey+2}" r="6" fill="{ink}"/><circle cx="19" cy="{ey+2}" r="6" fill="{ink}"/>'
                 f'<circle cx="-13" cy="{ey}" r="2" fill="#fff"/><circle cx="21" cy="{ey}" r="2" fill="#fff"/>')
        if mood == "happy":
            p.append(f'<path d="M-10,-80 Q0,-70 10,-80" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
        else:  # worried / sad
            p.append(f'<path d="M-28,{ey-14} L-8,{ey-22} M28,{ey-14} L8,{ey-22}" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                     f'<path d="M-9,-76 Q0,-84 9,-76" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
            if mood == "sad":
                p.append(f'<path d="M-26,{ey+10} q-6,12 0,16 q6,-4 0,-16 Z M26,{ey+10} q-6,12 0,16 q6,-4 0,-16 Z" fill="#9cdcff"/>')
    p.append(f'<ellipse cx="-34" cy="-82" rx="8" ry="5" fill="#ff8ab8" opacity="{0.8 if mood == "shy" else 0.45}"/>'
             f'<ellipse cx="34" cy="-82" rx="8" ry="5" fill="#ff8ab8" opacity="{0.8 if mood == "shy" else 0.45}"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def clam(x, y, s=1, open_=False, mood="asleep", pearl_inside=False):
    """Clammy, a big sleepy clam sitting on the sand at (x, y). About 180*s wide.
    open_=True shows the pearl (if pearl_inside). mood: asleep | laugh | happy."""
    shell, dark, ink = "#c7a8e0", "#9d7fc0", "#3a2450"
    ribs = "".join(f'<path d="M0,-6 L{90*math.cos(a):.0f},{-6 - 60*math.sin(a):.0f}" stroke="{dark}" stroke-width="3"/>'
                   for a in [math.pi * (0.15 + 0.7 * i / 6) for i in range(7)])
    p = []
    if open_:
        p.append(f'<g transform="rotate(-28 -80 -10)"><path d="M-90,-10 Q0,-110 90,-10 Z" fill="{shell}"/>'
                 f'<g transform="translate(0 -4)">{ribs}</g></g>')
        p.append(f'<path d="M-86,-6 Q0,10 86,-6 L80,-2 Q0,26 -80,-2 Z" fill="#ffd2e0"/>')
        if pearl_inside:
            p.append(pearl(10, -20, 16))
    p.append(f'<path d="M-90,-6 Q0,40 90,-6 Q0,10 -90,-6 Z" fill="{dark}"/>'
             f'<path d="M-90,-6 Q-80,24 0,26 Q80,24 90,-6 Q0,6 -90,-6 Z" fill="{shell}"/>')
    if not open_:
        p.append(f'<path d="M-90,-6 Q0,-100 90,-6 Z" fill="{shell}"/>{ribs}'
                 f'<path d="M-90,-6 Q0,6 90,-6" fill="none" stroke="{dark}" stroke-width="4"/>')
        fy = -40
        if mood == "laugh":
            p.append(f'<path d="M-30,{fy} q8,-10 16,0 M14,{fy} q8,-10 16,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                     f'<path d="M-16,{fy+14} Q0,{fy+34} 16,{fy+14} Z" fill="#7a2a4a"/>')
        elif mood == "happy":
            p.append(f'<circle cx="-22" cy="{fy}" r="5" fill="{ink}"/><circle cx="22" cy="{fy}" r="5" fill="{ink}"/>'
                     f'<path d="M-12,{fy+16} Q0,{fy+26} 12,{fy+16}" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
        else:
            p.append(f'<path d="M-30,{fy} q8,7 16,0 M14,{fy} q8,7 16,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                     f'<path d="M-6,{fy+18} q6,4 12,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
        p.append(f'<ellipse cx="-40" cy="{fy+12}" rx="9" ry="5" fill="#ff8ab8" opacity="0.5"/><ellipse cx="40" cy="{fy+12}" rx="9" ry="5" fill="#ff8ab8" opacity="0.5"/>')
    return g("".join(p), x, y, s)


def shell_house(x, y, s=1, color="#ffb37a", lit=True):
    """A spiral-shell house for Coral Town, base centre at (x, y). About 140*s wide."""
    win = "#ffe38a" if lit else "#6d7aa8"
    return g(f'<path d="M-70,0 C-80,-90 -20,-150 30,-130 C80,-110 80,-40 70,0 Z" fill="{color}"/>'
             f'<path d="M-40,-20 C-50,-80 0,-120 30,-100 C56,-82 46,-40 20,-40 C0,-40 -6,-70 14,-74" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.5" stroke-linecap="round"/>'
             f'<rect x="-14" y="-44" width="28" height="44" rx="14" fill="#8a5a3c"/>'
             f'<circle cx="-40" cy="-60" r="11" fill="{win}"/><circle cx="44" cy="-56" r="11" fill="{win}"/>', x, y, s)


def bathtub(x, y, s=1, color="#ffffff", foam=True):
    """A claw-foot bathtub, feet at (x, y). About 340*s wide. Draw Mehar (legs=False) before it."""
    p = [f'<path d="M-170,-150 H170 Q164,-20 120,-20 H-120 Q-164,-20 -170,-150 Z" fill="{color}" stroke="#c9d6ea" stroke-width="4"/>',
         '<rect x="-180" y="-160" width="360" height="18" rx="9" fill="#e6eef8"/>',
         '<path d="M-120,-20 l-14,20 M120,-20 l14,20" stroke="#d4af37" stroke-width="10" stroke-linecap="round"/>']
    if foam:
        p.append(bubbles([(-140, -170, 22), (-104, -178, 26), (-60, -170, 20), (60, -172, 22), (100, -180, 28), (146, -168, 20)]))
        p.append('<path d="M-160,-160 q20,-26 44,-8 q20,-24 46,-4 M60,-160 q22,-26 46,-6 q22,-20 44,0" fill="#ffffff" stroke="#ffffff" stroke-width="20" stroke-linecap="round"/>')
    return g("".join(p), x, y, s)


# ---------------------------------------------------------------- the star bakery (2026-12-01)

def dragon(x, y, s=1, mood="happy", fire=False, flip=False, color="#5cc46a"):
    """Funki, a small chubby dragon sitting and facing right, feet at (x, y). About 200*s wide.
    mood: happy | laugh | sad | sleepy | proud | cross | surprised. fire=True: a puff of warm fire from his snout."""
    dark, belly, ink = "#3f9a55", "#f3e6a0", "#1d3a1a"
    p = [f'<path d="M-50,-30 C-110,-10 -130,-60 -100,-80 C-90,-60 -80,-40 -50,-46 Z" fill="{color}"/>',  # tail
         '<path d="M-100,-80 l-10,-18 l18,6 Z" fill="#ffb74d"/>',
         f'<path d="M-30,-100 C-80,-150 -90,-100 -60,-80 Z" fill="{dark}"/>',  # wing
         f'<ellipse cx="0" cy="-62" rx="62" ry="62" fill="{color}"/>',
         f'<ellipse cx="14" cy="-52" rx="36" ry="44" fill="{belly}"/>',
         ''.join(f'<path d="M{bx},-{by} l{8},-14 l{8},14 Z" fill="#ffb74d"/>' for bx, by in ((-58, 90), (-46, 110), (-28, 122))),
         f'<ellipse cx="-24" cy="-4" rx="22" ry="10" fill="{dark}"/><ellipse cx="36" cy="-4" rx="22" ry="10" fill="{dark}"/>',
         f'<path d="M40,-80 q20,10 10,26" fill="none" stroke="{dark}" stroke-width="12" stroke-linecap="round"/>',
         f'<path d="M30,-170 l-6,-24 l16,14 Z M62,-172 l4,-24 l10,20 Z" fill="#ffb74d"/>',
         f'<circle cx="48" cy="-140" r="40" fill="{color}"/>',
         f'<ellipse cx="86" cy="-128" rx="28" ry="22" fill="{color}"/>',
         f'<circle cx="100" cy="-136" r="3" fill="{ink}"/><circle cx="108" cy="-130" r="3" fill="{ink}"/>']
    ex, ey = 56, -150
    if mood in ("happy", "proud"):
        p.append(f'<circle cx="{ex}" cy="{ey}" r="9" fill="#fff"/><circle cx="{ex+2}" cy="{ey+1}" r="5.5" fill="{ink}"/><circle cx="{ex+4}" cy="{ey-1}" r="1.8" fill="#fff"/>'
                 f'<path d="M70,-116 Q86,{-104 if mood == "proud" else -108} 104,-116" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    elif mood == "laugh":
        p.append(f'<path d="M{ex-9},{ey} q9,-10 18,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M70,-118 Q88,-92 106,-118 Z" fill="#7a2a2a"/>')
    elif mood == "sad":
        p.append(f'<circle cx="{ex}" cy="{ey}" r="9" fill="#fff"/><circle cx="{ex+1}" cy="{ey+3}" r="5" fill="{ink}"/>'
                 f'<path d="M{ex-12},{ey-16} L{ex+10},{ey-10}" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M74,-110 Q88,-118 102,-110" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M{ex-2},{ey+12} q-6,12 0,16 q6,-4 0,-16 Z" fill="#9cdcff"/>')
    elif mood == "cross":
        p.append(f'<circle cx="{ex}" cy="{ey}" r="9" fill="#fff"/><circle cx="{ex+2}" cy="{ey+2}" r="5.5" fill="{ink}"/>'
                 f'<path d="M{ex-12},{ey-10} L{ex+12},{ey-16}" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M74,-112 Q88,-120 104,-112" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 '<circle cx="114" cy="-150" r="7" fill="#c9c9d6" opacity="0.8"/><circle cx="126" cy="-162" r="5" fill="#c9c9d6" opacity="0.6"/>')
    elif mood == "surprised":
        p.append(f'<circle cx="{ex}" cy="{ey}" r="11" fill="#fff"/><circle cx="{ex+2}" cy="{ey}" r="5" fill="{ink}"/><circle cx="{ex+4}" cy="{ey-2}" r="1.8" fill="#fff"/>'
                 f'<path d="M{ex-10},{ey-18} q10,-8 20,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 '<ellipse cx="90" cy="-112" rx="7" ry="9" fill="#7a2a2a"/>')
    else:  # sleepy
        p.append(f'<path d="M{ex-9},{ey} q9,7 18,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="88" cy="-112" rx="6" ry="5" fill="#7a2a2a"/>')
    p.append(f'<ellipse cx="38" cy="-122" rx="9" ry="5" fill="#ff8a8a" opacity="0.6"/>')
    if fire:
        p.append('<path d="M112,-132 C140,-160 170,-150 200,-170 C190,-140 214,-130 230,-128 C210,-118 196,-96 200,-84 C176,-104 150,-100 112,-120 Z" fill="#ff8a3d"/>'
                 '<path d="M116,-128 C140,-146 160,-140 180,-150 C176,-130 190,-122 200,-122 C182,-112 170,-104 172,-96 C156,-108 140,-110 116,-122 Z" fill="#ffd23f"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def chef_hat(x, y, s=1):
    """A tall white baker's hat; (x, y) is the middle of its band (put it on a head)."""
    return g('<path d="M-34,0 V-30 C-60,-34 -60,-76 -30,-74 C-30,-104 10,-110 18,-84 C40,-104 70,-80 52,-58 C66,-44 50,-26 34,-30 V0 Z" fill="#ffffff" stroke="#d6dce8" stroke-width="3"/>'
             '<rect x="-36" y="-14" width="72" height="16" rx="5" fill="#eef2fa" stroke="#d6dce8" stroke-width="3"/>', x, y, s)


def baking_tray(x, y, s=1, stars="gold", n=5):
    """A baking tray, centre of its top edge at (x, y). About 240*s wide.
    stars: gold (baked and shining) | pale (soft, floppy, not ready) | raw | None."""
    p = ['<rect x="-120" y="0" width="240" height="22" rx="6" fill="#8d95a8"/>',
         '<rect x="-128" y="-4" width="256" height="10" rx="5" fill="#b8c0d0"/>']
    fill = {"gold": "#ffd23f", "pale": "#f4ead0", "raw": "#f6e2b3"}.get(stars)
    if fill:
        for i in range(n):
            sx = -96 + i * (192 / max(1, n - 1))
            rot = (i * 17) % 30 - 15
            path = star_path(0, 0, 20, inner=0.5)
            if stars == "pale":
                p.append(f'<g transform="translate({sx:.0f} -10) rotate({rot}) scale(1.1 0.7)"><path d="{path}" fill="{fill}" stroke="#e3d3ac" stroke-width="3" stroke-linejoin="round"/></g>')
            else:
                glow = f'<circle r="26" fill="#fff3c4" opacity="0.4"/>' if stars == "gold" else ""
                p.append(f'<g transform="translate({sx:.0f} -14) rotate({rot})">{glow}<path d="{path}" fill="{fill}" stroke="#f0b52a" stroke-width="3" stroke-linejoin="round"/></g>')
    return g("".join(p), x, y, s)


def hourglass(x, y, s=1, left=0.5):
    """A sand timer standing on (x, y). About 110*s tall. left: share of sand still on top (0-1)."""
    top = 44 * left
    return g('<rect x="-34" y="-110" width="68" height="10" rx="4" fill="#a8774a"/><rect x="-34" y="-10" width="68" height="10" rx="4" fill="#a8774a"/>'
             '<path d="M-26,-100 Q-26,-62 -4,-55 Q-26,-48 -26,-10 H26 Q26,-48 4,-55 Q26,-62 26,-100 Z" fill="#e6f4ff" stroke="#b8d0e6" stroke-width="3"/>'
             f'<path d="M{-22 * left:.0f},{-58 - top:.0f} H{22 * left:.0f} L2,-57 L-2,-57 Z" fill="#ffc94a"/>'
             f'<path d="M-24,-12 Q0,{-14 - 40 * (1 - left):.0f} 24,-12 Z" fill="#ffc94a"/>'
             + ('<path d="M0,-55 V-16" stroke="#ffc94a" stroke-width="2"/>' if 0 < left < 1 else ""), x, y, s)


def shooting_star(x, y, s=1, angle=-25, color="#ffe680"):
    """A shooting star with a glittering tail, head at (x, y), flying right-up by default."""
    return g(f'<g transform="rotate({angle})"><path d="M0,-8 L-160,-2 L-160,2 L0,8 Z" fill="{color}" opacity="0.45"/>'
             f'<path d="M0,-4 L-100,0 L0,4 Z" fill="#ffffff" opacity="0.7"/>'
             + "".join(f'<circle cx="{-30 - i*26}" cy="{(-1)**i * 10}" r="{3 - i*0.4:.1f}" fill="#ffffff"/>' for i in range(5))
             + f'<path d="{star_path(0, 0, 20, inner=0.5)}" fill="{color}" stroke="{color}" stroke-width="4" stroke-linejoin="round"/></g>', x, y, s)


# ---------------------------------------------------------------- Tenali Raman's garden (2026-12-01)

def man(x, y, s=1, mood="happy", arms="down", turban="#e8a33a", top="#fff6e0", dhoti="#ffffff",
        sash="#d42f3c", skin="#c98e64", mustache=True, tilak=False, beard=False):
    """A friendly grown-up man in a turban, kurta and dhoti, facing us, feet at (x, y).
    About 300*s tall. mood: happy | wink | laugh | sly | surprised | tired | shy.
    arms: down | wave | point | pull (both hands up on a rope) | hold (both hands in front) | hips."""
    ink, shade = "#2a1810", "#a8744e"
    p = [f'<path d="M-46,-110 L-54,-8 L54,-8 L46,-110 Z" fill="{dhoti}" stroke="#e3d9c8" stroke-width="2"/>',
         f'<path d="M0,-108 L-6,-10 M-24,-96 L-30,-12 M22,-96 L28,-12" stroke="#e3d9c8" stroke-width="3"/>',
         f'<ellipse cx="-26" cy="-4" rx="20" ry="8" fill="{shade}"/><ellipse cx="26" cy="-4" rx="20" ry="8" fill="{shade}"/>']
    p.append(f'<path d="M-46,-200 Q0,-214 46,-200 L54,-100 Q0,-90 -54,-100 Z" fill="{top}" stroke="#e3d9c8" stroke-width="2"/>'
             f'<path d="M-40,-200 L40,-110" stroke="{sash}" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M-12,-206 Q0,-196 12,-206" fill="none" stroke="#e3d9c8" stroke-width="3"/>')
    hands = {"down": ((-64, -110), (64, -110)), "wave": ((-64, -110), (80, -250)), "point": ((-64, -110), (110, -190)),
             "pull": ((-84, -284), (-64, -238)), "hold": ((-44, -150), (44, -150)), "hips": ((-62, -130), (62, -130))}[arms]
    shoulders = ((-44, -196), (44, -196))
    for (sx, sy), (hx, hy) in zip(shoulders, hands):
        if arms == "hips":
            ex = sx + (-30 if sx < 0 else 30)
            p.append(f'<path d="M{sx},{sy} L{ex},{-160} L{hx*0.7:.0f},{hy}" fill="none" stroke="{top}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>')
            p.append(f'<circle cx="{hx*0.7:.0f}" cy="{hy}" r="11" fill="{skin}"/>')
        else:
            p.append(f'<path d="M{sx},{sy} L{hx},{hy}" stroke="{top}" stroke-width="22" stroke-linecap="round"/>'
                     f'<circle cx="{hx}" cy="{hy}" r="11" fill="{skin}"/>')
    p.append(f'<rect x="-10" y="-220" width="20" height="18" fill="{skin}"/>'
             f'<ellipse cx="-34" cy="-246" rx="7" ry="10" fill="{skin}"/><ellipse cx="34" cy="-246" rx="7" ry="10" fill="{skin}"/>'
             f'<ellipse cx="0" cy="-246" rx="34" ry="38" fill="{skin}"/>')
    if beard:
        p.append(f'<path d="M-32,-244 Q-30,-196 0,-192 Q30,-196 32,-244 Q20,-222 0,-222 Q-20,-222 -32,-244 Z" fill="#3a2a20"/>')
    p.append(f'<path d="M-38,-262 Q-40,-300 0,-304 Q40,-300 38,-262 Q0,-276 -38,-262 Z" fill="{turban}"/>'
             f'<path d="M-36,-272 Q0,-290 36,-276 M-30,-288 Q4,-300 30,-288" fill="none" stroke="#00000022" stroke-width="4"/>'
             f'<circle cx="0" cy="-278" r="6" fill="#ffd23f"/>')
    if tilak:
        p.append('<path d="M-6,-274 L-4,-258 Q0,-254 4,-258 L6,-274" fill="none" stroke="#ffffff" stroke-width="3"/>'
                 '<path d="M0,-272 V-258" stroke="#d42f3c" stroke-width="3" stroke-linecap="round"/>')
    ey = -248
    if mood in ("happy", "surprised", "tired"):
        r = 5 if mood == "surprised" else 4
        p.append(f'<circle cx="-13" cy="{ey}" r="{r}" fill="{ink}"/><circle cx="13" cy="{ey}" r="{r}" fill="{ink}"/>')
        if mood == "tired":
            p.append(f'<path d="M-20,{ey-3} H-6 M6,{ey-3} H20" stroke="{skin}" stroke-width="6"/>'
                     f'<path d="M-20,{ey-2} H-6 M6,{ey-2} H20" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
                     '<path d="M40,-268 q-5,10 0,14 q5,-4 0,-14 Z M46,-244 q-4,8 0,11 q4,-3 0,-11 Z" fill="#9cc7ff"/>')
    elif mood == "wink":
        p.append(f'<circle cx="-13" cy="{ey}" r="4" fill="{ink}"/><path d="M7,{ey} q6,-6 12,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    elif mood == "sly":
        p.append(f'<path d="M-19,{ey} h12 M7,{ey} h12" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-20,{ey-8} L-6,{ey-5} M20,{ey-8} L6,{ey-5}" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    else:  # laugh / shy: closed happy eyes
        p.append(f'<path d="M-19,{ey+1} q6,-7 12,0 M7,{ey+1} q6,-7 12,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    if mood != "sly":
        p.append(f'<path d="M-20,{ey-12} q7,-4 14,0 M6,{ey-12} q7,-4 14,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    if mood == "laugh":
        p.append('<path d="M-12,-230 Q0,-210 12,-230 Z" fill="#7a2a2a"/>')
    elif mood == "surprised":
        p.append('<ellipse cx="0" cy="-226" rx="6" ry="7" fill="#7a2a2a"/>')
    elif mood == "sly":
        p.append(f'<path d="M-8,-228 Q4,-224 12,-232" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    elif mood == "tired":
        p.append(f'<path d="M-8,-226 Q0,-230 8,-226" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    else:
        p.append(f'<path d="M-9,-230 Q0,-221 9,-230" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    if mustache:
        p.append(f'<path d="M0,-236 C-8,-242 -22,-240 -26,-230 C-18,-234 -8,-232 0,-234 C8,-232 18,-234 26,-230 C22,-240 8,-242 0,-236 Z" fill="{ink}"/>')
    p.append(f'<path d="M-2,-246 q4,6 0,10" fill="none" stroke="{shade}" stroke-width="2.4" stroke-linecap="round"/>'
             f'<ellipse cx="-22" cy="-232" rx="6" ry="3.5" fill="#e0705a" opacity="{0.75 if mood == "shy" else 0.35}"/>'
             f'<ellipse cx="22" cy="-232" rx="6" ry="3.5" fill="#e0705a" opacity="{0.75 if mood == "shy" else 0.35}"/>')
    return g("".join(p), x, y, s)


def tenali(x, y, s=1, mood="happy", arms="down"):
    """Tenali Raman, the clever, cheerful poet of the king's court (see man())."""
    return man(x, y, s, mood=mood, arms=arms, turban="#f0c24a", top="#fff6e0", dhoti="#ffffff",
               sash="#d42f3c", skin="#c98e64", mustache=True, tilak=True)


def chest(x, y, s=1, open_=False, stones=False, note=False, wet=False):
    """A wooden treasure chest, base centre at (x, y). About 150*s wide.
    open_ shows what is inside: stones=True grey stones; note=True a little paper note."""
    wood, dark, band = "#9a6236", "#6e4224", "#c9a64a"
    p = []
    if open_:
        p.append(f'<path d="M-72,-80 L-60,-140 H60 L72,-80 Z" fill="{dark}"/>'
                 f'<path d="M-64,-86 L-54,-132 H54 L64,-86 Z" fill="{wood}"/>')
        if stones:
            p.append("".join(f'<ellipse cx="{sx}" cy="{sy}" rx="{rx}" ry="{rx*0.7:.0f}" fill="{c}"/>'
                             for sx, sy, rx, c in ((-44, -84, 20, "#8d8a86"), (-10, -90, 24, "#a8a49e"), (28, -86, 20, "#7a7772"), (52, -82, 14, "#9c9893"), (8, -78, 16, "#8d8a86"))))
        if note:
            p.append('<g transform="rotate(-12 10 -110)"><rect x="-18" y="-130" width="56" height="40" rx="3" fill="#fffaf0" stroke="#d8cdb6" stroke-width="2"/>'
                     '<path d="M-10,-118 H28 M-10,-108 H24 M-10,-98 H16" stroke="#8a7a66" stroke-width="2.4"/></g>')
    p.append(f'<rect x="-72" y="-80" width="144" height="80" rx="6" fill="{wood}" stroke="{dark}" stroke-width="3"/>'
             f'<rect x="-50" y="-80" width="12" height="80" fill="{band}"/><rect x="38" y="-80" width="12" height="80" fill="{band}"/>')
    if not open_:
        p.append(f'<path d="M-72,-80 Q-72,-124 0,-126 Q72,-124 72,-80 Z" fill="{wood}" stroke="{dark}" stroke-width="3"/>'
                 f'<path d="M-50,-80 Q-50,-118 -44,-121 M50,-80 Q50,-118 44,-121" stroke="{band}" stroke-width="12" fill="none"/>'
                 f'<rect x="-10" y="-90" width="20" height="24" rx="3" fill="{band}"/><circle cx="0" cy="-80" r="3" fill="{dark}"/>')
    if wet:
        p.append('<path d="M-60,0 q-4,10 0,14 q4,-4 0,-14 Z M20,0 q-4,10 0,14 q4,-4 0,-14 Z M66,-20 q-4,10 0,14 q4,-4 0,-14 Z" fill="#7fc0ee"/>')
    return g("".join(p), x, y, s)


def bucket(x, y, s=1, water=True, tip=False):
    """A wooden bucket on a rope, base centre at (x, y). About 60*s wide. tip=True tilts it to pour."""
    inner = ('<path d="M-30,-56 L-24,0 H24 L30,-56 Z" fill="#a8774a" stroke="#6e4224" stroke-width="3"/>'
             '<path d="M-28,-40 H28 M-26,-16 H26" stroke="#6e4224" stroke-width="4"/>'
             '<path d="M-30,-56 Q0,-96 30,-56" fill="none" stroke="#5a4a3a" stroke-width="3"/>'
             + ('<ellipse cx="0" cy="-56" rx="29" ry="7" fill="#5aa8e0"/>' if water else ""))
    if tip:
        inner = (f'<g transform="rotate(70 0 -28)">{inner}</g>'
                 '<path d="M30,-30 C60,-30 70,0 76,40 L56,40 C52,10 44,-6 26,-12 Z" fill="#7fc0ee" opacity="0.85"/>')
    return g(inner, x, y, s)


def plant(x, y, s=1, wilted=False, bloom="#ff7fb6"):
    """A garden plant in the ground at (x, y). About 110*s tall. wilted=True: droopy and dry."""
    leaf = "#b5a24a" if wilted else "#3f9a55"
    if wilted:
        return g(f'<path d="M0,0 C0,-50 10,-80 34,-70" fill="none" stroke="{leaf}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M0,-30 q-24,-4 -30,14 M2,-50 q22,-10 30,8" fill="none" stroke="{leaf}" stroke-width="8" stroke-linecap="round"/>'
                 f'<circle cx="36" cy="-64" r="9" fill="#b88a7a"/>', x, y, s)
    return g(f'<path d="M0,0 V-90" stroke="{leaf}" stroke-width="5"/>'
             f'<ellipse cx="-18" cy="-30" rx="18" ry="8" fill="{leaf}" transform="rotate(-25 -18 -30)"/>'
             f'<ellipse cx="18" cy="-50" rx="18" ry="8" fill="{leaf}" transform="rotate(25 18 -50)"/>'
             + "".join(f'<circle cx="{10*math.cos(a):.1f}" cy="{-96 + 10*math.sin(a):.1f}" r="10" fill="{bloom}"/>' for a in [i * math.pi * 2 / 6 for i in range(6)])
             + '<circle cx="0" cy="-96" r="7" fill="#ffd23f"/>', x, y, s)


# ---------------------------------------------------------------- night garden, frog king, cloud village (2026-12-02)

def hedgehog(x, y, s=1, mood="happy", flip=False):
    """Prickles the hedgehog, facing right, feet at (x, y). About 120*s long.
    mood: happy | scared (spikes up, shaking) | laugh"""
    spike, body, face, ink = "#6b4a32", "#8a6446", "#f0d3a8", "#2a1810"
    up = 1.25 if mood == "scared" else 1.0
    spikes = []
    for i in range(13):   # spikes fan out along the back of the body ellipse (centre (-6, -26), 52 x 30)
        a = math.pi * (1.02 - i * 0.052)
        bx, by = -6 + 50 * math.cos(a), -26 - 28 * abs(math.sin(a))
        L = (20 + 6 * math.sin(i / 12 * math.pi)) * up
        tx, ty = bx + L * math.cos(a), by - L * abs(math.sin(a)) - 4
        nx, ny = 7 * math.sin(a), 7 * math.cos(a)
        spikes.append(f'<path d="M{bx - nx:.1f},{by - ny:.1f} L{tx:.1f},{ty:.1f} L{bx + nx:.1f},{by + ny:.1f} Z" fill="{spike}"/>')
    spikes = "".join(spikes)
    p = [spikes,
         f'<ellipse cx="-6" cy="-26" rx="52" ry="30" fill="{body}"/>',
         f'<path d="M20,-40 C44,-44 62,-26 70,-14 C54,-4 30,-4 18,-10 Z" fill="{face}"/>',
         f'<circle cx="70" cy="-14" r="6" fill="{ink}"/>',
         f'<ellipse cx="20" cy="-42" rx="8" ry="7" fill="{face}"/>',
         f'<ellipse cx="-30" cy="-2" rx="9" ry="5" fill="{face}"/><ellipse cx="14" cy="-2" rx="9" ry="5" fill="{face}"/>',
         f'<ellipse cx="38" cy="-14" rx="5" ry="3" fill="#ff8a8a" opacity="0.7"/>']
    if mood == "scared":
        p.append(f'<circle cx="44" cy="-26" r="5" fill="#ffffff"/><circle cx="45" cy="-26" r="2.6" fill="{ink}"/>'
                 f'<path d="M50,-10 q4,-3 8,0" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>'
                 f'<path d="M-66,-30 l-8,-4 M-68,-18 l-9,0 M-64,-6 l-8,4" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>')
    elif mood == "laugh":
        p.append(f'<path d="M39,-28 q5,-5 10,0" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
                 f'<path d="M46,-12 Q54,-2 62,-12 Z" fill="{ink}"/>')
    else:
        p.append(f'<circle cx="44" cy="-26" r="3.6" fill="{ink}"/><circle cx="45" cy="-27.4" r="1.2" fill="#fff"/>'
                 f'<path d="M48,-10 q6,4 12,-1" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def castle(x, y, s=1, wall="#f6d6e8", roof="#8a6fd8", lit=True, door=True):
    """A fairy-tale castle, base centre at (x, y). About 420*s wide, 380*s tall."""
    win = "#ffe38a" if lit else "#6d7aa8"
    edge = "#d8b2cc"
    p = []
    for tx, tw, th in ((-170, 70, 250), (170, 70, 250)):
        p.append(f'<rect x="{tx - tw/2}" y="{-th}" width="{tw}" height="{th}" fill="{wall}" stroke="{edge}" stroke-width="3"/>'
                 f'<path d="M{tx - tw/2 - 10},{-th} L{tx},{-th - 90} L{tx + tw/2 + 10},{-th} Z" fill="{roof}"/>'
                 f'<path d="M{tx},{-th - 90} v-34" stroke="#8a6a4a" stroke-width="3"/><path d="M{tx},{-th - 124} l28,8 l-28,8 Z" fill="#ef5350"/>'
                 f'<rect x="{tx - 12}" y="{-th + 50}" width="24" height="36" rx="12" fill="{win}"/>')
    p.append(f'<rect x="-140" y="-200" width="280" height="200" fill="{wall}" stroke="{edge}" stroke-width="3"/>')
    p.append("".join(f'<rect x="{-140 + i*40}" y="-222" width="24" height="24" fill="{wall}" stroke="{edge}" stroke-width="3"/>' for i in range(8)))
    p.append(f'<rect x="-40" y="-330" width="80" height="140" fill="{wall}" stroke="{edge}" stroke-width="3"/>'
             f'<path d="M-52,-330 L0,-420 L52,-330 Z" fill="{roof}"/>'
             f'<path d="M0,-420 v-30" stroke="#8a6a4a" stroke-width="3"/><path d="M0,-450 l26,7 l-26,7 Z" fill="#ffd23f"/>'
             f'<circle cx="0" cy="-280" r="18" fill="{win}"/>')
    for wx in (-100, 70):
        p.append(f'<rect x="{wx}" y="-160" width="30" height="44" rx="15" fill="{win}"/>')
    if door:
        p.append('<path d="M-36,0 V-70 A36,36 0 0 1 36,-70 V0 Z" fill="#8a5a3c"/><circle cx="22" cy="-36" r="4" fill="#ffd23f"/>')
    return g("".join(p), x, y, s)


def golden_ball(x, y, r=22, glow=True):
    """A shiny golden ball centred at (x, y)."""
    return ((f'<circle cx="{x}" cy="{y}" r="{r*1.8:.0f}" fill="#ffe680" opacity="0.25"/>' if glow else "")
            + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffc23a" stroke="#d49a12" stroke-width="{max(1.5, r*0.08):.1f}"/>'
            + f'<path d="M{x - r},{y} Q{x},{y + r*0.5:.1f} {x + r},{y}" fill="none" stroke="#d49a12" stroke-width="{max(1.5, r*0.1):.1f}"/>'
            + f'<ellipse cx="{x - r*0.35:.1f}" cy="{y - r*0.4:.1f}" rx="{r*0.3:.1f}" ry="{r*0.18:.1f}" fill="#fff6c8" transform="rotate(-30 {x - r*0.35:.1f} {y - r*0.4:.1f})"/>')


def kite(x, y, s=1, color="#ffd23f", trim="#ef5350", string=None):
    """A diamond kite centred at (x, y) with a bow tail. About 110*s tall.
    string=(x2, y2): draws the kite string down to that point (in picture space)."""
    out = ""
    if string:
        out += f'<path d="M{x},{y + 40*s:.0f} Q{(x + string[0]) / 2 + 40:.0f},{(y + string[1]) / 2:.0f} {string[0]},{string[1]}" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.9"/>'
    inner = (f'<path d="M0,-60 L44,0 L0,60 L-44,0 Z" fill="{color}" stroke="{trim}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M0,-60 V60 M-44,0 H44" stroke="{trim}" stroke-width="3"/>'
             '<path d="M0,60 q-20,20 0,40 q20,20 0,40" fill="none" stroke="#ffffff" stroke-width="2.5"/>'
             + "".join(f'<path d="M-10,{86 + i*28} l10,6 l10,-6 l-10,-6 Z" fill="{c}"/>' for i, c in enumerate(("#ef5350", "#3f7be8", "#4cbf6b"))))
    return out + g(inner, x, y, s)


def raindrop(x, y, r=8, color="#7fc0ee"):
    return (f'<path d="M{x},{y - r*1.6:.1f} C{x + r*0.4:.1f},{y - r*0.8:.1f} {x + r},{y - r*0.2:.1f} {x + r},{y + r*0.3:.1f} '
            f'A{r},{r} 0 0 1 {x - r},{y + r*0.3:.1f} C{x - r},{y - r*0.2:.1f} {x - r*0.4:.1f},{y - r*0.8:.1f} {x},{y - r*1.6:.1f} Z" fill="{color}"/>'
            f'<ellipse cx="{x - r*0.35:.1f}" cy="{y:.1f}" rx="{r*0.2:.1f}" ry="{r*0.35:.1f}" fill="#ffffff" opacity="0.7"/>')


def rain(points, r=7, color="#7fc0ee"):
    return "".join(raindrop(px, py, r, color) for px, py in points)


def drop_jar(x, y, s=1, full=True, lid=True, glow=True):
    """A big glass jar packed with shiny raindrops, base centre at (x, y). About 120*s wide, 160*s tall."""
    drops = ""
    if full:
        drops = "".join(raindrop(dx, dy, 9, "#8fd0ff") for dx, dy in
                        ((-32, -20), (-8, -24), (18, -20), (38, -26), (-24, -52), (2, -56), (28, -54), (-36, -84),
                         (-10, -88), (16, -86), (36, -94), (-20, -116), (8, -118)))
    inner = ((f'<ellipse cx="0" cy="-70" rx="90" ry="100" fill="#bfe6ff" opacity="0.22"/>' if glow and full else "")
             + '<path d="M-48,-130 Q-60,-120 -60,-100 V-10 Q-60,0 -48,0 H48 Q60,0 60,-10 V-100 Q60,-120 48,-130 Z" fill="#e6f6ff" fill-opacity="0.45" stroke="#bfe0f4" stroke-width="4"/>'
             + drops
             + '<path d="M-42,-110 V-30" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.7"/>'
             + ('<rect x="-50" y="-148" width="100" height="22" rx="6" fill="#c0504a"/><rect x="-50" y="-140" width="100" height="5" fill="#9e3a36"/>' if lid else ""))
    return g(inner, x, y, s)


def puff_cloud(x, y, s=1, mood="happy", color="#ffffff", shade="#dfe8f7", blush="#ff8fb1", cid="pc"):
    """A friendly white cloud person (the cloud village folk), centred at (x, y). About 200*s wide.
    mood: happy | laugh | sad | worried | shy | surprised | sleepy | sorry"""
    blobs = [(-62, 10, 38), (-28, -22, 46), (26, -20, 44), (64, 12, 36), (0, 22, 46), (-36, 30, 32), (40, 30, 32)]
    shape = "".join(f'<circle cx="{bx}" cy="{by}" r="{r}"/>' for bx, by, r in blobs)
    ink = "#3a3560"
    p = [f'<defs><clipPath id="{cid}">{shape}</clipPath></defs><g fill="{color}">{shape}</g>',
         f'<g clip-path="url(#{cid})"><ellipse cx="0" cy="70" rx="130" ry="34" fill="{shade}"/></g>']
    if mood in ("happy", "laugh", "shy", "sleepy"):
        p.append(f'<path d="M-30,-2 q8,-8 16,0 M14,-2 q8,-8 16,0" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="-22" cy="-2" r="5" fill="{ink}"/><circle cx="22" cy="-2" r="5" fill="{ink}"/>'
                 f'<circle cx="-20.5" cy="-3.5" r="1.6" fill="#fff"/><circle cx="23.5" cy="-3.5" r="1.6" fill="#fff"/>')
    if mood in ("sad", "worried", "sorry"):
        p.append(f'<path d="M-30,-16 l14,5 M30,-16 l-14,5" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-10,22 q10,-8 20,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
        if mood == "sad":
            p.append(raindrop(-26, 16, 5, "#7fb3ff"))
    elif mood == "laugh":
        p.append(f'<path d="M-14,12 Q0,36 14,12 Z" fill="{ink}"/><ellipse cx="0" cy="24" rx="5" ry="3" fill="#ff8d8d"/>')
    elif mood == "surprised":
        p.append(f'<ellipse cx="0" cy="18" rx="7" ry="9" fill="{ink}"/>')
    elif mood == "sleepy":
        p.append(f'<path d="M-6,18 q6,4 12,0" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    else:
        p.append(f'<path d="M-12,14 Q0,26 12,14" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    cheek_op = 0.9 if mood == "shy" else 0.6
    p.append(f'<ellipse cx="-40" cy="12" rx="9" ry="5.5" fill="{blush}" opacity="{cheek_op}"/><ellipse cx="40" cy="12" rx="9" ry="5.5" fill="{blush}" opacity="{cheek_op}"/>')
    return g("".join(p), x, y, s)


def peacock(x, y, s=1, dance=False, flip=False, mood="happy"):
    """A peacock, facing right, feet at (x, y). About 150*s tall. dance=True fans the tail. mood: happy | sad"""
    blue, green, ink = "#2a6fd6", "#2f9a7a", "#1a2440"
    p = []
    if dance:
        for i in range(11):
            a = math.pi + (i / 10) * math.pi
            ex, ey = -10 + 120 * math.cos(a), -70 + 120 * math.sin(a)
            p.append(f'<path d="M-10,-60 L{ex:.0f},{ey:.0f}" stroke="{green}" stroke-width="16" stroke-linecap="round"/>'
                     f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="14" fill="{green}"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="9" fill="#ffd23f"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="5" fill="{blue}"/>')
    else:
        p.append(f'<path d="M-20,-30 C-80,-20 -120,0 -130,4 C-100,-6 -60,-6 -20,-12 Z" fill="{green}"/>'
                 + "".join(f'<circle cx="{-60 - i*22}" cy="{-12 + i*4}" r="6" fill="#ffd23f"/>' for i in range(3)))
    p.append(f'<path d="M-6,0 v-16 M8,0 v-16" stroke="#9a7a5a" stroke-width="4" stroke-linecap="round"/>'
             f'<ellipse cx="0" cy="-40" rx="30" ry="26" fill="{blue}"/>'
             f'<path d="M10,-56 C16,-80 20,-96 26,-104" stroke="{blue}" stroke-width="14" stroke-linecap="round" fill="none"/>'
             f'<circle cx="28" cy="-108" r="13" fill="{blue}"/>'
             f'<path d="M38,-108 l14,4 l-14,4 Z" fill="#e0b060"/>'
             + "".join(f'<path d="M26,-120 l{dx},-18" stroke="{blue}" stroke-width="2"/><circle cx="{26 + dx}" cy="-139" r="3.5" fill="{blue}"/>' for dx in (-6, 0, 6))
             + f'<path d="M24,-108 q6,4 12,0" fill="none" stroke="#ffffff" stroke-width="3"/>')
    if mood == "sad":
        p.append(f'<path d="M28,-112 q3,4 6,0" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="31" cy="-111" r="3" fill="{ink}"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def cloud_land(y=470, color="#ffffff", shade="#e3ecfa", gid="cloudland"):
    """The soft, bumpy cloud ground of the cloud village, top at about y."""
    bumps = "".join(f'<circle cx="{i*75}" cy="{y + (i % 2)*14}" r="{58 + (i % 3)*8}"/>' for i in range(10))
    return (f'<g fill="{shade}">' + "".join(f'<circle cx="{i*75 + 36}" cy="{y + 30}" r="60"/>' for i in range(9)) + '</g>'
            + f'<g fill="{color}">{bumps}</g><rect y="{y + 40}" width="{W}" height="{H}" fill="{color}"/>')


def cloud_house(x, y, s=1, roof="#9fd6ff", lit=True):
    """A round puffy cloud cottage, base centre at (x, y). About 130*s wide."""
    win = "#ffe38a" if lit else "#c9d6ea"
    shape = ('<circle cx="-36" cy="-40" r="40"/><circle cx="36" cy="-40" r="40"/><circle cx="0" cy="-70" r="50"/>'
             '<rect x="-70" y="-50" width="140" height="50"/>')
    return g(f'<g fill="#ffffff" stroke="#c9d6ea" stroke-width="8">{shape}</g><g fill="#ffffff">{shape}</g>'
             f'<path d="M-50,-104 Q0,-150 50,-104 Q0,-118 -50,-104 Z" fill="{roof}"/>'
             '<path d="M-16,0 V-34 A16,16 0 0 1 16,-34 V0 Z" fill="#c9b6f0"/>'
             f'<circle cx="-40" cy="-56" r="11" fill="{win}"/><circle cx="40" cy="-56" r="11" fill="{win}"/>', x, y, s)


# --- added 2026-12-03: the whispering library, the north wind and the sun, the jungle fair swing ---

def _tiny_face(cx, cy, mood="happy", ink="#2c2250", r=1.0):
    """Two dot eyes and a mouth for small talking things (books, a swing seat)."""
    ex = 7 * r
    if mood in ("asleep", "sleepy"):
        eyes = "".join(f'<path d="M{cx + sx*ex - 4*r:.1f},{cy:.1f} q{4*r:.1f},{4*r:.1f} {8*r:.1f},0" fill="none" stroke="{ink}" stroke-width="{2*r:.1f}" stroke-linecap="round"/>' for sx in (-1, 1))
    elif mood == "cross":
        eyes = "".join(f'<circle cx="{cx + sx*ex:.1f}" cy="{cy:.1f}" r="{2.6*r:.1f}" fill="{ink}"/>'
                       f'<path d="M{cx + sx*(ex + 5*r):.1f},{cy - 7*r:.1f} L{cx + sx*(ex - 4*r):.1f},{cy - 4*r:.1f}" stroke="{ink}" stroke-width="{2*r:.1f}" stroke-linecap="round"/>' for sx in (-1, 1))
    else:
        big = 3.4 if mood == "surprised" else 2.6
        eyes = "".join(f'<circle cx="{cx + sx*ex:.1f}" cy="{cy:.1f}" r="{big*r:.1f}" fill="{ink}"/>' for sx in (-1, 1))
    my = cy + 8 * r
    if mood == "surprised":
        mouth = f'<ellipse cx="{cx}" cy="{my + r:.1f}" rx="{3*r:.1f}" ry="{4*r:.1f}" fill="{ink}"/>'
    elif mood in ("cross", "sad"):
        mouth = f'<path d="M{cx - 6*r:.1f},{my + 3*r:.1f} Q{cx},{my - 3*r:.1f} {cx + 6*r:.1f},{my + 3*r:.1f}" fill="none" stroke="{ink}" stroke-width="{2*r:.1f}" stroke-linecap="round"/>'
    elif mood == "laugh":
        mouth = f'<path d="M{cx - 7*r:.1f},{my - r:.1f} Q{cx},{my + 10*r:.1f} {cx + 7*r:.1f},{my - r:.1f} Z" fill="{ink}"/>'
    elif mood in ("asleep", "sleepy"):
        mouth = f'<circle cx="{cx}" cy="{my + r:.1f}" r="{2*r:.1f}" fill="{ink}"/>'
    else:
        mouth = f'<path d="M{cx - 6*r:.1f},{my - r:.1f} Q{cx},{my + 6*r:.1f} {cx + 6*r:.1f},{my - r:.1f}" fill="none" stroke="{ink}" stroke-width="{2*r:.1f}" stroke-linecap="round"/>'
    cheeks = "" if mood in ("cross", "sad") else "".join(
        f'<circle cx="{cx + sx*(ex + 6*r):.1f}" cy="{cy + 6*r:.1f}" r="{3*r:.1f}" fill="#ff8fb1" opacity="0.6"/>' for sx in (-1, 1))
    return eyes + mouth + cheeks


def book(x, y, s=1, color="#e2445c", mood="happy", open_=False, flap=False):
    """A talking library book. Closed: standing upright, bottom centre at (x, y), about 50*s
    wide and 90*s tall, with a little face on its spine. open_=True: a book flying with its
    pages spread like wings, centred at (x, y), about 120*s wide (flap=True lifts the pages).
    mood: happy | laugh | surprised | sad | cross | asleep | None (no face)."""
    if open_:
        lift = -26 if flap else -10
        p = (f'<path d="M0,0 C-20,{lift - 6} -44,{lift - 4} -60,{lift + 4} L-56,22 C-40,14 -20,14 0,24 Z" fill="{color}"/>'
             f'<path d="M0,0 C20,{lift - 6} 44,{lift - 4} 60,{lift + 4} L56,22 C40,14 20,14 0,24 Z" fill="{color}"/>'
             f'<path d="M0,-4 C-18,{lift - 8} -40,{lift - 6} -54,{lift} L-52,16 C-36,10 -18,10 0,18 Z" fill="#fffaf0"/>'
             f'<path d="M0,-4 C18,{lift - 8} 40,{lift - 6} 54,{lift} L52,16 C36,10 18,10 0,18 Z" fill="#fffaf0"/>'
             + "".join(f'<path d="M{sx*10},{lift + 12 + i*8} q{sx*16},-4 {sx*34},0" fill="none" stroke="#c9bfae" stroke-width="2"/>' for sx in (-1, 1) for i in range(3))
             + '<path d="M0,-4 V18" stroke="#c9bfae" stroke-width="2"/>')
        return g(p, x, y, s)
    p = (f'<rect x="-25" y="-90" width="50" height="90" rx="5" fill="{color}"/>'
         '<rect x="-25" y="-90" width="50" height="90" rx="5" fill="#000000" opacity="0.08"/>'
         f'<rect x="-21" y="-86" width="42" height="82" rx="3" fill="{color}"/>'
         '<rect x="-21" y="-78" width="42" height="5" fill="#ffd23f"/><rect x="-21" y="-16" width="42" height="5" fill="#ffd23f"/>')
    if mood:
        p += _tiny_face(0, -52, mood, r=1.0)
    return g(p, x, y, s)


def bookshelf(x, y, s=1, wood="#8a5a36", dark="#5e3a22", colors=None, faces=None):
    """A tall wooden library shelf, base centre at (x, y), about 220*s wide and 400*s tall,
    three rows of books. faces: a list of moods (one per book, cycled) to make them talk."""
    colors = colors or ["#e2445c", "#3f7be8", "#ffd23f", "#4cbf6b", "#9b6ef3", "#ff9a3d", "#2bb3b1"]
    p = [f'<rect x="-110" y="-400" width="220" height="400" rx="8" fill="{dark}"/>',
         f'<rect x="-100" y="-390" width="200" height="380" fill="{wood}" opacity="0.55"/>']
    k = 0
    for row in range(3):
        base = -270 + row * 125
        bx = -96
        for i in range(6):
            w = 26 + (i * 7 + row * 5) % 10
            h = 78 + (i * 13 + row * 7) % 22
            c = colors[k % len(colors)]
            p.append(f'<rect x="{bx}" y="{base - h}" width="{w}" height="{h}" rx="3" fill="{c}"/>'
                     f'<rect x="{bx}" y="{base - h + 10}" width="{w}" height="4" fill="#ffffff" opacity="0.35"/>')
            if faces:
                p.append(_tiny_face(bx + w / 2, base - h / 2, faces[k % len(faces)], r=0.6))
            bx += w + 3
            k += 1
        p.append(f'<rect x="-110" y="{base}" width="220" height="14" fill="{dark}"/>')
    return g("".join(p), x, y, s)


def story_book(x, y, s=1, hole=False, glow=False, cover="#3f7be8", pip=None):
    """A big open picture book lying flat, centred at (x, y), about 300*s wide.
    hole=True tears a jagged dark hole in the right page; glow=True adds a soft golden glow;
    pip: an svg (e.g. a small dragon) drawn on the left page, in book space around (-70, 10)."""
    p = []
    if glow:
        p.append('<ellipse cx="0" cy="0" rx="210" ry="120" fill="#fff3a8" opacity="0.25"/>'
                 '<ellipse cx="0" cy="0" rx="180" ry="95" fill="#fff3a8" opacity="0.25"/>')
    p.append(f'<path d="M-160,-60 L0,-40 L160,-60 L164,70 L0,86 L-164,70 Z" fill="{cover}"/>'
             '<path d="M-150,-66 Q-70,-84 0,-50 L0,76 Q-70,56 -152,62 Z" fill="#fffaf0"/>'
             '<path d="M150,-66 Q70,-84 0,-50 L0,76 Q70,56 152,62 Z" fill="#fff6e6"/>'
             '<path d="M0,-50 V76" stroke="#d8ccb6" stroke-width="3"/>')
    for i in range(5):
        p.append(f'<path d="M24,{-40 + i*22} q50,-8 106,-2" fill="none" stroke="#c9bfae" stroke-width="3"/>')
    if hole:
        p.append('<path d="M40,-30 L66,-44 L80,-24 L108,-36 L118,-6 L100,14 L120,36 L90,48 L72,30 L50,46 L36,20 L52,0 Z" fill="#1b1640"/>'
                 '<path d="M50,-14 L70,-22 M86,26 L104,30" stroke="#3b3470" stroke-width="3"/>')
    if pip:
        p.append(pip)
    return g("".join(p), x, y, s)


def loose_page(x, y, s=1, angle=0, glow=False):
    """One torn-out book page, centred at (x, y), about 90*s wide, tilted by angle."""
    halo = '<ellipse cx="0" cy="0" rx="70" ry="80" fill="#fff3a8" opacity="0.3"/>' if glow else ""
    return g(f'<g transform="rotate({angle})">{halo}'
             '<path d="M-44,-58 L44,-58 L44,40 L34,48 L40,58 L24,52 L16,60 L4,52 L-8,60 L-18,52 L-30,58 L-44,50 Z" fill="#fff6e6" stroke="#d8ccb6" stroke-width="2"/>'
             + "".join(f'<path d="M-32,{-42 + i*16} h{64 - (i % 2)*14}" stroke="#c9bfae" stroke-width="3"/>' for i in range(5))
             + '</g>', x, y, s)


def sun(cx, cy, r=60, mood="happy", glow=True):
    """The Sun with a warm face and rays. mood: happy | proud | laugh | surprised | sleepy."""
    ink = "#8a4a10"
    out = []
    if glow:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*2.0:.0f}" fill="#fff3a8" opacity="0.18"/>'
                   f'<circle cx="{cx}" cy="{cy}" r="{r*1.55:.0f}" fill="#fff3a8" opacity="0.25"/>')
    rays = []
    for i in range(12):
        a = i * math.pi / 6
        r1, r2 = r * 1.12, r * (1.45 if i % 2 else 1.3)
        w = r * 0.14
        ax, ay = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        bx, by = cx + r2 * math.cos(a), cy + r2 * math.sin(a)
        px, py = -math.sin(a) * w, math.cos(a) * w
        rays.append(f'M{ax + px:.1f},{ay + py:.1f} L{bx:.1f},{by:.1f} L{ax - px:.1f},{ay - py:.1f} Z')
    out.append(f'<path d="{" ".join(rays)}" fill="#ffb627"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffd23f"/>'
               f'<circle cx="{cx - r*0.25:.1f}" cy="{cy - r*0.3:.1f}" r="{r*0.45:.1f}" fill="#ffe680" opacity="0.6"/>')
    ex, ey = r * 0.32, cy - r * 0.12
    for sx in (-1, 1):
        if mood in ("sleepy", "proud", "laugh"):
            out.append(f'<path d="M{cx + sx*ex - r*0.12:.1f},{ey:.1f} Q{cx + sx*ex:.1f},{ey + (r*0.1 if mood == "sleepy" else -r*0.12):.1f} {cx + sx*ex + r*0.12:.1f},{ey:.1f}" '
                       f'fill="none" stroke="{ink}" stroke-width="{r*0.06:.1f}" stroke-linecap="round"/>')
        else:
            big = 0.13 if mood == "surprised" else 0.09
            out.append(f'<ellipse cx="{cx + sx*ex:.1f}" cy="{ey:.1f}" rx="{r*big*0.8:.1f}" ry="{r*big:.1f}" fill="{ink}"/>')
    my = cy + r * 0.3
    if mood == "surprised":
        out.append(f'<ellipse cx="{cx}" cy="{my:.1f}" rx="{r*0.1:.1f}" ry="{r*0.13:.1f}" fill="{ink}"/>')
    elif mood == "laugh":
        out.append(f'<path d="M{cx - r*0.26:.1f},{my - r*0.06:.1f} Q{cx},{my + r*0.36:.1f} {cx + r*0.26:.1f},{my - r*0.06:.1f} Z" fill="{ink}"/>')
    else:
        out.append(f'<path d="M{cx - r*0.26:.1f},{my - r*0.05:.1f} Q{cx},{my + r*0.28:.1f} {cx + r*0.26:.1f},{my - r*0.05:.1f}" '
                   f'fill="none" stroke="{ink}" stroke-width="{r*0.06:.1f}" stroke-linecap="round"/>')
    out.append(f'<circle cx="{cx - r*0.55:.1f}" cy="{my - r*0.06:.1f}" r="{r*0.12:.1f}" fill="#ff8a5c" opacity="0.6"/>'
               f'<circle cx="{cx + r*0.55:.1f}" cy="{my - r*0.06:.1f}" r="{r*0.12:.1f}" fill="#ff8a5c" opacity="0.6"/>')
    return "".join(out)


def gust(x, y, s=1, color="#ffffff", flip=False):
    """Three curly wind lines blowing to the right from (x, y), about 160*s long."""
    inner = (f'<g fill="none" stroke="{color}" stroke-width="7" stroke-linecap="round" opacity="0.9">'
             '<path d="M0,0 H110 a22,22 0 1 0 -20,-26"/>'
             '<path d="M20,30 H150 a18,18 0 1 1 -14,24"/>'
             '<path d="M-10,60 H90"/></g>')
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def leaf(x, y, s=1, color="#e8873a", angle=0):
    """One autumn leaf, centred at (x, y), about 34*s long."""
    return g(f'<g transform="rotate({angle})"><path d="M-17,0 Q0,-14 17,0 Q0,14 -17,0 Z" fill="{color}"/>'
             '<path d="M-17,0 H17" stroke="#8a4a1a" stroke-width="1.6" opacity="0.6"/></g>', x, y, s)


def north_wind(x, y, s=1, mood="puff", flip=False, gusts=True):
    """The North Wind: a big blue-grey cloud face, centred at (x, y), about 240*s wide,
    blowing to the right (flip=True blows left).
    mood: puff (cheeks full, blowing hard) | gentle (soft little breath) | sad | surprised | laugh"""
    body, shade, ink = "#b9cbe6", "#93a9cc", "#2c3a5a"
    blobs = [(-80, 0, 52), (-30, -40, 62), (40, -30, 58), (80, 10, 46), (0, 22, 62), (-56, 36, 44), (50, 36, 44)]
    shape = "".join(f'<circle cx="{bx}" cy="{by}" r="{rr}"/>' for bx, by, rr in blobs)
    p = [f'<g fill="{shade}" transform="translate(6 8)">{shape}</g><g fill="{body}">{shape}</g>',
         '<path d="M-60,-60 q-20,-30 6,-46 M-10,-92 q4,-30 30,-28 M50,-74 q20,-26 44,-12" fill="none" stroke="#93a9cc" stroke-width="10" stroke-linecap="round"/>']
    if mood == "puff":
        p.append(f'<circle cx="-34" cy="18" r="26" fill="#d6e2f5"/><circle cx="40" cy="18" r="26" fill="#d6e2f5"/>'
                 f'<path d="M-40,-20 l20,8 M42,-20 l-20,8" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>'
                 f'<circle cx="-24" cy="-6" r="6" fill="{ink}"/><circle cx="24" cy="-6" r="6" fill="{ink}"/>'
                 f'<ellipse cx="62" cy="30" rx="11" ry="12" fill="{ink}"/><ellipse cx="62" cy="30" rx="5" ry="6" fill="#5a6a8a"/>')
        if gusts:
            p.append(gust(88, 14, 0.9))
    elif mood == "gentle":
        p.append(f'<path d="M-32,-6 q8,-8 16,0 M16,-6 q8,-8 16,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="64" cy="24" rx="8" ry="6" fill="{ink}"/>'
                 '<ellipse cx="-40" cy="16" rx="11" ry="7" fill="#ff8fb1" opacity="0.6"/><ellipse cx="40" cy="16" rx="11" ry="7" fill="#ff8fb1" opacity="0.6"/>')
        if gusts:
            p.append('<path d="M80,20 q30,-12 60,0 q30,12 60,0" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
    elif mood == "sad":
        p.append(f'<circle cx="-24" cy="-2" r="6" fill="{ink}"/><circle cx="24" cy="-2" r="6" fill="{ink}"/>'
                 f'<path d="M-36,-18 L-14,-24 M36,-18 L14,-24" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14,30 Q0,18 14,30" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M-26,10 q-5,10 0,14 q5,-4 0,-14 Z" fill="#9cdcff"/>')
    elif mood == "surprised":
        p.append(f'<circle cx="-24" cy="-4" r="9" fill="#ffffff"/><circle cx="24" cy="-4" r="9" fill="#ffffff"/>'
                 f'<circle cx="-24" cy="-4" r="5" fill="{ink}"/><circle cx="24" cy="-4" r="5" fill="{ink}"/>'
                 f'<ellipse cx="0" cy="28" rx="9" ry="12" fill="{ink}"/>')
    else:  # laugh
        p.append(f'<path d="M-32,-4 q8,-10 16,0 M16,-4 q8,-10 16,0" fill="none" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-20,16 Q0,46 20,16 Z" fill="{ink}"/><ellipse cx="0" cy="30" rx="7" ry="4" fill="#ff8d8d"/>'
                 '<ellipse cx="-44" cy="14" rx="11" ry="7" fill="#ff8fb1" opacity="0.6"/><ellipse cx="44" cy="14" rx="11" ry="7" fill="#ff8fb1" opacity="0.6"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def banyan(x, y, s=1, color="#3f8a4a", light="#5cae5e", trunk="#7a5236"):
    """A wide banyan tree with hanging roots, trunk base at (x, y), about 520*s wide.
    Its long branch runs left to right at y - 300*s, from x - 200*s to x + 200*s (hang a swing there)."""
    p = [f'<path d="M-40,0 C-30,-120 -36,-220 -20,-300 L20,-300 C36,-220 30,-120 40,0 Z" fill="{trunk}"/>',
         f'<path d="M-210,-296 Q0,-322 210,-296 L210,-286 Q0,-306 -210,-286 Z" fill="{trunk}"/>',
         ''.join(f'<path d="M{rx},-290 q{4 if i % 2 else -4},60 0,{80 + (i % 3)*30}" fill="none" stroke="#9a7048" stroke-width="4"/>' for i, rx in enumerate((-180, -120, 120, 170))),
         f'<g fill="{color}"><circle cx="-180" cy="-340" r="70"/><circle cx="-90" cy="-390" r="90"/><circle cx="10" cy="-410" r="100"/>'
         f'<circle cx="110" cy="-385" r="88"/><circle cx="195" cy="-336" r="68"/></g>',
         f'<g fill="{light}" opacity="0.7"><circle cx="-110" cy="-410" r="40"/><circle cx="20" cy="-440" r="46"/><circle cx="130" cy="-404" r="36"/></g>']
    return g("".join(p), x, y, s)


def swing(x, y, s=1, rope=200, mood="happy", rider=None, width=150, color="#e2445c"):
    """The magic jhoola: two ropes hanging from (x - width/2, y) and (x + width/2, y) to a
    painted wooden seat rope*s below, with a face on its front.
    mood: happy | laugh | cross | surprised | asleep | None.
    rider: svg drawn sitting on the seat (place it at about (0, rope) in swing space)."""
    hw = width / 2
    p = [f'<path d="M{-hw},0 V{rope} M{hw},0 V{rope}" stroke="#c8a46a" stroke-width="6"/>',
         ''.join(f'<path d="M{sx*hw - 4},{k} l8,10" stroke="#a8844a" stroke-width="2"/>' for sx in (-1, 1) for k in range(10, rope, 26))]
    if rider:
        p.append(rider)
    p.append(f'<rect x="{-hw - 16}" y="{rope}" width="{width + 32}" height="30" rx="10" fill="{color}"/>'
             f'<rect x="{-hw - 16}" y="{rope + 18}" width="{width + 32}" height="12" rx="6" fill="#000000" opacity="0.12"/>'
             + ''.join(f'<circle cx="{-hw + i*(width/4):.0f}" cy="{rope + 8}" r="3" fill="#ffd23f"/>' for i in range(5)))
    if mood:
        p.append(_tiny_face(0, rope + 12, mood, ink="#3a1020", r=0.9))
    return g("".join(p), x, y, s)


def bunting(x1, x2, y, sag=30, colors=("#ef5350", "#ffd23f", "#3f7be8", "#4cbf6b", "#ff9a3d", "#9b6ef3")):
    """A string of little triangle flags (jhandiyaan) from (x1, y) to (x2, y), sagging in the middle."""
    n = max(4, int((x2 - x1) / 40))
    p = [f'<path d="M{x1},{y} Q{(x1 + x2)/2},{y + 2*sag} {x2},{y}" fill="none" stroke="#8a6a4a" stroke-width="3"/>']
    for i in range(n):
        t = (i + 0.5) / n
        px = x1 + (x2 - x1) * t
        py = y + 4 * sag * t * (1 - t)
        p.append(f'<path d="M{px - 13:.1f},{py:.1f} L{px + 13:.1f},{py:.1f} L{px:.1f},{py + 26:.1f} Z" fill="{colors[i % len(colors)]}"/>')
    return "".join(p)


def balloon(x, y, s=1, color="#ef5350"):
    """A party balloon on a string, balloon centre at (x, y), string hanging about 90*s."""
    return g(f'<path d="M0,34 q-10,30 6,56" fill="none" stroke="#6a5a4a" stroke-width="2"/>'
             f'<ellipse cx="0" cy="0" rx="26" ry="32" fill="{color}"/><path d="M-5,32 h10 l-5,8 Z" fill="{color}"/>'
             '<ellipse cx="-9" cy="-12" rx="6" ry="10" fill="#ffffff" opacity="0.4"/>', x, y, s)


# ---------------------------------------------------------------- added 2026-12-04
# painting world (Scribble), the snail planet, and Akbar's court

def easel(x, y, s=1, inside="", glow=False, cid="easel"):
    """A wooden painting easel, feet at (x, y). The canvas is 200 x 160, its top-left corner at
    (-100, -300) in easel space; `inside` is svg in those coordinates, clipped to the canvas.
    About 320*s tall. glow=True: the canvas shines (magic is about to happen)."""
    wood, dark = "#b07a48", "#8a5a36"
    p = []
    if glow:
        p.append('<circle cx="0" cy="-220" r="170" fill="#fff3a8" opacity="0.18"/>'
                 '<circle cx="0" cy="-220" r="125" fill="#fff3a8" opacity="0.25"/>')
    p.append(f'<path d="M-70,0 L-20,-320 M70,0 L20,-320 M0,-320 L0,-40" stroke="{wood}" stroke-width="12" stroke-linecap="round"/>'
             f'<rect x="-112" y="-140" width="224" height="14" rx="5" fill="{dark}"/>'
             f'<defs><clipPath id="{cid}"><rect x="-100" y="-300" width="200" height="160"/></clipPath></defs>'
             '<rect x="-106" y="-306" width="212" height="172" rx="4" fill="#f3d9a8"/>'
             '<rect x="-100" y="-300" width="200" height="160" fill="#fffdf6"/>'
             f'<g clip-path="url(#{cid})">{inside}</g>')
    return g("".join(p), x, y, s)


def scribble(x, y, s=1, mood="cross", colors=None, feet=False, cid="scrib"):
    """Scribble: a tangle of crayon loops with big round eyes, feet at (x, y), about 170*s wide
    and 160*s tall. colors=None draws it black; a list of colours paints each loop a
    different colour (the rainbow caterpillar). feet=True adds lots of little feet.
    mood: cross | sad | scared | happy | laugh | surprised"""
    pts = []
    for i in range(241):
        t = 2 * math.pi * i / 240
        pts.append((72 * math.cos(t) + 20 * math.cos(6 * t), -78 + 52 * math.sin(t) + 20 * math.sin(6 * t)))
    p = []
    if feet:
        p.append("".join(f'<path d="M{fx},-24 q-4,14 4,24 h10" fill="none" stroke="#2c2250" stroke-width="5" stroke-linecap="round"/>'
                         for fx in (-60, -36, -12, 12, 36, 60)))
    else:
        p.append('<path d="M-30,-30 q-6,16 -2,30 h-12 M30,-30 q6,16 2,30 h12" fill="none" stroke="#1f1a2e" stroke-width="7" stroke-linecap="round"/>')
    if colors:
        n = len(colors)
        seg = 240 // n
        for k in range(n):
            chunk = pts[k * seg: (k + 1) * seg + 1]
            d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in chunk)
            p.append(f'<path d="{d}" fill="none" stroke="{colors[k]}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
    else:
        d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z"
        p.append(f'<path d="{d}" fill="#1f1a2e" fill-opacity="0.25" stroke="#1f1a2e" stroke-width="9" stroke-linejoin="round"/>')
    # face on a soft pale patch so it always reads
    face_bg = "#fffdf6" if colors else "#3a3350"
    ink = "#2c2250"
    p.append(f'<ellipse cx="0" cy="-80" rx="44" ry="32" fill="{face_bg}"/>')
    for sx in (-1, 1):
        ex = sx * 17
        if mood in ("laugh",):
            p.append(f'<path d="M{ex - 9},-86 q9,-10 18,0" fill="none" stroke="{ink if colors else "#ffffff"}" stroke-width="4" stroke-linecap="round"/>')
        else:
            r = 13 if mood in ("scared", "surprised") else 11
            p.append(f'<circle cx="{ex}" cy="-88" r="{r}" fill="#ffffff" stroke="{ink}" stroke-width="2"/>'
                     f'<circle cx="{ex + (0 if mood != "sad" else 0)}" cy="{-86 if mood != "sad" else -84}" r="5" fill="{ink}"/>')
        if mood == "cross":
            p.append(f'<path d="M{sx*32},-108 L{sx*6},-100" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>')
        if mood == "sad":
            p.append(f'<path d="M{sx*30},-104 L{sx*8},-108" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>')
    mc = ink if colors else "#ffffff"
    if mood == "cross":
        p.append(f'<path d="M-14,-62 l7,-6 l7,6 l7,-6 l7,6" fill="none" stroke="{mc}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
    elif mood == "sad":
        p.append(f'<path d="M-12,-60 Q0,-70 12,-60" fill="none" stroke="{mc}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M24,-74 q-5,10 0,14 q5,-4 0,-14 Z" fill="#9cc7ff"/>')
    elif mood in ("scared", "surprised"):
        p.append(f'<ellipse cx="0" cy="-62" rx="6" ry="8" fill="{mc}"/>')
    elif mood == "laugh":
        p.append(f'<path d="M-14,-70 Q0,-48 14,-70 Z" fill="{mc}"/>')
    else:
        p.append(f'<path d="M-13,-68 Q0,-54 13,-68" fill="none" stroke="{mc}" stroke-width="4" stroke-linecap="round"/>')
    if colors:
        p.append('<circle cx="-30" cy="-70" r="6" fill="#ff8fb1" opacity="0.6"/><circle cx="30" cy="-70" r="6" fill="#ff8fb1" opacity="0.6"/>')
    return g("".join(p), x, y, s)


def snail(x, y, s=1, shell="#ff8fb1", mood="happy", flip=False, body="#b9e07a"):
    """A big friendly snail facing right, foot resting on (x, y). About 200*s long.
    shell: house colour; mood: happy | laugh | surprised | sleepy | shy; flip=True faces left."""
    ink, dark = "#2c2250", "#00000022"
    p = [f'<path d="M-100,0 Q-110,-10 -90,-16 L60,-16 C80,-16 86,-40 86,-70 C86,-96 120,-96 120,-70 L118,-8 Q116,0 104,0 Z" fill="{body}"/>',
         f'<path d="M-96,-4 H110" stroke="{dark}" stroke-width="6"/>',
         f'<path d="M96,-90 L88,-140 M112,-90 L120,-138" stroke="{body}" stroke-width="7" stroke-linecap="round"/>',
         f'<circle cx="88" cy="-142" r="8" fill="{body}"/><circle cx="120" cy="-140" r="8" fill="{body}"/>']
    if mood == "sleepy":
        p.append(f'<path d="M83,-142 q5,4 10,0 M115,-140 q5,4 10,0" fill="none" stroke="{ink}" stroke-width="2.5" stroke-linecap="round"/>')
    else:
        r = 5 if mood == "surprised" else 4
        p.append(f'<circle cx="90" cy="-142" r="{r}" fill="{ink}"/><circle cx="122" cy="-140" r="{r}" fill="{ink}"/>')
    if mood == "laugh":
        p.append(f'<path d="M94,-62 Q104,-44 116,-62 Z" fill="{ink}"/>')
    elif mood == "surprised":
        p.append(f'<ellipse cx="106" cy="-56" rx="5" ry="6" fill="{ink}"/>')
    else:
        p.append(f'<path d="M96,-60 Q106,-50 116,-60" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    p.append('<ellipse cx="94" cy="-66" rx="6" ry="4" fill="#ff8fb1" opacity="0.7"/>' if mood == "shy" else
             '<ellipse cx="92" cy="-68" rx="5" ry="3" fill="#ff8fb1" opacity="0.5"/>')
    # the shell: a spiral house
    p.append(f'<circle cx="-10" cy="-86" r="74" fill="{shell}"/>'
             '<circle cx="-10" cy="-86" r="74" fill="none" stroke="#00000018" stroke-width="10"/>'
             '<path d="M-10,-86 m0,-8 a8,8 0 1 1 -8,8 a18,18 0 0 1 18,-18 a28,28 0 0 1 28,28 a40,40 0 0 1 -40,40 '
             'a52,52 0 0 1 -52,-52 a62,62 0 0 1 62,-62" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.75"/>'
             '<ellipse cx="-44" cy="-128" rx="16" ry="9" fill="#ffffff" opacity="0.35" transform="rotate(-30 -44 -128)"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def silver_trail(d, width=10):
    """A shiny snail trail along the svg path d."""
    return (f'<path d="{d}" fill="none" stroke="#dfe6ff" stroke-width="{width}" stroke-linecap="round" opacity="0.6"/>'
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{width*0.3:.1f}" stroke-linecap="round" stroke-dasharray="2 16"/>')


def planet_ground(y=470, color="#8a5ac8", shade="#6f44a8", bump=40):
    """The rolling purple ground of a little planet, with craters, from y down."""
    return (f'<path d="M0,{y} Q150,{y - bump} 300,{y} T600,{y - 10} V600 H0 Z" fill="{color}"/>'
            f'<ellipse cx="110" cy="{y + 60}" rx="50" ry="14" fill="{shade}"/><ellipse cx="110" cy="{y + 56}" rx="40" ry="9" fill="{color}"/>'
            f'<ellipse cx="460" cy="{y + 90}" rx="64" ry="16" fill="{shade}"/><ellipse cx="460" cy="{y + 85}" rx="52" ry="10" fill="{color}"/>'
            f'<ellipse cx="300" cy="{y + 112}" rx="30" ry="8" fill="{shade}"/>')


def ringed_planet(cx, cy, r=40, color="#ffb36b", ring="#ffe3b0"):
    """A far-away planet with a tilted ring, centred at (cx, cy)."""
    rx, ry, w = r * 1.8, r * 0.45, r * 0.16
    return (f'<g transform="translate({cx} {cy}) rotate(-15)">'
            f'<ellipse rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{ring}" stroke-width="{w:.1f}"/>'
            f'<circle r="{r}" fill="{color}"/>'
            f'<path d="M{-rx:.1f},0 A{rx:.1f},{ry:.1f} 0 0 0 {rx:.1f},0" fill="none" stroke="{ring}" stroke-width="{w:.1f}"/>'
            f'<ellipse cx="{-r*0.35:.1f}" cy="{-r*0.4:.1f}" rx="{r*0.25:.1f}" ry="{r*0.15:.1f}" fill="#ffffff" opacity="0.35"/></g>')


def rocket(x, y, s=1, flame=False, mood="happy", angle=0):
    """A little round silver rocket with a friendly porthole face, base at (x, y), about 220*s tall.
    flame=True: it is flying. angle tilts it (degrees)."""
    ink = "#2c2250"
    p = []
    if flame:
        p.append('<path d="M-26,-6 Q0,90 26,-6 Z" fill="#ff9a3d"/><path d="M-14,-6 Q0,50 14,-6 Z" fill="#ffd23f"/>')
    p.append('<path d="M-40,-60 L-70,0 L-30,-14 Z M40,-60 L70,0 L30,-14 Z" fill="#ef5350"/>'
             '<path d="M-40,-10 C-56,-90 -40,-170 0,-220 C40,-170 56,-90 40,-10 Z" fill="#e6ecf7"/>'
             '<path d="M0,-220 C-22,-194 -32,-176 -36,-160 H36 C32,-176 22,-194 0,-220 Z" fill="#ef5350"/>'
             '<rect x="-34" y="-24" width="68" height="16" rx="6" fill="#b8c2d6"/>'
             '<circle cx="0" cy="-110" r="28" fill="#3f7be8" stroke="#b8c2d6" stroke-width="7"/>'
             f'{_tiny_face(0, -114, mood, ink="#ffffff", r=1.3)}')
    return g(f'<g transform="rotate({angle})">' + "".join(p) + '</g>', x, y, s)


def star_flower(x, y, s=1, open_=False, glow=True):
    """The star flower that opens once a year, stem base at (x, y), about 260*s tall.
    open_=False: a fat closed bud; open_=True: a glowing star of petals."""
    p = ['<path d="M0,0 C-10,-80 12,-150 0,-200" fill="none" stroke="#4cbf6b" stroke-width="10" stroke-linecap="round"/>',
         '<path d="M0,-70 q-50,-20 -66,-60 q46,0 66,46 Z M2,-110 q50,-20 64,-60 q-46,4 -64,44 Z" fill="#3fae6a"/>']
    if open_:
        if glow:
            p.append('<circle cx="0" cy="-220" r="130" fill="#fff3a8" opacity="0.18"/><circle cx="0" cy="-220" r="85" fill="#fff3a8" opacity="0.3"/>')
        p.append(f'<path d="{star_path(0, -220, 70, 6, 0.42)}" fill="#ffe680" stroke="#ffd23f" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="{star_path(0, -220, 40, 6, 0.5)}" fill="#ffffff" opacity="0.7"/>'
                 '<circle cx="0" cy="-220" r="14" fill="#ff9a3d"/>')
    else:
        p.append('<path d="M0,-196 C-34,-200 -36,-250 0,-280 C36,-250 34,-200 0,-196 Z" fill="#9b6ef3"/>'
                 '<path d="M0,-200 C-14,-220 -12,-256 0,-278 M0,-200 C14,-220 12,-256 0,-278" fill="none" stroke="#7f5af0" stroke-width="4"/>')
    return g("".join(p), x, y, s)


def palace(x, y, s=1, lit=True, lamp=False, wall="#f3e2c4", dome="#fff6e8", trim="#d9a05b"):
    """A Mughal palace with onion domes and arches, bottom centre at (x, y). About 440*s wide.
    lamp=True: a tiny diya burns at the very top of the right tower."""
    win = "#ffd36b" if lit else "#6a5a7a"
    p = [f'<rect x="-200" y="-200" width="400" height="200" fill="{wall}"/>',
         f'<rect x="-200" y="-206" width="400" height="12" fill="{trim}"/>',
         f'<path d="M-80,-206 C-80,-290 0,-300 0,-350 C0,-300 80,-290 80,-206 Z" fill="{dome}" stroke="{trim}" stroke-width="4"/>',
         f'<path d="M0,-350 V-376" stroke="{trim}" stroke-width="5"/><circle cx="0" cy="-380" r="6" fill="{trim}"/>']
    for tx in (-200, 200):
        p.append(f'<rect x="{tx - 26}" y="-300" width="52" height="300" fill="{wall}" stroke="{trim}" stroke-width="3"/>'
                 f'<path d="M{tx - 30},-300 C{tx - 30},-334 {tx},-336 {tx},-360 C{tx},-336 {tx + 30},-334 {tx + 30},-300 Z" fill="{dome}" stroke="{trim}" stroke-width="3"/>'
                 f'<rect x="{tx - 10}" y="-270" width="20" height="34" rx="10" fill="{win}"/>'
                 f'<rect x="{tx - 10}" y="-190" width="20" height="34" rx="10" fill="{win}"/>')
    for ax in (-130, -55, 55, 130):
        p.append(f'<path d="M{ax - 24},-40 V-120 Q{ax},-160 {ax + 24},-120 V-40 Z" fill="{win}" stroke="{trim}" stroke-width="3"/>')
    p.append(f'<path d="M-26,0 V-100 Q0,-140 26,-100 V0 Z" fill="#8a5a36" stroke="{trim}" stroke-width="4"/>')
    if lamp:
        p.append('<circle cx="200" cy="-372" r="26" fill="#ffd23f" opacity="0.3"/>' + diya(200, -360, 0.5))
    return g("".join(p), x, y, s)


def diya(x, y, s=1, flame=True):
    """A little clay oil lamp (diya), base at (x, y), about 60*s wide."""
    p = []
    if flame:
        p.append('<circle cx="0" cy="-40" r="24" fill="#ffd23f" opacity="0.25"/>'
                 '<path d="M0,-58 C10,-42 8,-26 0,-24 C-8,-26 -10,-42 0,-58 Z" fill="#ff9a3d"/>'
                 '<path d="M0,-48 C5,-38 4,-30 0,-28 C-4,-30 -5,-38 0,-48 Z" fill="#ffe680"/>')
    p.append('<path d="M-30,-22 Q0,8 30,-22 Q34,-26 30,-26 H-30 Q-34,-26 -30,-22 Z" fill="#c0603a"/>'
             '<path d="M-26,-24 H26" stroke="#8a3a20" stroke-width="3"/>')
    return g("".join(p), x, y, s)


def campfire(x, y, s=1, small=False):
    """A cosy little fire on crossed sticks, base at (x, y). small=True: just a tiny flame."""
    k = 0.5 if small else 1.0
    p = ['<path d="M-40,0 L36,-16 M40,0 L-36,-16" stroke="#7a5236" stroke-width="10" stroke-linecap="round"/>',
         g('<path d="M0,-90 C30,-50 26,-14 0,-10 C-26,-14 -30,-50 0,-90 Z" fill="#ff7a3d"/>'
           '<path d="M0,-60 C14,-40 12,-18 0,-16 C-12,-18 -14,-40 0,-60 Z" fill="#ffd23f"/>', 0, -4, k)]
    return g("".join(p), x, y, s)


def handi(x, y, s=1, steam=False, rope=0, color="#b5603a"):
    """A round clay cooking pot (handi) full of khichdi, base at (x, y), about 110*s wide.
    rope: length of a string going straight up from the rim (to hang it from a branch)."""
    p = []
    if rope:
        p.append(f'<path d="M-30,-70 L0,{-70 - rope} L30,-70" fill="none" stroke="#8a6a4a" stroke-width="3"/>')
    p.append(f'<path d="M-40,-70 C-70,-60 -64,-6 0,0 C64,-6 70,-60 40,-70 Z" fill="{color}"/>'
             '<rect x="-44" y="-80" width="88" height="14" rx="6" fill="#8a4a2a"/>'
             '<ellipse cx="0" cy="-80" rx="38" ry="7" fill="#f2d48a"/>'
             '<path d="M-40,-40 Q0,-30 40,-40" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.35"/>')
    if steam:
        p.append('<path d="M-14,-92 q-10,-16 2,-30 q10,-14 -2,-28 M14,-92 q-10,-16 2,-30 q10,-14 -2,-28" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>')
    return g("".join(p), x, y, s)


def gold_coins(x, y, s=1):
    """A little cloth bag spilling shiny gold coins, base at (x, y), about 120*s wide."""
    coins = ((-40, -6), (-14, -2), (14, -6), (40, -2), (-26, -18), (2, -20), (28, -18))
    return g('<path d="M-30,-20 C-60,-30 -50,-110 -10,-110 L10,-110 C50,-110 60,-30 30,-20 Z" fill="#c0503a"/>'
             '<path d="M-14,-108 L0,-124 L14,-108" fill="#c0503a" stroke="#ffd23f" stroke-width="4"/>'
             + "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="15" ry="9" fill="#ffd23f" stroke="#e8a33a" stroke-width="3"/>' for cx, cy in coins), x, y, s)


def akbar(x, y, s=1, mood="happy", arms="down"):
    """Badshah Akbar: a kind emperor with a beard, a jewelled turban and a royal green coat (see man())."""
    return man(x, y, s, mood=mood, arms=arms, turban="#f6f0ff", top="#2f8a5a", dhoti="#f3e2c4",
               sash="#ffd23f", skin="#d8a67a", mustache=True, beard=True) + \
        g('<path d="M-10,-300 q10,-26 20,0" fill="#3f7be8" stroke="#ffd23f" stroke-width="3"/><circle cx="0" cy="-286" r="8" fill="#e2445c" stroke="#ffd23f" stroke-width="3"/>', x, y, s)


def birbal(x, y, s=1, mood="happy", arms="down"):
    """Birbal, the emperor's wise and witty friend: saffron turban, white kurta, red sash (see man())."""
    return man(x, y, s, mood=mood, arms=arms, turban="#ff9a3d", top="#fffaf0", dhoti="#ffffff",
               sash="#e2445c", skin="#c98e64", mustache=True, tilak=True)


# ---------------------------------------------------------------- the bug circus (2026-12-05)

def ladybird(x, y, s=1, mood="happy", hat=False, flip=False):
    """Madame Dot, a ladybird standing on her back legs, facing right, feet at (x, y).
    About 110*s tall (more with hat=True: a ringmaster's tall top hat).
    mood: happy | laugh | surprised | worried."""
    red, dark, ink = "#e2373f", "#1f1a2e", "#1f1a2e"
    p = [f'<path d="M-14,-4 l-6,4 M10,-4 l6,4" stroke="{dark}" stroke-width="5" stroke-linecap="round"/>',
         f'<path d="M-14,-30 v26 M10,-30 v26" stroke="{dark}" stroke-width="5" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="-52" rx="36" ry="40" fill="{red}"/>',
         f'<path d="M0,-92 V-12" stroke="{dark}" stroke-width="3"/>']
    for sx, sy, r in ((-18, -70, 7), (16, -66, 6), (-20, -40, 6), (18, -36, 7), (-6, -24, 4), (6, -82, 4)):
        p.append(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="{dark}"/>')
    p.append(f'<path d="M30,-60 q22,-6 28,-24 M-30,-60 q-18,4 -26,-12" fill="none" stroke="{dark}" stroke-width="5" stroke-linecap="round"/>')
    p.append(f'<circle cx="12" cy="-100" r="22" fill="{dark}"/>'
             f'<path d="M4,-118 q-6,-18 -16,-20 M20,-118 q6,-18 16,-20" fill="none" stroke="{dark}" stroke-width="3" stroke-linecap="round"/>'
             '<circle cx="-12" cy="-138" r="4" fill="#1f1a2e"/><circle cx="36" cy="-138" r="4" fill="#1f1a2e"/>')
    big = 6.5 if mood == "surprised" else 5.5
    for ex in (5, 21):
        p.append(f'<circle cx="{ex}" cy="-104" r="{big}" fill="#ffffff"/><circle cx="{ex + 1}" cy="-103" r="2.6" fill="{ink}"/>')
    if mood == "worried":
        p.append('<path d="M-1,-114 l9,3 M27,-114 l-9,3" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>'
                 '<path d="M6,-88 Q13,-93 20,-88" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>')
    elif mood == "laugh":
        p.append('<path d="M4,-92 Q13,-80 22,-92 Z" fill="#ff8fb1"/>')
    elif mood == "surprised":
        p.append('<ellipse cx="13" cy="-88" rx="4" ry="5" fill="#ff8fb1"/>')
    else:
        p.append('<path d="M5,-92 Q13,-84 21,-92" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>')
    p.append('<circle cx="-2" cy="-94" r="3.5" fill="#ff8fb1" opacity="0.7"/><circle cx="28" cy="-94" r="3.5" fill="#ff8fb1" opacity="0.7"/>')
    if hat:
        p.append('<g transform="rotate(-10 12 -122)"><rect x="-6" y="-170" width="36" height="46" rx="3" fill="#3a2a5e"/>'
                 '<rect x="-6" y="-140" width="36" height="8" fill="#ffd23f"/>'
                 '<rect x="-16" y="-126" width="56" height="8" rx="4" fill="#3a2a5e"/></g>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def caterpillar(x, y, s=1, mood="happy", color="#7ed36a", curled=False, flip=False):
    """Bibi, a little green caterpillar, facing right, resting on (x, y). About 140*s long.
    curled=True: rolled up in a ball, hiding.  mood: happy | laugh | surprised | sad | scared | proud."""
    light, ink = "#c8f59a", "#24402a"
    p = []
    if curled:
        for i in range(8):
            a = math.pi * 2 * i / 8
            p.append(f'<circle cx="{26 * math.cos(a):.1f}" cy="{-34 + 26 * math.sin(a):.1f}" r="15" fill="{color if i % 2 else light}"/>')
        p.append(f'<circle cx="0" cy="-34" r="18" fill="{color}"/>')
        hx, hy = 6, -36
    else:
        for i, bx in enumerate((-78, -58, -38, -18)):
            p.append(f'<path d="M{bx - 3},-2 v4 M{bx + 5},-2 v4" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
            p.append(f'<circle cx="{bx}" cy="-16" r="{14 + i}" fill="{color if i % 2 else light}"/>')
        p.append(f'<circle cx="4" cy="-28" r="19" fill="{color}"/>')
        hx, hy = 22, -54
    p.append(f'<path d="M{hx - 8},{hy - 20} q-6,-14 -14,-16 M{hx + 8},{hy - 20} q6,-14 14,-16" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
             f'<circle cx="{hx - 22}" cy="{hy - 36}" r="4" fill="#ffd23f"/><circle cx="{hx + 22}" cy="{hy - 36}" r="4" fill="#ffd23f"/>'
             f'<circle cx="{hx}" cy="{hy}" r="22" fill="{light}"/>')
    if mood == "scared":
        p.append(_tiny_face(hx, hy - 4, "surprised", ink, 1.1)
                 + f'<path d="M{hx + 18},{hy - 12} q-3,7 0,9 q3,-2 0,-9 Z" fill="#7fb3ff"/>')
    elif mood == "proud":
        p.append(_tiny_face(hx, hy - 4, "happy", ink, 1.1))
    else:
        p.append(_tiny_face(hx, hy - 4, mood, ink, 1.1))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def ant(x, y, s=1, holding=None, flip=False, color="#3a2a2a"):
    """A little ant standing on its back legs, facing right, feet at (x, y). About 70*s tall.
    holding: svg drawn above its raised front legs (at about (10, -78)), e.g. crumbs to juggle."""
    p = [f'<path d="M-14,-2 l-8,2 M-4,-2 l4,2 M-10,-26 l-14,10" stroke="{color}" stroke-width="3" stroke-linecap="round"/>',
         f'<ellipse cx="-10" cy="-16" rx="13" ry="16" fill="{color}"/>',
         f'<ellipse cx="0" cy="-38" rx="8" ry="10" fill="{color}"/>',
         f'<path d="M2,-40 l14,-24 M-2,-38 l-8,-26" stroke="{color}" stroke-width="3" stroke-linecap="round"/>',
         f'<circle cx="8" cy="-56" r="12" fill="{color}"/>',
         f'<path d="M6,-66 q2,-14 10,-16 M12,-66 q8,-10 16,-8" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round"/>',
         '<circle cx="12" cy="-58" r="3.6" fill="#ffffff"/><circle cx="13" cy="-58" r="1.8" fill="#111"/>',
         '<path d="M10,-50 q4,3 8,0" fill="none" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>']
    if holding:
        p.append(g(holding, 10, -78))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def crumbs(points, r=6, color="#e8b86a"):
    """Little biscuit crumbs at (x, y) points (for ants to juggle or throw as confetti)."""
    return "".join(f'<path d="M{px - r},{py} q{r*0.4:.1f},{-r} {r},{-r*0.9:.1f} q{r},{-r*0.1:.1f} {r},{r*0.9:.1f} '
                   f'q{-r*0.2:.1f},{r} {-r},{r} q{-r*0.9:.1f},0 {-r},{-r} Z" fill="{color}" stroke="#c08a3a" stroke-width="1.5"/>'
                   for px, py in points)


def rose_bush(x, y, s=1, roses=PAINT["pink"]):
    """A round rose bush with a few roses, base centre at (x, y). About 300*s wide."""
    p = []
    for bx, by, r in ((-100, -60, 70), (-30, -110, 84), (60, -90, 80), (110, -40, 56), (0, -40, 76)):
        p.append(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#2f8445"/>')
    for bx, by, r in ((-70, -120, 40), (40, -140, 36), (-10, -70, 30)):
        p.append(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#3f9a55"/>')
    for rx, ry in ((-110, -90), (-40, -170), (50, -150), (110, -70), (-20, -60), (70, -40), (-80, -30)):
        p.append(f'<circle cx="{rx}" cy="{ry}" r="17" fill="{roses}"/>'
                 f'<path d="M{rx - 8},{ry} a8,8 0 1 1 8,8 a5,5 0 1 1 -4,-6" fill="none" stroke="#ffffff" stroke-width="2.4" opacity="0.6"/>')
    return g("".join(p), x, y, s)


def circus_tent(x, y, s=1, flag="#ffd23f", lit=True):
    """A little striped circus tent, bottom centre at (x, y). About 260*s wide, 260*s tall."""
    p = [f'<path d="M-130,0 V-110 L0,-220 L130,-110 V0 Z" fill="#ffffff"/>']
    for i in range(-130, 130, 52):
        p.append(f'<path d="M{i},0 V-110 L0,-220 L{i + 26},-110 V0 Z" fill="#e2445c"/>')
    p.append('<path d="M-140,-110 Q-105,-90 -70,-110 Q-35,-90 0,-110 Q35,-90 70,-110 Q105,-90 140,-110" fill="none" stroke="#ffd23f" stroke-width="8"/>'
             f'<path d="M-36,0 Q0,-110 36,0 Z" fill="{"#ffe38a" if lit else "#3a2a5e"}"/>'
             f'<path d="M0,-220 V-266" stroke="#8a5a36" stroke-width="5"/><path d="M0,-266 L36,-254 L0,-242 Z" fill="{flag}"/>')
    return g("".join(p), x, y, s)


def big_top(gid="bigtop"):
    """Inside the circus tent: red and cream stripes rising to the top, and a sawdust ring floor."""
    p = [f'<rect width="{W}" height="{H}" fill="#fff3da"/>']
    for i in range(-3, 14):
        x0 = i * 60
        p.append(f'<path d="M{x0},{H} L{W / 2},-40 L{x0 + 30},{H} Z" fill="#d93a4a"/>')
    p.append(f'<defs><radialGradient id="{gid}" cx="0.5" cy="0.4" r="0.7"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#1a0f2e" stop-opacity="0.55"/></radialGradient></defs>'
             f'<rect width="{W}" height="{H}" fill="url(#{gid})"/>'
             '<ellipse cx="300" cy="540" rx="340" ry="110" fill="#e8c98a"/>'
             '<ellipse cx="300" cy="540" rx="300" ry="86" fill="none" stroke="#c0503a" stroke-width="14"/>'
             '<ellipse cx="300" cy="540" rx="300" ry="86" fill="none" stroke="#ffd23f" stroke-width="4" stroke-dasharray="14 12"/>')
    return "".join(p)


def spotlight(x, y, w=120, color="#fff8c4"):
    """A soft beam of light from above, landing in a pool at (x, y), w wide."""
    return (f'<path d="M{x - 14},0 L{x - w / 2},{y} L{x + w / 2},{y} L{x + 14},0 Z" fill="{color}" opacity="0.28"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{w / 7:.0f}" fill="{color}" opacity="0.45"/>')


def tightrope(x1, x2, y, sag=8, post=True, ground=560):
    """A shiny spider-silk tightrope from (x1, y) to (x2, y) on two striped poles standing on ground."""
    p = []
    if post:
        for px in (x1, x2):
            p.append(f'<rect x="{px - 7}" y="{y - 10}" width="14" height="{ground - y + 10}" fill="#ffffff"/>'
                     + "".join(f'<rect x="{px - 7}" y="{yy}" width="14" height="14" fill="#3f7be8"/>' for yy in range(int(y), int(ground), 28))
                     + f'<circle cx="{px}" cy="{y - 12}" r="10" fill="#ffd23f"/>')
    p.append(f'<path d="M{x1},{y} Q{(x1 + x2) / 2},{y + 2 * sag} {x2},{y}" fill="none" stroke="#ffffff" stroke-width="5"/>'
             f'<path d="M{x1},{y} Q{(x1 + x2) / 2},{y + 2 * sag} {x2},{y}" fill="none" stroke="#bfe6ff" stroke-width="2" stroke-dasharray="3 9"/>')
    return "".join(p)


# ---------------------------------------------------------------- a snowy Nikolaus night (2026-12-05)

def boot(x, y, s=1, color="#c62f3c", filled=False, peek=0, flip=False):
    """A tall shiny winter boot with a white fur cuff, toe to the right, sole centre at (x, y).
    About 110*s wide, 150*s tall. filled=True: nuts, an apple, a mandarin and chocolate on top.
    peek: how many little mice (0-3) peep out of the top."""
    dark = "#8e1f2b"
    p = []
    if filled:
        p.append('<circle cx="-22" cy="-150" r="18" fill="#e2373f"/><path d="M-22,-168 v-8" stroke="#5a3a1a" stroke-width="3"/>'
                 '<ellipse cx="-14" cy="-176" rx="7" ry="4" fill="#4cbf6b"/>'
                 '<circle cx="14" cy="-152" r="17" fill="#ff9a3d"/><circle cx="18" cy="-158" r="2" fill="#e0782a"/>'
                 '<rect x="-4" y="-196" width="22" height="46" rx="3" fill="#6a3a24" transform="rotate(14 7 -173)"/>'
                 '<rect x="-4" y="-170" width="22" height="20" fill="#3f7be8" transform="rotate(14 7 -173)"/>'
                 '<ellipse cx="-40" cy="-140" rx="9" ry="8" fill="#b07a4a"/><ellipse cx="36" cy="-140" rx="9" ry="8" fill="#b07a4a"/>'
                 '<path d="M-40,-148 v16 M36,-148 v16" stroke="#8a5a36" stroke-width="2"/>')
    mice = [(-30, -160), (0, -170), (30, -160)][:peek]
    for mx, my in mice:
        p.append(f'<circle cx="{mx - 12}" cy="{my - 14}" r="9" fill="#a9a4b8"/><circle cx="{mx + 12}" cy="{my - 14}" r="9" fill="#a9a4b8"/>'
                 f'<circle cx="{mx - 12}" cy="{my - 14}" r="5" fill="#ffb3c7"/><circle cx="{mx + 12}" cy="{my - 14}" r="5" fill="#ffb3c7"/>'
                 f'<circle cx="{mx}" cy="{my}" r="15" fill="#a9a4b8"/>'
                 f'<circle cx="{mx - 5}" cy="{my - 3}" r="2.8" fill="#2a2440"/><circle cx="{mx + 5}" cy="{my - 3}" r="2.8" fill="#2a2440"/>'
                 f'<circle cx="{mx}" cy="{my + 5}" r="3" fill="#ff7fa0"/>'
                 f'<path d="M{mx + 4},{my + 6} l12,-2 M{mx - 4},{my + 6} l-12,-2" stroke="#2a2440" stroke-width="1" opacity="0.6"/>')
    p.append(f'<path d="M-44,-130 V-40 C-44,-8 -30,0 0,0 H52 C64,0 66,-26 40,-34 L8,-46 V-130 Z" fill="{color}"/>'
             f'<path d="M-44,-6 H62" stroke="{dark}" stroke-width="10" stroke-linecap="round"/>'
             '<path d="M-30,-110 V-56" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.4"/>'
             '<rect x="-52" y="-142" width="68" height="26" rx="13" fill="#ffffff"/>'
             + "".join(f'<circle cx="{cx}" cy="-129" r="7" fill="#eef2fa"/>' for cx in (-40, -24, -8, 6)))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def walnut_shell(x, y, s=1, angle=0):
    """Half a walnut shell (a mouse-sized snow shovel), centred at (x, y), about 50*s wide."""
    return g(f'<g transform="rotate({angle})"><path d="M-25,0 A25,20 0 0 0 25,0 Z" fill="#b07a4a"/>'
             '<path d="M-25,0 H25" stroke="#7a4a2a" stroke-width="4" stroke-linecap="round"/>'
             '<path d="M-14,4 q4,8 0,12 M0,6 q4,8 0,12 M14,4 q-4,8 0,12" fill="none" stroke="#7a4a2a" stroke-width="2"/></g>', x, y, s)


def paw_prints(points, color="#c9d6ee", r=4):
    """Tiny mouse footprints at (x, y) points in the snow."""
    return "".join(f'<ellipse cx="{px}" cy="{py}" rx="{r}" ry="{r * 1.3:.1f}" fill="{color}"/>'
                   f'<circle cx="{px - r}" cy="{py - r * 1.6:.1f}" r="{r * 0.45:.1f}" fill="{color}"/><circle cx="{px}" cy="{py - r * 2:.1f}" r="{r * 0.45:.1f}" fill="{color}"/><circle cx="{px + r}" cy="{py - r * 1.6:.1f}" r="{r * 0.45:.1f}" fill="{color}"/>'
                   for px, py in points)


def front_door(x, y, s=1, color="#3f5fa8", lit=False):
    """A house front door with a step and a wreath, bottom centre at (x, y). About 160*s wide, 300*s tall."""
    p = ['<rect x="-90" y="-320" width="180" height="320" fill="#e9d5b4"/>',
         f'<rect x="-62" y="-280" width="124" height="270" rx="8" fill="{color}"/>',
         '<rect x="-50" y="-266" width="46" height="110" rx="5" fill="#00000022"/><rect x="4" y="-266" width="46" height="110" rx="5" fill="#00000022"/>',
         '<circle cx="40" cy="-140" r="7" fill="#ffd23f"/>',
         '<circle cx="0" cy="-210" r="34" fill="none" stroke="#2f8445" stroke-width="16"/>',
         '<circle cx="-20" cy="-186" r="5" fill="#e2373f"/><circle cx="22" cy="-230" r="5" fill="#e2373f"/><circle cx="26" cy="-190" r="5" fill="#e2373f"/>',
         '<rect x="-100" y="-12" width="200" height="16" rx="4" fill="#9c8f84"/>']
    if lit:
        p.append('<rect x="-62" y="-280" width="124" height="270" rx="8" fill="#ffe38a" opacity="0.25"/>')
    return g("".join(p), x, y, s)


# ---------------------------------------------------------------- the thirsty crow (2026-12-05)

def matka(x, y, s=1, level=0.3, pebbles=0, tilt=0, peek=True):
    """A round clay water pot (ghada / matka), base centre at (x, y). About 150*s wide, 190*s tall.
    peek=True shows a little window into the pot: the water reaches `level` (0 empty .. 1 brim)
    and `pebbles` stones (0-14) lie at the bottom. tilt: degrees to rock the pot (it's wobbling)."""
    clay, dark, rim = "#c0663a", "#9a4a28", "#d98250"
    p = [f'<path d="M-36,-160 C-40,-140 -80,-130 -78,-80 C-76,-24 -40,0 0,0 C40,0 76,-24 78,-80 C80,-130 40,-140 36,-160 Z" fill="{clay}"/>',
         f'<rect x="-42" y="-182" width="84" height="22" rx="10" fill="{rim}"/>',
         f'<ellipse cx="0" cy="-180" rx="36" ry="7" fill="#5a2a18"/>',
         f'<path d="M-70,-96 Q0,-80 70,-96" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.5"/>',
         f'<path d="M-66,-76 Q0,-60 66,-76" fill="none" stroke="{dark}" stroke-width="4" stroke-dasharray="8 8"/>']
    if peek:
        top, bottom = -168, -14
        wl = bottom - (bottom - top) * max(0, min(1, level))
        cid = f"matka{int(x)}{int(y)}"
        stones = "".join(f'<ellipse cx="{-24 + (i % 5) * 12}" cy="{bottom - 8 - (i // 5) * 11}" rx="7" ry="5.5" fill="#9c97a8" stroke="#6d6878" stroke-width="1.5"/>'
                         for i in range(pebbles))
        p.append(f'<defs><clipPath id="{cid}"><path d="M-30,{top} H30 C40,-120 44,-60 38,{bottom} H-38 C-44,-60 -40,-120 -30,{top} Z"/></clipPath></defs>'
                 f'<g clip-path="url(#{cid})"><rect x="-50" y="{top}" width="100" height="{bottom - top}" fill="#7a3a20"/>'
                 f'<rect x="-50" y="{wl:.0f}" width="100" height="{bottom - wl:.0f}" fill="#5aa8e0"/>'
                 f'<path d="M-50,{wl:.0f} H50" stroke="#bfe6ff" stroke-width="4"/>{stones}</g>'
                 f'<path d="M-30,{top} H30 C40,-120 44,-60 38,{bottom} H-38 C-44,-60 -40,-120 -30,{top} Z" fill="none" stroke="{dark}" stroke-width="4"/>')
    inner = "".join(p)
    if tilt:
        inner = f'<g transform="rotate({tilt})">{inner}</g>'
    return g(inner, x, y, s)


def pebbles(points, r=7):
    """Little grey pebbles at (x, y) points."""
    return "".join(f'<ellipse cx="{px}" cy="{py}" rx="{r}" ry="{r * 0.78:.1f}" fill="#9c97a8" stroke="#6d6878" stroke-width="1.5"/>'
                   f'<ellipse cx="{px - r * 0.3:.1f}" cy="{py - r * 0.3:.1f}" rx="{r * 0.3:.1f}" ry="{r * 0.2:.1f}" fill="#ffffff" opacity="0.5"/>'
                   for px, py in points)


def squirrel(x, y, s=1, mood="happy", flip=False):
    """Golu the squirrel, sitting up, facing right, feet at (x, y). About 110*s tall.
    mood: happy | sad | laugh | surprised."""
    fur, dark, belly, ink = "#c47a3a", "#9a5a28", "#f6dcb8", "#2a1b14"
    p = [f'<path d="M-20,-10 C-80,-20 -80,-110 -40,-120 C-14,-126 -10,-96 -30,-86 C-54,-74 -40,-40 -14,-34 Z" fill="{fur}"/>',
         f'<path d="M-40,-112 C-60,-100 -62,-60 -30,-46" fill="none" stroke="{dark}" stroke-width="4" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="-34" rx="26" ry="32" fill="{fur}"/><ellipse cx="6" cy="-30" rx="15" ry="22" fill="{belly}"/>',
         f'<ellipse cx="-6" cy="-2" rx="14" ry="6" fill="{dark}"/><ellipse cx="16" cy="-2" rx="12" ry="5" fill="{dark}"/>',
         f'<path d="M6,-50 q10,6 14,0" fill="none" stroke="{dark}" stroke-width="6" stroke-linecap="round"/>',
         f'<path d="M4,-92 L0,-112 L16,-98 Z" fill="{fur}"/>',
         f'<circle cx="14" cy="-80" r="22" fill="{fur}"/><ellipse cx="26" cy="-72" rx="12" ry="9" fill="{belly}"/>',
         f'<circle cx="36" cy="-76" r="3.5" fill="{ink}"/>']
    if mood == "sad":
        p.append(f'<circle cx="20" cy="-84" r="3.6" fill="{ink}"/><path d="M14,-94 l10,3" stroke="{ink}" stroke-width="2"/>'
                 f'<path d="M24,-64 Q30,-68 34,-64" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    elif mood == "surprised":
        p.append(f'<circle cx="20" cy="-84" r="4.6" fill="{ink}"/><ellipse cx="30" cy="-64" rx="3" ry="4" fill="{ink}"/>')
    elif mood == "laugh":
        p.append(f'<path d="M16,-86 q4,-4 8,0" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
                 f'<path d="M24,-68 Q30,-58 36,-68 Z" fill="{ink}"/>')
    else:
        p.append(f'<circle cx="20" cy="-84" r="3.6" fill="{ink}"/><circle cx="21" cy="-85" r="1.2" fill="#fff"/>'
                 f'<path d="M24,-66 Q30,-62 35,-67" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    p.append('<circle cx="16" cy="-70" r="4" fill="#ff8fb1" opacity="0.6"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def dry_ground(y=460, color="#e8c27a", shade="#c99a52", cracks=True):
    """Hot, dry, cracked earth from y down (a land waiting for rain)."""
    p = [f'<path d="M0,{y} Q160,{y - 24} 320,{y - 4} T600,{y - 14} V600 H0 Z" fill="{color}"/>']
    if cracks:
        for cx, cy in ((80, y + 60), (260, y + 90), (440, y + 50), (520, y + 120), (150, y + 120)):
            p.append(f'<path d="M{cx - 30},{cy} l14,-6 l10,8 l16,-10 l12,6 M{cx},{cy + 2} l-4,14 l6,10" fill="none" stroke="{shade}" stroke-width="3" stroke-linecap="round"/>')
    return "".join(p)


def bare_tree(x, y, s=1, color="#8a6a4a"):
    """A dry, leafless tree, base at (x, y). About 260*s tall."""
    return g(f'<path d="M-12,0 C-10,-80 -8,-140 -4,-180 L4,-180 C8,-140 10,-80 12,0 Z" fill="{color}"/>'
             f'<g fill="none" stroke="{color}" stroke-linecap="round">'
             '<path d="M0,-120 C-30,-150 -60,-160 -90,-200" stroke-width="10"/><path d="M-50,-160 L-60,-210" stroke-width="6"/>'
             '<path d="M0,-150 C30,-170 60,-190 80,-230" stroke-width="10"/><path d="M50,-180 L90,-190" stroke-width="6"/>'
             '<path d="M0,-180 L-10,-250" stroke-width="8"/></g>', x, y, s)


def leaf_cup(x, y, s=1, water=True):
    """A little cup folded from a leaf (dona), base at (x, y), about 60*s wide."""
    return g('<path d="M-30,-22 Q0,10 30,-22 Z" fill="#3f9a55"/><path d="M-30,-22 Q0,-14 30,-22" fill="none" stroke="#2f7a45" stroke-width="3"/>'
             + ('<ellipse cx="0" cy="-20" rx="24" ry="4" fill="#5aa8e0"/>' if water else ""), x, y, s)


def brass_bell(x, y, s=1, color="#e8b13a", shade="#b9832a", angle=0):
    """A shiny little bell with a red bow, base centre at (x, y). About 60*s wide."""
    return g(f'<g transform="rotate({angle} 0 -30)"><path d="M-30,0 C-30,-30 -22,-58 0,-60 C22,-58 30,-30 30,0 Z" fill="{color}"/>'
             f'<path d="M-34,0 H34" stroke="{shade}" stroke-width="6" stroke-linecap="round"/>'
             f'<circle cx="0" cy="6" r="7" fill="{shade}"/>'
             '<path d="M-14,-48 C-20,-30 -20,-14 -18,-6" fill="none" stroke="#fff6c8" stroke-width="5" stroke-linecap="round" opacity="0.8"/>'
             '<path d="M0,-60 l-14,-10 v16 Z M0,-60 l14,-10 v16 Z" fill="#e2445c"/><circle cx="0" cy="-60" r="4" fill="#c02f45"/></g>', x, y, s)


def treasure_heap(x, y, s=1, top=None, spill=False):
    """A dragon's heap of shiny odds and ends (coins, spoons, bells, buttons, a crown),
    base centre at (x, y). About 340*s wide, 200*s tall. top: extra svg drawn on the peak
    (local coordinates, peak at (0, -190)). spill=True: bits tumbling down the sides."""
    gold, dark = "#ffd23f", "#d49a12"
    p = [f'<path d="M-170,0 C-140,-70 -80,-170 0,-180 C80,-170 140,-70 170,0 Z" fill="{dark}"/>',
         f'<path d="M-150,0 C-120,-60 -70,-150 0,-162 C70,-150 120,-60 150,0 Z" fill="{gold}"/>']
    for cx, cy in ((-110, -20), (-80, -50), (-40, -90), (10, -120), (50, -80), (90, -40), (120, -14), (-20, -40), (30, -20), (-60, -10), (70, -110), (-10, -150)):
        p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="9" fill="#ffe680" stroke="{dark}" stroke-width="3"/>')
    p.append('<g transform="translate(-70 -90) rotate(-30)"><ellipse cx="0" cy="-30" rx="11" ry="15" fill="#dfe6f2" stroke="#9aa7bd" stroke-width="3"/>'
             '<rect x="-3" y="-16" width="6" height="40" rx="3" fill="#dfe6f2" stroke="#9aa7bd" stroke-width="2"/></g>')
    p.append('<g transform="translate(80 -70) rotate(40)"><ellipse cx="0" cy="-30" rx="11" ry="15" fill="#dfe6f2" stroke="#9aa7bd" stroke-width="3"/>'
             '<rect x="-3" y="-16" width="6" height="40" rx="3" fill="#dfe6f2" stroke="#9aa7bd" stroke-width="2"/></g>')
    for bx, by, c in ((-30, -60, "#3f7be8"), (40, -140, "#e2445c"), (110, -60, "#4cbf6b"), (-120, -40, "#9b6ef3")):
        p.append(f'<circle cx="{bx}" cy="{by}" r="11" fill="{c}"/><circle cx="{bx - 3}" cy="{by - 3}" r="2" fill="#fff"/><circle cx="{bx + 3}" cy="{by + 3}" r="2" fill="#fff"/>')
    p.append('<g transform="translate(-6 -100)"><path d="M-30,0 L-30,-30 L-15,-16 L0,-36 L15,-16 L30,-30 L30,0 Z" fill="#ffe680" stroke="#c9861a" stroke-width="3"/>'
             '<circle cx="0" cy="-12" r="6" fill="#e2445c"/></g>')
    p.append(sparkles([(-90, -110), (60, -170), (130, -90), (-140, -60), (20, -60)], "#ffffff", 3))
    if spill:
        for cx, cy, a in ((-190, -30, 20), (-210, -8, -10), (190, -40, -20), (220, -12, 30), (160, -90, 10)):
            p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="14" ry="8" fill="#ffe680" stroke="{dark}" stroke-width="3" transform="rotate({a} {cx} {cy})"/>')
        p.append('<path d="M-200,-60 l-10,-8 M-186,-70 l-4,-12 M206,-70 l10,-8 M190,-80 l4,-12" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.8"/>')
    if top:
        p.append(top)
    return g("".join(p), x, y, s)


def kite_friend(x, y, s=1, color="#ffd23f", trim="#ef5350", mood="happy", string=None, cut=False, angle=0):
    """A kite with a face, for a world where kites talk. Centred at (x, y), about 110*s tall.
    mood: as _tiny_face (happy | laugh | surprised | sad | cross | sleepy).
    string=(x2, y2) draws its string to that point; cut=True draws a short snapped string instead."""
    out = ""
    if string and not cut:
        out += f'<path d="M{x},{y + 40*s:.0f} Q{(x + string[0]) / 2 + 40:.0f},{(y + string[1]) / 2:.0f} {string[0]},{string[1]}" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.9"/>'
    inner = (f'<path d="M0,-60 L44,0 L0,60 L-44,0 Z" fill="{color}" stroke="{trim}" stroke-width="4" stroke-linejoin="round"/>'
             '<path d="M0,60 q-20,20 0,40 q20,20 0,40" fill="none" stroke="#ffffff" stroke-width="2.5"/>'
             + "".join(f'<path d="M-10,{86 + i*28} l10,6 l10,-6 l-10,-6 Z" fill="{c}"/>' for i, c in enumerate(("#ef5350", "#3f7be8", "#4cbf6b")))
             + '<ellipse cx="0" cy="-6" rx="24" ry="20" fill="#ffffff" opacity="0.35"/>'
             + _tiny_face(0, -10, mood, "#2c2250", 1.5))
    if cut:
        inner += ('<path d="M0,40 q10,14 -4,26 q-10,8 2,18" fill="none" stroke="#ffffff" stroke-width="2"/>'
                  '<path d="M-6,84 l8,4 M-2,80 l10,-2" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>')
    return out + g(f'<g transform="rotate({angle})">{inner}</g>', x, y, s)


def giant_turnip(x, y, s=1, buried=True, mood=None):
    """A giant white-and-purple turnip (Rübe), its middle at ground level (x, y).
    About 300*s wide. buried=True: only the purple top and leaves show above the soil;
    False: the whole round root with its tail, popped out of the ground.
    mood: None | happy | surprised | sleepy (a little face on it)."""
    leaves = "".join(f'<path d="M0,-120 C{dx * 0.4:.0f},-180 {dx},{-230 + abs(dx) * 0.3:.0f} {dx * 1.2:.0f},{-300 + abs(dx) * 0.6:.0f} '
                     f'C{dx * 0.6 + 30:.0f},{-260 + abs(dx) * 0.4:.0f} {dx * 0.2 + 10:.0f},-190 0,-120 Z" fill="{c}"/>'
                     for dx, c in ((-110, "#3f9a55"), (-40, "#4cbf6b"), (40, "#3fae6a"), (110, "#4cbf6b"), (0, "#5cc46a")))
    body = ('<path d="M0,-130 C110,-130 150,-40 130,20 C110,80 40,100 0,140 C-40,100 -110,80 -130,20 C-150,-40 -110,-130 0,-130 Z" fill="#fbf6ee"/>'
            '<path d="M0,-130 C110,-130 150,-40 136,-10 C80,-30 -80,-30 -136,-10 C-150,-40 -110,-130 0,-130 Z" fill="#9b4fb5"/>'
            '<path d="M-60,-100 C-80,-80 -90,-50 -88,-30" fill="none" stroke="#c98ee0" stroke-width="10" stroke-linecap="round" opacity="0.7"/>'
            '<path d="M0,140 q6,30 -4,60" fill="none" stroke="#e8dccb" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M-60,50 q20,6 30,0 M40,70 q16,4 26,-4" fill="none" stroke="#e8dccb" stroke-width="4" stroke-linecap="round"/>')
    face = ""
    if mood:
        face = _tiny_face(0, -70, mood, "#3a1f4a", 2.2)
    if buried:
        inner = (leaves + f'<clipPath id="turnipclip"><rect x="-200" y="-200" width="400" height="200"/></clipPath>'
                 f'<g clip-path="url(#turnipclip)">{body}{face}</g>'
                 '<ellipse cx="0" cy="0" rx="170" ry="22" fill="#7a5236"/><ellipse cx="0" cy="-4" rx="150" ry="12" fill="#8a6446"/>')
    else:
        inner = leaves + body + face
    return g(inner, x, y, s)


def garden_bed(y=470, color="#8a6446", grass="#4cbf6b"):
    """Grass and a dug brown vegetable patch from y down."""
    return (f'<rect y="{y}" width="600" height="{600 - y}" fill="{grass}"/>'
            f'<path d="M-10,{y + 30} Q300,{y + 10} 610,{y + 30} V{y + 110} Q300,{y + 130} -10,{y + 110} Z" fill="{color}"/>'
            + "".join(f'<path d="M{x},{y + 60} q20,-10 40,0" fill="none" stroke="#6b4a32" stroke-width="4" stroke-linecap="round"/>' for x in range(20, 600, 90)))


# ---------------------------------------------------------------- 2026-12-07: the puddle kingdom

def puddle(x, y, rx=130, ry=28, sky_color="#bfe3ff"):
    """A round, shiny rain puddle on the ground, centred at (x, y)."""
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#5a9ad8"/>'
            f'<ellipse cx="{x}" cy="{y - 2}" rx="{rx - 10}" ry="{ry - 7}" fill="{sky_color}" opacity="0.55"/>'
            f'<ellipse cx="{x - rx*0.35:.0f}" cy="{y - ry*0.3:.0f}" rx="{rx*0.25:.0f}" ry="{ry*0.18:.0f}" fill="#ffffff" opacity="0.7"/>'
            f'<ellipse cx="{x + rx*0.3:.0f}" cy="{y + 2}" rx="{rx*0.5:.0f}" ry="{ry*0.45:.0f}" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.5"/>')


def puddle_world(gid="pw"):
    """Inside the Puddle Kingdom: green-blue water light, the shiny puddle 'ceiling'
    far above with light falling through, reeds at the sides and a mossy floor."""
    rays = "".join(f'<path d="M{a},40 L{a - 40},470 L{a + 40},470 L{a + 30},40 Z" fill="#e8fff4" opacity="0.10"/>' for a in (140, 300, 450))
    reeds = "".join(f'<path d="M{rx},600 Q{rx + bend},{380 - h} {rx + bend * 2},{300 - h}" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
                    f'<ellipse cx="{rx + bend * 2}" cy="{316 - h}" rx="9" ry="24" fill="#8a5a36"/>'
                    for rx, bend, h, c in ((20, 6, 0, "#3f9a55"), (50, -4, 40, "#4cbf6b"), (565, -6, 20, "#3f9a55"), (590, 4, -20, "#4cbf6b")))
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd6c8"/>'
            f'<stop offset="1" stop-color="#2f8a7a"/></linearGradient></defs><rect width="600" height="600" fill="url(#{gid})"/>'
            '<path d="M0,40 Q75,26 150,40 T300,40 T450,40 T600,40 V0 H0 Z" fill="#bfe3ff" opacity="0.8"/>'
            + rays + reeds
            + '<path d="M0,480 Q150,460 300,476 T600,470 V600 H0 Z" fill="#3f9a55"/>'
            + '<path d="M0,500 Q160,486 320,500 T600,494 V600 H0 Z" fill="#358a4a"/>')


def lily_pad(x, y, s=1, bloom=False):
    """A flat round lily pad with a notch, centred at (x, y). About 160*s wide."""
    out = ('<path d="M0,0 L-14,-22 A80,26 0 1 0 14,-22 Z" fill="#4cbf6b" transform="translate(0 22)"/>'
           '<path d="M0,22 L-40,10 M0,22 L40,8 M0,22 L0,-2" stroke="#3f9a55" stroke-width="2.5" stroke-linecap="round"/>')
    if bloom:
        out += ''.join(f'<ellipse cx="50" cy="-6" rx="8" ry="18" fill="#ffb3cf" transform="rotate({a} 50 6)"/>' for a in (-50, -25, 0, 25, 50)) \
               + '<circle cx="50" cy="4" r="6" fill="#ffd23f"/>'
    return g(out, x, y, s)


def rain_drum(x, y, s=1, cracked=False):
    """The Rain Drum of the Puddle Kingdom, base centre at (x, y). About 200*s wide, 180*s tall.
    cracked=True draws a long crack across its skin."""
    cords = "".join(f'<path d="M{-90 + i*30},-150 L{-75 + i*30},-30" stroke="#ffd23f" stroke-width="4"/>' for i in range(7)) \
        + "".join(f'<path d="M{-75 + i*30},-150 L{-90 + i*30},-30" stroke="#ffd23f" stroke-width="4"/>' for i in range(7))
    p = ['<ellipse cx="0" cy="-6" rx="100" ry="14" fill="#000000" opacity="0.18"/>',
         '<path d="M-95,-150 L-95,-26 Q0,6 95,-26 L95,-150 Z" fill="#3f7be8"/>',
         '<clipPath id="drumside"><path d="M-95,-150 L-95,-26 Q0,6 95,-26 L95,-150 Z"/></clipPath>',
         f'<g clip-path="url(#drumside)">{cords}</g>',
         '<path d="M-95,-34 Q0,-2 95,-34" fill="none" stroke="#d42f3c" stroke-width="12"/>',
         '<path d="M-95,-140 Q0,-110 95,-140" fill="none" stroke="#d42f3c" stroke-width="10"/>',
         '<ellipse cx="0" cy="-152" rx="98" ry="30" fill="#e8f6ff" stroke="#ffd23f" stroke-width="8"/>',
         '<ellipse cx="-30" cy="-158" rx="26" ry="8" fill="#ffffff" opacity="0.8"/>',
         raindrop(0, -80, 14, "#bfe3ff")]
    if cracked:
        p.append('<path d="M-80,-158 L-50,-146 L-30,-162 L0,-144 L20,-160 L48,-146 L70,-156" fill="none" stroke="#3a2a4a" stroke-width="4" stroke-linejoin="round"/>')
    return g("".join(p), x, y, s)


def tiny_crown(x, y, s=1, color="#ffd23f"):
    """A little gold crown sitting with its base centre at (x, y). About 40*s wide."""
    return g(f'<path d="M-20,0 L-22,-24 L-10,-12 L0,-28 L10,-12 L22,-24 L20,0 Z" fill="{color}" stroke="#c9861a" stroke-width="2" stroke-linejoin="round"/>'
             '<circle cx="0" cy="-8" r="3.5" fill="#ef5350"/>', x, y, s)


def frog_queen(x, y, s=1, mood="happy", croak=False):
    """The Frog Queen: Dadu the frog's shape, in a little crown and a pearl necklace."""
    extra = ('<path d="M-22,-18 Q0,-6 22,-18" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="1 6" stroke-linecap="round"/>'
             + tiny_crown(0, -66, 0.9))
    return g(frog(0, 0, 1, mood, croak) + extra, x, y, s)


def toad(x, y, s=1, mood="grumpy", croak=False):
    """Grumbel the old toad, sitting and facing us, feet at (x, y). About 150*s wide.
    mood: grumpy | sad | happy | surprised | proud. croak=True puffs out his big throat."""
    skin, dark, belly, ink = "#a07a46", "#7a5a32", "#ead8a6", "#2a1d10"
    warts = "".join(f'<circle cx="{wx}" cy="{wy}" r="{r}" fill="{dark}"/>' for wx, wy, r in
                    ((-38, -48, 4), (-22, -66, 3), (30, -60, 4), (44, -40, 3), (-48, -30, 3), (12, -70, 2.5)))
    p = [f'<ellipse cx="-50" cy="-8" rx="30" ry="13" fill="{dark}"/><ellipse cx="50" cy="-8" rx="30" ry="13" fill="{dark}"/>',
         f'<ellipse cx="0" cy="-40" rx="62" ry="40" fill="{skin}"/><ellipse cx="0" cy="-24" rx="38" ry="22" fill="{belly}"/>', warts,
         f'<path d="M-22,-8 l-10,8 M22,-8 l10,8" stroke="{skin}" stroke-width="10" stroke-linecap="round"/>',
         f'<circle cx="-28" cy="-74" r="16" fill="{skin}"/><circle cx="28" cy="-74" r="16" fill="{skin}"/>',
         '<circle cx="-28" cy="-74" r="9" fill="#ffe680"/><circle cx="28" cy="-74" r="9" fill="#ffe680"/>',
         f'<circle cx="-27" cy="-73" r="4.6" fill="{ink}"/><circle cx="29" cy="-73" r="4.6" fill="{ink}"/>']
    if mood in ("grumpy", "sad"):   # heavy, sleepy-looking lids over the top of each eye
        p.append(f'<path d="M-45,-73 A17,17 0 0 1 -11,-73 Z" fill="{skin}"/><path d="M11,-73 A17,17 0 0 1 45,-73 Z" fill="{skin}"/>'
                 f'<path d="M-45,-73 H-11 M11,-73 H45" stroke="{dark}" stroke-width="2.5" stroke-linecap="round"/>')
    if croak:
        p.append('<ellipse cx="0" cy="-22" rx="30" ry="24" fill="#f2d36a" opacity="0.95"/>'
                 f'<ellipse cx="0" cy="-50" rx="14" ry="7" fill="#7a2a2a"/>')
    elif mood == "grumpy":
        p.append(f'<path d="M-24,-46 Q0,-56 24,-46" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    elif mood == "sad":
        p.append(f'<path d="M-18,-44 Q0,-54 18,-44" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 '<path d="M-36,-62 q-5,10 0,14 q5,-4 0,-14 Z M36,-62 q-5,10 0,14 q5,-4 0,-14 Z" fill="#9fd0ff"/>')
    elif mood == "surprised":
        p.append(f'<ellipse cx="0" cy="-48" rx="8" ry="9" fill="{ink}"/>')
    else:   # happy / proud
        p.append(f'<path d="M-26,-54 Q0,-34 26,-54" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
                 '<ellipse cx="-42" cy="-52" rx="7" ry="4" fill="#ff8fb1" opacity="0.6"/><ellipse cx="42" cy="-52" rx="7" ry="4" fill="#ff8fb1" opacity="0.6"/>')
    return g("".join(p), x, y, s)


def medal(x, y, s=1):
    """A round gold medal on a red ribbon, hanging from (x, y)."""
    return g('<path d="M-10,0 L0,26 L10,0" fill="none" stroke="#d42f3c" stroke-width="7"/>'
             '<circle cx="0" cy="36" r="13" fill="#ffd23f" stroke="#c9861a" stroke-width="2.5"/>'
             + star(0, 36, 6, "#fff3a8"), x, y, s)


# ---------------------------------------------------------------- 2026-12-07: four old musicians

def _animal_mouth(cx, cy, mood, ink, r=1.0):
    if mood == "sing":
        return f'<ellipse cx="{cx}" cy="{cy + 3*r:.1f}" rx="{6*r:.1f}" ry="{8*r:.1f}" fill="#7a2a2a" stroke="{ink}" stroke-width="{1.5*r:.1f}"/>'
    if mood in ("surprised", "scared"):
        return f'<ellipse cx="{cx}" cy="{cy + 2*r:.1f}" rx="{4*r:.1f}" ry="{5*r:.1f}" fill="{ink}"/>'
    if mood == "sad":
        return f'<path d="M{cx - 7*r:.1f},{cy + 4*r:.1f} Q{cx},{cy - 2*r:.1f} {cx + 7*r:.1f},{cy + 4*r:.1f}" fill="none" stroke="{ink}" stroke-width="{2.4*r:.1f}" stroke-linecap="round"/>'
    return f'<path d="M{cx - 8*r:.1f},{cy - r:.1f} Q{cx},{cy + 8*r:.1f} {cx + 8*r:.1f},{cy - r:.1f}" fill="none" stroke="{ink}" stroke-width="{2.4*r:.1f}" stroke-linecap="round"/>'


def _animal_eye(cx, cy, mood, ink, r=1.0):
    if mood == "sing":
        return f'<path d="M{cx - 5*r:.1f},{cy:.1f} q{5*r:.1f},{-5*r:.1f} {10*r:.1f},0" fill="none" stroke="{ink}" stroke-width="{2.4*r:.1f}" stroke-linecap="round"/>'
    big = 5.2 if mood in ("surprised", "scared") else 4.2
    out = f'<circle cx="{cx}" cy="{cy}" r="{big*r:.1f}" fill="{ink}"/><circle cx="{cx + 1.3*r:.1f}" cy="{cy - 1.5*r:.1f}" r="{1.4*r:.1f}" fill="#ffffff"/>'
    if mood == "sad":
        out += f'<path d="M{cx - 6*r:.1f},{cy - 9*r:.1f} l{11*r:.1f},{4*r:.1f}" stroke="{ink}" stroke-width="{2*r:.1f}" stroke-linecap="round"/>'
    return out


def donkey(x, y, s=1, mood="happy", flip=False):
    """Esel the old grey donkey, standing, facing right, hooves at (x, y). About 260*s wide,
    260*s tall. mood: happy | sad | sing | surprised."""
    fur, dark, light, ink = "#9c9aa8", "#6d6b7a", "#dcd8e2", "#2a2433"
    droop = 40 if mood == "sad" else 0
    p = [f'<path d="M-82,-128 C-104,-110 -104,-80 -98,-60" fill="none" stroke="{fur}" stroke-width="7" stroke-linecap="round"/>'
         f'<ellipse cx="-98" cy="-56" rx="7" ry="12" fill="{dark}"/>']
    for lx in (-62, -36, 34, 60):
        p.append(f'<rect x="{lx - 9}" y="-96" width="18" height="90" rx="8" fill="{fur}"/><rect x="{lx - 10}" y="-14" width="20" height="14" rx="4" fill="{dark}"/>')
    p += [f'<ellipse cx="0" cy="-112" rx="92" ry="46" fill="{fur}"/><ellipse cx="0" cy="-96" rx="60" ry="22" fill="{light}" opacity="0.6"/>',
          f'<path d="M46,-140 L84,-214 L122,-196 L92,-118 Z" fill="{fur}"/>',
          f'<path d="M50,-146 L86,-216" stroke="{dark}" stroke-width="12" stroke-linecap="round"/>']
    ears = (f'<ellipse cx="94" cy="-262" rx="11" ry="34" fill="{fur}" transform="rotate({-15 - droop} 96 -232)"/>'
            f'<ellipse cx="94" cy="-262" rx="5" ry="24" fill="#e8b0c0" transform="rotate({-15 - droop} 96 -232)"/>'
            f'<ellipse cx="114" cy="-258" rx="11" ry="34" fill="{fur}" transform="rotate({20 + droop} 112 -230)"/>')
    p += [ears, f'<ellipse cx="114" cy="-210" rx="36" ry="30" fill="{fur}"/>',
          f'<ellipse cx="140" cy="-188" rx="26" ry="22" fill="{light}"/>',
          f'<circle cx="150" cy="-196" r="3" fill="{dark}"/>',
          _animal_eye(112, -218, mood, ink), _animal_mouth(142, -176, mood, ink, 0.9),
          '<ellipse cx="122" cy="-198" rx="6" ry="4" fill="#ff8fb1" opacity="0.6"/>']
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def dog(x, y, s=1, mood="happy", flip=False):
    """Hund the old hound, standing, facing right, paws at (x, y). About 170*s wide, 150*s tall.
    mood: happy | sad | sing | surprised."""
    fur, dark, light, ink = "#c8955a", "#8a5a30", "#f2dcb8", "#2a1b14"
    tail = "M-62,-66 Q-90,-80 -86,-110" if mood != "sad" else "M-62,-62 Q-84,-50 -88,-30"
    p = [f'<path d="{tail}" fill="none" stroke="{fur}" stroke-width="10" stroke-linecap="round"/>']
    for lx in (-44, -24, 26, 44):
        p.append(f'<rect x="{lx - 7}" y="-56" width="14" height="54" rx="6" fill="{fur}"/><ellipse cx="{lx + 3}" cy="-3" rx="10" ry="5" fill="{light}"/>')
    p += [f'<ellipse cx="0" cy="-64" rx="66" ry="30" fill="{fur}"/><ellipse cx="-14" cy="-72" rx="24" ry="14" fill="{dark}" opacity="0.6"/>',
          f'<ellipse cx="62" cy="-104" rx="32" ry="30" fill="{fur}"/>',
          f'<ellipse cx="90" cy="-94" rx="22" ry="15" fill="{light}"/><ellipse cx="108" cy="-100" rx="7" ry="6" fill="{ink}"/>',
          f'<ellipse cx="46" cy="-92" rx="13" ry="28" fill="{dark}" transform="rotate({10 if mood != "sad" else 2} 46 -116)"/>',
          _animal_eye(72, -114, mood, ink), _animal_mouth(94, -84, mood, ink, 0.8),
          '<ellipse cx="80" cy="-98" rx="5" ry="3.5" fill="#ff8fb1" opacity="0.6"/>']
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def cat(x, y, s=1, mood="happy", color="#9a9aa6"):
    """Katze the old tabby cat, sitting and facing us, feet at (x, y). About 110*s wide, 150*s tall.
    mood: happy | sad | sing | surprised."""
    ink, stripe = "#2a2433", "#6d6b7a"
    p = [f'<path d="M30,-10 C70,-10 76,-60 54,-74" fill="none" stroke="{color}" stroke-width="10" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="-44" rx="36" ry="44" fill="{color}"/><ellipse cx="0" cy="-34" rx="20" ry="28" fill="#eceaf2"/>',
         f'<ellipse cx="-16" cy="-4" rx="12" ry="7" fill="{color}"/><ellipse cx="16" cy="-4" rx="12" ry="7" fill="{color}"/>',
         f'<path d="M-30,-118 L-34,-150 L-8,-130 Z M30,-118 L34,-150 L8,-130 Z" fill="{color}"/>',
         '<path d="M-28,-124 L-30,-142 L-16,-130 Z M28,-124 L30,-142 L16,-130 Z" fill="#e8b0c0"/>',
         f'<circle cx="0" cy="-108" r="32" fill="{color}"/>',
         f'<path d="M-10,-138 l2,10 M0,-140 v12 M10,-138 l-2,10" stroke="{stripe}" stroke-width="3" stroke-linecap="round"/>',
         f'<path d="M-34,-50 h12 M-34,-38 h10 M34,-50 h-12 M34,-38 h-10" stroke="{stripe}" stroke-width="4" stroke-linecap="round"/>']
    if mood == "sing":
        p.append(_animal_eye(-12, -112, mood, ink) + _animal_eye(12, -112, mood, ink))
    else:
        for ex in (-12, 12):
            big = 7 if mood in ("surprised", "scared") else 6
            p.append(f'<ellipse cx="{ex}" cy="-112" rx="{big}" ry="{big + 1}" fill="#b8e06a"/><ellipse cx="{ex}" cy="-112" rx="2.4" ry="{big - 1}" fill="{ink}"/>')
        if mood == "sad":
            p.append(f'<path d="M-20,-124 l12,4 M20,-124 l-12,4" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>')
    p += ['<path d="M-4,-100 L4,-100 L0,-95 Z" fill="#ff8fb1"/>',
          _animal_mouth(0, -90, mood, ink, 0.7),
          f'<path d="M-8,-98 l-24,-4 M-8,-95 l-24,4 M8,-98 l24,-4 M8,-95 l24,4" stroke="{ink}" stroke-width="1.2" opacity="0.6"/>',
          '<ellipse cx="-20" cy="-98" rx="5" ry="3.5" fill="#ff8fb1" opacity="0.6"/><ellipse cx="20" cy="-98" rx="5" ry="3.5" fill="#ff8fb1" opacity="0.6"/>']
    return g("".join(p), x, y, s)


def rooster(x, y, s=1, mood="happy", flip=False):
    """Hahn the old rooster, standing, facing right, feet at (x, y). About 120*s wide, 140*s tall.
    mood: happy | sad | sing | surprised."""
    body, dark, ink = "#c8553a", "#9a3a26", "#2a1b14"
    p = ['<path d="M-30,-60 C-70,-110 -60,-130 -40,-120 C-48,-100 -40,-80 -24,-66 Z" fill="#2f8a6a"/>',
         '<path d="M-30,-56 C-80,-80 -78,-108 -60,-100 C-60,-84 -46,-70 -26,-60 Z" fill="#1f5f4a"/>',
         '<path d="M-28,-52 C-70,-50 -76,-74 -60,-74 C-54,-62 -40,-58 -26,-56 Z" fill="#3fae7a"/>',
         '<path d="M-6,-24 L-10,0 M10,-24 L12,0 M-16,0 h12 M4,0 h14" stroke="#f2b13a" stroke-width="4" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="-48" rx="38" ry="30" fill="{body}"/><path d="M-20,-52 Q0,-34 22,-48" fill="none" stroke="{dark}" stroke-width="5" stroke-linecap="round"/>',
         f'<path d="M14,-66 L26,-100 L46,-94 L34,-60 Z" fill="{body}"/>',
         f'<circle cx="36" cy="-104" r="20" fill="{body}"/>',
         '<path d="M22,-118 q2,-14 10,-12 q2,-12 10,-8 q6,-8 10,2 q-8,8 -30,18 Z" fill="#ef3340"/>',
         '<path d="M44,-92 q4,12 -2,16 q-8,-4 -4,-16 Z" fill="#ef3340"/>']
    if mood == "sing":
        p.append('<path d="M54,-108 L74,-112 L56,-102 Z M54,-100 L72,-92 L54,-96 Z" fill="#f2b13a"/>')
        p.append(_animal_eye(40, -110, "sing", ink, 0.8))
    else:
        p.append('<path d="M54,-108 L70,-102 L54,-96 Z" fill="#f2b13a"/>')
        p.append(_animal_eye(42, -110, mood, ink, 0.8))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def robber(x, y, s=1, mood="happy", shirt="#3a3a4a", flip=False):
    """A round, rather silly robber in a striped shirt, woolly hat and eye mask, feet at (x, y).
    About 220*s tall. mood: happy (munching cake) | scared (arms up, running) | surprised."""
    skin, ink = "#e8b48a", "#1d1a24"
    stripes = "".join(f'<rect x="-50" y="{-150 + i*20}" width="100" height="9" fill="#f4f1ea"/>' for i in range(6))
    up = mood == "scared"
    arm = ('<path d="M-46,-120 L-74,-178 M46,-120 L74,-178" stroke="{c}" stroke-width="18" stroke-linecap="round"/>'
           '<circle cx="-74" cy="-180" r="11" fill="{k}"/><circle cx="74" cy="-180" r="11" fill="{k}"/>') if up else \
          ('<path d="M-46,-120 L-62,-70 M46,-120 L62,-70" stroke="{c}" stroke-width="18" stroke-linecap="round"/>'
           '<circle cx="-62" cy="-66" r="11" fill="{k}"/><circle cx="62" cy="-66" r="11" fill="{k}"/>')
    p = ['<path d="M-20,-50 L-24,-6 M20,-50 L24,-6" stroke="#4a4a5a" stroke-width="20" stroke-linecap="round"/>',
         '<ellipse cx="-26" cy="-4" rx="18" ry="8" fill="#2a2433"/><ellipse cx="26" cy="-4" rx="18" ry="8" fill="#2a2433"/>',
         arm.format(c=shirt, k=skin),
         f'<clipPath id="robberbody"><ellipse cx="0" cy="-96" rx="52" ry="60"/></clipPath><ellipse cx="0" cy="-96" rx="52" ry="60" fill="{shirt}"/>',
         f'<g clip-path="url(#robberbody)">{stripes}</g>',
         f'<circle cx="0" cy="-176" r="36" fill="{skin}"/>',
         '<path d="M-36,-182 Q-38,-222 0,-224 Q38,-222 36,-182 Z" fill="#d42f3c"/><circle cx="0" cy="-226" r="9" fill="#d42f3c"/>',
         '<rect x="-38" y="-186" width="76" height="20" rx="9" fill="#1d1a24"/>']
    big = 6.5 if mood in ("scared", "surprised") else 5
    p.append(f'<circle cx="-14" cy="-176" r="{big + 2}" fill="#ffffff"/><circle cx="14" cy="-176" r="{big + 2}" fill="#ffffff"/>'
             f'<circle cx="-14" cy="-176" r="{big - 2}" fill="{ink}"/><circle cx="14" cy="-176" r="{big - 2}" fill="{ink}"/>')
    if mood in ("scared", "surprised"):
        p.append(f'<ellipse cx="0" cy="-152" rx="8" ry="10" fill="{ink}"/>')
    else:
        p.append(f'<path d="M-12,-156 Q0,-144 12,-156" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def loot_sack(x, y, s=1):
    """A bulging brown sack with a candlestick, a spoon and a little clock peeping out, base centre (x, y)."""
    return g('<rect x="-30" y="-150" width="10" height="60" fill="#ffd23f"/><ellipse cx="-25" cy="-150" rx="14" ry="4" fill="#ffd23f"/>'
             '<path d="M14,-150 L24,-92" stroke="#cfd6e2" stroke-width="7" stroke-linecap="round"/><ellipse cx="12" cy="-158" rx="10" ry="14" fill="#cfd6e2"/>'
             '<circle cx="40" cy="-110" r="20" fill="#ef5350"/><circle cx="40" cy="-110" r="14" fill="#fffdf7"/><path d="M40,-110 v-9 M40,-110 h7" stroke="#2a2433" stroke-width="2.5"/>'
             '<path d="M-60,0 C-80,-60 -60,-110 -40,-112 Q0,-96 46,-112 C70,-100 82,-50 60,0 Z" fill="#b48a5a"/>'
             '<path d="M-40,-112 Q0,-96 46,-112" fill="none" stroke="#7a5236" stroke-width="6"/>'
             '<path d="M-30,-40 q20,8 40,0" fill="none" stroke="#8a6446" stroke-width="3" stroke-linecap="round"/>', x, y, s)


def music_notes(points, color="#ffffff"):
    """Little music notes floating at the given (x, y) points."""
    return "".join(f'<g transform="translate({nx} {ny})"><ellipse cx="0" cy="0" rx="8" ry="6" fill="{color}" transform="rotate(-20)"/>'
                   f'<path d="M7,-2 V-30 l12,6" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round"/></g>' for nx, ny in points)


# ---------------------------------------------------------------- 2026-12-07: Timtim the firefly

def jugnu(x, y, s=1, lit=True, mood="happy", flip=False):
    """Timtim the little firefly as a character, centred at (x, y), facing right. About 90*s long.
    lit=False: his tail lamp is dark and grey. mood: happy | scared | surprised | sad | laugh | sleepy."""
    tail = "#e8ff7a" if lit else "#8a8c7a"
    p = []
    if lit:
        p.append('<circle cx="-26" cy="6" r="46" fill="#e8ff7a" opacity="0.16"/><circle cx="-26" cy="6" r="26" fill="#e8ff7a" opacity="0.3"/>')
    p += ['<ellipse cx="-4" cy="-20" rx="16" ry="11" fill="#ffffff" opacity="0.75" transform="rotate(-35 -4 -20)"/>',
          '<ellipse cx="10" cy="-22" rx="16" ry="11" fill="#ffffff" opacity="0.75" transform="rotate(25 10 -22)"/>',
          '<ellipse cx="0" cy="0" rx="24" ry="14" fill="#5a4a7a"/>',
          f'<ellipse cx="-26" cy="6" rx="16" ry="13" fill="{tail}"/>',
          '<path d="M30,-14 q4,-16 14,-18 M24,-16 q-2,-16 6,-22" fill="none" stroke="#3a2f4a" stroke-width="2.2" stroke-linecap="round"/>',
          '<circle cx="46" cy="-32" r="3" fill="#3a2f4a"/><circle cx="30" cy="-38" r="3" fill="#3a2f4a"/>',
          '<circle cx="28" cy="-2" r="17" fill="#ffcf7a"/>',
          _tiny_face(30, -5, {"scared": "surprised"}.get(mood, mood), "#2c2250", 0.75)]
    if mood == "scared":
        p.append('<path d="M14,-22 l5,4 M42,-22 l-5,4" stroke="#2c2250" stroke-width="1.6" stroke-linecap="round"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


# ---------------------------------------------------------------- 2026-12-08: Pippa the penguin, the Wichtel
# workshop, and the balloon town

def penguin(x, y, s=1, mood="happy", pose="stand", angle=None, bow="#ff7fb6", holding=None, flip=False):
    """Pippa the little penguin, facing us, feet at (x, y). About 150*s tall.
    mood: happy | sad | surprised | scared | laugh | proud
    pose: stand (flippers down) | flap (flippers up) | swim (lying flat, head to the right,
    for zooming through water or sliding on her tummy; angle= tilts her, default 80).
    bow: colour of the little bow on her head (None for none). holding: svg at her beak."""
    black, white, orange, ink = "#23283a", "#fbfaf6", "#ff9a3d", "#1a1d2a"
    p = [f'<ellipse cx="-16" cy="-4" rx="15" ry="7" fill="{orange}"/><ellipse cx="16" cy="-4" rx="15" ry="7" fill="{orange}"/>']
    if pose == "flap":
        p.append(f'<ellipse cx="-50" cy="-96" rx="11" ry="36" fill="{black}" transform="rotate(-50 -50 -96)"/>'
                 f'<ellipse cx="50" cy="-96" rx="11" ry="36" fill="{black}" transform="rotate(50 50 -96)"/>')
    elif pose == "swim":
        p.append(f'<ellipse cx="-36" cy="-40" rx="10" ry="34" fill="{black}" transform="rotate(20 -36 -40)"/>'
                 f'<ellipse cx="36" cy="-40" rx="10" ry="34" fill="{black}" transform="rotate(-20 36 -40)"/>')
    else:
        p.append(f'<ellipse cx="-42" cy="-58" rx="11" ry="34" fill="{black}" transform="rotate(16 -42 -58)"/>'
                 f'<ellipse cx="42" cy="-58" rx="11" ry="34" fill="{black}" transform="rotate(-16 42 -58)"/>')
    p.append(f'<ellipse cx="0" cy="-66" rx="44" ry="62" fill="{black}"/>'
             f'<path d="M0,-12 C-34,-12 -36,-56 -30,-84 C-26,-108 -16,-112 -8,-100 Q0,-92 8,-100 C16,-112 26,-108 30,-84 C36,-56 34,-12 0,-12 Z" fill="{white}"/>')
    ey, er = -96, 1.0
    if mood in ("surprised", "scared"):
        p.append(f'<circle cx="-12" cy="{ey}" r="7" fill="#ffffff" stroke="{ink}" stroke-width="1.5"/><circle cx="12" cy="{ey}" r="7" fill="#ffffff" stroke="{ink}" stroke-width="1.5"/>'
                 f'<circle cx="-12" cy="{ey + 1}" r="3.4" fill="{ink}"/><circle cx="12" cy="{ey + 1}" r="3.4" fill="{ink}"/>')
    elif mood in ("laugh", "proud"):
        p.append(f'<path d="M-18,{ey + 2} q6,-8 12,0 M6,{ey + 2} q6,-8 12,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    else:
        p.append(f'<circle cx="-12" cy="{ey}" r="4.6" fill="{ink}"/><circle cx="12" cy="{ey}" r="4.6" fill="{ink}"/>'
                 f'<circle cx="-10.6" cy="{ey - 1.6}" r="1.5" fill="#fff"/><circle cx="13.4" cy="{ey - 1.6}" r="1.5" fill="#fff"/>')
    if mood == "sad":
        p.append(f'<path d="M-20,{ey - 9} l11,4 M20,{ey - 9} l-11,4" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>'
                 f'<path d="M-15,{ey + 8} q-5,10 0,13 q5,-3 0,-13 Z" fill="#9fd0ff"/>')
    if mood in ("surprised", "scared", "laugh"):
        p.append(f'<path d="M-8,-86 L0,-80 L8,-86 Z" fill="{orange}"/><path d="M-8,-84 L0,-70 L8,-84 Z" fill="#e0782a"/>'
                 '<path d="M-5,-82 L0,-76 L5,-82 Z" fill="#7a2a2a"/>')
    else:
        p.append(f'<path d="M-9,-86 L0,-74 L9,-86 Z" fill="{orange}"/>')
    if mood == "proud":
        p.append(f'<path d="M-4,-50 q4,-6 8,0" fill="none" stroke="#e3d9c8" stroke-width="2"/>')
    p.append('<ellipse cx="-24" cy="-82" rx="6" ry="3.5" fill="#ff8fb1" opacity="0.7"/><ellipse cx="24" cy="-82" rx="6" ry="3.5" fill="#ff8fb1" opacity="0.7"/>')
    if bow:
        p.append(f'<path d="M14,-124 l-14,-8 v16 Z M14,-124 l14,-8 v16 Z" fill="{bow}"/><circle cx="14" cy="-124" r="4" fill="{bow}"/>')
    if holding:
        p.append(g(holding, 0, -72))
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    if pose == "swim":
        a = 80 if angle is None else angle
        inner = f'<g transform="rotate({a}) translate(0 66)">{inner}</g>'
    elif angle:
        inner = f'<g transform="rotate({angle})">{inner}</g>'
    return g(inner, x, y, s)


def ice_sea(y=430, gid="icesea", deep="#1d4f86", top="#3f86c8"):
    """Cold blue sea from y down to the bottom of the picture, with little waves on top."""
    waves = "".join(f'<path d="M{i*60},{y} q15,-10 30,0 t30,0" fill="none" stroke="#bfe3ff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>'
                    for i in range(10))
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{deep}"/></linearGradient></defs>'
            f'<rect y="{y}" width="{W}" height="{H - y}" fill="url(#{gid})"/>' + waves)


def ice_floe(x, y, w=220, h=50, snow=True):
    """A flat block of floating ice, top centre at (x, y), w wide; the underwater part shows paler."""
    hw = w / 2
    out = (f'<path d="M{x - hw:.0f},{y} L{x + hw:.0f},{y} L{x + hw - 24:.0f},{y + h * 2.2:.0f} L{x - hw + 30:.0f},{y + h * 2.2:.0f} Z" fill="#bfe3ff" opacity="0.35"/>'
           f'<path d="M{x - hw:.0f},{y} L{x + hw:.0f},{y} L{x + hw - 8:.0f},{y + h:.0f} L{x - hw + 10:.0f},{y + h:.0f} Z" fill="#e6f4ff"/>'
           f'<path d="M{x - hw + 10:.0f},{y + h * 0.55:.0f} L{x + hw - 12:.0f},{y + h * 0.55:.0f}" stroke="#bcd8f0" stroke-width="3"/>')
    if snow:
        out += f'<path d="M{x - hw:.0f},{y} Q{x - hw / 2:.0f},{y - 14} {x:.0f},{y - 4} T{x + hw:.0f},{y} Z" fill="#ffffff"/>'
    return out


def iceberg(x, y, s=1, color="#e6f4ff", shade="#bcd8f0"):
    """A tall pointy iceberg, base centre at (x, y). About 220*s wide, 200*s tall."""
    return g(f'<path d="M-110,0 L-60,-120 L-30,-90 L10,-200 L60,-110 L80,-130 L110,0 Z" fill="{color}"/>'
             f'<path d="M10,-200 L60,-110 L80,-130 L110,0 L30,0 Z" fill="{shade}"/>'
             '<path d="M-60,-120 L-44,-100 M10,-200 L2,-160" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>', x, y, s)


def mitten(x, y, s=1, color="#e2445c", angle=0):
    """A knitted mitten, centred at (x, y). About 40*s tall."""
    return g(f'<g transform="rotate({angle})"><path d="M-12,16 L-14,-6 Q-14,-22 0,-22 Q14,-22 13,-4 L12,16 Z" fill="{color}"/>'
             f'<ellipse cx="-15" cy="0" rx="6" ry="9" fill="{color}" transform="rotate(-25 -15 0)"/>'
             '<rect x="-14" y="12" width="28" height="9" rx="3" fill="#ffffff"/>'
             '<path d="M-6,-10 l3,4 l3,-4 l3,4" fill="none" stroke="#ffffff" stroke-width="1.6" opacity="0.7"/></g>', x, y, s)


def shoemaker(x, y, s=1, mood="happy", arms="down", apron="#8a5a3c"):
    """Hans the old shoemaker: white hair and beard, round glasses, a leather apron. Feet at (x, y),
    about 290*s tall. mood: happy | sad | surprised | laugh | tired.
    arms: down | hold (hands together in front) | up | point (right hand to the side)."""
    skin, ink, shirt, trousers, hair = "#f0c4a0", "#2a1810", "#f4efe2", "#4a5a7a", "#f4f4f0"
    p = [f'<rect x="-36" y="-110" width="30" height="104" rx="10" fill="{trousers}"/><rect x="6" y="-110" width="30" height="104" rx="10" fill="{trousers}"/>',
         '<ellipse cx="-24" cy="-4" rx="22" ry="9" fill="#3a2a1e"/><ellipse cx="24" cy="-4" rx="22" ry="9" fill="#3a2a1e"/>',
         f'<path d="M-48,-196 Q0,-210 48,-196 L54,-100 Q0,-92 -54,-100 Z" fill="{shirt}" stroke="#e3d9c8" stroke-width="2"/>',
         f'<path d="M-34,-170 L34,-170 L40,-70 Q0,-62 -40,-70 Z" fill="{apron}"/>',
         f'<path d="M-34,-170 L-26,-200 M34,-170 L26,-200" stroke="{apron}" stroke-width="6"/>',
         '<rect x="-16" y="-134" width="32" height="22" rx="4" fill="#00000022"/>']
    hands = {"down": ((-62, -106), (62, -106)), "hold": ((-18, -140), (18, -140)),
             "up": ((-80, -260), (80, -260)), "point": ((-62, -106), (112, -190))}[arms]
    for (sx, sy), (hx, hy) in zip(((-44, -192), (44, -192)), hands):
        p.append(f'<path d="M{sx},{sy} L{hx},{hy}" stroke="{shirt}" stroke-width="22" stroke-linecap="round"/>'
                 f'<circle cx="{hx}" cy="{hy}" r="11" fill="{skin}"/>')
    p.append(f'<rect x="-10" y="-218" width="20" height="16" fill="{skin}"/>'
             f'<ellipse cx="-34" cy="-246" rx="7" ry="10" fill="{skin}"/><ellipse cx="34" cy="-246" rx="7" ry="10" fill="{skin}"/>'
             f'<ellipse cx="0" cy="-248" rx="34" ry="38" fill="{skin}"/>'
             f'<path d="M-36,-252 Q-44,-226 -30,-218 M36,-252 Q44,-226 30,-218" fill="none" stroke="{hair}" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M-30,-238 Q-30,-196 0,-192 Q30,-196 30,-238 Q16,-222 0,-224 Q-16,-222 -30,-238 Z" fill="{hair}"/>'
             f'<path d="M-30,-268 Q0,-296 30,-268" fill="none" stroke="{hair}" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
    ey = -252
    if mood == "laugh":
        p.append(f'<path d="M-20,{ey + 2} q7,-8 14,0 M6,{ey + 2} q7,-8 14,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    elif mood == "tired":
        p.append(f'<path d="M-20,{ey} q7,4 14,0 M6,{ey} q7,4 14,0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>')
    else:
        r = 5 if mood == "surprised" else 3.8
        p.append(f'<circle cx="-13" cy="{ey}" r="{r}" fill="{ink}"/><circle cx="13" cy="{ey}" r="{r}" fill="{ink}"/>')
    if mood == "sad":
        p.append(f'<path d="M-22,{ey - 12} l12,4 M22,{ey - 12} l-12,4" stroke="#c9c4b8" stroke-width="3" stroke-linecap="round"/>')
    p.append(f'<circle cx="-13" cy="{ey}" r="11" fill="none" stroke="#8a6a3a" stroke-width="2.4"/><circle cx="13" cy="{ey}" r="11" fill="none" stroke="#8a6a3a" stroke-width="2.4"/>'
             f'<path d="M-2,{ey} h4" stroke="#8a6a3a" stroke-width="2.4"/>'
             f'<ellipse cx="0" cy="{ey + 14}" rx="7" ry="6" fill="#e89a8a"/>')
    if mood in ("surprised",):
        p.append(f'<ellipse cx="0" cy="{ey + 30}" rx="6" ry="7" fill="#7a2a2a"/>')
    elif mood == "sad":
        p.append(f'<path d="M-10,{ey + 32} Q0,{ey + 25} 10,{ey + 32}" fill="none" stroke="#7a2a2a" stroke-width="3" stroke-linecap="round"/>')
    elif mood == "laugh":
        p.append(f'<path d="M-12,{ey + 24} Q0,{ey + 40} 12,{ey + 24} Z" fill="#7a2a2a"/>')
    else:
        p.append(f'<path d="M-11,{ey + 26} Q0,{ey + 34} 11,{ey + 26}" fill="none" stroke="#7a2a2a" stroke-width="3" stroke-linecap="round"/>')
    if mood != "sad":
        p.append(f'<ellipse cx="-24" cy="{ey + 14}" rx="7" ry="4" fill="#ff8a8a" opacity="0.5"/><ellipse cx="24" cy="{ey + 14}" rx="7" ry="4" fill="#ff8a8a" opacity="0.5"/>')
    return g("".join(p), x, y, s)


def wichtel(x, y, s=1, mood="happy", clothes="rags", cap="#d42f3c", arms="down", flip=False):
    """A tiny Wichtel (elf shoemaker), feet at (x, y). About 120*s tall.
    clothes: rags (patched little shirt, bare feet) | new (red jacket, green trousers, cap, boots).
    cap: colour of the pointy cap (with new clothes). mood: happy | laugh | surprised | sad | cold.
    arms: down | up (cheering) | hammer (tapping with a tiny hammer)."""
    skin, ink = "#f3c9a8", "#2a1810"
    p = []
    if clothes == "new":
        p.append('<rect x="-14" y="-40" width="11" height="34" rx="4" fill="#3f8a4a"/><rect x="3" y="-40" width="11" height="34" rx="4" fill="#3f8a4a"/>'
                 '<ellipse cx="-10" cy="-4" rx="10" ry="5" fill="#5a3a22"/><ellipse cx="10" cy="-4" rx="10" ry="5" fill="#5a3a22"/>'
                 '<path d="M-20,-76 Q0,-84 20,-76 L24,-36 Q0,-30 -24,-36 Z" fill="#d42f3c"/>'
                 '<path d="M-22,-40 H22" stroke="#ffd23f" stroke-width="4"/><circle cx="0" cy="-60" r="2.4" fill="#ffd23f"/><circle cx="0" cy="-50" r="2.4" fill="#ffd23f"/>')
        sleeve = "#d42f3c"
    else:
        p.append(f'<rect x="-12" y="-38" width="9" height="34" rx="4" fill="{skin}"/><rect x="3" y="-38" width="9" height="34" rx="4" fill="{skin}"/>'
                 f'<ellipse cx="-8" cy="-3" rx="8" ry="4" fill="{skin}"/><ellipse cx="8" cy="-3" rx="8" ry="4" fill="{skin}"/>'
                 '<path d="M-18,-76 Q0,-82 18,-76 L22,-34 L14,-38 L8,-32 L0,-38 L-8,-32 L-14,-38 L-22,-34 Z" fill="#a8a090"/>'
                 '<rect x="-12" y="-62" width="10" height="10" fill="#8a8272"/><path d="M6,-56 l8,6 M14,-56 l-8,6" stroke="#6a6252" stroke-width="1.6"/>')
        sleeve = "#a8a090"
    hands = {"down": ((-28, -42), (28, -42)), "up": ((-32, -104), (32, -104)), "hammer": ((-26, -48), (30, -92))}[arms]
    for (sx, sy), (hx, hy) in zip(((-16, -72), (16, -72)), hands):
        p.append(f'<path d="M{sx},{sy} L{hx},{hy}" stroke="{sleeve}" stroke-width="9" stroke-linecap="round"/><circle cx="{hx}" cy="{hy}" r="5" fill="{skin}"/>')
    if arms == "hammer":
        p.append('<path d="M30,-92 L44,-110" stroke="#8a5a3c" stroke-width="4" stroke-linecap="round"/><rect x="36" y="-120" width="18" height="9" rx="2" fill="#7a7a86" transform="rotate(-50 45 -115)"/>')
    p.append(f'<path d="M-30,-102 L-20,-96 L-24,-88 Z M30,-102 L20,-96 L24,-88 Z" fill="{skin}"/>'
             f'<circle cx="0" cy="-96" r="22" fill="{skin}"/>')
    ey = -98
    if mood == "laugh":
        p.append(f'<path d="M-12,{ey + 1} q4,-5 8,0 M4,{ey + 1} q4,-5 8,0" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>'
                 f'<path d="M-7,{ey + 9} Q0,{ey + 19} 7,{ey + 9} Z" fill="#7a2a2a"/>')
    else:
        r = 3.6 if mood == "surprised" else 2.8
        p.append(f'<circle cx="-8" cy="{ey}" r="{r}" fill="{ink}"/><circle cx="8" cy="{ey}" r="{r}" fill="{ink}"/>')
        if mood == "surprised":
            p.append(f'<ellipse cx="0" cy="{ey + 12}" rx="3.5" ry="4.5" fill="#7a2a2a"/>')
        elif mood in ("sad", "cold"):
            p.append(f'<path d="M-6,{ey + 14} Q0,{ey + 9} 6,{ey + 14}" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
        else:
            p.append(f'<path d="M-7,{ey + 9} Q0,{ey + 15} 7,{ey + 9}" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>')
    p.append(f'<circle cx="0" cy="{ey + 6}" r="3.4" fill="#e89a8a"/>'
             f'<ellipse cx="-14" cy="{ey + 7}" rx="4.5" ry="3" fill="#ff8a8a" opacity="0.6"/><ellipse cx="14" cy="{ey + 7}" rx="4.5" ry="3" fill="#ff8a8a" opacity="0.6"/>')
    if clothes == "new":
        p.append(f'<path d="M-24,-106 Q0,-120 24,-106 L6,-152 Q2,-158 -2,-150 Z" fill="{cap}"/><circle cx="4" cy="-154" r="5" fill="#ffffff"/>')
    else:
        p.append('<path d="M-20,-108 Q-14,-124 0,-120 Q14,-126 20,-108 Q10,-114 0,-112 Q-10,-116 -20,-108 Z" fill="#8a5a3c"/>')
    if mood == "cold":
        p.append('<path d="M-34,-60 l-6,-4 M-34,-52 l-8,0 M34,-60 l6,-4 M34,-52 l8,0" stroke="#9fd0ff" stroke-width="2.4" stroke-linecap="round"/>')
    inner = "".join(p)
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def shoe(x, y, s=1, color="#8a4a2a", done=True, buckle="#ffd23f", flip=False):
    """A little leather shoe, sole centre at (x, y), toe to the right. About 90*s long.
    done=False draws the cut-out leather pieces lying flat instead."""
    if not done:
        return g(f'<path d="M-44,-4 Q-40,-26 -6,-24 Q30,-24 40,-10 Q44,-2 30,0 L-40,0 Z" fill="{color}" opacity="0.85"/>'
                 '<path d="M-36,-6 Q0,-16 34,-6" fill="none" stroke="#ffffff" stroke-width="2" stroke-dasharray="5 4" opacity="0.7"/>'
                 f'<ellipse cx="0" cy="6" rx="46" ry="6" fill="{color}" opacity="0.6"/>', x, y, s)
    inner = (f'<path d="M-44,0 L-44,-30 Q-36,-38 -24,-34 Q-10,-20 10,-22 Q36,-24 44,-8 L46,0 Z" fill="{color}"/>'
             '<path d="M-46,0 H48 V6 H-46 Z" fill="#3a2a1e"/>'
             '<path d="M-24,-34 Q-14,-18 6,-20" fill="none" stroke="#00000033" stroke-width="3"/>'
             f'<rect x="-6" y="-30" width="14" height="11" rx="2" fill="none" stroke="{buckle}" stroke-width="3"/>'
             '<path d="M-36,-26 Q-30,-30 -26,-26" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.5"/>')
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return g(inner, x, y, s)


def candle(x, y, s=1, lit=True):
    """A candle in a little brass holder, base at (x, y). About 90*s tall."""
    out = ('<ellipse cx="0" cy="-4" rx="26" ry="7" fill="#c9a24a"/><path d="M18,-6 q16,-2 12,-16 q-4,-6 -10,0" fill="none" stroke="#c9a24a" stroke-width="4"/>'
           '<rect x="-10" y="-62" width="20" height="58" rx="3" fill="#fff6e0"/><path d="M-10,-56 q4,8 0,16" fill="none" stroke="#efe4c8" stroke-width="3"/>'
           '<path d="M0,-62 v-8" stroke="#3a2a1e" stroke-width="2"/>')
    if lit:
        out = ('<circle cx="0" cy="-80" r="40" fill="#ffd23f" opacity="0.18"/>' + out +
               '<path d="M0,-94 Q9,-80 0,-68 Q-9,-80 0,-94 Z" fill="#ffb02e"/><path d="M0,-86 Q4,-78 0,-71 Q-4,-78 0,-86 Z" fill="#fff3a8"/>')
    return g(out, x, y, s)


def workbench(x, y, s=1, items=True):
    """The shoemaker's wooden workbench, front feet at y, centred at x. About 300*s wide,
    table top at about y - 120*s. items=True adds a hammer, nails and a spool of thread."""
    p = ['<rect x="-150" y="-128" width="300" height="22" rx="5" fill="#a0683e"/>',
         '<rect x="-150" y="-110" width="300" height="8" fill="#7a4e2e"/>',
         '<rect x="-136" y="-104" width="18" height="104" fill="#8a5a34"/><rect x="118" y="-104" width="18" height="104" fill="#8a5a34"/>',
         '<rect x="-136" y="-40" width="272" height="10" fill="#7a4e2e"/>']
    if items:
        p.append('<path d="M-110,-138 L-70,-134" stroke="#8a5a3c" stroke-width="6" stroke-linecap="round"/><rect x="-72" y="-146" width="12" height="22" rx="2" fill="#7a7a86"/>'
                 '<circle cx="100" cy="-140" r="12" fill="#e2445c"/><rect x="92" y="-144" width="16" height="8" fill="#d6c6a8"/>'
                 + "".join(f'<path d="M{nx},-130 v-8" stroke="#9a9aa6" stroke-width="2.4"/>' for nx in (30, 40, 48, 58)))
    return g("".join(p), x, y, s)


def workshop(gid="workshop", night=True):
    """Inside the shoemaker's little workshop: wooden walls, a floor, and a small window
    (snowy night, or day with night=False) at the top right."""
    inside = sky("night" if night else "day", gid + "-sky")
    win = (f'<g><clipPath id="{gid}-clip"><rect x="400" y="70" width="140" height="140" rx="10"/></clipPath>'
           f'<g clip-path="url(#{gid}-clip)">{inside}'
           + ("".join(f'<circle cx="{sx}" cy="{sy}" r="3" fill="#ffffff"/>' for sx, sy in ((420, 100), (460, 130), (500, 90), (520, 160), (440, 180), (480, 190)))
              + '<path d="M400,196 Q460,180 540,196 V210 H400 Z" fill="#ffffff"/>' if night else "")
           + '</g></g><rect x="400" y="70" width="140" height="140" rx="10" fill="none" stroke="#6e4628" stroke-width="10"/>'
           '<path d="M470,70 V210 M400,140 H540" stroke="#6e4628" stroke-width="6"/>')
    planks = "".join(f'<path d="M0,{py} H600" stroke="#7a5030" stroke-width="3" opacity="0.5"/>' for py in range(60, 460, 70))
    return (f'<rect width="{W}" height="{H}" fill="#a87448"/>' + planks + win +
            '<rect y="460" width="600" height="140" fill="#6e4a2e"/><rect y="452" width="600" height="12" fill="#00000026"/>'
            '<path d="M40,60 H180 M40,60 v20 M180,60 v20" stroke="#5a3a22" stroke-width="5"/>')


def balloon_friend(x, y, s=1, color="#4f8cf0", mood="happy", patch=False, leak=False, small=1.0, string=True):
    """Gappu, a round balloon with a face, centred at (x, y). About 120*s wide.
    mood: happy | laugh | sad | surprised | scared | proud | sleepy.
    patch=True: a gold star sticker on his side. leak=True: air puffing out with sss lines.
    small (0.6 to 1): how much air is left in him. string=True hangs his ribbon."""
    r = 58 * small
    p = []
    if string:
        p.append(f'<path d="M0,{r + 8:.0f} q-14,30 6,60 q14,24 -4,52" fill="none" stroke="#6a5a4a" stroke-width="2.4"/>')
    p.append(f'<path d="M-7,{r - 2:.0f} h14 l-7,12 Z" fill="{color}"/>'
             f'<ellipse cx="0" cy="0" rx="{r * 0.96:.0f}" ry="{r:.0f}" fill="{color}"/>'
             f'<ellipse cx="{-r * 0.4:.0f}" cy="{-r * 0.5:.0f}" rx="{r * 0.16:.0f}" ry="{r * 0.26:.0f}" fill="#ffffff" opacity="0.45" transform="rotate(30 {-r * 0.4:.0f} {-r * 0.5:.0f})"/>')
    if mood == "proud":
        p.append(_tiny_face(0, -4 * small, "laugh", "#1f2250", 2.0 * small))
    elif mood == "scared":
        p.append(_tiny_face(0, -4 * small, "surprised", "#1f2250", 2.0 * small)
                 + f'<path d="M{-28*small:.0f},{-26*small:.0f} l12,4 M{28*small:.0f},{-26*small:.0f} l-12,4" stroke="#1f2250" stroke-width="2.6" stroke-linecap="round"/>')
    else:
        p.append(_tiny_face(0, -4 * small, mood, "#1f2250", 2.0 * small))
    if mood == "sad":
        p.append(f'<path d="M{-18*small:.0f},{6*small:.0f} q-5,10 0,13 q5,-3 0,-13 Z" fill="#cfe8ff"/>')
    if patch:
        p.append(f'<path d="{star_path(r * 0.62, r * 0.42, 15 * small)}" fill="#ffd23f" stroke="#e6a92a" stroke-width="2" stroke-linejoin="round"/>')
    if leak:
        p.append(f'<g stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.85">'
                 f'<path d="M{r * 0.8:.0f},{r * 0.4:.0f} l22,6 M{r * 0.82:.0f},{r * 0.5:.0f} l18,16 M{r * 0.74:.0f},{r * 0.58:.0f} l8,20"/></g>'
                 f'<text x="{r + 26:.0f}" y="{r * 0.5 + 34:.0f}" font-family="Arial, sans-serif" font-weight="700" font-size="18" fill="#ffffff">sss</text>')
    return g("".join(p), x, y, s)


def balloon_house(x, y, s=1, color="#ff7fb6", door="#8a5a3c"):
    """A house that is a big balloon, with a round window and a little door, tied down by a
    ribbon; (x, y) is where the ribbon is tied (on a cloud). About 160*s wide, 240*s tall."""
    return g(f'<path d="M0,0 q-12,-30 0,-60" fill="none" stroke="#6a5a4a" stroke-width="3"/>'
             f'<ellipse cx="0" cy="-150" rx="80" ry="92" fill="{color}"/><path d="M-10,-60 h20 l-10,14 Z" fill="{color}"/>'
             '<ellipse cx="-34" cy="-196" rx="14" ry="24" fill="#ffffff" opacity="0.35" transform="rotate(30 -34 -196)"/>'
             '<circle cx="24" cy="-168" r="20" fill="#ffe38a" stroke="#ffffff" stroke-width="5"/>'
             '<path d="M24,-188 V-148 M4,-168 H44" stroke="#ffffff" stroke-width="3"/>'
             f'<path d="M-36,-70 V-108 Q-24,-124 -12,-108 V-70 Z" fill="{door}"/><circle cx="-18" cy="-88" r="2.4" fill="#ffd23f"/>', x, y, s)


def pointy_tower(x, y, s=1, color="#b9a7e8", roof="#7f5af0"):
    """A thin tower with a sharp pointy roof, base at (x, y). About 70*s wide, 300*s tall."""
    return g(f'<rect x="-26" y="-210" width="52" height="210" fill="{color}"/>'
             f'<rect x="-10" y="-150" width="20" height="30" rx="10" fill="#ffe38a"/>'
             f'<path d="M-36,-206 L0,-300 L36,-206 Z" fill="{roof}"/>'
             '<path d="M0,-300 V-322" stroke="#5a4a7a" stroke-width="3" stroke-linecap="round"/>', x, y, s)


def rainbow(cx, cy, r=220, width=16, opacity=0.9):
    """A rainbow arch centred at (cx, cy), outer radius r."""
    cols = ("#ef5350", "#ff9a3d", "#ffd23f", "#4cbf6b", "#3f7be8", "#9b6ef3")
    return "".join(f'<path d="M{cx - (r - i*width):.0f},{cy} A{r - i*width:.0f},{r - i*width:.0f} 0 0 1 {cx + r - i*width:.0f},{cy}" '
                   f'fill="none" stroke="{c}" stroke-width="{width}" opacity="{opacity}"/>' for i, c in enumerate(cols))
