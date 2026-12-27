"""Inked comic-book drawing kit for the Super Mehar comics.

The bedtime books use the soft, flat pieces in storyart.py. The comics need something
bolder: thick ink lines, posable heroes, halftone dots, speed lines, sound words and
panels that pop in one after the other. A comic page is one SVG, 1000 x 1400, that
comic.html places inside the page so its panels can move.

    from comicart import *
    pg = Page("p01")
    pg.panel([(36, 36), (964, 36), (964, 700), (36, 700)], [pg.rays(500, 360), hero(500, 400)])
    pg.over(sfx(("BOOM!", "BUMM!", "धड़ाम!"), 500, 640, 150), 500, 600)
    pg.save("01.svg")

Mehar's face is drawn from her family's photos (never stored here): a chin-length dark
bob parted at the side and held by a white clip, a high forehead, full cheeks, big dark
eyes, soft brows and a wide smile. Every text is a tuple (English, German, Hindi).
"""
import math
import random

W, H = 1000, 1400
INK = "#1b1030"
SKIN, SKIN_SH, CHEEK = "#eebb93", "#d6946b", "#ff7d7d"
HAIR, HAIR_HI, HAIR_TIP = "#2b1a16", "#7b5342", "#4a2d22"
RED, RED_D, GOLD, GOLD_D = "#e5283c", "#ad1631", "#ffc928", "#e8960f"
PLUM, PLUM_D = "#4b2a86", "#341a63"
CAPE, CAPE_D = "#ff5fa2", "#d13a80"
SKY, SUN, CREAM = "#37b6f0", "#ffdf4d", "#fff6df"
LANGS = ("en", "de", "hi")
COMIC = "Bangers, &apos;Baloo 2&apos;, Impact, sans-serif"
ROUND = "&apos;Baloo 2&apos;, &apos;Arial Rounded MT Bold&apos;, sans-serif"


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def g(inner, x=0, y=0, s=1, r=0, flip=False, extra=""):
    sx = -s if flip else s
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(r)}) scale({sx} {s})" {extra}>{inner}</g>'


def P(d, fill="none", sw=6, ink=INK, extra=""):
    line = f'stroke="{ink}" stroke-width="{f(sw)}" stroke-linejoin="round" stroke-linecap="round"' if sw else ""
    return f'<path d="{d}" fill="{fill}" {line} {extra}/>'


def E(cx, cy, rx, ry, fill, sw=6, extra=""):
    line = f'stroke="{INK}" stroke-width="{f(sw)}"' if sw else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" {line} {extra}/>'


def poly(pts):
    return "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts) + " Z"


def smooth(pts, closed=False):
    """A soft curve through all the points."""
    n = len(pts)
    at = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    d = f"M{f(pts[0][0])},{f(pts[0][1])}"
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = at(i - 1), at(i), at(i + 1), at(i + 2)
        d += (f" C{f(p1[0] + (p2[0] - p0[0]) / 6)},{f(p1[1] + (p2[1] - p0[1]) / 6)} "
              f"{f(p2[0] - (p3[0] - p1[0]) / 6)},{f(p2[1] - (p3[1] - p1[1]) / 6)} {f(p2[0])},{f(p2[1])}")
    return d + (" Z" if closed else "")


def star_d(cx, cy, r, n=5, inner=0.45, rot=-90):
    return poly([(cx + (r if i % 2 == 0 else r * inner) * math.cos(math.radians(rot + 180 / n * i)),
                  cy + (r if i % 2 == 0 else r * inner) * math.sin(math.radians(rot + 180 / n * i))) for i in range(2 * n)])


def move(cls, inner, ox=0, oy=0, style=""):
    """Wrap a piece so it moves while its page is open. cls: bob | shake | pulse | sway |
    spin | flicker | twinkle | drop | hop. ox, oy is the point it moves around."""
    return f'<g class="{cls}" style="transform-origin:{f(ox)}px {f(oy)}px;{style}">{inner}</g>'


# ------------------------------------------------------------------ words

def words(t, x, y, size, attrs, fit=None):
    """The same words in all three languages; comic.html shows one of them.
    fit = the width they have to squeeze into; longer translations get smaller letters."""
    if isinstance(t, str):
        t = (t, t, t)
    out, full = [], size
    for lang, s in zip(LANGS, t):
        lines = s.split("|")
        size = full if not fit else min(full, fit / (0.48 * max(len(ln) for ln in lines)))
        top = y - (len(lines) - 1) * size * 0.98 / 2
        spans = "".join(f'<tspan x="{f(x)}" y="{f(top + i * size * 0.98)}">{ln}</tspan>' for i, ln in enumerate(lines))
        out.append(f'<text class="l {lang}" lang="{lang}" text-anchor="middle" font-size="{f(size)}" {attrs}>{spans}</text>')
    return "".join(out)


def sfx(t, x, y, size=120, fill=SUN, rot=-6, burst=None, edge="#ffffff", br=None, cls="pulse"):
    """A big sound word. burst=colour puts a jagged splash behind it."""
    font = f'font-family="{COMIC}" letter-spacing="2" stroke-linejoin="round"'
    b = ""
    if burst:
        longest = max(len(s) for s in ((t,) if isinstance(t, str) else t))
        rx, ry = br or (size * 0.30 * longest + size * 0.45, size * 0.95)
        pts = []
        rnd = random.Random(int(x * 7 + y))
        for i in range(28):
            k = (1.12 + rnd.random() * 0.2) if i % 2 == 0 else 0.84
            a = math.pi * i / 14
            pts.append((x + rx * k * math.cos(a), y - size * 0.34 + ry * k * math.sin(a)))
        b = P(poly([(px + 9, py + 11) for px, py in pts]), INK, 8) + P(poly(pts), burst, 9)
    word = (words(t, x + size * .05, y + size * .06, size, f'{font} fill="{INK}" stroke="{INK}" stroke-width="{f(size * .2)}"')
            + words(t, x, y, size, f'{font} fill="{edge}" stroke="{INK}" stroke-width="{f(size * .2)}"')
            + words(t, x, y, size, f'{font} fill="{edge}" stroke="{edge}" stroke-width="{f(size * .09)}"')
            + words(t, x, y, size, f'{font} fill="{fill}"'))
    return move(cls, f'<g transform="rotate({rot} {f(x)} {f(y)})">{b}{word}</g>', x, y - size * .35)


