"""Turns each themes/<slug>/theme.json into ready-to-use files for every supported terminal.

Usage: python tools/build.py [slug ...]        (no slug = every theme)

It checks that every text colour can be read on the theme's background before it writes anything.
Only the Python standard library is needed.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ANSI = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
BRIGHT = ["bright" + name.capitalize() for name in ANSI]
SUBAGENT = ["red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan"]
RAINBOW = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
TEXT_BAR, FAINT_BAR = 4.5, 3.0
# A theme.json comes from a contributor, and its values end up in file names and config files, so they are held to these shapes.
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
LABEL = re.compile(r"[A-Za-z0-9 .,()'-]{1,64}")
HEX = re.compile(r"#[0-9a-fA-F]{6}")


def rgb(colour):
    return [int(colour[i:i + 2], 16) for i in (1, 3, 5)]


def mix(a, b, amount):
    return "#" + "".join(f"{round(x + (y - x) * amount):02x}" for x, y in zip(rgb(a), rgb(b)))


def luminance(colour):
    parts = [c / 255 for c in rgb(colour)]
    parts = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def check(theme, folder_name=None):
    """Names must be safe to use in file names, and every colour must be six-digit hex and readable. Returns a list of problems."""
    problems = []
    slug = theme.get("slug")
    if not (isinstance(slug, str) and SLUG.fullmatch(slug)):
        return [f"slug must be lower-case letters, digits and dashes, got {slug!r}"]
    if folder_name is not None and slug != folder_name:
        return [f"slug {slug!r} must match its folder name {folder_name!r}"]
    for key, variant in theme["variants"].items():
        if not SLUG.fullmatch(key):
            problems.append(f"variant key must be lower-case letters, digits and dashes, got {key!r}")
        label = variant.get("label")
        if not (isinstance(label, str) and LABEL.fullmatch(label)):
            problems.append(f"{key}: label must be 1 to 64 plain letters, digits, spaces and . , ( ) ' -, got {label!r}")
        if variant.get("mode") not in ("dark", "light"):
            problems.append(f"{key}: mode must be dark or light")
    if problems:
        return problems
    for key, variant in theme["variants"].items():
        bg = variant["background"]
        flat = {**variant["ansi"], **variant["surfaces"]}
        for name in ("background", "foreground", "cursor", "selection", "accent"):
            flat[name] = variant[name]
        for name, colour in flat.items():
            if not (isinstance(colour, str) and HEX.fullmatch(colour)):
                problems.append(f"{key}: {name} must be six-digit hex, got {colour!r}")
        if problems:
            continue
        missing = [name for name in ANSI + BRIGHT if name not in variant["ansi"]]
        if missing:
            problems.append(f"{key}: missing colours {missing}")
            continue
        # The colour that sits closest to the background (black on dark, nothing on light) is not text.
        quiet = {"black"} if variant["mode"] == "dark" else set()
        for name in ANSI + BRIGHT:
            if name in quiet:
                continue
            ratio = contrast(variant["ansi"][name], bg)
            if ratio < TEXT_BAR:
                problems.append(f"{key}: {name} {variant['ansi'][name]} is {ratio:.1f}:1 on the background, needs {TEXT_BAR}")
        for name, bar in (("foreground", 7.0), ("accent", TEXT_BAR), ("cursor", FAINT_BAR)):
            ratio = contrast(variant[name], bg)
            if ratio < bar:
                problems.append(f"{key}: {name} is {ratio:.1f}:1 on the background, needs {bar}")
        ratio = contrast(variant["surfaces"]["muted"], bg)
        if ratio < TEXT_BAR:
            problems.append(f"{key}: surfaces.muted is {ratio:.1f}:1 on the background, needs {TEXT_BAR}")
        ratio = contrast(variant["foreground"], variant["selection"])
        if ratio < TEXT_BAR:
            problems.append(f"{key}: text on the selection colour is {ratio:.1f}:1, needs {TEXT_BAR}")
        # A variant may name the page colour of its background picture, when that differs from the background.
        # Text sits on that colour too, so it is held to the same bar there.
        backdrop = variant.get("backdrop")
        if backdrop is not None:
            if not (isinstance(backdrop, str) and HEX.fullmatch(backdrop)):
                problems.append(f"{key}: backdrop must be six-digit hex, got {backdrop!r}")
                continue
            on_backdrop = {name: variant["ansi"][name] for name in ANSI + BRIGHT if name not in quiet}
            on_backdrop.update(foreground=variant["foreground"], accent=variant["accent"], muted=variant["surfaces"]["muted"])
            for name, colour in on_backdrop.items():
                ratio = contrast(colour, backdrop)
                if ratio < TEXT_BAR:
                    problems.append(f"{key}: {name} {colour} is {ratio:.1f}:1 on the backdrop, needs {TEXT_BAR}")
    return problems


def claude_code(variant):
    """A custom theme for Claude Code in the terminal (~/.claude/themes/<name>.json, then /theme)."""
    a, s = variant["ansi"], variant["surfaces"]
    bg, fg, dark = variant["background"], variant["foreground"], variant["mode"] == "dark"
    shimmer = (lambda c: mix(c, "#ffffff", 0.4)) if dark else (lambda c: mix(c, "#ffffff", 0.3))
    orange = mix(a["yellow"], a["red"], 0.45)
    o = {
        "claude": variant["accent"], "claudeShimmer": shimmer(variant["accent"]),
        "text": fg, "inverseText": bg, "inactive": s["muted"], "inactiveShimmer": shimmer(s["muted"]), "subtle": s["subtle"],
        "suggestion": a["blue"], "permission": a["blue"], "permissionShimmer": shimmer(a["blue"]), "remember": a["magenta"],
        "success": a["green"], "error": a["red"], "warning": a["yellow"], "warningShimmer": shimmer(a["yellow"]),
        "merged": a["magenta"], "promptBorder": s["subtle"], "promptBorderShimmer": s["muted"],
        "planMode": a["cyan"], "autoAccept": a["magenta"], "bashBorder": a["red"], "ide": a["blue"],
        "fastMode": orange, "fastModeShimmer": shimmer(orange), "effortUltra": a["red"],
        "diffAdded": mix(bg, a["green"], 0.24), "diffRemoved": mix(bg, a["red"], 0.24),
        "diffAddedDimmed": mix(bg, a["green"], 0.12), "diffRemovedDimmed": mix(bg, a["red"], 0.12),
        "diffAddedWord": mix(bg, a["green"], 0.42), "diffRemovedWord": mix(bg, a["red"], 0.42),
        "userMessageBackground": s["raised"], "userMessageBackgroundHover": s["hover"],
        "bashMessageBackgroundColor": mix(bg, a["red"], 0.14), "memoryBackgroundColor": mix(bg, a["blue"], 0.16),
        "selectionBg": variant["selection"], "composerSidebarBackground": mix(bg, s["raised"], 0.5),
        "rate_limit_fill": variant["accent"], "rate_limit_empty": s["hover"],
        "briefLabelYou": a["red"], "briefLabelClaude": variant["accent"],
    }
    named = {"red": a["red"], "blue": a["blue"], "green": a["green"], "yellow": a["yellow"], "purple": a["magenta"],
             "orange": orange, "pink": a["brightMagenta"], "cyan": a["cyan"], "indigo": a["blue"], "violet": a["magenta"]}
    named["blue_rainbow"] = a["cyan"]
    for name in SUBAGENT:
        o[f"{name}_FOR_SUBAGENTS_ONLY"] = named[name]
    for name in RAINBOW:
        colour = named["blue_rainbow"] if name == "blue" else named[name]
        o[f"rainbow_{name}"] = colour
        o[f"rainbow_{name}_shimmer"] = shimmer(colour)
    faint = [key for key in ("diffAdded", "diffRemoved", "diffAddedWord", "diffRemovedWord", "userMessageBackground",
                             "userMessageBackgroundHover", "bashMessageBackgroundColor", "memoryBackgroundColor")
             if contrast(fg, o[key]) < TEXT_BAR]
    assert not faint, f"{variant['label']}: text is too faint on {faint}"
    return json.dumps({"name": variant["label"], "base": variant["mode"], "overrides": o}, indent=2) + "\n"


def wt_name(name):
    return {"magenta": "purple", "brightMagenta": "brightPurple"}.get(name, name)


def windows_terminal_scheme(variant):
    a = variant["ansi"]
    scheme = {"name": variant["label"], "background": variant["background"], "foreground": variant["foreground"],
              "cursorColor": variant["cursor"], "selectionBackground": variant["selection"]}
    scheme.update({wt_name(name): a[name] for name in ANSI + BRIGHT})
    return scheme


def ghostty(variant):
    a = variant["ansi"]
    lines = [f"palette = {i}={a[name]}" for i, name in enumerate(ANSI + BRIGHT)]
    lines += [f"background = {variant['background']}", f"foreground = {variant['foreground']}",
              f"cursor-color = {variant['cursor']}", f"cursor-text = {variant['background']}",
              f"selection-background = {variant['selection']}", f"selection-foreground = {variant['foreground']}"]
    return "\n".join(lines) + "\n"


def alacritty(variant):
    a = variant["ansi"]
    out = [f"# {variant['label']}", "[colors.primary]", f"background = \"{variant['background']}\"", f"foreground = \"{variant['foreground']}\"", "",
           "[colors.cursor]", f"cursor = \"{variant['cursor']}\"", f"text = \"{variant['background']}\"", "",
           "[colors.selection]", f"background = \"{variant['selection']}\"", f"text = \"{variant['foreground']}\"", "", "[colors.normal]"]
    out += [f"{name} = \"{a[name]}\"" for name in ANSI]
    out += ["", "[colors.bright]"] + [f"{name} = \"{a['bright' + name.capitalize()]}\"" for name in ANSI]
    return "\n".join(out) + "\n"


def kitty(variant):
    a = variant["ansi"]
    out = [f"# {variant['label']}", f"background {variant['background']}", f"foreground {variant['foreground']}",
           f"cursor {variant['cursor']}", f"cursor_text_color {variant['background']}",
           f"selection_background {variant['selection']}", f"selection_foreground {variant['foreground']}"]
    out += [f"color{i} {a[name]}" for i, name in enumerate(ANSI + BRIGHT)]
    return "\n".join(out) + "\n"


def wezterm(variant):
    a = variant["ansi"]
    quote = lambda names: "[" + ", ".join(f"\"{a[name]}\"" for name in names) + "]"
    return "\n".join([
        "[colors]", f"background = \"{variant['background']}\"", f"foreground = \"{variant['foreground']}\"",
        f"cursor_bg = \"{variant['cursor']}\"", f"cursor_border = \"{variant['cursor']}\"", f"cursor_fg = \"{variant['background']}\"",
        f"selection_bg = \"{variant['selection']}\"", f"selection_fg = \"{variant['foreground']}\"",
        f"ansi = {quote(ANSI)}", f"brights = {quote(BRIGHT)}", "", "[metadata]", f"name = \"{variant['label']}\"", ""])


def iterm2(variant):
    def entry(key, colour):
        r, g, b = (c / 255 for c in rgb(colour))
        return (f"\t<key>{key}</key>\n\t<dict>\n\t\t<key>Color Space</key>\n\t\t<string>sRGB</string>\n"
                f"\t\t<key>Red Component</key>\n\t\t<real>{r:.6f}</real>\n\t\t<key>Green Component</key>\n\t\t<real>{g:.6f}</real>\n"
                f"\t\t<key>Blue Component</key>\n\t\t<real>{b:.6f}</real>\n\t</dict>\n")
    a = variant["ansi"]
    body = "".join(entry(f"Ansi {i} Color", a[name]) for i, name in enumerate(ANSI + BRIGHT))
    for key, colour in (("Background Color", variant["background"]), ("Foreground Color", variant["foreground"]),
                        ("Bold Color", variant["foreground"]), ("Cursor Color", variant["cursor"]),
                        ("Cursor Text Color", variant["background"]), ("Selection Color", variant["selection"]),
                        ("Selected Text Color", variant["foreground"])):
        body += entry(key, colour)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" '
            '"http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n<plist version="1.0">\n<dict>\n' + body + "</dict>\n</plist>\n")


def write(path, text):
    if not path.resolve().is_relative_to((ROOT / "themes").resolve()):
        raise ValueError(f"refusing to write outside themes/: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def build(folder):
    theme = json.loads((folder / "theme.json").read_text(encoding="utf-8"))
    problems = check(theme, folder.name)
    if problems:
        print(f"{theme['slug']}: NOT built")
        for line in problems:
            print("  -", line)
        return False
    schemes = []
    for key, variant in theme["variants"].items():
        name = f"{theme['slug']}-{key}"
        write(folder / "claude-code" / f"{name}.json", claude_code(variant))
        if (folder / "claude-desktop").is_dir():
            # The Claude plugin carries the same terminal themes, so one install covers the app and the terminal.
            write(folder / "claude-desktop" / "themes" / f"{name}.json", claude_code(variant))
        write(folder / "ghostty" / name, ghostty(variant))
        write(folder / "alacritty" / f"{name}.toml", alacritty(variant))
        write(folder / "kitty" / f"{name}.conf", kitty(variant))
        write(folder / "wezterm" / f"{name}.toml", wezterm(variant))
        write(folder / "iterm2" / f"{name}.itermcolors", iterm2(variant))
        schemes.append(windows_terminal_scheme(variant))
    write(folder / "windows-terminal" / f"{theme['slug']}.json", json.dumps({"schemes": schemes}, indent=2) + "\n")
    print(f"{theme['slug']}: built {len(theme['variants'])} variants x 7 targets")
    return True


def main():
    wanted = sys.argv[1:]
    folders = sorted(p.parent for p in (ROOT / "themes").glob("*/theme.json") if not wanted or p.parent.name in wanted)
    if not folders:
        sys.exit("no theme found")
    results = [build(folder) for folder in folders]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
