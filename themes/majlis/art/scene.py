"""Draws the Majlis for the Claude desktop app: one vector scene that follows light and dark mode.

Usage: python tools/scene.py majlis

The room, its sprites and its colours come from themes/sadu/art/majlis.py, which draws the terminal pictures. Here the
same room is laid out again as vector art, with the fire, the sparks and the incense moved by CSS.
"""
import math
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "themes" / "sadu" / "art")]
import majlis as m  # noqa: E402
import weave as w  # noqa: E402
from pixelart import PX, Layer, Scene  # noqa: E402

ALT = "A Najdi sitting room: a hearth fire under shelves of coffee pots, Sadu cushions and rug, an incense burner, and a man in thawb and shimagh working on his laptop"
ICON = (250, 104, 62)      # the man at his laptop: left, top and size in scene pixels


def terminal_pictures(folder):
    """The terminal keeps the moving pictures that themes/sadu/art/majlis.py draws."""
    source = ROOT / "themes" / "sadu" / "windows-terminal"
    for theirs, ours in (("tent", "night"), ("day", "day")):
        shutil.copyfile(source / f"sadu-{theirs}-majlis.gif", folder / f"majlis-{ours}-background.gif")
        shutil.copyfile(source / f"sadu-{theirs}-majlis-still.png", folder / f"majlis-{ours}-background-still.png")


def hexed(colour):
    return "#%02x%02x%02x" % tuple(colour)


def cloth(scene, bands, top, height, scale, prefix):
    """The woven cloth as repeating patterns. top and height in scene pixels; scale in page units per weave unit."""
    y, body, FW, FH = 0, [], w.FLOAT_W, w.FLOAT_H
    limit = height * PX / scale
    width = 1600 / scale
    for index, band in enumerate(bands):
        if y >= limit:
            break
        grid, colours = band["grid"], band["colours"]
        h = len(grid) * FH
        cols = len(grid[0])
        if cols == 1:
            body.append(f'<rect class="w-{colours["."]}" y="{y}" width="{width:.0f}" height="{h}"/>')
        else:
            tile, rects = cols * FW, [f'<rect class="w-{colours["."]}" width="{cols * FW}" height="{h}"/>']
            for r, line in enumerate(grid):
                shift = -FW // 2 if (y // FH + r) % 2 else 0
                c = 0
                while c < cols:
                    end = c
                    while end < cols and line[end] == line[c]:
                        end += 1
                    if line[c] != ".":
                        x, wd = c * FW + shift, (end - c) * FW
                        for sx, sw in ([(x, wd)] if x >= 0 else [(0, wd + x), (tile + x, -x)]):
                            if sw > 0:
                                rects.append(f'<rect class="w-{colours[line[c]]}" x="{sx}" y="{r * FH}" width="{sw}" height="{FH}"/>')
                    c = end
            scene.defs.append(f'<pattern id="{prefix}{index}" patternUnits="userSpaceOnUse" x="0" y="{y}" width="{tile}" height="{h}">{"".join(rects)}</pattern>')
            body.append(f'<rect fill="url(#{prefix}{index})" y="{y}" width="{width:.0f}" height="{h}"/>')
        for name in colours.values():
            scene.palette.setdefault(f"w-{name}", hexed(w.rgb(w.WOOL[name])))
        y += h
    scene.defs.append(f'<clipPath id="{prefix}c"><rect width="1600" height="{height * PX}"/></clipPath>')
    scene.raw(f'<g transform="translate(0,{top * PX})"><g clip-path="url(#{prefix}c)"><g transform="scale({scale})">{"".join(body)}</g></g></g>')