def bubble(t, x, y, w, h, tail=None, size=52, kind="say", fill="#ffffff"):
    """A speech bubble centred on x, y. kind: say | shout | think. tail = the point it comes from."""
    if kind == "shout":
        pts = [(x + w / 2 * (1.16 if i % 2 == 0 else .95) * math.cos(math.pi * i / 13),
                y + h / 2 * (1.24 if i % 2 == 0 else .95) * math.sin(math.pi * i / 13)) for i in range(26)]
        shape = poly(pts)
    else:
        pts = []
        for i in range(24):
            a = 2 * math.pi * i / 24
            c, s = math.cos(a), math.sin(a)
            pts.append((x + w / 2 * math.copysign(abs(c) ** .72, c), y + h / 2 * math.copysign(abs(s) ** .72, s)))
        shape = smooth(pts, True)
    tl = ""
    if tail and kind != "think":
        ang = math.atan2(tail[1] - y, tail[0] - x)
        bx, by = x + w * .28 * math.cos(ang), y + h * .28 * math.sin(ang)
        nx, ny = -math.sin(ang) * 26, math.cos(ang) * 26
        tl = f"M{f(bx + nx)},{f(by + ny)} Q{f((bx + tail[0]) / 2 + nx * .2)},{f((by + tail[1]) / 2 + ny * .2)} {f(tail[0])},{f(tail[1])} Q{f((bx + tail[0]) / 2 - nx * .9)},{f((by + tail[1]) / 2 - ny * .9)} {f(bx - nx)},{f(by - ny)} Z"
    out = P(shape, fill, 14) + (P(tl, fill, 14) if tl else "") + P(shape, fill, 0) + (P(tl, fill, 0) if tl else "")
    if tail and kind == "think":
        for k, r in ((.62, 15), (.82, 9)):
            out += E(x + (tail[0] - x) * k, y + (tail[1] - y) * k, r, r, fill, 6)
    return out + words(t, x, y + size * .33, size, f'font-family="{ROUND}" font-weight="800" fill="{INK}"', w * .86)


def caption(t, x, y, w, h=74, size=44, fill="#fff3a8"):
    """A narrator's box, top-left at x, y."""
    return (f'<rect x="{x + 7}" y="{y + 8}" width="{w}" height="{h}" fill="{INK}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="7"/>'
            + words(t, x + w / 2, y + h / 2 + size * .33, size, f'font-family="{ROUND}" font-weight="800" fill="{INK}"'))


# ------------------------------------------------------------------ the page

class Page:
    def __init__(self, pid, paper="#ffffff"):
        self.id, self.n, self.items, self.defs, self.paper = pid, 0, [], [], paper

    def uid(self, k):
        self.n += 1
        return f"{self.id}-{k}{self.n}"

    def panel(self, pts, parts, over=(), sound=None, line=11):
        """One panel: pts are its corners, parts are clipped to it, over may stick out of the frame."""
        c = self.uid("c")
        i = sum(1 for x in self.items if x.startswith('<g class="panel'))
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        self.defs.append(f'<clipPath id="{c}"><path d="{poly(pts)}"/></clipPath>')
        snd = f' data-sound="{sound}"' if sound else ""
        self.items.append(
            f'<g class="panel" style="--i:{i};transform-origin:{f(cx)}px {f(cy)}px"{snd}>'
            f'<g clip-path="url(#{c})">{"".join(parts)}</g>{P(poly(pts), "none", line)}'
            f'{"".join(self._pop(o, i) for o in over)}</g>')

    def _pop(self, o, i):
        inner, x, y = o
        return f'<g class="pop" style="transform-origin:{f(x)}px {f(y)}px">{inner}</g>'

    def dots(self, x, y, w, h, color, r=7, gap=26, opacity=.5, fade=None):
        """Halftone dots. fade='up' or 'down' makes them shrink that way."""
        out = []
        rows = int(h / gap * 2) + 1
        for j in range(rows):
            k = 1 - j / rows if fade == "down" else j / rows if fade == "up" else 1
            if r * k < 1:
                continue
            yy = y + j * gap / 2
            off = gap / 2 if j % 2 else 0
            out.append(f'M{f(x + off)},{f(yy)}H{f(x + w)}" stroke-width="{f(2 * r * k)}')
        return (f'<g stroke="{color}" fill="none" stroke-linecap="round" stroke-dasharray="0 {gap}" opacity="{opacity}">'
                + "".join(f'<path d="{o}"/>' for o in out) + "</g>")

    def fill(self, color):
        return f'<rect width="{W}" height="{H}" fill="{color}"/>'

    def grad(self, top, bottom, y1=0, y2=H):
        k = self.uid("g")
        self.defs.append(f'<linearGradient id="{k}" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{y1}" y2="{y2}">'
                         f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>')
        return f'<rect width="{W}" height="{H}" fill="url(#{k})"/>'

    def rays(self, cx, cy, a="#ffd23f", b="#ffb21f", n=18, r=1500, spin=True):
        d = "".join(f"M{f(cx)},{f(cy)} L{f(cx + r * math.cos(2 * math.pi * i / n))},{f(cy + r * math.sin(2 * math.pi * i / n))} "
                    f"L{f(cx + r * math.cos(2 * math.pi * (i + .5) / n))},{f(cy + r * math.sin(2 * math.pi * (i + .5) / n))} Z " for i in range(n))
        rays = f'<path d="{d}" fill="{b}"/>'
        return self.fill(a) + (move("spin", rays, cx, cy) if spin else rays)

    def zoom(self, cx, cy, r0=260, color=INK, n=60, r=1300, seed=1, w=11):
        """Lines rushing in towards one point."""
        rnd = random.Random(seed)
        d = ""
        for i in range(n):
            a = 2 * math.pi * (i + rnd.random() * .7) / n
            q = r0 * (1 + rnd.random() * .45)
            t = w * (.4 + rnd.random()) / r
            d += (f"M{f(cx + q * math.cos(a))},{f(cy + q * math.sin(a))} L{f(cx + r * math.cos(a - t))},{f(cy + r * math.sin(a - t))} "
                  f"L{f(cx + r * math.cos(a + t))},{f(cy + r * math.sin(a + t))} Z ")
        return move("flicker", f'<path d="{d}" fill="{color}"/>', cx, cy)

    def speed(self, x, y, w, h, angle=0, color="#ffffff", n=16, seed=2, t=10):
        """Streaks of speed inside a box, turned by angle."""
        rnd = random.Random(seed)
        d = ""
        for i in range(n):
            yy = y + h * (i + rnd.random()) / n
            a, L = x + rnd.random() * w * .6, w * (.25 + rnd.random() * .4)
            k = t * (.4 + rnd.random())
            d += f"M{f(a)},{f(yy)} L{f(a + L)},{f(yy - k / 2)} L{f(a + L)},{f(yy + k / 2)} Z "
        return f'<g transform="rotate({angle} {f(x + w / 2)} {f(y + h / 2)})">' + f'<g class="rush"><path d="{d}" fill="{color}"/></g></g>'

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="comic-art" data-page="{self.id}">'
                f'<style>.ol *{{stroke:{INK}!important;stroke-width:13px!important;stroke-linejoin:round;opacity:1!important}}'
                f'svg:not([data-lang]) .l.de,svg:not([data-lang]) .l.hi,[data-lang=en] .l:not(.en),[data-lang=de] .l:not(.de),[data-lang=hi] .l:not(.hi){{display:none}}</style>'
                f'<defs>{"".join(self.defs)}</defs><rect width="{W}" height="{H}" fill="{self.paper}"/>'
                + "\n".join(self.items) + "</svg>\n")

    def save(self, path):
        open(path, "w", encoding="utf-8").write(self.svg())


