# Terminal and desktop themes

Themes for your terminal, for Claude Code, for the Claude desktop app and for your desktop wallpaper, all drawn from one small palette file. The collection is open: add your own theme and send a pull request.

## Sadu السدو

The first theme. Al Sadu is the Bedouin weaving of the Gulf: goat-hair black, undyed wool, madder red, saffron and indigo, woven in bands of eyes, horse teeth and facing triangles. It comes in two looks. **Sadu Tent** is the goat-hair tent at night, and **Sadu Day** is wool in daylight.

![Sadu Tent and Sadu Day in a terminal, each with the rug hanging on the right](themes/sadu/previews/sadu-terminal.png)

![The Majlis background: a Najdi sitting room at night with a hearth fire, coffee pots and a man in thawb and shimagh on his laptop](themes/sadu/previews/sadu-majlis.png)

![The Sadu Tent wallpaper: a rug woven across dark goat-hair cloth](themes/sadu/wallpapers/sadu-tent-4k.png)

Sadu is based on [sadu-ui](https://github.com/y0u-0/sadu-ui) by y0u-0, a React component library styled after Al Sadu. Its colours and motif grids are used here with the author's permission. Details and every install step are in [themes/sadu](themes/sadu/README.md).

## Majlis مجلس

The same wool colours in a Najdi sitting room: a hearth fire, coffee pots, and a man in thawb and shimagh on his laptop. Night and day. Details in [themes/majlis](themes/majlis/README.md).

![Majlis in a mock Claude window, night and day](themes/majlis/previews/majlis-desktop.png)

## Studio

A desk by the window in pixel art, in daylight and in the evening with the lamp on. Details in [themes/studio](themes/studio/README.md).

![Studio in a mock Claude window, day and evening](themes/studio/previews/studio-desktop.png)

## Saut Najdi صوت نجدي

Najd at night: a lit goat-hair tent, a camel and a fire under the cliffs of Tuwaiq, in deep blue with cyan, indigo and violet. Dark only. Details in [themes/saut-najdi](themes/saut-najdi/README.md).

![Saut Najdi in a mock Claude window](themes/saut-najdi/previews/saut-najdi-desktop.png)

## Install

Use `majlis`, `studio` or `saut-najdi` in place of `sadu` for the other themes.

| Where | How |
| --- | --- |
| Claude desktop app and Claude Code | `/plugin install sadu --marketplace sultan0alshami/terminal-desktop-themes` |
| Claude Code only | `python tools/install.py claude-code sadu`, then `/theme` |
| Windows Terminal | `python tools/install.py windows-terminal sadu` |
| Ghostty, Alacritty, kitty, WezTerm, iTerm2 | copy the file from `themes/sadu/<terminal>/` (steps in the theme's README) |
| Wallpaper | pick a picture from `themes/sadu/wallpapers/` |

The plugin line is typed at the prompt of a Claude Code session. It asks to add this repository as a marketplace (`y`), then where to install.

## What is in a theme

```
themes/<name>/
  theme.json          the palette: the only file you write by hand
  claude-code/        Claude Code themes, made by the build
  windows-terminal/   colour schemes, made by the build
  ghostty/ alacritty/ kitty/ wezterm/ iterm2/
  wallpapers/         optional art
  claude-desktop/     optional plugin for the Claude desktop app
  previews/           pictures for the README
```

`python tools/build.py` reads every `theme.json`, checks that each text colour can be read on its background, and writes the files for all seven targets. It needs Python 3.9 or later and nothing else.

## Add your own theme

1. Copy `templates/theme.json` to `themes/<your-theme>/theme.json` and change the colours.
2. Run `python tools/build.py <your-theme>`. Fix whatever it says is too faint to read.
3. Add a preview picture and a short `README.md` in your theme's folder.
4. Open a pull request.

[CONTRIBUTING.md](CONTRIBUTING.md) has the full rules, including what a theme may borrow from other people's work.

## License

The code and the themes are under the [MIT license](LICENSE). Each theme's README lists its own sources and credits.