def draw(fade="app"):
    N, D = m.ROOM["night"], m.ROOM["day"]
    palette = {k: (hexed(D[k]), hexed(N[k])) for k in N}
    palette.update({f"s-{k if k.islower() else k * 2}": hexed(v) for k, v in m.C.items()})
    palette.update({"arm": "#76150f", "armtop": "#e6d9bf", "armline": "#cf7a1b"})
    keys = {k: f"s-{k if k.islower() else k * 2}" for k in m.C}
    page = ("#e3d4ba", "#16110d")
    s = Scene(palette, page)
    a = Layer()
    a.box(0, 0, 320, 150, "wall")
    for x in range(4, 320, 12):
        for step in range(5):
            a.box(x + step, 14 + step, 10 - 2 * step, 1, "carve")
    a.box(0, 10, 320, 1, "line")
    a.box(0, 22, 320, 1, "line")
    for x in range(20, 320, 44):
        for step in range(7):
            a.box(x + step, 40 + step * 2, 14 - 2 * step, 2, "niche")
    s.add(a)
    cloth(s, w.STRIP + w.STRIP, 112, 38, 5 / 3, "a")
    cloth(s, [w.stripe("black", 3)] + w.HALF[3:] + [w.stripe("madder", 6)], 150, 50, 2.5, "b")
    b, top, hx = Layer(), 112, m.HEARTH
    for x in range(30, 320, 64):
        b.box(x, top + 8, 12, 30, "arm")
        b.box(x, top + 8, 12, 2, "armtop")
        b.box(x, top + 14, 12, 1, "armline")
    b.box(hx, 58, 70, 92, "plaster")
    b.box(hx, 58, 70, 3, "edge")
    for step in range(6):
        b.box(hx + 4 + step * 11, 52, 7, 6, "plaster")
    for ny in (68, 94):
        for col in range(3):
            b.box(hx + 6 + col * 21, ny, 17, 22, "shelf")
            b.sprite(m.DALLAH, hx + 8 + col * 21, ny + 4, keys)
    b.box(hx + 8, 124, 54, 26, "pit")
    b.box(hx - 14, 150, 98, 8, "step")
    b.box(hx - 10, 146, 90, 4, "edge")
    b.sprite(m.DALLAH, hx - 9, 128, keys)
    b.sprite(m.MABKHARA, 86, 160, keys)
    b.sprite([row[::-1] for row in m.MAN], m.MAN_X, m.MAN_Y, keys, 2)
    s.add(b)
    # the fire: a four-picture flip-book, embers under it
    flames = []
    for i in range(4):
        turn = 2 * math.pi * i / 4 + 0.4
        shifts = [round(math.sin(turn + r / 2.2) * (13 - r) / 8) for r in range(len(m.FLAME))]
        f = Layer()
        f.sprite(m.FLAME, hx + 19, 122, keys, 2, shifts)
        for j, x in enumerate((hx + 14, hx + 26, hx + 44, hx + 54)):
            f.box(x, 147 + j % 2, 4, 2, "s-f" if (i + j) % 2 else "s-e")
        flames.append(f)
    s.frames(flames, 1.2, "fire")
    # night: the room sinks into the dark away from the fire, then the fire warms it
    fx, fy = hx + 35, 138
    deep = 0.86
    s.radial("dark", fx, fy, 215, [(0, "#0c0805", 0), (0.22, "#0c0805", 0.3), (0.55, "#0c0805", deep * 0.72), (1, "#0c0805", deep)])
    s.wash("dark", "n")
    s.radial("warm", fx, fy, 120, [(0, "#ff9a3c", 0.34), (0.45, "#e0702a", 0.15), (1, "#c0501a", 0)])
    s.css.append("@keyframes glow{0%{opacity:.82}50%{opacity:1}100%{opacity:.82}}")
    s.raw('<g class="n"><rect width="1600" height="1000" fill="url(#warm)" style="animation:glow 3.6s ease-in-out infinite"/></g>')
    s.radial("cold", m.MAN_X + 8, m.MAN_Y + 30, 22, [(0, "#a0d0ec", 0.28), (1, "#a0d0ec", 0)])
    s.wash("cold", "n")
    # sparks and incense
    s.css.append("@keyframes up{from{transform:translate(0,0);opacity:.9}to{transform:translate(0,-34px);opacity:0}}")
    for i, (x, sec) in enumerate(((hx + 26, 3.1), (hx + 35, 3.9), (hx + 43, 3.5))):
        k = Layer()
        k.box(x, 120, 1, 1, "s-o")
        s.add(k, style=f"opacity:0;animation:up {sec}s steps(20,end) -{i * 1.3}s infinite")
    s.palette["smoke"] = ("#8d8272", "#9a8f7e")
    s.css.append("@keyframes drift{0%{transform:translate(0,0);opacity:0}20%{opacity:.55}100%{transform:translate(3px,-32px);opacity:0}}")
    for i in range(4):
        k = Layer()
        k.box(91 + i % 2, 157, 2, 2, "smoke")
        s.add(k, style=f"opacity:0;animation:drift 6s steps(30,end) -{i * 1.5}s infinite")
    # the page colour comes back over the side where the words sit
    P, Q = page
    # Words sit on this picture: "app" keeps the chat column quiet, "terminal" the whole width, "none" is the bare scene.
    stops = {
        "app": ([(0, P, 1), (0.35, P, 0.92), (0.55, P, 0.76), (0.8, P, 0.7), (0.88, P, 0.44), (1, P, 0.34)],
                [(0, Q, 0.75), (0.35, Q, 0.62), (0.55, Q, 0.54), (0.8, Q, 0.5), (0.9, Q, 0.1), (1, Q, 0)]),
    }
    if fade in stops:
        for name, line, mode in zip(("dayfade", "nightfade"), stops[fade], ("d", "n")):
            s.linear(name, 0, 0, 320, 0, line)
            s.wash(name, mode)
    return s
