# Majlis مجلس

A Najdi sitting room by the hearth. The fire burns under shelves of coffee pots, incense smokes on the Sadu rug, and a man in thawb and shimagh works on his laptop. **Majlis Night** is dark, **Majlis Day** is light, and the fire and smoke move in both.

![Majlis in the Claude desktop app, a mock window](previews/majlis-desktop.png)

## Install

Claude desktop app and Claude Code, at the prompt of a Claude Code session:

```
/plugin install majlis --marketplace sultan0alshami/terminal-desktop-themes
```

In the terminal, type `/theme` and pick Majlis Night or Majlis Day. On Windows the scene shows in the desktop app only when Settings > Personalization > Colors > Transparency effects is on.

Windows Terminal, with the room behind your text, from the root of this repository:

```
python tools/install.py windows-terminal majlis night --apply --background
python tools/install.py windows-terminal majlis day --apply --background
python tools/install.py windows-terminal --undo
```

For a picture that does not move, use `--background=background-still`. Other terminals work as described for [Sadu](../sadu/README.md).

## Change it

Colours live in `theme.json` (`python tools/build.py majlis`). The app scene is `art/scene.py` (`python tools/scene.py majlis`), and the room's sprites are in `themes/sadu/art/majlis.py`.

## Credits

Colours and woven motifs come from [sadu-ui](https://github.com/y0u-0/sadu-ui) by y0u-0, used with the author's permission. The motifs belong to the Al Sadu weaving tradition; see [Sadu](../sadu/README.md).