def inked(piece):
    """Give a soft storyart piece (Hasi the bunny, Uhu the owl...) a comic ink outline."""
    return f'<g class="ol">{piece}</g>{piece}'


# ------------------------------------------------------------------ Mehar

FACES = {  # eyes, brows, mouth
    "happy": ("open", "soft", "smile"), "joy": ("arc", "up", "open"), "laugh": ("arc", "up", "grin"),
    "brave": ("open", "cross", "smirk"), "shout": ("open", "cross", "shout"), "strain": ("squeeze", "cross", "teeth"),
    "oh": ("wide", "up", "oh"), "shock": ("wide", "worried", "shout"), "worried": ("open", "worried", "wobbly"),
    "oops": ("side", "worried", "teeth"), "kind": ("open", "worried", "soft"), "wink": ("wink", "up", "smile"),
    "calm": ("closed", "soft", "soft"), "sleepy": ("closed", "soft", "soft"), "dizzy": ("squeeze", "worried", "wobbly"),
}


def _eye(x, y, kind, side, look):
    lx, ly = look
    if kind in ("arc", "closed"):
        k = -17 if kind == "arc" else 13
        return P(f"M{x - 17},{y + 4} Q{x},{y + 4 + k * 1.3:.0f} {x + 17},{y + 4}", sw=7) + P(f"M{x + side * 17},{y + 3} l{side * 8},{-6 if k < 0 else 4}", sw=4.5)
    if kind == "squeeze":
        a, b = (x + 14, x - 14) if side < 0 else (x - 14, x + 14)
        return P(f"M{b},{y - 11} L{a},{y + 3} L{b},{y + 15}", sw=7)
    big = 1.18 if kind == "wide" else 1
    rx, ry = 16.5 * big, 20 * big
    pr = .74 if kind == "wide" else .9
    dx, dy = lx * 5, ly * 5
    return (E(x, y, rx, ry, "#fff", 0)
            + E(x + dx, y + dy + 1, rx * pr * .86, ry * pr * .9, "#5a3220", 0) + E(x + dx, y + dy, rx * pr * .56, ry * pr * .62, "#140a08", 0)
            + E(x + dx + 5, y + dy - 7, 5.4, 6.4, "#fff", 0) + E(x + dx - 5, y + dy + 8, 2.6, 2.8, "#fff", 0)
            # heavy upper lash line with a flick
            + P(f"M{x - 18 * big:.1f},{y - 3} C{x - 13 * big:.1f},{y - 25 * big:.1f} {x + 13 * big:.1f},{y - 25 * big:.1f} {x + 18 * big:.1f},{y - 3}", sw=7)
            + P(f"M{x + side * 18 * big:.1f},{y - 5} l{side * 9},-7 M{x + side * 14 * big:.1f},{y - 14} l{side * 8},-8", sw=4.5)
            + P(f"M{x - 9},{y + ry:.1f} Q{x},{y + ry + 3:.1f} {x + 9},{y + ry:.1f}", sw=3))


def _mouth(kind, x, y):
    dark, tongue = "#7b1e2b", "#ff7d86"
    if kind == "smile":
        return (P(f"M{x - 27},{y - 5} Q{x},{y + 3} {x + 27},{y - 5} Q{x + 17},{y + 23} {x},{y + 23} Q{x - 17},{y + 23} {x - 27},{y - 5} Z", dark, 5)
                + P(f"M{x - 22},{y - 2} Q{x},{y + 5} {x + 22},{y - 2} L{x + 17},{y + 7} Q{x},{y + 11} {x - 17},{y + 7} Z", "#fff", 0))
    if kind in ("open", "grin", "shout"):
        w, h = {"open": (24, 30), "grin": (32, 34), "shout": (29, 42)}[kind]
        top = y - 8
        return (P(f"M{x - w},{top} Q{x},{top + 7} {x + w},{top} Q{x + w * .8:.0f},{top + h} {x},{top + h} Q{x - w * .8:.0f},{top + h} {x - w},{top} Z", dark, 5.5)
                + P(f"M{x - w + 5},{top + 4} Q{x},{top + 9} {x + w - 5},{top + 4} L{x + w - 9},{top + 11} Q{x},{top + 15} {x - w + 9},{top + 11} Z", "#fff", 0)
                + E(x, top + h - 8, w * .5, 6.5, tongue, 0))
    if kind == "teeth":
        return (P(f"M{x - 25},{y - 6} Q{x},{y - 12} {x + 25},{y - 6} Q{x + 25},{y + 15} {x},{y + 15} Q{x - 25},{y + 15} {x - 25},{y - 6} Z", "#fff", 5.5)
                + P(f"M{x - 24},{y + 3} H{x + 24} M{x - 10},{y - 8} V{y + 14} M{x + 10},{y - 8} V{y + 14}", sw=2.6))
    if kind == "oh":
        return E(x, y + 6, 10, 14, dark, 5.5)
    if kind == "smirk":
        return P(f"M{x - 17},{y + 5} Q{x + 4},{y + 13} {x + 23},{y - 6}", sw=6.5) + P(f"M{x + 20},{y - 10} q6,2 6,8", sw=4)
    if kind == "wobbly":
        return P(f"M{x - 20},{y + 6} q7,-10 13,-2 t13,0 t13,-2", sw=6)
    return P(f"M{x - 17},{y + 1} Q{x},{y + 14} {x + 17},{y + 1}", sw=6)


