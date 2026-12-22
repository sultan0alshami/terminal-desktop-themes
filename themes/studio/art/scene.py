"""Draws the Studio: a desk by the window, in daylight and in the evening with the lamp on.

Usage: python tools/scene.py studio
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "tools")]
from pixelart import PX, Layer, Scene  # noqa: E402

ALT = "A pixel-art room with a desk by the window: oak shelves with books, a robot, a rocket and a smiling plush cat, a poster of a red sun, a big screen, a laptop, a lamp, an orange fan, a plant and a mesh chair"
ICON = (60, 49, 30)        # the smiling cat: left, top and size in scene pixels


PLUSH = [
    "..kk.........kk...", ".kppk.......kppk..", ".kpWkkkkkkkkkWpk..", ".kWWWWWWWWWWWWWk..", "kWWWWWWWWWWWWWWWk.", "kWWkkWWWWWWWkkWWk.",
    "kWkWWkWWWWWkWWkWk.", "kWWWWWWWpWWWWWWWk.", "kWWwWWWkWkWWWwWWk.", "kWWWWWWWWWWWWWWWk.", ".kWWWWWWWWWWWWWk..", "..kpppppppppppk...",
    ".kWWpWWpWWpWWWWk..", "kWWWWWWWWWWWWWWWk.", "kWWkWWWWWWWWWkWWk.", "kWWkWWWWWWWWWkWWk.", ".kkWWWWWWWWWWWkk..", "..kWWppWWWppWWk...", "..kWWppWWWppWWk...", "...kkkkkkkkkkk....",
]
ROBOT = [
    ".....k....", "....kok...", ".kkkkkkkk.", ".kooooook.", ".kogookgk.", ".kooooook.", ".kkkkkkkk.", "..kccck...", "kkcccccckk", "okcyccccko", "okcccccck.", ".kcccccck.", ".kkkkkkkk.", "..kk..kk..", "..kk..kk..", ".kkk..kkk.",
]


def draw(fade="app"):
    # (day, evening) for everything; the evening is the same room with the lamp on
    palette = {
        "wall": ("#d9d7d1", "#2a2c2f"), "wall2": ("#cfccc5", "#26282b"), "sun": ("#f4f3ee", "#2a2c2f"), "skirt": ("#c4bfb6", "#222427"),
        "oak": ("#c99a6c", "#7a5638"), "oakl": ("#ddb286", "#946b48"), "oakd": ("#a67850", "#573b27"), "shade": ("#b7b3aa", "#1f2123"),
        "frame": ("#74838d", "#3c4850"), "framel": ("#93a3ad", "#4d5b64"), "framed": ("#5a6871", "#2c353b"), "glass": ("#eef5f8", "#141c2c"), "glass2": ("#dbe9f0", "#19233a"),
        "city": ("#cddde5", "#0f1523"), "cityl": ("#cddde5", "#f2c879"), "cur": ("#bdb7ad", "#3a3a3b"), "curl": ("#d2cdc4", "#464647"), "curd": ("#a39d93", "#2d2e30"),
        "ink": ("#2f3438", "#15171a"), "ink2": ("#454c52", "#22262a"), "scr": ("#5f7280", "#33566b"), "scrl": ("#7f95a3", "#4b7d99"), "scrd": ("#4a5a66", "#22404f"), "ui": ("#dfe7ec", "#a8d4ea"),
        "al": ("#d6d8d9", "#777c81"), "all": ("#eceeee", "#92989d"), "ald": ("#a9aeb1", "#53585c"), "white": ("#f8f7f4", "#b9b5ae"), "whited": ("#dedbd4", "#8f8b85"),
        "or": ("#dd7a35", "#c4672a"), "orl": ("#f0a05c", "#e08a48"), "ord": ("#ad5520", "#87431a"), "red": ("#c6453c", "#93352f"), "redd": ("#96302a", "#6d2622"),
        "leaf": ("#6f9446", "#4b6a35"), "leafl": ("#93b562", "#64884a"), "leafd": ("#4f7034", "#344c26"), "stem": ("#7a6146", "#4e3e2d"), "pot": ("#8d8478", "#524c45"), "potl": ("#a69c8f", "#665f57"),
        "pink": ("#eab0a5", "#a87a72"), "yel": ("#e3b04b", "#b98c38"), "teal": ("#5d8f94", "#3b6266"), "paper": ("#f6f3ec", "#8d8a83"), "bulb": ("#fffdf6", "#ffe9b0"), "nav": ("#3d5568", "#293a47"),
        "blade": ("#f7c58d", "#eba765"),
    }
    page = ("#dedcd6", "#1d1f22")
    s = Scene(palette, page)
    a = Layer()
    a.box(0, 0, 320, 170, "wall")
    s.add(a)
    # sunlight through the window, falling across the wall
    s.css.append("@keyframes breathe{0%{opacity:.75}50%{opacity:1}100%{opacity:.75}}")
    s.raw('<g class="d"><g style="animation:breathe 9s ease-in-out infinite"><path fill="#fffdf6" fill-opacity=".55" d="M640 330L1010 250V560L640 700ZM620 740L1010 600V790L620 900Z"/></g></g>')
    b = Layer()

    def shelf(x, y, wd):
        b.box(x, y, wd, 1, "oakl")
        b.box(x, y + 1, wd, 3, "oak")
        b.box(x, y + 4, wd, 1, "oakd")
        b.box(x + 3, y + 5, wd - 4, 2, "wall2")

    # upper shelf: frames, a toy robot, books, a little rocket
    shelf(58, 34, 168)
    b.box(64, 8, 22, 26, "ink"); b.box(66, 10, 18, 22, "paper"); b.box(69, 13, 12, 8, "teal"); b.box(69, 23, 12, 1, "ald"); b.box(69, 26, 8, 1, "ald")
    b.sprite(ROBOT, 94, 18, {"k": "ink", "o": "or", "g": "glass", "c": "nav", "y": "yel"})
    b.box(118, 4, 24, 30, "oakd"); b.box(120, 6, 20, 26, "paper"); b.disc(130, 17, 6, "or"); b.box(122, 24, 16, 1, "nav"); b.box(122, 26, 16, 1, "nav"); b.box(124, 28, 12, 1, "nav")
    for i, (wd, h, key) in enumerate(((4, 18, "red"), (3, 21, "nav"), (5, 17, "yel"), (3, 20, "white"), (4, 16, "teal"), (3, 19, "ink2"))):
        x = 154 + sum((4, 3, 5, 3, 4, 3)[:i])
        b.box(x, 34 - h, wd, h, key)
        b.box(x, 34 - h + 3, wd, 1, "yel" if key != "yel" else "ord")
    for i, half in enumerate((0, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3)):              # the rocket
        b.box(204 - half, 14 + i, 2 * half + 1, 1, "white" if i > 2 else "red")
    b.box(203, 20, 3, 2, "teal"); b.box(200, 25, 9, 2, "red"); b.box(199, 27, 2, 4, "redd"); b.box(208, 27, 2, 4, "redd"); b.box(202, 27, 5, 4, "whited"); b.box(203, 31, 3, 3, "or")
    # lower shelf: a red magazine, boxes, the plush cat, a speaker, a plant
    shelf(58, 74, 168)
    b.box(146, 48, 20, 26, "red"); b.box(148, 50, 16, 4, "paper"); b.disc(156, 62, 5, "redd"); b.disc(156, 62, 3, "yel"); b.box(148, 70, 16, 1, "paper")
    b.box(88, 66, 22, 8, "white"); b.box(88, 73, 22, 1, "whited"); b.box(91, 69, 9, 1, "ald")
    b.box(92, 56, 12, 10, "whited"); b.box(92, 56, 12, 1, "white"); b.disc(98, 61, 2, "ald")
    b.sprite(PLUSH, 66, 54, {"k": "ald", "p": "pink", "W": "white", "w": "pink"})
    b.box(170, 65, 26, 9, "ink"); b.box(170, 65, 26, 1, "ink2"); b.disc(173, 69, 3, "ink2"); b.box(181, 68, 5, 2, "or")
    b.box(202, 62, 14, 12, "pot"); b.box(202, 62, 14, 2, "potl"); b.box(204, 72, 10, 2, "potl")
    for dx, dy in ((-7, -8), (-3, -12), (1, -14), (5, -11), (8, -7)):
        b.line(209, 61, 209 + dx, 61 + dy, "leaf", 2)
        b.box(209 + dx, 61 + dy, 2, 2, "leafl")
    # the poster: a sun over dunes
    b.box(234, 24, 38, 58, "oak"); b.box(234, 24, 38, 1, "oakl"); b.box(236, 26, 34, 54, "paper"); b.disc(253, 44, 10, "red")
    b.poly([(236, 62), (246, 55), (258, 62), (270, 56), (270, 72), (236, 72)], "or")
    b.poly([(236, 68), (250, 62), (270, 69), (270, 74), (236, 74)], "ord")
    b.box(239, 76, 14, 1, "ink2"); b.box(239, 78, 9, 1, "ald"); b.box(262, 76, 5, 2, "red")
    # the window and the curtain
    b.box(292, 0, 28, 124, "framed"); b.box(294, 0, 26, 122, "frame"); b.box(298, 0, 22, 70, "glass"); b.box(298, 74, 22, 44, "glass"); b.box(298, 70, 22, 4, "framel"); b.box(294, 0, 1, 122, "framel")
    for x, h in ((299, 26), (304, 34), (309, 22), (314, 30)):
        b.box(x, 118 - h, 5, h, "city")
        for wy in range(118 - h + 3, 116, 5):
            b.box(x + 1 + (wy % 2), wy, 1, 2, "cityl")
    b.box(298, 0, 22, 14, "glass2")
    b.box(290, 122, 30, 3, "framel"); b.box(290, 125, 30, 1, "framed")
    for i in range(16):
        x = 277 + i
        b.box(x, 0, 1, 128 - (i % 5 == 0), ("curd", "cur", "curl", "curl", "cur")[i % 5])
    s.add(b)
    # the desk
    c = Layer()
    c.box(96, 162, 224, 38, "oak"); c.box(96, 162, 224, 2, "oakl"); c.box(96, 197, 224, 3, "oakd")
    for x, y, wd in ((110, 170, 34), (168, 176, 46), (232, 172, 28), (130, 186, 60), (214, 190, 50), (276, 184, 30)):
        c.box(x, y, wd, 1, "oakd")
    # the monitor and its light bar
    mx = 172
    c.box(mx + 32, 157, 22, 5, "ink2"); c.box(mx + 39, 150, 8, 8, "ink2")
    c.box(mx, 100, 86, 52, "ink"); c.box(mx + 2, 102, 82, 47, "scr"); c.box(mx + 2, 102, 82, 5, "scrd"); c.box(mx + 2, 107, 15, 42, "scrd")
    for i, wd in enumerate((9, 7, 10, 6, 8, 9, 5, 8)):
        c.box(mx + 5, 110 + i * 4, wd, 1, "scrl")
    c.box(mx + 23, 112, 25, 15, "ui"); c.box(mx + 52, 112, 14, 7, "or"); c.box(mx + 52, 122, 14, 5, "scrl")
    c.box(mx + 23, 132, 11, 9, "scrl"); c.box(mx + 37, 132, 11, 9, "ui"); c.box(mx + 51, 132, 15, 9, "scrl")
    c.box(mx + 10, 97, 66, 3, "ink2"); c.box(mx + 10, 97, 66, 1, "ald")
    # the laptop, lifted on its stand
    c.box(126, 122, 40, 27, "ald"); c.box(126, 122, 40, 1, "all"); c.box(128, 124, 36, 23, "scrd"); c.box(130, 126, 9, 19, "nav")
    for y, wd, key in ((127, 12, "ui"), (130, 18, "scrl"), (133, 15, "scrl"), (136, 9, "or"), (139, 17, "scrl"), (142, 12, "ui")):
        c.box(142, y, wd, 1, key)
    for i in range(6):
        c.box(125 - i // 2, 149 + i, 42 + 2 * (i // 2), 1, "al" if i < 5 else "ald")
    for i in range(3):
        c.box(128 - i // 2, 150 + i, 36 + 2 * (i // 2), 1, "ink2" if i % 2 == 0 else "ald")
    c.box(132, 155, 4, 7, "ald"); c.box(156, 155, 4, 7, "ald"); c.box(130, 161, 32, 1, "ald")
    # keyboard with a wooden rest, mouse, cup, watch
    c.box(192, 170, 46, 12, "whited"); c.box(192, 170, 46, 1, "white")
    for r in range(3):
        for i in range(14):
            c.box(194 + i * 3 + r % 2, 172 + r * 3, 2, 2, "or" if (r, i) in ((0, 0), (2, 13)) else "white")
    c.box(192, 184, 46, 4, "oakl"); c.box(192, 187, 46, 1, "oakd")
    c.box(244, 172, 9, 12, "white"); c.box(244, 182, 9, 2, "whited"); c.box(248, 172, 1, 4, "ald")
    c.box(160, 172, 12, 16, "whited"); c.box(159, 170, 14, 2, "white"); c.box(161, 177, 10, 11, "stem"); c.box(167, 160, 2, 11, "ink")
    # the plant
    c.box(299, 146, 18, 17, "potl"); c.box(299, 146, 18, 2, "white"); c.box(301, 161, 14, 2, "pot")
    c.line(307, 146, 305, 112, "stem", 3)
    s.add(c)
    leaves = Layer()
    for x, y, r, key in ((297, 110, 6, "leaf"), (312, 104, 7, "leafl"), (304, 97, 5, "leaf"), (315, 119, 5, "leafd"), (294, 124, 4, "leafd"), (308, 113, 5, "leaf")):
        leaves.line(307, 124, x, y, "leafd")
        leaves.disc(x, y, r, key)
        leaves.line(x - r + 1, y + r - 2, x + r - 2, y - r + 2, "leafl" if key != "leafl" else "white")
    s.css.append("@keyframes lean{0%{transform:rotate(-1.2deg)}50%{transform:rotate(1.4deg)}100%{transform:rotate(-1.2deg)}}")
    s.add(leaves, style="transform-origin:307px 146px;animation:lean 8s ease-in-out infinite")
    # the orange fan: its blades turn slowly
    f = Layer()
    f.box(275, 140, 22, 23, "or"); f.box(275, 140, 22, 1, "orl"); f.box(275, 161, 22, 2, "ord"); f.box(281, 136, 10, 2, "white"); f.box(280, 137, 2, 3, "white"); f.box(290, 137, 2, 3, "white")
    f.disc(286, 150, 8, "ord"); f.disc(286, 150, 7, "orl")
    s.add(f)
    s.css.append("@keyframes spin{to{transform:rotate(360deg)}}")
    blades = "".join(f'<path class="ord" transform="rotate({k * 72} 286.5 150.5)" d="M285.7 150.5L284.6 144.2h3.8L287.3 150.5z"/>' for k in range(5))
    s.raw(f'<g transform="scale({PX})" shape-rendering="auto"><g style="transform-origin:286.5px 150.5px;animation:spin 7s linear infinite">{blades}</g><circle class="blade" cx="286.5" cy="150.5" r="1.8"/></g>')
    # the reading lamp
    g = Layer()
    g.box(259, 160, 14, 2, "white"); g.box(259, 161, 14, 1, "whited"); g.line(266, 160, 270, 126, "white"); g.line(270, 126, 262, 92, "white"); g.line(267, 160, 271, 126, "whited")
    g.poly([(250, 88), (263, 82), (269, 93), (255, 102)], "white"); g.poly([(250, 90), (254, 88), (260, 99), (255, 103)], "bulb"); g.box(263, 84, 5, 4, "whited")
    s.add(g)
    # the desk chair in front, seen from behind
    h = Layer()
    h.poly([(274, 200), (277, 181), (283, 175), (308, 170), (316, 174), (319, 186), (319, 200)], "ink")
    h.poly([(278, 200), (281, 183), (286, 178), (307, 174), (313, 177), (316, 187), (316, 200)], "ink2")
    for y in range(180, 200, 2):
        for x in range(282 + y % 4 // 2, 315, 2):
            if h.cells.get((x, y)) == "ink2":
                h.box(x, y, 1, 1, "ink")
    s.add(h)
    # evening: the room dims and the lamp takes over
    s.linear("eve", 0, 0, 0, 200, [(0, "#0b0d10", 0.42), (0.5, "#0b0d10", 0.18), (1, "#0b0d10", 0.3)])
    s.wash("eve", "n")
    s.radial("lamp", 246, 116, 80, [(0, "#ffcf86", 0.4), (0.5, "#f0a35c", 0.15), (1, "#f0a35c", 0)])
    s.wash("lamp", "n")
    # dust in the sun
    s.palette["dust"] = ("#fffdf4", "#ffdca0")
    s.css.append("@keyframes float{0%{transform:translate(0,0);opacity:0}30%{opacity:.8}100%{transform:translate(-9px,-22px);opacity:0}}")
    for i, (x, y) in enumerate(((150, 120), (176, 96), (196, 90), (228, 98), (166, 142), (206, 128))):
        k = Layer()
        k.box(x, y, 1, 1, "dust")
        s.add(k, style=f"opacity:0;animation:float {9 + i}s linear -{i * 2.1:.1f}s infinite")
    P, Q = page
    # Words sit on this picture: "app" keeps the chat column quiet, "terminal" the whole width, "none" is the bare scene.
    stops = {
        "app": ([(0, P, 0.95), (0.3, P, 0.86), (0.55, P, 0.78), (0.8, P, 0.72), (0.88, P, 0.3), (1, P, 0.12)],
                [(0, Q, 0.86), (0.3, Q, 0.74), (0.55, Q, 0.66), (0.8, Q, 0.62), (0.88, Q, 0.18), (1, Q, 0.05)]),
        "terminal": ([(0, P, 0.94), (0.3, P, 0.87), (1, P, 0.74)],
                [(0, Q, 0.88), (0.3, Q, 0.79), (1, Q, 0.62)]),
    }
    if fade in stops:
        for name, line, mode in zip(("dayfade", "nightfade"), stops[fade], ("d", "n")):
            s.linear(name, 0, 0, 320, 0, line)
            s.wash(name, mode)
    return s
