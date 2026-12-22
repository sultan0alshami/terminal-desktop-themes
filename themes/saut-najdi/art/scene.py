"""Draws the Saut Najdi scene: a camp under Jebel Tuwaiq at night, with a sound wave standing on the horizon.

Usage: python tools/scene.py saut-najdi
"""
import math
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "themes" / "sadu" / "art")]
import majlis as m  # noqa: E402  (for its coffee pot)
from pixelart import GH, GW, PX, Layer, Scene  # noqa: E402

ALT = "A pixel-art desert camp at night: a black goat-hair tent with a Sadu band, a camel, a fire with a coffee pot, palms, the cliffs of Tuwaiq, a sound wave on the horizon, a full moon and stars"


SPECTRUM = [(46, 196, 230), (91, 108, 229), (138, 79, 192), (226, 60, 96)]


def spectrum(t):
    t = max(0, min(0.9999, t)) * (len(SPECTRUM) - 1)
    a, b = SPECTRUM[int(t)], SPECTRUM[int(t) + 1]
    return tuple(round(p + (q - p) * (t % 1)) for p, q in zip(a, b))


CAMEL = [
    "......................kkk...", ".....................kbbbk..", ".....................kbbbbbk", ".....................kbbkkk.",
    ".........kkkk........kbbk...", "........kbbbbk.......kbbk...", ".......kbbbbbbk.....kbbbk...", "....kkkRRRRRRRRkk..kbbbk....",
    "...kbbbRwRwRwRwbbkkbbbbk....", "..kbbbbRRRRRRRRbbbbbbbk.....", "..kbbbbbyRyRyRbbbbbbbk......", ".kbkbbbbbbbbbbbbbbbkk.......",
    ".kbkbbbbbbbbbbbbbbk.........", ".kb.kbbkkkkkkkbbbbk.........", ".kk.kbbk.....kbkbbk.........", "....kbbk.....kbkkbk.........",
    "....kbk......kbk.kbk........", "....kbk......kbk.kbk........", "....kbk......kbk.kbk........", "....kbk......kbk.kbk........",
    "....kbbk.....kbbkkbbk.......",
]
CAMPFIRE = [
    [".....r......", "....rr......", "....ror..r..", "...rooor....", "..rroyor.r..", "..royyoor...", ".rroyyyorr..", ".royyfyyor..", ".royffyyor..", "..rofffyor..", "...rrooorr.."],
    ["......r.....", ".....rr.....", "..r..ror....", "....rooor...", "..r.royorr..", "...rooyyor..", "..rroyyyorr.", "..royyfyyor.", "..royyffyor.", "..royfffor..", "..rrooorr..."],
    ["............", "....r..r....", "....rr......", "...rror.....", "..rrooor.r..", "..rooyyorr..", ".rroyyyyor..", ".royyffyor..", ".royyffyor..", "..rofffyor..", "...rroorrr.."],
]


