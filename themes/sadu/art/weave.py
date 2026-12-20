"""Draws the Sadu cloth: desktop wallpapers, terminal background strips, the Claude desktop scene and the preview.

Usage: python themes/sadu/art/weave.py        (needs Pillow: pip install pillow)

The cloth is warp-faced weaving: a grid of small horizontal floats, each row shifted half a float from the one above.
Motif grids are rows of characters: "." ground, "x" dye, "k" accent, "w" wool, "b" black. They come from sadu-ui
(https://github.com/y0u-0/sadu-ui), used with the author's permission.
"""
import json
import pathlib

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
THEME = HERE.parent
SPEC = json.loads((THEME / "theme.json").read_text(encoding="utf-8"))

WOOL = {"madder": "#a3231b", "saffron": "#cf7a1b", "indigo": "#2a3c63", "camel": "#a87a4f", "black": "#1f1813",
        "wool": "#e6d9bf", "charcoal": "#2b221c", "night": "#16110d", "bone": "#fbf7f0", "sand": "#ece0cc"}
FLOAT_W, FLOAT_H = 8, 3

AIN = ["........", "...x....", "...xx...", "..xkx...", "..xkkx..", ".xkbkx.k", "..xkkx..", "..xkx...", "...xx...", "...x....", "........"]
UWAIRJAN = ["xxxxxxx.", "xxxxxx..", ".xxxxx..", ".xxxx...", "..xxx..k", "..xx..kk", "k..x..kk", "k....kkk", "kk...kkk", "kk..kkkk", "kkk.kkkk"]
DHURS = ["kkkkkkkk", "xxxx....", "xxxx....", "xxxx....", "xxxx....", "kkkkkkkk", "....xxxx", "....xxxx", "....xxxx", "....xxxx", "kkkkkkkk"]
DHALLA = ["....", "xx..", "xx..", "xx..", "xx..", "xx..", "xx..", "xx..", "xx..", "xx..", "...."]
HUBUB = ["....", "....", "x...", "....", "..k.", "....", "x...", "....", "..k.", "....", "...."]
SHAJARAH = [
    "..........................",
    "kkkkk....k.....k..........",
    ".kkkk....kk....kk...kkkkk.",
    ".kkk....kxk....k....kkkkk.",
    "..kk....kxxk........k.k.k.",
    "..x....kx.xk...x....k.k.k.",
    "..kk....kxxk........k.k.k.",
    ".kkk....kxk....k....k.k.k.",
    ".kkkk....kk....kk...k.k.k.",
    "kkkkk....k.....k..........",
    "..........................",
]


def motif(grid, ground, dye, accent):
    return {"grid": grid, "colours": {".": ground, "x": dye, "k": accent, "w": "wool", "b": "black"}}


def stripe(colour, rows):
    return {"grid": ["."] * rows, "colours": {".": colour}}


# One half of the rug, from the selvedge to the centre band. The other half mirrors it.
HALF = [
    stripe("black", 2), stripe("wool", 1), stripe("black", 2),
    motif(DHURS, "black", "wool", "madder"),
    stripe("saffron", 1), stripe("madder", 4), stripe("saffron", 1),
    motif(UWAIRJAN, "wool", "madder", "black"),
    stripe("black", 1), stripe("indigo", 3), stripe("black", 1),
    motif(HUBUB, "madder", "wool", "saffron"),
    stripe("black", 1), stripe("camel", 2), stripe("black", 1),
    motif(AIN, "madder", "wool", "black"),
    stripe("wool", 1), stripe("black", 2), stripe("saffron", 1), stripe("black", 2),
]
CENTRE = motif(SHAJARAH, "black", "madder", "wool")
RUG = HALF + [CENTRE] + HALF[::-1]
# A narrow strip for the edge of a terminal window and the top of the desktop app.
STRIP = [
    stripe("black", 2), stripe("saffron", 1), stripe("madder", 2),
    motif(DHURS, "black", "wool", "madder"),
    stripe("madder", 2), stripe("wool", 1),
    motif(AIN, "madder", "wool", "black"),
    stripe("wool", 1), stripe("madder", 2),
    motif(DHURS, "black", "wool", "madder"),
    stripe("madder", 2), stripe("saffron", 1), stripe("black", 2),
]


