# Sadu for Claude

A theme for the Claude desktop app and Claude Code, styled after Al Sadu, the Bedouin weaving of the Gulf.

In the desktop app it sets the colours for light mode (wool in daylight) and dark mode (the goat-hair tent at night), and draws one woven band of horse teeth and eye motifs across the top of the window. Nothing moves, so it costs nothing to run. In the terminal, the plugin adds two themes to `/theme`: Sadu Tent and Sadu Day.

## Install

At the prompt of a Claude Code session:

```
/plugin install sadu --marketplace sultan0alshami/terminal-desktop-themes
```

Answer `y` to add the marketplace, then choose where to install it. From a shell the same line is `claude plugin install sadu --marketplace sultan0alshami/terminal-desktop-themes`.

On Windows the band shows only when Settings > Personalization > Colors > Transparency effects is on.

## Files

- `hooks/register.tsx` sets the look. The colours are near the top.
- `hooks/scene.js` is the woven band as vector art. It is written by `themes/sadu/art/weave.py` in the repository; change the weave there.
- `themes/` holds the two terminal themes, written by `tools/build.py`.

The colours and motifs come from [sadu-ui](https://github.com/y0u-0/sadu-ui) by y0u-0, used with the author's permission. MIT license.
