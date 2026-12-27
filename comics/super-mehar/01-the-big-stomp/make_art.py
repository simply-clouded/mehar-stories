#!/usr/bin/env python3
"""Draws "Super Mehar and the Big Stomp". Run: python3 make_art.py"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comicart import *  # noqa
from storyart import bunny, owl  # noqa


def save(pg, name):
    pg.save(os.path.join(HERE, name))


def box(x1, y1, x2, y2):
    return [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]


def hasi(x, y, s=1, eyes="open", flip=False):
    return g(inked(bunny(0, 0, 1, eyes=eyes)), x, y, s, 0, flip)


def uhu(x, y, s=1, wings="up"):
    return g(inked(owl(0, 0, 1, wings=wings)), x, y, s)


def ground(y, color="#8c86a8", dark="#6f698c"):
    return f'<rect x="-20" y="{y}" width="1040" height="900" fill="{color}"/>' + P(f"M-20,{y} H1020", sw=8) + P(f"M-20,{y + 26} H1020", sw=6, ink=dark)


def confetti(n, x0, y0, x1, y1, seed=5):
    rnd = random.Random(seed)
    cols = ("#ffdf4d", "#ff5fa2", "#37b6f0", "#7ed957", "#ffffff", "#ff8a1f")
    return "".join(
        f'<g class="drop" style="animation-delay:{-rnd.random() * 3:.2f}s"><rect x="{rnd.randint(x0, x1)}" y="{rnd.randint(y0, y1)}" width="16" height="24" rx="3" '
        f'fill="{rnd.choice(cols)}" stroke="{INK}" stroke-width="3" transform="rotate({rnd.randint(-40, 40)})"/></g>' for _ in range(n))


def brick_tower(x, y, s=1):
    cols = [("#37b6f0", "#1c86bd"), ("#ffc928", "#d99a0a"), ("#5ccb6b", "#379a48"), ("#ff8a1f", "#cc6508")]
    return "".join(toy_brick(x + (6 if i % 2 else -4) * s, y - i * 56 * s, s, 0, *cols[i]) for i in range(4))


# ------------------------------------------------------------------ cover

def cover(title=True):
    pg = Page("cover")
    art = [pg.rays(500, 640, "#37b6f0", "#1f97dc", 20), pg.dots(0, 0, 1000, 700, "#ffffff", 8, 30, .28, "down"),
           skyline(1130, "#1c6fb4", lo=160, hi=330),
           move("bob", dino(735, 1310, 1.22, "roar", arms="up"), 735, 1310),
           city(1420, lo=130, hi=270, seed=12),
           puff(110, 1040, .9), puff(930, 1110, .8),
           pg.speed(-60, 760, 620, 520, -58, "#ffffff", 14, 5, 14),
           move("bob", hero(300, 960, 1.42, "fly", "joy", wind=-1), 300, 960)]
    over = []
    if title:
        over = [(sfx(("SUPER", "SUPER", "सुपर"), 330, 200, 190, "#ffdf4d", -7, cls=""), 330, 150),
                (sfx(("MEHAR", "MEHAR", "मेहर"), 590, 356, 236, "#ff3f4f", -7, cls=""), 590, 280),
                (sfx(("and the BIG STOMP!", "und das GROSSE STAMPFEN!", "और बड़ी धम-धम!"), 500, 1340, 86, "#ffffff", -3, edge="#e5283c", cls=""), 500, 1310)]
    pg.panel(box(0, 0, 1000, 1400), art, over, "whoosh", 0)
    return pg


# ------------------------------------------------------------------ pages

def p1():
    pg = Page("p1")
    pg.panel(box(34, 34, 966, 470), [
        pg.grad("#58c8f8", "#e4f7ff", 34, 470), move("spin", P(star_d(815, 150, 118, 16, .74), "#ffc928", 0), 815, 150), E(815, 150, 70, 70, "#ffe36b", 7),
        skyline(500, "#9ad7f5"), puff(300, 190, .7), puff(560, 120, .5), city(520, lo=90, hi=210, seed=3)],
        [(caption(("One sunny morning...", "Ein sonniger Morgen …", "एक सुनहरी सुबह..."), 20, 20, 520), 280, 57)])
    room = [pg.fill("#ffd9a0"), pg.dots(34, 490, 620, 380, "#ffb866", 8, 30, .6, "down"),
            P("M330,540 H700 V1010 H330 Z", "#8edcff", 9), skyline(1010, "#4fb2e8", 330, 700, 80, 200), puff(450, 690, .45),
            P("M330,540 H400 C392,700 380,800 342,900 L330,900 Z", "#ff7fae", 8), P("M306,540 H720", sw=18, ink="#a3603a"),
            P("M20,1130 H700 V1400 H20 Z", "#c98250", 9), P("M20,1160 H700", sw=6, ink="#9c5d33"),
            hero(165, 1130, 1.22, "wave", "joy", "dino", ra=((104, -62), (196, -84), -14, "open"), turn=.5),
            P("M20,1150 H660 V1400 H20 Z", "#dd9862", 9), P("M60,1220 H560 M120,1300 H500", sw=6, ink="#b8733f"),
            brick_tower(440, 1118, 1.05), move("teeter", toy_brick(556, 1108, .95, 14), 590, 1140)]
    pg.panel([(34, 494), (640, 494), (600, 1366), (34, 1366)], room, [
        (bubble(("One more!", "Noch einer!", "एक और!"), 400, 590, 330, 130, (250, 740)), 400, 590)])
    pg.panel([(664, 494), (966, 494), (966, 1366), (624, 1366)], [
        pg.grad("#58c8f8", "#dff5ff", 494, 1366), building(560, 1420, 170, 860, "#ff9f7a", seed=8), skyline(1390, "#8dd0f2", 720, 1000, 120, 300),
        pg.speed(560, 640, 520, 260, 90, "#ffffff", 9, 3, 12), ground(1290),
        move("hop", toy_brick(846, 1010, 1.15, 24), 846, 1010)],
        [(sfx(("PLINK!", "PLING!", "टन!"), 812, 1220, 92, "#ffffff", -8, edge="#ff3b30"), 812, 1190)], "plink")
    save(pg, "01.svg")


def p2():
    pg = Page("p2")
    pg.panel(box(34, 34, 966, 640), [
        pg.rays(520, 500, "#ffb347", "#ff9a24", 22, spin=False), skyline(560, "#e2701c", lo=100, hi=260),
        building(-6, 580, 180, 330, "#c9a2ee", "point", 2), building(820, 580, 170, 280, "#7ed0c4", "dome", 5), ground(560),
        move("shake", P("M330,-20 C300,200 290,360 320,520 L700,520 C720,360 700,200 660,-20 Z", DINO, 12)
             + P("M560,-20 C600,200 612,360 600,516 L696,518 C716,360 700,200 660,-20 Z", DINO_D, 0)
             + P("M290,560 C280,470 360,440 510,440 C660,440 740,470 730,560 Z", DINO, 12)
             + "".join(P(f"M{x - 46},562 C{x - 46},470 {x + 46},470 {x + 46},562 Z", "#fff", 10) for x in (370, 510, 650)), 510, 560),
        crack(300, 600, 1.2, 160), crack(730, 600, 1.2, 0), puff(220, 566, .75), puff(810, 566, .75)],
        [(sfx(("STOMP!", "STAMPF!", "धम!"), 500, 230, 210, "#ffdf4d", -7, edge="#e5283c"), 500, 160)], "boom")
    pg.panel([(34, 664), (966, 664), (966, 880), (34, 850)], [
        pg.fill("#ffe27a"), pg.zoom(500, 765, 420, "#ff9a24", 46, seed=3), move("shake", g(head("oh", clip="white"), 500, 740, 3.1), 500, 760)])
    pg.panel([(34, 874), (966, 904), (966, 1366), (34, 1366)], [
        pg.grad("#ff8f5c", "#ffd98a", 880, 1366), pg.dots(34, 880, 940, 300, "#ffffff", 7, 28, .3, "down"), skyline(1300, "#e8763d"),
        move("bob", dino(660, 1475, .9, "roar", arms="up"), 660, 1475), city(1390, lo=66, hi=84, seed=21), ground(1326),
        move("hop", hasi(170, 1350, .95, flip=True), 170, 1350)],
        [(bubble(("HELP!", "HILFE!", "बचाओ!"), 230, 1010, 300, 150, (185, 1200), 72, "shout"), 230, 1010)], "roar")
    save(pg, "02.svg")


def p3():
    pg = Page("p3")
    pg.panel([(34, 34), (966, 34), (966, 420), (34, 500)], [
        pg.fill("#ff5fa2"), pg.zoom(330, 270, 250, "#ff8fbf", 54, seed=2, w=16), g(head("brave", turn=.4, clip="white"), 300, 300, 1.75)],
        [(bubble(("Hero time!", "Heldenzeit!", "हीरो का समय!"), 730, 190, 400, 170, (500, 280), 62, "shout"), 730, 190)])
    pg.panel([(34, 524), (966, 444), (966, 826), (34, 760)], [
        pg.rays(470, 640, "#6b3fd1", "#5a2fbd", 20), g(head("calm", clip="white"), 540, 820, 2.5),
        move("pulse", P(star_d(410, 655, 120, 8, .5), "#fff3a8", 0) + P(star_d(410, 655, 74, 5), GOLD, 9), 410, 655),
        g(_point(), 250, 690, 2.6, -14)],
        [(sfx(("CLICK!", "KLICK!", "क्लिक!"), 780, 560, 118, "#ffffff", 6, edge="#ff8a1f"), 780, 520)], "click")
    glow = [pg.rays(500, 1080, "#fff3a8", "#ffdf4d", 26), pg.dots(34, 780, 940, 600, "#ff8a1f", 8, 30, .35, "up")]
    for i, (rx, c, w) in enumerate(((290, "#ff5fa2", 30), (230, "#37b6f0", 24), (330, "#ffffff", 16))):
        glow.append(move("swirl", P(f"M{500 - rx},{1140 - i * 60} C{500 - rx},{1220 - i * 60} {500 + rx},{1210 - i * 60} {500 + rx},{1120 - i * 60}", sw=w + 12)
                         + P(f"M{500 - rx},{1140 - i * 60} C{500 - rx},{1220 - i * 60} {500 + rx},{1210 - i * 60} {500 + rx},{1120 - i * 60}", sw=w, ink=c), 500, 1100, f"animation-delay:{-i * .4}s"))
    sil = hero(500, 1190, 1.05, "reach", "calm", cape=False)
    glow.insert(2, move("bob", f'<g class="ol glowline">{sil}</g>{sil}', 500, 1100))
    glow += [twinkle(x, y, r, "#ffffff", d) for x, y, r, d in ((180, 900, 40, 0), (830, 930, 52, .4), (140, 1230, 34, .8), (860, 1260, 38, .2), (690, 850, 26, .6), (300, 830, 24, 1))]
    pg.panel([(34, 784), (966, 850), (966, 1366), (34, 1366)], glow,
             [(sfx(("ZIIING!", "ZISCH!", "झिंग!"), 760, 1320, 140, "#37b6f0", -8), 760, 1270)], "zing")
    save(pg, "03.svg")


def _point():
    from comicart import _hand, _limb
    a, b = _limb([(-150, 60), (-60, 26), (0, 0)], 27, "#fff8ea")
    return a + b + _hand(0, 0, -20, "point", SKIN)


def p4():
    pg = Page("p4")
    pg.panel(box(34, 34, 966, 1366), [
        pg.rays(500, 700, "#ffdf4d", "#ffb21f", 24), pg.dots(34, 34, 940, 620, "#ff5f3c", 9, 32, .4, "down"),
        skyline(1300, "#f07f2a", lo=160, hi=340), puff(140, 760, .9), puff(880, 700, .8), city(1420, lo=90, hi=190, seed=30),
        P("M250,1190 H750 L790,1420 H210 Z", "#e2543f", 10) + P("M226,1190 H774 V1232 H226 Z", "#fff3d6", 10) + "".join(P(f"M{x},1250 l-14,120", sw=6, ink="#a93426") for x in (340, 440, 560, 660)),
        hero(500, 936, 1.72, "proud", "brave", cape=(28, 330)),
        twinkle(300, 500, 34), twinkle(720, 470, 42, delay=.5), twinkle(760, 900, 28, delay=.9)],
        [(sfx(("SUPER", "SUPER", "सुपर"), 330, 180, 160, "#37b6f0", -5), 330, 130),
         (sfx(("MEHAR!", "MEHAR!", "मेहर!"), 640, 330, 190, "#ff3f4f", -5), 640, 270)], "fanfare")
    save(pg, "04.svg")


def p5():
    pg = Page("p5")
    pg.panel([(34, 34), (966, 34), (966, 470), (34, 590)], [
        pg.grad("#1f97dc", "#a8e4ff", 34, 590), skyline(620, "#5cb6ea", lo=60, hi=200), puff(820, 130, .7), puff(130, 420, .7),
        pg.speed(-40, 60, 900, 460, -6, "#ffffff", 18, 6, 14), city(700, lo=60, hi=170, seed=44),
        move("bob", hero(430, 340, 1.08, "zoom", "joy", wind=-1), 430, 340)],
        [(sfx(("WHOOOSH!", "WUUUSCH!", "सूँऽऽऽ!"), 300, 170, 128, "#ffdf4d", -6), 300, 120)], "whoosh")
    pg.panel([(34, 614), (470, 558), (430, 1366), (34, 1366)], [
        pg.fill("#ff8a5c"), pg.zoom(240, 1080, 210, "#ffb48f", 40, seed=8),
        move("shake", P("M100,500 C96,600 90,660 84,740 L400,740 C392,660 392,600 392,500 Z", DINO, 12) + P("M330,500 C334,600 338,660 340,740 L396,740 C390,660 388,600 388,500 Z", DINO_D, 0)
             + P("M50,850 C36,740 120,694 244,694 C366,694 446,740 436,850 Z", DINO, 12)
             + "".join(P(f"M{x - 42},852 C{x - 42},768 {x + 42},768 {x + 42},852 Z", "#fff", 9) for x in (124, 243, 362)), 240, 800),
        ground(1240), E(240, 1290, 200, 34, "#3a3358", 0, 'opacity=".5"'), hasi(240, 1300, 1.5)],
        [(bubble(("Oh no!", "Oh nein!", "अरे नहीं!"), 236, 960, 290, 124, (240, 1070)), 236, 960)], "boom")
    pg.panel([(494, 555), (966, 494), (966, 1366), (454, 1366)], [
        pg.fill("#37b6f0"), pg.zoom(720, 960, 260, "#8fdcff", 54, seed=5, w=16), pg.speed(420, 760, 640, 560, -52, "#ffffff", 12, 9, 14),
        move("bob", hero(690, 1150, 1.2, "fly", "joy", wind=-1, la=((-50, -56), (20, -36), 0, "none"))
             + hasi(735, 1150, .95) + g(P("M-60,26 C-20,44 20,40 62,14", sw=44) + P("M-60,26 C-20,44 20,40 62,14", sw=31, ink=GOLD), 730, 1096), 690, 1150)],
        [(bubble(("Got you!", "Hab dich!", "पकड़ लिया!"), 690, 650, 340, 140, (760, 790), 58), 690, 650)], "whoosh")
    save(pg, "05.svg")


def p6():
    pg = Page("p6")
    pg.panel([(34, 34), (966, 34), (966, 700), (34, 640)], [
        pg.fill("#ff5a3c"), pg.zoom(500, 330, 330, "#ffb21f", 60, seed=9, w=20), move("shake", g(dino_head("roar"), 500, 236, 1.42), 500, 300)],
        [(sfx(("ROAAAR!", "ROAAAR!", "गर्रर्र!"), 500, 634, 140, "#ffdf4d", -4, edge="#ffffff"), 500, 590)], "roar")
    pg.panel([(34, 664), (560, 698), (500, 1366), (34, 1366)], [
        pg.grad("#37b6f0", "#c9f0ff", 664, 1366), pg.speed(-160, 780, 820, 480, 24, "#ffffff", 16, 3, 16),
        move("tumble", hero(270, 1130, 1.0, "tumble", "shock", r=-16), 270, 1060)],
        [(bubble(("Whoaaa!", "Woaaah!", "अरेरेरे!"), 280, 790, 340, 140, (250, 880), 62, "shout"), 280, 790)], "whoosh")
    pg.panel([(584, 700), (966, 724), (966, 1366), (524, 1366)], [
        pg.grad("#5a55b8", "#b9a4ea", 700, 1366), pg.dots(500, 720, 480, 300, "#ffffff", 6, 28, .25, "down"),
        puff(700, 1290, 1.7), hero(740, 1150, .98, "sit", "worried", look=(1, -.6), tilt=6), puff(900, 1345, 1.1)],
        [(bubble(("sniff... sniff...", "schnief … schnief …", "सुबक... सुबक..."), 762, 790, 330, 96, None, 40, fill="#dff1ff"), 762, 790)], "sniff")
    save(pg, "06.svg")


def p7():
    pg = Page("p7")
    pg.panel([(34, 34), (966, 34), (966, 720), (34, 720)], [
        pg.grad("#4a62c9", "#a9c6ff", 34, 720), pg.dots(34, 300, 940, 420, "#ffffff", 7, 28, .22, "up"),
        g(dino_head("cry", look=(-.7, .5)), 640, 370, 1.75), move("drip", tear(520, 440, 1.25), 520, 440), move("drip", tear(762, 440, 1.25), 762, 440, "animation-delay:-.8s"),
        move("bob", hero(196, 570, .82, "hug", "kind", turn=.8, look=(1, -.3)), 196, 570)],
        [(bubble(("You're crying?", "Du weinst ja?", "तुम रो रहे हो?"), 262, 130, 400, 138, (225, 260), 54), 262, 130)], "sniff")
    pg.panel([(34, 744), (440, 744), (400, 1366), (34, 1366)], [
        pg.fill("#ffb21f"), pg.zoom(220, 1090, 250, "#ffd66b", 44, seed=12, w=16), ground(1300),
        move("shake", dino(200, 1330, .66, "ow", "up", arms="in", brick=toy_brick(0, 4, .5)), 200, 1330)],
        [(sfx(("OW!", "AUA!", "उई!"), 160, 850, 120, "#ff3f4f", -10), 160, 810)], "boing")
    pg.panel([(464, 744), (966, 744), (966, 1366), (424, 1366)], [
        pg.fill("#7ed0c4"), pg.dots(420, 744, 560, 400, "#ffffff", 8, 30, .35, "down"),
        P("M420,1130 C440,890 960,850 1010,1090 V1420 H420 Z", DINO, 12), E(740, 1160, 200, 130, "#ffb3c7", 9),
        "".join(E(x, y, 48, 44, "#fff", 10) for x, y in ((548, 1000), (700, 948), (858, 966))),
        move("pulse", toy_brick(770, 1170, 1.7, -10), 770, 1170), P("M650,1080 l-34,-22 M640,1150 h-44 M900,1090 l34,-24 M906,1160 h44", sw=9),
        hero(560, 1440, 1.0, "stand", "oops", turn=.6)],
        [(bubble(("Oops... that's MINE!", "Ups … das ist MEINER!", "ऊप्स... ये तो मेरा है!"), 712, 820, 474, 124, (585, 1108), 44), 712, 820)], "plink")
    save(pg, "07.svg")


def p8():
    pg = Page("p8")
    pg.panel([(34, 34), (966, 34), (966, 500), (34, 560)], [
        pg.fill("#8a5be0"), pg.zoom(560, 300, 260, "#b591f5", 54, seed=14, w=16),
        P("M640,-20 C560,120 560,460 660,640 H1010 V-20 Z", DINO, 12), P("M700,60 C640,180 650,420 720,520 L1010,520 V60 Z", "#ffb3c7", 9),
        move("shake", toy_brick(640, 270, 1.35, -90) + hero(420, 370, 1.02, "push", "strain", flip=False, neck=(-30, -110), la=((60, -60), (150, -110), -10, "fist"), ra=((84, -110), (158, -146), -10, "fist"),
             ll=((44, 48), (96, 118), 20), rl=((20, 66), (30, 140), 20), cape=(190, 210)), 420, 370)],
        [(sfx(("NNNGH!", "HNNNG!", "हईशा!"), 215, 480, 92, "#ffffff", -8, edge="#ff8a1f"), 215, 450)], "boing")
    burst = [(500 + (560 if i % 2 == 0 else 350) * (1 + .12 * ((i * 7) % 3)) * math.cos(math.pi * i / 12), 960 + (470 if i % 2 == 0 else 300) * math.sin(math.pi * i / 12)) for i in range(24)]
    pg.panel([(34, 584), (966, 524), (966, 1366), (34, 1366)], [
        pg.fill("#ff3f4f"), pg.dots(34, 524, 940, 860, "#ffb21f", 9, 32, .55), P(poly(burst), "#ffdf4d", 12),
        P(poly([(500 + (x - 500) * .74, 960 + (y - 960) * .74) for x, y in burst]), "#ffffff", 9),
        P("M716,836 L640,914 M690,800 L628,862 M752,852 L700,908", sw=11), move("tumble", toy_brick(800, 750, 1.5, 28), 800, 750),
        move("bob", hero(300, 1170, 1.02, "tumble", "laugh", r=6, flip=True), 300, 1100),
        move("bob", g(dino_head("oh"), 760, 1170, .92), 760, 1170)],
        [(sfx(("POP!", "PLOPP!", "फटाक!"), 420, 820, 230, "#ff5fa2", -9, edge="#ffffff"), 420, 740)], "pop")
    save(pg, "08.svg")


def p9():
    pg = Page("p9")
    pg.panel([(34, 34), (520, 34), (470, 620), (34, 620)], [
        pg.fill("#ff9ec4"), "".join(move("twinkle", P(f"M{x},{y} c-26,-34 -58,2 0,40 c58,-38 26,-74 0,-40 Z", "#ff3f6d", 6), x, y, f"animation-delay:{d}s") for x, y, d in ((90, 250, 0), (430, 230, .5), (420, 110, .9))),
        g(dino_head("shy", look=(0, .8)), 260, 560, 1.22), hero(270, 384, .74, "hug", "kind", ll=((-40, 44), (-70, 84), 170), rl=((40, 44), (70, 84), 10))],
        [(bubble(("Sorry!", "Tut mir leid!", "माफ़ करना!"), 176, 92, 262, 104, (228, 178), 46), 176, 92)])
    pg.panel([(544, 34), (966, 34), (966, 620), (494, 620)], [
        pg.fill("#7ed957"), pg.zoom(740, 340, 230, "#b9f08f", 44, seed=4, w=16), g(dino_head("laugh"), 850, 410, 1.15),
        P("M790,470 C720,560 640,540 610,330 C606,290 672,286 676,330 C690,440 740,440 800,430 Z", "#ff6f86", 9), P("M640,340 C660,470 710,490 770,462", sw=6, ink="#d8405f"),
        move("shake", hero(600, 420, .74, "reach", "laugh", wind=-1), 600, 420), "".join(tear(x, y, .42) for x, y in ((536, 210), (716, 176), (742, 250)))],
        [(sfx(("SLUUURP!", "SCHLECK!", "स्लर्प!"), 745, 140, 112, "#ffffff", 5, edge="#ff5fa2"), 745, 100)], "slurp")
    pg.panel(box(34, 644, 966, 1366), [
        pg.rays(500, 1000, "#58c8f8", "#37b6f0", 22), skyline(1300, "#1f97dc", lo=100, hi=260), city(1330, lo=60, hi=170, seed=51), ground(1290),
        confetti(34, 0, 600, 960, 1200),
        move("bob", dino(500, 1350, .82, "laugh", arms="up") + g(hasi(0, 0, .8), 500, 880), 500, 1350),
        move("hop", hero(196, 1200, .86, "reach", "laugh"), 170, 1200), uhu(845, 1330, 1.1)],
        [(bubble(("HOORAY!", "HURRA!", "हुर्रे!"), 762, 772, 330, 160, (650, 890), 68, "shout"), 762, 772)], "fanfare")
    save(pg, "09.svg")


def p10():
    pg = Page("p10")
    cols = [("#37b6f0", "#1c86bd"), ("#ffc928", "#d99a0a"), ("#5ccb6b", "#379a48"), ("#ff8a1f", "#cc6508")]
    pg.panel(box(34, 34, 966, 520), [
        pg.fill("#ffcf94"), pg.dots(34, 34, 940, 300, "#ffb866", 8, 30, .6, "down"), P("M-20,440 H1020 V600 H-20 Z", "#c98250", 8),
        hero(310, 380, .92, "stand", "happy", "pyjama", ra=((84, -66), (150, -96), -10, "none"), turn=.5, look=(1, .3)),
        P("M540,330 H860 L836,480 H564 Z", "#ff5fa2", 10), "".join(toy_brick(600 + i * 66, 322 - (i % 2) * 22, .82, -12 + i * 9, *cols[i]) for i in range(4)),
        P("M526,330 H874 V366 H526 Z", "#ff86b8", 10), P(star_d(700, 424, 40), "#fff3a8", 7),
        move("hop", toy_brick(500, 270, .95, 14), 500, 270)],
        [(bubble(("All tidy!", "Aufgeräumt!", "सब समेट लिया!"), 640, 130, 370, 130, (440, 190), 54), 640, 130)], "plink")
    pg.panel(box(34, 544, 966, 1000), [
        pg.grad("#161a54", "#5a4fb0", 544, 1000), comic_moon(840, 680, 74), *[twinkle(x, y, r, "#fff3a8", d, 0) for x, y, r, d in ((120, 620, 18, 0), (300, 600, 13, .5), (640, 610, 16, .9), (80, 800, 14, .3), (700, 760, 12, .7))],
        move("bob", g(dino_head("wink"), 500, 868, 1.12), 500, 868), skyline(1010, "#0f1240", lo=20, hi=62)],
        [(bubble(("Good night, hero!", "Gute Nacht, Heldin!", "शुभ रात्रि, हीरो!"), 280, 632, 440, 112, (400, 745), 50), 280, 632)])
    pg.panel(box(34, 1024, 966, 1366), [
        pg.fill("#3a3486"), pg.dots(34, 1024, 940, 200, "#6a62c4", 7, 28, .6, "down"),
        P("M60,1120 C60,1080 130,1080 130,1120 V1380 H60 Z", "#c98250", 9), P("M110,1230 C130,1160 420,1160 440,1230 V1330 H110 Z", "#ffffff", 9),
        g(head("sleepy", clip=None), 280, 1190, .92, -6), P("M150,1262 C300,1226 640,1220 780,1270 C810,1300 810,1380 800,1400 H120 C116,1340 124,1280 150,1262 Z", "#ff5fa2", 9),
        "".join(P(star_d(x, y, 20), "#ffdf4d", 5) for x, y in ((260, 1310), (400, 1290), (530, 1330), (660, 1296))),
        P("M850,1260 H966 V1400 H850 Z", "#c98250", 9),
        move("pulse", P(star_d(908, 1208, 64, 8, .5), "#fff3a8", 0), 908, 1208), P(star_d(908, 1218, 38), GOLD, 7), twinkle(946, 1160, 18, delay=.3), twinkle(866, 1172, 13, delay=.8)],
        [(sfx(("THE END", "ENDE", "समाप्त"), 640, 1160, 100, "#ffdf4d", -4), 640, 1130)], "lull")
    save(pg, "10.svg")


if __name__ == "__main__":
    save(cover(), "cover.svg")
    save(cover(title=False), "cover-art.svg")
    for fn in (p1, p2, p3, p4, p5, p6, p7, p8, p9, p10):
        fn()
