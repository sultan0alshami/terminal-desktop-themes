"""Installs a theme from this repo on this computer. Only the Python standard library is needed.

    python tools/install.py claude-code sadu            copy the Claude Code themes, then pick one with /theme
    python tools/install.py windows-terminal sadu        add the colour schemes to Windows Terminal (pick one in Settings)
    python tools/install.py windows-terminal sadu tent --apply [--background | --background=majlis]
                                                         also make it the default look, with a background picture if asked
    python tools/install.py windows-terminal --undo      put back the settings saved before the last --apply

Nothing is changed without a copy being saved first, and --undo puts that copy back.
"""
import hashlib
import json
import os
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
HOME = pathlib.Path.home()


def theme_folder(slug):
    folder = ROOT / "themes" / slug
    if not (folder / "theme.json").is_file():
        sys.exit(f"no theme called {slug!r} in themes/")
    if not (folder / "claude-code").is_dir():
        sys.exit("run python tools/build.py first")
    return folder


def claude_code(slug):
    target = HOME / ".claude" / "themes"
    target.mkdir(parents=True, exist_ok=True)
    for source in sorted((theme_folder(slug) / "claude-code").glob("*.json")):
        shutil.copyfile(source, target / source.name)
        print("copied", target / source.name)
    print("Now type /theme in Claude Code and pick it.")


def wt_settings():
    local = pathlib.Path(os.environ.get("LOCALAPPDATA", ""))
    for path in (local / "Packages/Microsoft.WindowsTerminal_8wekyb3d8bbwe/LocalState/settings.json",
                 local / "Packages/Microsoft.WindowsTerminalPreview_8wekyb3d8bbwe/LocalState/settings.json",
                 local / "Microsoft/Windows Terminal/settings.json"):
        if path.is_file():
            return path
    sys.exit("Windows Terminal settings not found")


def windows_terminal(slug, variant, apply, background):
    folder = theme_folder(slug)
    fragments = pathlib.Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft/Windows Terminal/Fragments/terminal-desktop-themes"
    fragments.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(folder / "windows-terminal" / f"{slug}.json", fragments / f"{slug}.json")
    print("added colour schemes:", fragments / f"{slug}.json")
    if not apply:
        print("Restart Windows Terminal, then choose the scheme in Settings > Defaults > Appearance.")
        return
    spec = json.loads((folder / "theme.json").read_text(encoding="utf-8"))
    if variant not in spec["variants"]:
        sys.exit(f"pick a variant: {', '.join(spec['variants'])}")
    settings = wt_settings()
    backup = settings.with_name("settings.before-terminal-desktop-themes.json")
    if not backup.is_file():
        # Keep the oldest copy, so applying twice never replaces your own settings with an already themed file.
        shutil.copyfile(settings, backup)
        print("saved your settings to", backup)
    try:
        data = json.loads(settings.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError:
        sys.exit("Your settings.json has comments, so it is left untouched. Choose the scheme in Settings instead.")
    defaults = data.setdefault("profiles", {}).setdefault("defaults", {})
    defaults["colorScheme"] = spec["variants"][variant]["label"]
    # Also write the scheme into the settings themselves, so it works at once without a restart.
    ours = json.loads((folder / "windows-terminal" / f"{slug}.json").read_text(encoding="utf-8"))["schemes"]
    names = {scheme["name"] for scheme in ours}
    data["schemes"] = [scheme for scheme in data.get("schemes", []) if scheme.get("name") not in names] + ours
    picture = None
    if background:
        # --background is the theme's plain picture; --background=name picks another one, moving (.gif) before still (.png).
        if not NAME.fullmatch(background):
            sys.exit("a background name is lower-case letters, digits and dashes")
        found = [p for p in (folder / "windows-terminal" / f"{slug}-{variant}-{background}{ext}" for ext in (".gif", ".png")) if p.is_file()]
        if not found:
            sys.exit(f"no background called {background!r} for {slug} {variant}")
        picture = found[0]
    if picture:
        # Windows Terminal keeps a picture in memory by its file name, so a changed picture under the same name
        # would not show until a restart. The copy's name carries a short fingerprint of its content instead.
        digest = hashlib.sha256(picture.read_bytes()).hexdigest()[:8]
        kept = fragments / f"{picture.stem}-{digest}{picture.suffix}"
        shutil.copyfile(picture, kept)
        earlier = re.compile(re.escape(picture.stem) + r"(-[0-9a-f]{8})?" + re.escape(picture.suffix))
        for old in fragments.iterdir():
            if old != kept and earlier.fullmatch(old.name):
                try:
                    old.unlink()
                except OSError:
                    pass  # still open in a running window; it is only a leftover copy
        defaults.update({"backgroundImage": str(kept), "backgroundImageStretchMode": "uniformToFill",
                         "backgroundImageAlignment": "bottomRight", "backgroundImageOpacity": 1.0})
    else:
        for key in ("backgroundImage", "backgroundImageStretchMode", "backgroundImageAlignment", "backgroundImageOpacity"):
            defaults.pop(key, None)
    settings.write_text(json.dumps(data, indent=4, ensure_ascii=False) + "\n", encoding="utf-8")
    print("applied", defaults["colorScheme"], "- undo with: python tools/install.py windows-terminal --undo")


def undo():
    settings = wt_settings()
    backup = settings.with_name("settings.before-terminal-desktop-themes.json")
    if not backup.is_file():
        sys.exit("nothing to undo")
    shutil.copyfile(backup, settings)
    backup.unlink()
    print("put back", settings)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a.split("=")[0] for a in sys.argv[1:] if a.startswith("--")}
    named = [a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--background=")]
    background = named[0] if named else ("background" if "--background" in flags else "")
    if not args:
        sys.exit(__doc__)
    if args[0] == "claude-code" and len(args) == 2:
        claude_code(args[1])
    elif args[0] == "windows-terminal" and "--undo" in flags:
        undo()
    elif args[0] == "windows-terminal" and len(args) >= 2:
        windows_terminal(args[1], args[2] if len(args) > 2 else "", "--apply" in flags, background)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
