"""Writes a theme's scene for the Claude desktop app, and the pictures made from it.

Usage: python tools/scene.py <slug> [--no-pictures]

The scene itself is drawn by themes/<slug>/art/scene.py. This writes:
  claude-desktop/hooks/scene.js                     the moving scene, as vector art
  windows-terminal/<slug>-<variant>-background.png  the same scene, quieter, behind a terminal
  previews/<slug>-desktop.png                       a mock Claude window for each variant
  claude-desktop/.claude-plugin/icon.png            a square cut from the scene, if the script names one
The pictures need Chrome, Edge or Chromium, which runs without a window and opens only the local file.
"""
import base64
import concurrent.futures
import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build  # noqa: E402  (the checks live there)

# A still scene is written out again by the app, which can double its length, and past 131,072 characters it stays blank.
LONGEST = 55_000
BROWSERS = ["chrome", "google-chrome", "chromium", "msedge", "C:/Program Files/Google/Chrome/Application/chrome.exe",
            "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]


def load(slug):
    if not build.SLUG.fullmatch(slug):
        sys.exit("a theme name is lower-case letters, digits and dashes")
    folder = build.ROOT / "themes" / slug
    theme = json.loads((folder / "theme.json").read_text(encoding="utf-8"))
    problems = build.check(theme, folder.name)
    if problems:
        sys.exit("\n".join(problems))
    spec = importlib.util.spec_from_file_location("theme_scene", folder / "art" / "scene.py")
    art = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(art)
    return folder, theme, art


def browser():
    return next((found for name in BROWSERS if (found := shutil.which(name) or (name if os.path.isfile(name) else None))), None)


def shoot(program, html, size, out):
    """One screenshot of one local page, in a browser profile that is thrown away."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp:
        page = pathlib.Path(temp) / "page.html"
        page.write_text(html, encoding="utf-8")
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([program, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", f"--user-data-dir={temp}/profile",
                        f"--window-size={size[0]},{size[1]}", "--virtual-time-budget=900", f"--screenshot={out}", page.as_uri()],
                       check=True, capture_output=True, timeout=90)
    if not out.is_file():
        raise RuntimeError(f"no picture was written: {out}")


def picture(svg, style):
    return f'<img style="{style}" src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}">'


def window(variant, svg):
    """A mock Claude window. The veil over the picture is the 30% that the plugins ask the app for."""
    dark = variant["mode"] == "dark"
    page, card = variant.get("backdrop", variant["background"]), variant["surfaces"]["raised"] if dark else variant["background"]
    text, muted, edge, a = variant["foreground"], variant["surfaces"]["muted"], variant["surfaces"]["hover"], variant["ansi"]
    box = f"background:{card};border:1px solid {edge};border-radius:12px;padding:12px 20px"
    at = "position:absolute;left:560px;width:760px"
    return f"""<div style="position:relative;width:1600px;height:1000px;overflow:hidden;color:{text};font:19px/1.55 'Segoe UI',sans-serif">
{picture(svg, "position:absolute;inset:0;width:1600px;height:1000px")}
<div style="position:absolute;inset:0;background:{page}4d"></div>
<div style="position:absolute;inset:0 auto 0 0;width:270px;background:{page}4d;border-right:1px solid {edge};padding:26px 30px;font-size:17px;line-height:2.6">
<div style="color:{muted}">Sessions</div><div style="background:{card};border-radius:9px;margin:0 -14px;padding:0 14px">Add upload spinner</div><div>Fix flaky date test</div><div>Write release notes</div></div>
<div style="{at};top:64px"><div style="{box};margin-left:auto;width:max-content">Add a loading spinner to the upload button</div>
<p style="margin:28px 0 18px">Done. The button now shows a spinner while the upload runs, and it can't be pressed twice.</p>
<div style="{box};font:17px/1.7 Consolas,monospace"><span style="color:{a["green"]}">+ setBusy(true)</span><br><span style="color:{a["red"]}">- upload(file)</span><br><span style="color:{a["green"]}">+ await upload(file)</span><br>return done</div>
<p style="margin:18px 0 4px">I also covered the case where the upload fails: the spinner stops and the old label comes back.</p><span style="color:{muted}">2 files changed, 14 tests pass</span></div>
<div style="{at};bottom:44px;height:104px;{box};color:{muted}">Message Claude<div style="position:absolute;right:16px;bottom:16px;width:42px;height:42px;border-radius:11px;background:{variant["accent"]}"></div></div></div>"""


def main():
    names = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(names) != 1:
        sys.exit(__doc__)
    folder, theme, art = load(names[0])
    slug = theme["slug"]
    svg = art.draw("app").svg()
    if len(svg) > LONGEST:
        sys.exit(f"the scene is {len(svg)} characters, more than the {LONGEST} the app can be trusted to draw")
    build.write(folder / "claude-desktop" / "hooks" / "scene.js",
                f"// Written by tools/scene.py from themes/{slug}/art/scene.py. Change the drawing there, not here.\nexport const SCENE = {json.dumps(svg)}\n")
    print(f"{slug}: wrote claude-desktop/hooks/scene.js, {len(svg)} characters")
    if "--no-pictures" in sys.argv:
        return
    program = browser()
    if program is None:
        sys.exit("no Chrome, Edge or Chromium found, so the pictures were not drawn")
    shell = '<!doctype html><meta charset="utf-8"><style>*{margin:0;box-sizing:border-box}body{overflow:hidden;display:flex}</style>'
    variants = theme["variants"]
    modes = {key: "night" if v["mode"] == "dark" else "day" for key, v in variants.items()}
    jobs = [(shell + "".join(window(v, art.draw("app").svg(modes[key])) for key, v in variants.items()), (1600 * len(variants), 1000), folder / "previews" / f"{slug}-desktop.png")]
    if hasattr(art, "terminal_pictures"):
        (folder / "windows-terminal").mkdir(exist_ok=True)
        art.terminal_pictures(folder / "windows-terminal")
    else:
        jobs += [(shell + picture(art.draw("terminal").svg(modes[key]), "width:1920px;height:1200px"), (1920, 1200),
                  folder / "windows-terminal" / f"{slug}-{key}-background.png") for key in variants]
    if hasattr(art, "ICON"):
        x, y, size = (n * 5 for n in art.ICON)
        cut = art.draw("none").svg(modes[next(iter(variants))]).replace('viewBox="0 0 1600 1000"', f'viewBox="{x} {y} {size} {size}"')
        jobs.append((shell + picture(cut, "width:1024px;height:1024px"), (1024, 1024), folder / "claude-desktop" / ".claude-plugin" / "icon.png"))
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda job: shoot(program, *job), jobs))
    print(f"{slug}: drew " + ", ".join(str(job[2].relative_to(folder).as_posix()) for job in jobs))


if __name__ == "__main__":
    main()
