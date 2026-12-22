# Saut Najdi صوت نجدي

A deep night-blue theme with cyan, indigo and violet accents. The colours come from the dark palette of the Saut Najdi website, shared here by its co-founder. Dark only.

In the Claude desktop app the colours come with a moving scene: a goat-hair tent, a camel and a fire under the cliffs of Tuwaiq, with a sound wave on the horizon.

![Saut Najdi in a mock Claude window](previews/saut-najdi-desktop.png)

![Saut Najdi in a terminal](previews/saut-najdi-terminal.png)

| Colour | Hex |
| --- | --- |
| Night | `#080d1c` |
| Ink | `#eef1f8` |
| Cyan | `#5fd8f2` |
| Indigo | `#8b99f5` |
| Violet | `#b98ce0` |
| Mint | `#5ee0b0` |
| Amber | `#f5c26b` |
| Red | `#ff6b7f` |

## Install

Run the commands from the root of this repository.

**Claude desktop app and Claude Code, in one step.** At the prompt of a Claude Code session:

```
/plugin install saut-najdi --marketplace sultan0alshami/terminal-desktop-themes
```

In the terminal, type `/theme` and pick Saut Najdi.

**Claude Code only.** `python tools/install.py claude-code saut-najdi`, then `/theme`.

**Windows Terminal.** `python tools/install.py windows-terminal saut-najdi`, or to make it the default look:

```
python tools/install.py windows-terminal saut-najdi night --apply --background
python tools/install.py windows-terminal --undo
```

**Other terminals.** Copy the file from `ghostty/`, `alacritty/`, `kitty/`, `wezterm/` or `iterm2/`, as described for [Sadu](../sadu/README.md).

## Change it

Colours live in `theme.json`. After a change run `python tools/build.py saut-najdi`. The scene is `art/scene.py`; after a change run `python tools/scene.py saut-najdi`.

The name Saut Najdi and its logo belong to the company. This theme shares the colours and a scene drawn for it, not the logo.