def head(face="happy", look=(0, 0), turn=0, wind=0, clip="white"):
    """Mehar's head, centred on 0, 0 and about 230 tall.
    turn: -1..1 turns her face. wind: -1 / 1 blows her hair left / right. clip: white | star."""
    eyes, brows, mouth = FACES[face]
    t, ty = turn * 13, look[1] * 4
    c = []
    if wind:
        c.append(f'<g transform="scale({-wind} 1)">' + move("sway", P(
            "M20,-112 C-70,-128 -120,-96 -186,-92 C-160,-78 -150,-72 -138,-62 C-172,-58 -196,-44 -222,-26 C-186,-26 -166,-22 -150,-10 "
            "C-178,2 -190,18 -204,44 C-160,28 -128,40 -84,76 L40,60 Z", HAIR, 8)
            + P("M-60,-92 C-104,-92 -132,-82 -160,-84 M-84,-52 C-120,-48 -160,-44 -196,-30 M-90,4 C-130,4 -160,16 -186,34", sw=4, ink=HAIR_HI), 60, -20) + "</g>")
        c.append(P("M-96,0 C-108,-92 -58,-120 4,-120 C72,-120 110,-86 98,4 C96,34 88,58 72,78 L-72,78 C-88,58 -96,34 -96,0 Z", HAIR, 8))
    else:
        c.append(P("M-98,0 C-110,-92 -60,-120 4,-120 C72,-120 112,-86 100,6 C100,36 104,58 112,78 C96,94 70,92 56,78 L-56,78 C-70,92 -96,94 -112,78 C-104,58 -100,36 -98,0 Z", HAIR, 8))
    # face, with full round cheeks and a little shadow under the hair
    c.append(P("M-79,-22 C-89,14 -87,48 -63,71 C-43,88 -20,94 0,94 C20,94 43,88 63,71 C87,48 89,14 79,-22 C72,-90 -72,-90 -79,-22 Z", SKIN, 6))
    c.append(P("M-74,-10 C-60,-34 -14,-44 20,-90 C34,-62 58,-40 74,-14 L74,-34 C64,-100 -64,-100 -74,-34 Z", SKIN_SH, 0, extra='opacity=".55"'))
    c.append(E(-55 + t * .6, 45, 18, 13, CHEEK, 0, 'opacity=".55"') + E(55 + t * .6, 45, 18, 13, CHEEK, 0, 'opacity=".55"'))
    ink_lines = f'M{-62 + t * .6:.0f},49 l6,-9 M{-52 + t * .6:.0f},50 l6,-9 M{49 + t * .6:.0f},50 l6,-9 M{59 + t * .6:.0f},49 l6,-9'
    c.append(P(ink_lines, sw=3, ink="#d9534f"))
    ex, ey = 34, 10 + ty
    kinds = ("arc", "open") if eyes == "wink" else (eyes, eyes)
    lk = look
    if eyes == "side":
        kinds, lk = ("wide", "wide"), (1.2, .5)
    c.append(_eye(-ex + t, ey, kinds[0], -1, lk) + _eye(ex + t, ey, kinds[1], 1, lk))
    a, m, b = {"soft": (0, -8, -1), "up": (-7, -17, -8), "worried": (2, -9, -15), "cross": (-10, -8, 6)}[brows]
    for s in (-1, 1):   # outer end, middle, inner end
        c.append(P(f"M{s * 52 + t:.0f},{-19 + a + ty:.0f} Q{s * 36 + t:.0f},{-23 + m + ty:.0f} {s * 18 + t:.0f},{-20 + b + ty:.0f}", sw=7.5, ink=HAIR))
    c.append(P(f"M{-5 + t * 1.5:.0f},{37 + ty:.0f} q6,6 11,-1", sw=4, ink="#a8623f"))
    c.append(_mouth(mouth, t * 1.1, 58 + ty))
    # hair in front: parted at the side, swept across and tucked behind the clip
    if wind:
        left = "M22,-116 C-34,-122 -92,-90 -98,-12 C-98,18 -94,40 -82,58 C-76,40 -76,10 -70,-14 C-44,-28 6,-50 24,-94 Z"
        right = "M22,-116 C74,-118 106,-74 100,0 C98,26 92,44 82,58 C76,40 78,8 71,-16 C54,-34 32,-60 24,-94 Z"
        if wind > 0:
            left, right = left, right
    else:
        left = "M22,-116 C-34,-122 -96,-90 -99,-10 C-101,28 -105,56 -113,78 C-94,88 -78,72 -77,46 C-79,20 -80,2 -73,-16 C-44,-28 6,-50 24,-94 Z"
        right = "M22,-116 C76,-118 108,-74 101,0 C101,30 105,56 113,78 C94,88 78,72 77,46 C79,20 80,2 73,-16 C54,-34 32,-60 24,-94 Z"
    c.append(P(left, HAIR, 6) + P(right, HAIR, 6))
    c.append(P("M8,-103 C-32,-94 -66,-70 -80,-30 M-8,-88 C-36,-76 -58,-58 -70,-36 M44,-98 C70,-82 84,-52 86,-18 M-89,-6 C-91,14 -93,28 -97,46 M91,4 C92,18 94,30 98,46",
               sw=4.5, ink=HAIR_HI))
    if clip == "star":
        c.append(P(star_d(-52, -66, 33, rot=-105), GOLD, 7) + P("M-62,-76 q5,-6 11,-6", sw=5, ink="#fff"))
    elif clip:
        c.append('<g transform="rotate(-42 -52 -66)">' + P("M-78,-66 C-78,-78 -34,-80 -24,-68 C-34,-56 -78,-56 -78,-66 Z", "#fffaf0", 5) + P("M-68,-66 H-42", sw=3, ink="#d8cbb4") + "</g>")
    return "".join(c)


def _limb(pts, w, color, ink=INK):
    d = smooth(pts)
    base = f'd="{d}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path {base} stroke="{ink}" stroke-width="{w + 13}"/>', f'<path {base} stroke="{color}" stroke-width="{w}"/>'


def _hand(x, y, ang, kind, color):
    """fist | open | point | flat, pointing along ang (degrees)."""
    if kind == "none":
        return ""
    if kind == "open":
        body = "".join(P(f"M0,0 L{f(34 * math.cos(math.radians(a)))},{f(34 * math.sin(math.radians(a)))}", sw=23) for a in (-58, -20, 10, 38))
        body += E(3, 0, 20, 19, color, 6)
        body += "".join(P(f"M0,0 L{f(34 * math.cos(math.radians(a)))},{f(34 * math.sin(math.radians(a)))}", sw=12, ink=color) for a in (-58, -20, 10, 38))
    elif kind == "point":
        body = P("M0,-4 L40,-6", sw=24) + E(2, 0, 21, 19, color, 6) + P("M6,-6 L40,-6", sw=12, ink=color) + P("M12,6 h9 M10,14 h7", sw=4)
    else:
        body = P("M-14,-19 C4,-27 26,-22 27,-6 C30,10 20,23 4,22 C-12,22 -18,10 -14,-19 Z", color, 6.5) + P("M27,-8 h-10 M27,2 h-11 M24,12 h-9", sw=4)
    return g(body, x, y, 1.08, ang)


def _boot(x, y, ang, color, dark):
    """A foot; ang is where the toes point (0 = right)."""
    flip = 90 < (ang % 360) < 270
    body = P("M-20,-16 C-22,8 -22,17 -10,18 L34,18 C46,17 44,-3 28,-7 C18,-9 14,-14 13,-20 Z", color, 6.5) + P("M-19,11 H40", sw=4, ink=dark)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale(1 {-1 if flip else 1})">{body}</g>'


