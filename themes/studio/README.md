# Studio

A desk by the window, in pixel art: warm wall, oak shelves, a smiling plush cat, a big screen, an orange fan and a plant. **Studio Day** has sun on the wall. **Studio Evening** is the same room with the lamp on.

![Studio in the Claude desktop app, a mock window](previews/studio-desktop.png)

## Install

Claude desktop app and Claude Code, at the prompt of a Claude Code session:

```
/plugin install studio --marketplace sultan0alshami/terminal-desktop-themes
```

In the terminal, type `/theme` and pick Studio Day or Studio Evening. On Windows the scene shows in the desktop app only when Settings > Personalization > Colors > Transparency effects is on.

Windows Terminal, with the room behind your text, from the root of this repository:

```
python tools/install.py windows-terminal studio day --apply --background
python tools/install.py windows-terminal studio evening --apply --background
python tools/install.py windows-terminal --undo
```

Other terminals work as described for [Sadu](../sadu/README.md).

## Change it

Colours live in `theme.json` (`python tools/build.py studio`). The scene is `art/scene.py` (`python tools/scene.py studio`).

## Credits

Colours and mood come from a photo of a home desk. The scene is drawn from scratch and no part of the photo is included.