def draw(fade="app"):
    palette = {
        "sky0": "#070b1a", "sky1": "#090f22", "sky2": "#0c142c", "sky3": "#101a38", "sky4": "#161f45", "sky5": "#201f4c", "sky6": "#2f2250", "sky7": "#45264f",
        "st1": "#eef1f8", "st2": "#8fa0c4", "st3": "#5fd8f2", "st4": "#f0dcb0", "moon": "#f3e3bd", "moon2": "#dcc896", "moon3": "#fbf2da",
        "farc": "#1d1d45", "farr": "#322c60", "fars": "#17173a", "nearc": "#141532", "nearr": "#27234f", "nears": "#0f1029",
        "du1": "#33233f", "du1r": "#55385a", "du2": "#251b36", "du2r": "#443052", "du3": "#1a1429", "du3r": "#31243f", "grain": "#3d2c4b",
        "palm": "#0b0b1c", "palm2": "#15152e", "tent": "#14111d", "tent2": "#1d1829", "tentr": "#4a4163", "red": "#c22640", "wool": "#e8e2d2", "gold": "#e0a63e",
        "lit1": "#ffdf96", "lit2": "#f5b45b", "lit3": "#dc7a3e", "pole": "#6b5874", "rug": "#8f1f33",
        "k": "#1f1524", "b": "#8d6473", "Rr": "#c22640", "ww": "#e8e2d2", "yy": "#e0a63e",
        "fr": "#ec3b3a", "fo": "#f0824b", "fy": "#f5c26b", "ff": "#fff2c4", "log": "#6b3a2c", "log2": "#8a4c33", "stone": "#5b5266", "stone2": "#776c84",
        "pot": "#d9a94a", "poth": "#f3d78a", "pots": "#9a6f26",
    }
    s = Scene(palette, "#080d1c")
    a = Layer()
    for y, key in ((0, "sky0"), (26, "sky1"), (50, "sky2"), (72, "sky3"), (90, "sky4"), (103, "sky5"), (113, "sky6"), (120, "sky7")):
        a.box(0, y, 320, 200 - y, key)
    rnd = random.Random(1446)
    for i in range(120):
        a.box(rnd.randrange(GW), rnd.randrange(0, 100), 1, 1, rnd.choice(["st1", "st2", "st2", "st2", "st3", "st4"]))
    s.add(a)
    s.css.append("@keyframes tw{0%{opacity:1}50%{opacity:.15}100%{opacity:1}}")
    for i in range(12):
        k, x, y = Layer(), rnd.randrange(8, 312), rnd.randrange(4, 84)
        k.box(x - 1, y, 3, 1, "st2")
        k.box(x, y - 1, 1, 3, "st2")
        k.box(x, y, 1, 1, rnd.choice(["st1", "st3", "st4"]))
        s.add(k, style=f"animation:tw {3 + i % 4}s ease-in-out -{i * 0.7:.1f}s infinite")
    s.radial("halo", 288, 30, 60, [(0, "#f3e3bd", 0.2), (1, "#f3e3bd", 0)])
    s.wash("halo")
    b = Layer()
    b.disc(288, 30, 13, "moon")
    b.disc(284, 26, 7, "moon3")
    for x, y, r in ((292, 35, 3), (283, 37, 2), (294, 25, 2), (287, 31, 1)):
        b.disc(x, y, r, "moon2")
    s.add(b)
    # the voice: a sound wave standing on the horizon, swaying slowly
    bars = [6, 9, 13, 8, 5, 8, 14, 20, 12, 7, 10, 17, 25, 18, 10, 14, 22, 30, 20, 12, 8, 13, 21, 27, 17, 10, 15, 23, 16, 9, 12, 18, 11, 6, 9, 5]
    s.css.append("@keyframes sway{0%{transform:scaleY(1)}50%{transform:scaleY(.6)}100%{transform:scaleY(1)}}")
    far = [(0, 104), (38, 104), (46, 111), (66, 111), (72, 118), (118, 118), (142, 122), (190, 122), (206, 117), (224, 113), (270, 113), (277, 107), (320, 107)]
    for i, h in enumerate(bars):
        c = "#%02x%02x%02x" % spectrum(i / (len(bars) - 1))
        x = 66 + i * 5
        ground = 2 + next(y0 + (y1 - y0) * (x - x0) / (x1 - x0) for (x0, y0), (x1, y1) in zip(far, far[1:]) if x0 <= x <= x1)
        s.raw(f'<rect x="{x * PX}" y="{(ground - h) * PX:.0f}" width="{2 * PX}" height="{h * PX}" fill="{c}" fill-opacity="0.55" '
              f'style="transform-origin:0 {ground * PX:.0f}px;animation:sway {3.2 + (i % 5) * 0.5}s ease-in-out -{i * 0.37:.2f}s infinite"/>')
    # Jebel Tuwaiq: flat-topped cliffs in two rows
    c = Layer()
    near = [(0, 116), (24, 116), (31, 124), (56, 124), (62, 131), (242, 131), (250, 126), (282, 126), (288, 119), (320, 119)]
    for pts, base, rim, crack in ((far, "farc", "farr", "fars"), (near, "nearc", "nearr", "nears")):
        for x in range(GW):
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                if x0 <= x <= x1:
                    top = round(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
                    break
            c.box(x, top, 1, 170 - top, base)
            c.box(x, top, 1, 2, rim)
            if (x * 7) % 23 in (3, 4, 11):
                c.box(x, top + 3, 1, 170 - top, crack)
    for x in range(GW):
        for base, rim, y0, amp, wave, ph in (("du1", "du1r", 139, 4.0, 38, 0.6), ("du2", "du2r", 154, 5.0, 55, 2.2), ("du3", "du3r", 178, 5.0, 47, 4.4)):
            y = y0 + round(amp * math.sin(x / wave + ph))
            c.box(x, y, 1, 200 - y, base)
            c.box(x, y, 1, 1, rim)
    for i in range(90):
        c.box(rnd.randrange(GW), rnd.randrange(162, GH), rnd.choice((1, 2)), 1, "grain")
    s.add(c)

    def palm(layer, x, base, tall):
        for i in range(tall):
            layer.box(x + round(2.5 * math.sin(i / tall * 1.4)), base - i, 2, 1, "palm" if i % 3 else "palm2")
        tx, ty = x + 3, base - tall
        for dx, dy in ((-11, 5), (-12, -1), (-8, -6), (-2, -8), (5, -8), (10, -4), (12, 2), (10, 7), (-7, 9), (6, 9)):
            for i in range(13):
                t = i / 12
                px, py = tx + dx * t, ty + dy * t + 5 * t * t - 3 * t
                layer.box(px, py, 2 if t < 0.7 else 1, 1, "palm")
                if i % 3 == 1:
                    layer.box(px, py + 1, 1, 2, "palm")

    d = Layer()
    palm(d, 306, 152, 40)
    palm(d, 14, 158, 38)
    palm(d, 32, 162, 27)
    # bayt sha'ar: the long goat-hair tent, three peaks, a Sadu band, lit from inside
    x0, x1, peaks, foot = 196, 290, (212, 243, 274), 157
    for x in range(x0, x1):
        near_peak = min(abs(x - p) for p in peaks)
        top = 128 + min(8, near_peak // 2)
        d.box(x, top, 1, foot - top, "tent" if (x // 3) % 2 else "tent2")
        d.box(x, top, 1, 1, "tentr")
        d.box(x, 142, 1, 5, "red")
        d.box(x, 144, 1, 1, ("wool", "wool", "tent", "red")[x % 4])
        d.box(x, 141, 1, 1, "wool" if x % 2 else "tent")
        d.box(x, 147, 1, 1, "wool" if x % 2 else "tent")
    for x in range(229, 258):
        away = abs(x - 243)
        for y in range(135 + away // 2, foot):
            d.box(x, y, 1, 1, "lit1" if away < 5 else "lit2" if away < 10 else "lit3")
    d.box(243, 133, 1, foot - 133, "pole")
    d.box(232, 153, 24, 4, "rug")
    for x in range(233, 255, 3):
        d.box(x, 154, 1, 2, "wool")
    for side, ex in ((x0, x0 - 11), (x1 - 1, x1 + 10)):
        d.line(side, 137, ex, foot, "pole")
    d.sprite(CAMEL, 156, 137, {"k": "k", "b": "b", "R": "Rr", "w": "ww", "y": "yy"})
    s.add(d)
    # firelight on the sand, then the fire and the coffee
    fx, fy = 276, 176
    s.radial("fl", fx, fy, 74, [(0, "#ff9a4c", 0.5), (0.4, "#f0703a", 0.2), (1, "#f0703a", 0)])
    s.css.append("@keyframes glow{0%{opacity:.8}50%{opacity:1}100%{opacity:.8}}")
    s.raw('<rect width="1600" height="1000" fill="url(#fl)" style="animation:glow 3.4s ease-in-out infinite"/>')
    e = Layer()
    for x, y in ((262, 180), (267, 182), (273, 183), (279, 183), (285, 182), (289, 180)):
        e.box(x, y, 4, 2, "stone")
        e.box(x, y, 3, 1, "stone2")
    e.box(265, 178, 23, 3, "log")
    e.box(268, 177, 17, 1, "log2")
    pots = {"y": "pot", "h": "poth", "s": "pots"}
    e.sprite(m.DALLAH, 294, 168, pots)
    s.add(e)
    fkeys = {"r": "fr", "o": "fo", "y": "fy", "f": "ff"}
    flip = []
    for grid in CAMPFIRE:
        f = Layer()
        f.sprite(grid, 265, 156, fkeys, 2)
        flip.append(f)
    s.frames(flip, 0.9, "fire")
    s.css.append("@keyframes up{from{transform:translate(0,0);opacity:.95}to{transform:translate(2px,-52px);opacity:0}}")
    for i in range(6):
        k = Layer()
        k.box(270 + i * 2 + (i % 2) * 3, 154, 1, 1, "fo" if i % 2 else "fy")
        s.add(k, style=f"opacity:0;animation:up {3.4 + i * 0.35:.2f}s steps(26,end) -{i * 0.9:.1f}s infinite")
    Q = "#080d1c"
    # Words sit on this picture: "app" keeps the chat column quiet, "terminal" the whole width, "none" is the bare scene.
    stops = {
        "app": [(0, Q, 0.72), (0.35, Q, 0.66), (0.8, Q, 0.56), (0.89, Q, 0.14), (1, Q, 0.05)],
        "terminal": [(0, Q, 0.84), (0.4, Q, 0.76), (1, Q, 0.64)],
    }
    if fade in stops:
        s.linear("fade", 0, 0, 320, 0, stops[fade])
        s.wash("fade")
    return s
