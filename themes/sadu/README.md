# Sadu السدو

Al Sadu is the weaving of the Bedouin of the Gulf. The cloth is warp-faced: the pattern is made by the lengthwise threads, so it reads as a grid of small horizontal floats, each row shifted half a float from the one above. This theme takes its colours from the dyed wool and its art from the woven bands.

- **Sadu Tent** (dark): the goat-hair tent at night.
- **Sadu Day** (light): wool in daylight.

![Sadu Tent and Sadu Day in a terminal](previews/sadu-terminal.png)

## Colours

| Wool | Arabic | Hex |
| --- | --- | --- |
| Madder | أحمر | `#a3231b` |
| Saffron | زعفراني | `#cf7a1b` |
| Indigo | نيلي | `#2a3c63` |
| Camel | وبر | `#a87a4f` |
| Goat hair | شعر الماعز | `#1f1813` |
| Undyed wool | صوف | `#e6d9bf` |

The terminal needs a green and a cyan that the loom does not have, so the theme adds a sidr-leaf green and a turquoise-bead cyan tuned to sit beside the wool.

## Motifs

| Name | Arabic | What it is |
| --- | --- | --- |
| Ain | عين | the eye, a diamond |
| Dhurus al-khail | ضروس الخيل | horse teeth, the border band |
| Uwairjan | عويرجان | facing triangles |
| Hubub | حبوب | seeds |
| Shajarah | شجرة | "the tree", the picked centre band of pictographs |

## Install

Run the commands from the root of this repository.

**Claude desktop app and Claude Code, in one step.** At the prompt of a Claude Code session:

```
/plugin install sadu --marketplace sultan0alshami/terminal-desktop-themes
```

The desktop app then shows the Sadu colours and a woven band across the top of the window, and follows light and dark mode. In the terminal, type `/theme` and pick Sadu Tent or Sadu Day.

**Claude Code only.**

```
python tools/install.py claude-code sadu
```

Then `/theme`. By hand: copy `claude-code/*.json` to `~/.claude/themes/`.

**Windows Terminal.**

```
python tools/install.py windows-terminal sadu
```

This adds both colour schemes. Restart Windows Terminal and choose one under Settings > Defaults > Appearance. To make it the default look with the rug hanging on the right side of the window:

```
python tools/install.py windows-terminal sadu tent --apply --background
python tools/install.py windows-terminal --undo
```

The first line saves a copy of your settings before it changes them, and the second puts that copy back.

**The Majlis.** Both looks also have a second background, the Majlis: a Najdi sitting room, by night for Sadu Tent and by day for Sadu Day. The hearth (wijar) burns on the right with its coffee pots (dallah), an incense burner smokes on the rug, and a man in thawb and shimagh works on his laptop beside it. The fire, the embers and the smoke move, and the left side stays plain for your text.

![The Majlis at night](previews/sadu-majlis.png)

![The Majlis by day](previews/sadu-majlis-day.png)

```
python tools/install.py windows-terminal sadu tent --apply --background=majlis
python tools/install.py windows-terminal sadu day --apply --background=majlis
```

For a picture that does not move, use `--background=majlis-still`.

**Ghostty.** Copy `ghostty/sadu-tent` and `ghostty/sadu-day` to `~/.config/ghostty/themes/`, then set `theme = dark:sadu-tent,light:sadu-day`.

**Alacritty.** Add `import = ["/path/to/alacritty/sadu-tent.toml"]` under `[general]` in `alacritty.toml`.

**kitty.** Add `include /path/to/kitty/sadu-tent.conf` to `kitty.conf`.

**WezTerm.** Copy `wezterm/*.toml` to `~/.config/wezterm/colors/`, then set `config.color_scheme = "Sadu Tent"`.

**iTerm2.** Settings > Profiles > Colors > Color Presets > Import, and choose `iterm2/sadu-tent.itermcolors`.

**Wallpapers.** `wallpapers/` has three pictures at 3840 by 2160: `sadu-tent-4k.png`, `sadu-day-4k.png` and `sadu-loom-4k.png`.

## Change it

- Colours live in `theme.json`. After a change run `python tools/build.py sadu`.
- The Majlis is drawn by `art/majlis.py` (needs Pillow). Every object is a small grid of characters near the top of that file.
- The cloth is drawn by `art/weave.py` (needs Pillow). The rug is a list of stripes and motif bands near the top of that file. After a change run `python themes/sadu/art/weave.py`.

## Sources and credits

- [sadu-ui](https://github.com/y0u-0/sadu-ui) by y0u-0: the palette, the motif grids and the idea of drawing an interface as woven cloth. Used with the author's permission.
- The motifs belong to the Al Sadu weaving tradition, which UNESCO lists as intangible cultural heritage. sadu-ui names its own sources as the Al Sadu Society and Sadu House in Kuwait, and the work of Crichton and Canavan. Its grids are drawn from published descriptions, not copied from pieces.
- If you are a weaver or know the craft and see a motif drawn or named wrongly, please open an issue.