# Slimmer still, for narrow places.
TERMINAL_STRIP = [
    stripe("black", 2), stripe("saffron", 1), stripe("madder", 2), stripe("wool", 1),
    motif(AIN, "madder", "wool", "black"),
    stripe("wool", 1), stripe("madder", 2), stripe("saffron", 1), stripe("black", 2),
]


def rows_of(bands):
    return sum(len(band["grid"]) for band in bands)


def rgb(colour):
    return tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, amount):
    return tuple(round(x + (y - x) * amount) for x, y in zip(a, b))


def draw_cloth(image, bands, top, scale, left=0, right=None):
    """Weaves the bands into the image from `top` down, across the whole width."""
    draw = ImageDraw.Draw(image)
    right = image.width if right is None else right
    w, h = FLOAT_W * scale, FLOAT_H * scale
    row = 0
    for band in bands:
        for line in band["grid"]:
            y = top + row * h
            shift = -w // 2 if row % 2 else 0
            column, x = 0, left + shift
            while x < right:
                colour = rgb(WOOL[band["colours"][line[column % len(line)]]])
                x0, x1 = max(x, left), min(x + w, right)
                if x1 > x0:
                    third = max(1, h // 3)
                    draw.rectangle([x0, y, x1 - 1, y + h - 1], fill=colour)
                    draw.rectangle([x0, y, x1 - 1, y + third - 1], fill=mix(colour, (255, 255, 255), 0.10))
                    draw.rectangle([x0, y + h - third, x1 - 1, y + h - 1], fill=mix(colour, (0, 0, 0), 0.16))
                    if x + w <= right:
                        draw.rectangle([x + w - scale, y, x + w - 1, y + h - 1], fill=mix(colour, (0, 0, 0), 0.22))
                x += w
                column += 1
            row += 1
    return top + row * h


def wallpaper(name, ground, bands, size=(3840, 2160), scale=3):
    """Goat-hair or wool cloth across the whole screen with the rug woven through the middle."""
    width, height = size
    h = FLOAT_H * scale
    total = -(-height // h)
    before = (total - rows_of(bands)) // 2
    after = total - rows_of(bands) - before
    image = Image.new("RGB", size, rgb(WOOL[ground]))
    draw_cloth(image, [stripe(ground, before)] + bands + [stripe(ground, after)], 0, scale)
    path = THEME / "wallpapers" / f"{name}.png"
    path.parent.mkdir(exist_ok=True)
    image.save(path, optimize=True)
    print("wrote", path.relative_to(THEME), image.size)


def terminal_background(key, size=(2560, 1600), scale=2, strength=0.75, save=True):
    """The terminal's own background colour with the whole rug hanging down the right side and fading into it,
    so the left, where most text sits, stays plain."""
    variant = SPEC["variants"][key]
    background = rgb(variant["background"])
    rug_width = rows_of(RUG) * FLOAT_H * scale
    cloth = Image.new("RGB", (size[1], rug_width))
    draw_cloth(cloth, RUG, 0, scale)
    cloth = cloth.rotate(90, expand=True)
    plain = Image.new("RGB", cloth.size, background)
    cloth = Image.blend(plain, cloth, strength)
    mask = Image.new("L", cloth.size)
    pen = ImageDraw.Draw(mask)
    for x in range(rug_width):
        pen.line([(x, 0), (x, size[1])], fill=round(255 * (x / (rug_width - 1)) ** 1.6))
    image = Image.new("RGB", size, background)
    image.paste(Image.composite(cloth, plain, mask), (size[0] - rug_width, 0))
    if save:
        path = THEME / "windows-terminal" / f"sadu-{key}-background.png"
        image.save(path, optimize=True)
        print("wrote", path.relative_to(THEME), image.size)
    return image


def font(size, bold=False):
    for name in (["consolab.ttf", "CascadiaMono.ttf"] if bold else ["consola.ttf", "CascadiaMono.ttf"]) + ["DejaVuSansMono.ttf", "Menlo.ttc"]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def preview():
    """Both variants as terminal windows, side by side, for the README."""
    pane, gap, pad = (1180, 760), 40, 40
    sheet = Image.new("RGB", (pane[0] * 2 + gap + pad * 2, pane[1] + pad * 2), rgb(WOOL["camel"]))
    draw_cloth(sheet, [stripe("camel", -(-sheet.height // 6))], 0, 2)
    for index, key in enumerate(SPEC["variants"]):
        variant = SPEC["variants"][key]
        a = variant["ansi"]
        window = terminal_background(key, size=pane, scale=1, save=False)
        draw = ImageDraw.Draw(window)
        regular, bold = font(24), font(24, bold=True)
        lines = [
            [(variant["surfaces"]["muted"], "~/majlis "), (a["green"], "main "), (variant["foreground"], "$ git status")],
            [(a["red"], "  modified:   "), (variant["foreground"], "loom/weave.py")],
            [(a["green"], "  new file:   "), (variant["foreground"], "motifs/ain.txt")],
            [],
            [(variant["accent"], "* "), (variant["foreground"], variant["label"]), (variant["surfaces"]["muted"], "  " + variant["about"])],
            [],
            [(a["magenta"], "def "), (a["blue"], "weave"), (variant["foreground"], "(band, "), (a["yellow"], "dye"), (variant["foreground"], "="), (a["green"], '"madder"'), (variant["foreground"], "):")],
            [(variant["surfaces"]["subtle"], "    # each row shifts half a float")],
            [(a["magenta"], "    return "), (a["cyan"], "beat"), (variant["foreground"], "(band, rows="), (a["yellow"], "11"), (variant["foreground"], ")")],
            [],
        ]
        y = 34
        for line in lines:
            x = 34
            for colour, text in line:
                draw.text((x, y), text, font=bold if text.startswith(variant["label"]) else regular, fill=rgb(colour))
                x += draw.textlength(text, font=regular)
            y += 38
        x = 34
        for name in ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]:
            draw.rectangle([x, y, x + 56, y + 34], fill=rgb(a[name]))
            draw.rectangle([x, y + 42, x + 56, y + 76], fill=rgb(a["bright" + name.capitalize()]))
            x += 66
        y += 110
        draw.rectangle([34, y, 46, y + 28], fill=rgb(variant["cursor"]))
        sheet.paste(window, (pad + index * (pane[0] + gap), pad))
    path = THEME / "previews" / "sadu-terminal.png"
    path.parent.mkdir(exist_ok=True)
    sheet.save(path, optimize=True)
    print("wrote", path.relative_to(THEME), sheet.size)


def scene():
    """The same strip as vector art for the Claude desktop app. Colours follow the app's light or dark mode."""
    names = sorted({name for band in STRIP for name in band["colours"].values()})
    defs, body, y = [], [], 0
    for index, band in enumerate(STRIP):
        grid, colours = band["grid"], band["colours"]
        height = len(grid) * FLOAT_H
        if len(grid[0]) == 1:
            body.append(f'<rect class="{colours["."]}" y="{y}" width="1600" height="{height}"/>')
        else:
            cols = len(grid[0])
            tile = cols * FLOAT_W
            rects = [f'<rect class="{colours["."]}" width="{tile}" height="{height}"/>']
            for r, line in enumerate(grid):
                shift = -FLOAT_W // 2 if (y // FLOAT_H + r) % 2 else 0
                c = 0
                while c < cols:
                    end = c
                    while end < cols and line[end] == line[c]:
                        end += 1
                    if line[c] != ".":
                        x, width = c * FLOAT_W + shift, (end - c) * FLOAT_W
                        spans = [(x, width)] if x >= 0 else [(0, width + x), (tile + x, -x)]
                        rects += [f'<rect class="{colours[line[c]]}" x="{sx}" y="{r * FLOAT_H}" width="{sw}" height="{FLOAT_H}"/>' for sx, sw in spans if sw > 0]
                    c = end
            defs.append(f'<pattern id="b{index}" patternUnits="userSpaceOnUse" x="0" y="{y}" width="{tile}" height="{height}">{"".join(rects)}</pattern>')
            body.append(f'<rect fill="url(#b{index})" y="{y}" width="1600" height="{height}"/>')
        y += height
    defs.append(f'<pattern id="dimple" patternUnits="userSpaceOnUse" width="{FLOAT_W}" height="{FLOAT_H * 2}">'
                f'<rect x="{FLOAT_W - 1}" width="1" height="{FLOAT_H}" fill="#000000" fill-opacity="0.22"/>'
                f'<rect x="{FLOAT_W // 2 - 1}" y="{FLOAT_H}" width="1" height="{FLOAT_H}" fill="#000000" fill-opacity="0.22"/></pattern>')
    defs.append(f'<pattern id="shade" patternUnits="userSpaceOnUse" width="{FLOAT_W}" height="{FLOAT_H}">'
                f'<rect width="{FLOAT_W}" height="1" fill="#ffffff" fill-opacity="0.1"/>'
                f'<rect y="{FLOAT_H - 1}" width="{FLOAT_W}" height="1" fill="#000000" fill-opacity="0.16"/></pattern>')
    body += [f'<rect fill="url(#shade)" width="1600" height="{y}"/>', f'<rect fill="url(#dimple)" width="1600" height="{y}"/>',
             f'<rect y="{y}" width="1600" height="6" fill="#000000" fill-opacity="0.18"/>']
    day = "".join(f".{name}{{fill:{WOOL[name]}}}" for name in names)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMin slice">'
           f'<style>.page{{fill:{WOOL["sand"]}}}{day}@media (prefers-color-scheme: dark){{.page{{fill:{WOOL["night"]}}}.madder{{fill:#b02c20}}}}</style>'
           f'<defs>{"".join(defs)}</defs><rect class="page" width="1600" height="1000"/>{"".join(body)}</svg>')
    path = THEME / "claude-desktop" / "hooks" / "scene.js"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("// Written by themes/sadu/art/weave.py. Change the weave there, not here.\n"
                    f"export const SCENE = {json.dumps(svg)}\n", encoding="utf-8", newline="\n")
    (THEME / "previews").mkdir(exist_ok=True)
    (THEME / "previews" / "sadu-desktop-scene.svg").write_text(svg, encoding="utf-8", newline="\n")
    print("wrote claude-desktop/hooks/scene.js", len(svg), "characters")


def icon(size=1024, scale=8):
    """A square of the cloth, centred on one eye, for the Claude plugin listing and the repo."""
    bands = [stripe("black", 4), stripe("saffron", 1), stripe("madder", 3), stripe("wool", 1), motif(AIN, "madder", "wool", "black"),
             stripe("wool", 1), motif(AIN, "madder", "wool", "black"), stripe("wool", 1), stripe("madder", 3), stripe("saffron", 1), stripe("black", 4)]
    height = rows_of(bands) * FLOAT_H * scale
    cloth = Image.new("RGB", (size, height))
    draw_cloth(cloth, bands, 0, scale)
    image = Image.new("RGB", (size, size), rgb(WOOL["black"]))
    image.paste(cloth, (0, (size - height) // 2))
    for path in (THEME / "claude-desktop" / ".claude-plugin" / "icon.png", THEME / "previews" / "sadu-icon.png"):
        path.parent.mkdir(parents=True, exist_ok=True)
        image.save(path, optimize=True)
    print("wrote icon", image.size)


if __name__ == "__main__":
    icon()
    wallpaper("sadu-tent-4k", "night", RUG)
    wallpaper("sadu-day-4k", "bone", RUG)
    wallpaper("sadu-loom-4k", "charcoal", HALF + [CENTRE] + HALF[::-1] + HALF + [CENTRE] + HALF[::-1], scale=3)
    for variant_key in SPEC["variants"]:
        terminal_background(variant_key)
    preview()
    scene()
