"""Draws a plain terminal preview for a theme: one window per variant, with sample text and the 16 colours.

Usage: python tools/preview.py <slug>        (needs Pillow: pip install pillow)
Writes themes/<slug>/previews/<slug>-terminal.png and a square icon for a Claude plugin if the theme has one.
"""
import json
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build  # noqa: E402  (the checks live there)

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]


def rgb(colour):
    return tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))


def font(size, bold=False):
    for name in (["consolab.ttf"] if bold else ["consola.ttf"]) + ["CascadiaMono.ttf", "DejaVuSansMono.ttf", "Menlo.ttc"]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def window(variant, size=(1180, 760)):
    a, s, fg = variant["ansi"], variant["surfaces"], variant["foreground"]
    image = Image.new("RGB", size, rgb(variant["background"]))
    draw = ImageDraw.Draw(image)
    regular, bold = font(24), font(24, bold=True)
    lines = [
        [(s["muted"], "~/project "), (a["green"], "main "), (fg, "$ git status")],
        [(a["red"], "  modified:   "), (fg, "src/app.ts")],
        [(a["green"], "  new file:   "), (fg, "src/theme.json")],
        [],
        [(variant["accent"], "* "), (fg, variant["label"]), (s["muted"], "  " + variant.get("about", ""))],
        [],
        [(a["magenta"], "const "), (a["blue"], "greet"), (fg, " = ("), (a["yellow"], "name"), (fg, ") => "), (a["green"], '"marhaba, "'), (fg, " + name")],
        [(s["subtle"], "// a comment in the quiet colour")],
        [(a["magenta"], "return "), (a["cyan"], "greet"), (fg, "("), (a["yellow"], "42"), (fg, ")")],
        [],
    ]
    y = 34
    for line in lines:
        x = 34
        for colour, text in line:
            draw.text((x, y), text, font=bold if text == variant["label"] else regular, fill=rgb(colour))
            x += draw.textlength(text, font=regular)
        y += 38
    x = 34
    for name in NAMES:
        draw.rectangle([x, y, x + 56, y + 34], fill=rgb(a[name]))
        draw.rectangle([x, y + 42, x + 56, y + 76], fill=rgb(a["bright" + name.capitalize()]))
        x += 66
    draw.rectangle([34, y + 110, 46, y + 138], fill=rgb(variant["cursor"]))
    return image


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not build.SLUG.fullmatch(sys.argv[1]):
        sys.exit("a theme name is lower-case letters, digits and dashes")
    folder = ROOT / "themes" / sys.argv[1]
    theme = json.loads((folder / "theme.json").read_text(encoding="utf-8"))
    # The same gate as the build: names and colours from a contributed theme.json are checked before they are used.
    problems = build.check(theme, folder.name)
    if problems:
        sys.exit("\n".join(problems))
    variants = list(theme["variants"].values())
    pad, gap = 40, 40
    panes = [window(v) for v in variants]
    sheet = Image.new("RGB", (pad * 2 + sum(p.width for p in panes) + gap * (len(panes) - 1), panes[0].height + pad * 2), rgb(variants[0]["surfaces"]["hover"]))
    x = pad
    for pane in panes:
        sheet.paste(pane, (x, pad))
        x += pane.width + gap
    (folder / "previews").mkdir(exist_ok=True)
    sheet.save(folder / "previews" / f"{theme['slug']}-terminal.png", optimize=True)
    print("wrote", f"previews/{theme['slug']}-terminal.png", sheet.size)
    plugin = folder / "claude-desktop" / ".claude-plugin"
    if plugin.is_dir() and not (plugin / "icon.png").is_file():
        v = variants[0]
        icon = Image.new("RGB", (1024, 1024), rgb(v["background"]))
        draw = ImageDraw.Draw(icon)
        colours = [v["ansi"][n] for n in ("cyan", "blue", "magenta", "red", "yellow", "green")]
        for i, colour in enumerate(colours):       # six bars of rising and falling height, like a quiet sound wave
            height = [260, 460, 620, 520, 380, 220][i]
            draw.rounded_rectangle([172 + i * 120, 512 - height // 2, 172 + i * 120 + 80, 512 + height // 2], radius=40, fill=rgb(colour))
        icon.save(plugin / "icon.png", optimize=True)
        print("wrote the plugin icon")


if __name__ == "__main__":
    main()