def wavy_cape(x, y, ang, length=230, w0=38, w1=120, amp=22, waves=1.2, color=CAPE, dark=CAPE_D):
    """A cape streaming from x, y towards ang (degrees). It flutters."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))

    def at(u, v):
        return x + u * ca - v * sa, y + u * sa + v * ca

    def shape(ph):
        def off(t):
            return amp * (t ** .8) * math.sin(2 * math.pi * waves * t - ph)
        top = [at(length * t, -(w0 + (w1 - w0) * t) / 2 + off(t)) for t in (0, .25, .5, .75, 1)]
        end = [at(length * (1 + (.09 if k % 2 else -.03)), -w1 / 2 + w1 * k / 6 + off(1)) for k in range(1, 6)]
        bot = [at(length * t, (w0 + (w1 - w0) * t) / 2 + off(t)) for t in (1, .75, .5, .25, 0)]
        return smooth(top + end + bot) + " Z"

    def fold(ph, k):
        def off(t):
            return amp * (t ** .8) * math.sin(2 * math.pi * waves * t - ph)
        return smooth([at(length * t, k * (w0 + (w1 - w0) * t) + off(t)) for t in (.2, .45, .7, .93)])
    phases = [0, 1.57, 3.14, 4.71, 6.28]

    def anim(fn):
        return f'<animate attributeName="d" dur="1.1s" repeatCount="indefinite" values="{";".join(fn(p) for p in phases)}"/>'
    line = f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"'
    out = f'<path d="{shape(0)}" fill="{color}" {line}>{anim(shape)}</path>'
    for k in (-.2, .22):
        out += f'<path d="{fold(0, k)}" fill="none" stroke="{dark}" stroke-width="9" stroke-linecap="round">{anim(lambda p, k=k: fold(p, k))}</path>'
    return out


SUITS = {
    "super": dict(top=RED, dark=RED_D, sleeve=RED, hand=GOLD, leg=PLUM, shoe=GOLD, shoe_d=GOLD_D, boot=True, flare=66),
    "dino": dict(top="#fff8ea", dark="#e4d6bd", sleeve="#fff8ea", hand=SKIN, leg="#2c2438", shoe="#ff8fb1", shoe_d="#d95d86", boot=False, flare=46),
    "pyjama": dict(top="#8fb4ff", dark="#5f86dd", sleeve="#8fb4ff", hand=SKIN, leg="#8fb4ff", shoe=SKIN, shoe_d=SKIN_SH, boot=False, flare=46),
}


def _dino_print(x, y, s, color, r=0):
    return g(P("M-22,10 C-24,-4 -12,-10 0,-10 C4,-24 22,-26 26,-14 C27,-8 18,-5 12,-6 C14,4 12,10 10,16 L4,16 L3,10 L-6,10 L-7,16 L-13,16 L-14,10 C-20,14 -30,14 -36,6 C-30,8 -26,6 -22,10 Z", color, 0), x, y, s, r)


def _torso(suit, name, L):
    """Drawn pointing straight up from the hips at 0, 0; L is hip to neck."""
    fl = suit["flare"]
    d = f"M-40,{-L + 8} C-20,{-L - 6} 20,{-L - 6} 40,{-L + 8} C46,{-L * .55:.0f} 38,-34 {fl},24 C{fl * .4:.0f},36 {-fl * .4:.0f},36 {-fl},24 C-38,-34 -46,{-L * .55:.0f} -40,{-L + 8} Z"
    out = P(d, suit["top"], 7)
    out += P(f"M22,{-L + 6} C30,{-L * .5:.0f} 26,-20 {fl - 16},28 L{fl - 3},23 C38,-34 44,{-L * .55:.0f} 38,{-L + 10} Z", suit["dark"], 0, extra='opacity=".75"')
    if name == "super":
        out += P(f"M{-fl + 3},14 C{-fl * .4:.0f},27 {fl * .4:.0f},27 {fl - 3},14", sw=9, ink=GOLD)
        out += P("M-41,-24 C-16,-14 16,-14 41,-24 L42,-8 C16,3 -16,3 -42,-8 Z", GOLD, 5.5) + P(star_d(0, -11, 14), "#fff", 4)
        cy = -L * .6
        out += E(0, cy, 30, 29, GOLD, 5.5)                    # her sign: a big M
        out += P(f"M-15,{cy + 14:.0f} V{cy - 13:.0f} L0,{cy + 4:.0f} L15,{cy - 13:.0f} V{cy + 14:.0f}", sw=12) + P(f"M-15,{cy + 14:.0f} V{cy - 13:.0f} L0,{cy + 4:.0f} L15,{cy - 13:.0f} V{cy + 14:.0f}", sw=6.5, ink="#fff")
        out += P(f"M-24,{-L + 1} C-12,{-L + 16} 12,{-L + 16} 24,{-L + 1}", sw=9, ink=GOLD)
    elif name == "dino":
        for x, y, s, c, r in ((-14, -72, .85, "#1f63d6", -8), (18, -92, .5, "#f3a51d", 14), (18, -44, .7, "#ea4a26", 10),
                              (-26, -26, .62, "#f3a51d", -14), (12, -2, .7, "#1f63d6", 4), (-34, 8, .5, "#ea4a26", 0)):
            out += _dino_print(x, y, s, c, r)
        out += P(f"M-22,{-L + 2} C-10,{-L + 14} 10,{-L + 14} 22,{-L + 2}", sw=7, ink="#e4d6bd")
    else:
        for x, y in ((-20, -80), (16, -66), (-10, -38), (26, -16), (-32, 0), (2, 6)):
            out += P(star_d(x, y, 9), "#fff3a8", 0)
        out += P(f"M-18,{-L + 2} L0,{-L + 20} L18,{-L + 2}", sw=6, ink="#5f86dd")
    return out


# A pose is a set of joints, with the hips at 0, 0. up is negative y.
#   neck; la/ra = her arms on the left/right of the picture (elbow, hand, hand angle, hand shape);
#   ll/rl = legs (knee, foot, toe angle); cape = direction, length; head = tilt; behind = limbs behind the body
POSES = {
    "proud":  dict(neck=(0, -118), la=((-88, -78), (-46, -12), 10, "fist"), ra=((88, -78), (46, -12), 170, "fist"),
                   ll=((-36, 62), (-44, 128), 180), rl=((36, 62), (44, 128), 0), cape=(74, 230), tilt=0),
    "stand":  dict(neck=(0, -118), la=((-60, -58), (-66, -4), 95, "fist"), ra=((60, -58), (66, -4), 85, "fist"),
                   ll=((-26, 62), (-28, 128), 180), rl=((26, 62), (28, 128), 0), cape=(80, 200), tilt=0),
    "fly":    dict(neck=(34, -112), la=((-46, -70), (-66, -20), 110, "fist"), ra=((120, -134), (186, -238), -58, "fist"),
                   ll=((-34, 58), (-92, 96), 130), rl=((6, 68), (-26, 140), 115), cape=(142, 270), tilt=10),
    "zoom":   dict(neck=(96, -66), la=((80, 4), (142, 28), 5, "fist"), ra=((190, -40), (310, -84), -14, "fist"),
                   ll=((-62, 22), (-138, 18), 165), rl=((-60, 58), (-128, 82), 150), cape=(172, 290), tilt=-14),
    "reach":  dict(neck=(0, -118), la=((-104, -118), (-140, -206), -110, "open"), ra=((104, -118), (140, -206), -70, "open"),
                   ll=((-40, 58), (-52, 124), 180), rl=((40, 58), (52, 124), 0), cape=(80, 210), tilt=0),
    "wave":   dict(neck=(0, -118), la=((-62, -60), (-70, -4), 95, "fist"), ra=((104, -98), (138, -186), -72, "open"),
                   ll=((-26, 62), (-28, 128), 180), rl=((26, 62), (28, 128), 0), cape=(100, 200), tilt=5),
    "push":   dict(neck=(52, -96), la=((122, -34), (196, -66), -14, "open"), ra=((150, -88), (218, -136), -14, "open"),
                   ll=((-58, 34), (-112, 104), 20), rl=((36, 44), (8, 118), 10), cape=(165, 220), tilt=8),
    "tumble": dict(neck=(-40, -108), la=((-120, -140), (-150, -80), 80, "open"), ra=((50, -140), (110, -176), -40, "open"),
                   ll=((40, 54), (112, 40), -40), rl=((66, 6), (130, -36), -70), cape=(-20, 210), tilt=-14),
    "tap":    dict(neck=(0, -118), la=((-104, -128), (-84, -206), -58, "point"), ra=((88, -78), (46, -12), 170, "fist"),
                   ll=((-28, 62), (-30, 128), 180), rl=((28, 62), (30, 128), 0), cape=(80, 200), tilt=-4),
    "hug":    dict(neck=(0, -118), la=((-84, -112), (-128, -140), 200, "open"), ra=((84, -112), (128, -140), -20, "open"),
                   ll=((-26, 62), (-40, 124), 170), rl=((26, 62), (30, 128), 20), cape=(80, 190), tilt=-6),
    "sit":    dict(neck=(0, -118), la=((-62, -62), (-40, -8), 60, "fist"), ra=((62, -62), (48, -14), 120, "fist"),
                   ll=((-58, 22), (-80, 76), 180), rl=((58, 22), (80, 76), 0), cape=(120, 180), tilt=0),
}


def hero(x, y, s=1, pose="proud", face="brave", suit="super", r=0, flip=False, look=(0, 0), turn=0, wind=0,
         clip=None, cape=None, head_s=1.0, **joints):
    """Mehar from top to toe, hips at x, y; about 500 tall standing. Any joint can be overridden."""
    p = dict(POSES[pose]); p.update(joints)
    c = SUITS[suit]
    nx, ny = p["neck"]
    L = math.hypot(nx, ny)
    lean = math.degrees(math.atan2(nx, -ny))
    ax, ay = nx / L, ny / L                 # up along the body
    px, py = -ay, ax                        # to her side
    sh = lambda k: (nx + k * 34 * px - ax * 18, ny + k * 34 * py - ay * 18)
    hp = lambda k: (k * 20 * px, k * 20 * py + 8)
    out = []
    if suit == "super" and cape is not False:
        ang, ln = cape or p["cape"]
        out.append(wavy_cape(nx - ax * 8, ny - ay * 8, ang, ln, w0=66, w1=130 if ln < 240 else 150))

    def leg(k, j):
        knee, foot, toe = j
        a, b = _limb([hp(k), knee, foot], 33, c["leg"])
        res = a + b
        if suit == "super":     # the little white dots on her favourite leggings
            hx, hy = hp(k)
            for t, o in ((.3, -7), (.55, 7), (.8, -5)):
                res += f'<circle cx="{f(hx + (knee[0] - hx) * t + o)}" cy="{f(hy + (knee[1] - hy) * t)}" r="3.4" fill="#fff"/>'
        if c["boot"]:
            mx, my = knee[0] + (foot[0] - knee[0]) * .3, knee[1] + (foot[1] - knee[1]) * .3
            a2, b2 = _limb([(mx, my), (foot[0] + (mx - foot[0]) * .15, foot[1] + (my - foot[1]) * .15)], 35, c["shoe"])
            res += a2 + b2
        return res + _boot(foot[0], foot[1], toe, c["shoe"], c["shoe_d"])

    def arm(k, j):
        elbow, hand, ang, kind = j
        a, b = _limb([sh(k), elbow, hand], 27, c["sleeve"])
        res = a + b
        if suit == "super":
            mx, my = elbow[0] + (hand[0] - elbow[0]) * .35, elbow[1] + (hand[1] - elbow[1]) * .35
            a2, b2 = _limb([(mx, my), hand], 30, GOLD)
            res += a2 + b2
        elif suit == "dino":
            res += _dino_print((sh(k)[0] + elbow[0]) / 2, (sh(k)[1] + elbow[1]) / 2, .42, "#ea4a26" if k < 0 else "#1f63d6", 30)
        return res + _hand(hand[0], hand[1], ang, kind, c["hand"])
    behind = p.get("behind", "")
    out += [leg(-1, p["ll"]), leg(1, p["rl"])]
    if "l" in behind:
        out.append(arm(-1, p["la"]))
    if "r" in behind:
        out.append(arm(1, p["ra"]))
    a, b = _limb([(nx - ax * 6, ny - ay * 6), (nx + ax * 16, ny + ay * 16)], 24, SKIN_SH)
    out += [a, b, g(_torso(c, suit, L), 0, 0, 1, lean)]
    arms = ("" if "l" in behind else arm(-1, p["la"])) + ("" if "r" in behind else arm(1, p["ra"]))
    hd = g(head(face, look, turn, wind, clip or ("star" if suit == "super" else "white")),
           nx + ax * 86 * head_s, ny + ay * 86 * head_s, .92 * head_s, lean * .6 + p["tilt"])
    out += [hd, arms] if p.get("arms_front", pose == "tap") else [arms, hd]
    return g("".join(out), x, y, s, r, flip)


# ------------------------------------------------------------------ Bruno the dinosaur

DINO, DINO_D, DINO_L, SPIKE, BELLY = "#2f7fe6", "#1c57b5", "#6db0ff", "#ff8a1f", "#ffe9a6"


def dino_head(mood="happy", look=(0, 0)):
    """His big head, centred on 0, 0, about 330 wide. mood: roar | ow | cry | happy | laugh | oh | wink | sleepy | shy."""
    c = []
    for a in (-62, -31, 0, 31, 62):         # spikes round the back of the head
        r = math.radians(a - 90)
        c.append(g(P("M-32,14 C-14,-10 -8,-36 2,-56 C10,-34 18,-8 32,14 Z", SPIKE, 8), 118 * math.cos(r), 6 + 118 * math.sin(r), 1, a))
    roar = mood == "roar"
    if roar:                                # the lower jaw hangs right open
        c.append(P("M-128,40 C-138,150 -90,214 0,214 C90,214 138,150 128,40 Z", DINO, 9))
        c.append(P("M-108,46 C-112,140 -70,190 0,190 C70,190 112,140 108,46 Z", "#7b1230", 7))
        c.append(P("M-66,164 C-58,112 58,112 66,164 C40,190 -40,190 -66,164 Z", "#ff6f86", 5) + P("M0,132 V170", sw=4, ink="#d8405f"))
        c.append("".join(P(f"M{x - 13},{y} l13,-26 l13,26 Z", "#fff", 5) for x, y in ((-76, 164), (76, 164))))
    # skull and wide muzzle
    c.append(P("M-108,-34 C-112,-112 -62,-140 0,-140 C62,-140 112,-112 108,-34 C146,-18 166,14 162,46 C156,92 90,104 0,104 C-90,104 -156,92 -162,46 C-166,14 -146,-18 -108,-34 Z", DINO, 9))
    c.append(P("M-146,58 C-120,92 -70,97 0,97 C70,97 120,92 146,58 C120,76 60,80 0,80 C-60,80 -120,76 -146,58 Z", DINO_D, 0, extra='opacity=".6"'))
    c.append(E(-64, -96, 16, 10, DINO_L, 0) + E(-36, -114, 9, 6, DINO_L, 0) + E(70, -92, 11, 8, DINO_L, 0))
    c.append(E(-30, 6, 10, 7, INK, 0) + E(30, 6, 10, 7, INK, 0))
    c.append(E(-116, 38, 24, 14, "#ff9ec0", 0, 'opacity=".75"') + E(116, 38, 24, 14, "#ff9ec0", 0, 'opacity=".75"'))
    # eyes
    for s in (-1, 1):
        x = s * 56
        if mood in ("happy", "laugh"):
            c.append(P(f"M{x - 27},-40 Q{x},-82 {x + 27},-40", sw=11))
        elif mood == "sleepy" or (mood == "wink" and s < 0):
            c.append(P(f"M{x - 27},-54 Q{x},-28 {x + 27},-54", sw=11))
        elif mood in ("ow",):
            c.append(P(f"M{x + s * 26},-78 L{x - s * 22},-56 L{x + s * 26},-34", sw=11))
        else:
            lx, ly = look
            wet = mood == "cry"
            c.append(E(x, -58, 32, 36, "#fff", 8) + E(x + lx * 9, -54 + ly * 9, 18 if not roar else 11, 23 if not roar else 14, INK, 0)
                     + E(x + lx * 9 + 7, -64 + ly * 9, 7, 8, "#fff", 0))
            if wet:
                c.append(P(f"M{x - 30},-44 Q{x},-22 {x + 30},-44 Q{x + 22},-22 {x},-21 Q{x - 22},-22 {x - 30},-44 Z", "#8fdcff", 0))
        if roar or mood == "ow":
            c.append(P(f"M{s * 92},-112 L{s * 24},-88", sw=14))
        elif mood in ("cry", "shy"):
            c.append(P(f"M{s * 92},-96 Q{s * 60},-112 {s * 28},-118", sw=12))
    if roar:
        c.append("".join(P(f"M{x - 15},{y} l15,31 l15,-31 Z", "#fff", 5) for x, y in ((-92, 93), (-55, 99), (-18, 101), (18, 101), (55, 99), (92, 93))))
    elif mood in ("happy", "wink", "sleepy", "shy"):
        c.append(P("M-86,46 Q0,92 86,46", sw=9) + P("M-94,40 q4,12 14,12 M94,40 q-4,12 -14,12", sw=7))
        if mood != "sleepy":
            c.append(P("M-42,64 l9,17 l11,-13 Z M22,68 l11,13 l9,-17 Z", "#fff", 5))
    elif mood == "laugh":
        c.append(P("M-92,34 Q0,64 92,34 Q74,96 0,97 Q-74,96 -92,34 Z", "#7b1230", 8) + E(0, 84, 38, 12, "#ff6f86", 0)
                 + P("M-62,44 l12,18 l13,-13 Z M37,49 l13,13 l12,-18 Z", "#fff", 4))
    elif mood in ("cry", "ow"):
        c.append(P("M-66,72 q17,-24 33,-8 t33,0 t33,0 t33,8", sw=9))
    elif mood == "oh":
        c.append(E(0, 62, 22, 26, "#7b1230", 8))
    return "".join(c)


def tear(x, y, s=1, color="#7fd6ff"):
    return g(P("M0,-40 C22,-6 30,8 24,24 C16,42 -16,42 -24,24 C-30,8 -22,-6 0,-40 Z", color, 7) + P("M-10,18 q2,10 11,11", sw=5, ink="#fff"), x, y, s)


def dino(x, y, s=1, mood="happy", foot="down", flip=False, arms="down", brick=None, r=0):
    """Bruno, standing with his feet at y; about 640 tall. foot: down | up (the sore one lifted)."""
    c = []
    c.append(move("sway", P("M40,-110 C170,-40 250,-90 300,-190 C316,-222 350,-206 344,-172 C326,-50 220,40 40,0 Z", DINO, 9)
                  + "".join(g(P("M-20,8 C-8,-6 -5,-22 2,-34 C8,-22 12,-6 20,8 Z", SPIKE, 7), tx, ty, 1, a) for tx, ty, a in ((174, -92, 14), (236, -118, -28), (278, -164, -52))), 40, -50))

    def leg(k, up):
        lx = k * 82
        if up:
            sole = E(0, 0, 62, 54, DINO, 9) + E(0, 8, 38, 30, "#ffb3c7", 5) + "".join(E(tx, -48 + abs(tx) * .18, 15, 15, "#fff", 6) for tx in (-36, 0, 36))
            return P(f"M{lx - 40},-120 C{lx - 50},-60 {lx - 20},-50 {lx + 10},-50 L{lx + 60},-110 Z", DINO, 9) + g(sole + (brick or ""), lx + 14, -78, 1, 12)
        return (P(f"M{lx - 58},-130 C{lx - 74},-40 {lx - 76},-10 {lx - 66},0 L{lx + 66},0 C{lx + 76},-10 {lx + 74},-40 {lx + 58},-130 Z", DINO, 9)
                + "".join(P(f"M{lx + tx - 15},0 C{lx + tx - 15},-28 {lx + tx + 15},-28 {lx + tx + 15},0 Z", "#fff", 6) for tx in (-40, 0, 40)))
    c.append(leg(-1, False) + ("" if foot == "up" else leg(1, False)))
    c.append(P("M-104,-330 C-170,-240 -168,-60 -92,-34 C-40,-18 40,-18 92,-34 C168,-60 170,-240 104,-330 Z", DINO, 9))
    c.append(P("M-70,-300 C-116,-220 -112,-76 -64,-56 C-30,-44 30,-44 64,-56 C112,-76 116,-220 70,-300 Z", BELLY, 6)
             + P("M-88,-212 Q0,-190 88,-212 M-98,-158 Q0,-136 98,-158 M-90,-104 Q0,-84 90,-104", sw=5, ink="#eec25a"))
    if foot == "up":
        c.append(leg(1, True))
    for k in (-1, 1):
        if arms == "up":
            d = f"M{k * 112},-262 C{k * 168},-276 {k * 186},-318 {k * 182},-352"
            hx, hy = k * 182, -356
        elif arms == "in":
            d = f"M{k * 118},-250 C{k * 120},-206 {k * 82},-196 {k * 44},-214"
            hx, hy = k * 44, -214
        else:
            d = f"M{k * 118},-252 C{k * 164},-234 {k * 172},-206 {k * 158},-176"
            hx, hy = k * 158, -174
        c.append(P(d, sw=56) + E(hx, hy, 27, 25, DINO, 8) + P(d, sw=40, ink=DINO))
    c.append(g(dino_head(mood), 0, -436, 1.12))
    return g("".join(c), x, y, s, r, flip)


# ------------------------------------------------------------------ things and places

def toy_brick(x, y, s=1, r=0, color="#ff3b30", dark="#c01f1a"):
    """A little toy building brick. Ouch."""
    b = ("".join(P(f"M{x0 - 13},-26 V-40 C{x0 - 13},-47 {x0 + 13},-47 {x0 + 13},-40 V-26 Z", color, 6) for x0 in (-28, 8, 44))
         + P("M-52,-28 H56 L72,-40 V12 L56,28 H-52 Z", dark, 6) + P("M-52,-28 H56 V28 H-52 Z", color, 6) + P("M-40,-16 H-14", sw=6, ink="#ffb0a8"))
    return g(b, x, y, s, r)


def building(x, base, w, h, color, roof="flat", seed=0, lit="#fff3a8", dark="#5b4b8a", line=7):
    rnd = random.Random(seed + int(x))
    out = ""
    if roof == "point":
        out += P(f"M{x - 12},{base - h} L{x + w / 2},{base - h - w * .7} L{x + w + 12},{base - h} Z", "#e2543f", line)
    elif roof == "dome":
        out += P(f"M{x + 6},{base - h} C{x + 6},{base - h - w * .75} {x + w - 6},{base - h - w * .75} {x + w - 6},{base - h} Z", "#ffc928", line) + P(f"M{x + w / 2},{base - h - w * .56} v-34", sw=6)
    elif roof == "tank":
        out += P(f"M{x + w * .3},{base - h} v-44 h{w * .4} v44 Z", "#a66a4a", line)
    out += P(f"M{x},{base} V{base - h} H{x + w} V{base} Z", color, line) + f'<rect x="{x + w * .78}" y="{base - h + 4}" width="{w * .2}" height="{h - 6}" fill="{INK}" opacity=".16"/>'
    n = max(1, int(w / 52))
    gap = w / n
    win = ""
    for j in range(int((h - 30) / 62)):
        for i in range(n):
            col = lit if rnd.random() < .62 else dark
            win += f'<rect x="{f(x + gap * i + gap / 2 - 13)}" y="{f(base - h + 26 + j * 62)}" width="26" height="34" fill="{col}" stroke="{INK}" stroke-width="4"/>'
    return out + win


CITY = ["#ff9f7a", "#7ed0c4", "#ffd36b", "#c9a2ee", "#ff8fa8", "#8fc0ff", "#b7dd7a"]


def city(base, x0=-20, x1=1020, lo=150, hi=360, seed=1, colors=CITY, **kw):
    rnd = random.Random(seed)
    x, out, last = x0, "", None
    while x < x1:
        w = rnd.choice((104, 130, 156))
        c = rnd.choice([k for k in colors if k != last]); last = c
        out += building(x, base, w, rnd.randint(lo, hi), c, rnd.choice(("flat", "point", "dome", "tank", "flat")), seed, **kw)
        x += w + rnd.choice((0, 0, 10))
    return out


def skyline(base, color, x0=-20, x1=1020, lo=80, hi=240, seed=4):
    """Far-away rooftops in one flat colour."""
    rnd = random.Random(seed)
    x, d = x0, f"M{x0},{base}"
    while x < x1:
        w, h = rnd.randint(50, 110), rnd.randint(lo, hi)
        d += f" V{base - h} " + (f"L{x + w / 2},{base - h - 40} L{x + w},{base - h}" if rnd.random() < .3 else f"H{x + w}")
        x += w
    return P(d + f" V{base} Z", color, 0)


def puff(x, y, s=1, color="#ffffff", line=8):
    """A cartoon cloud, or a puff of dust."""
    d = "M-110,30 C-150,28 -150,-26 -106,-26 C-108,-66 -50,-84 -26,-54 C-4,-94 66,-86 66,-40 C112,-48 136,14 96,30 Z"
    return g(P(d, color, line) + P("M-84,-8 q8,-16 26,-14 M20,-50 q18,-4 24,12", sw=5, ink="#c9d8ee"), x, y, s)


def crack(x, y, s=1, r=0):
    return g(P("M0,0 L40,-14 L62,6 L108,-10 M40,-14 L52,-44 M62,6 L70,36 M0,0 L-34,-18 L-58,4 L-100,-10 M-34,-18 L-30,-46", sw=8), x, y, s, r)


def twinkle(x, y, r=22, color="#ffffff", delay=0, line=4):
    return move("twinkle", P(star_d(x, y, r, 4, .28), color, line), x, y, f"animation-delay:{delay}s")


def comic_moon(x, y, r=90, face=True):
    out = E(x, y, r * 1.35, r * 1.35, "#fff3b0", 0, 'opacity=".25"') + E(x, y, r, r, "#fff0a8", 8)
    out += E(x + r * .45, y - r * .42, r * .15, r * .13, "#f0cf6a", 0) + E(x - r * .52, y + r * .4, r * .1, r * .09, "#f0cf6a", 0)
    if face:
        out += P(f"M{f(x - r * .45)},{f(y)} q{f(r * .13)},{f(-r * .2)} {f(r * .26)},0 M{f(x + r * .19)},{f(y)} q{f(r * .13)},{f(-r * .2)} {f(r * .26)},0", sw=6)
        out += P(f"M{f(x - r * .24)},{f(y + r * .28)} q{f(r * .24)},{f(r * .26)} {f(r * .48)},0", sw=6)
    return out
