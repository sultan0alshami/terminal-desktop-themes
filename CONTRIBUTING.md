# Contributing

Thank you for adding to the collection. A new theme, a new terminal target and a fix to an existing theme are all welcome.

## Add a theme

1. Copy `templates/theme.json` to `themes/<slug>/theme.json`. The slug is lower case with dashes, such as `desert-dawn`.
2. Fill in the colours. Every colour is six-digit hex, such as `#a3231b`. A theme has one or more variants, and each variant says whether it is `dark` or `light`.
3. Run `python tools/build.py <slug>`. The build writes nothing until every colour passes:
   - text colours need a contrast of 4.5 to 1 on the background
   - the main text needs 7 to 1
   - in a dark variant, `black` is the one colour allowed to sit close to the background
   - if a variant has a background picture whose page colour differs from `background`, name that colour as `backdrop`, and text must reach 4.5 to 1 on it too
4. Add `themes/<slug>/README.md` with one or two sentences on the idea, a preview picture in `previews/`, and your sources.
5. Commit the generated files together with `theme.json`, so people can install without running anything.

Art is optional. If you add wallpapers or a Claude desktop plugin, keep the script that draws them in `themes/<slug>/art/`, as Sadu does, so others can change and rebuild it. `tools/pixelart.py` helps you draw a moving pixel-art scene, and `python tools/scene.py <slug>` writes it out with its pictures.

## Add a terminal target

Add one function to `tools/build.py` that turns a variant into that terminal's file format, call it from `build()`, then run `python tools/build.py` and commit the new files for every theme.

## What a theme may use

- Your own colours and art, or work whose license allows reuse. Name the source in the theme's README.
- Traditional crafts and patterns are welcome. Say where they come from and who keeps them alive.
- No company logos, characters, fonts or artwork that belong to someone else.
- An unofficial port of a well-known palette is fine if its license allows it. Say that it is unofficial.

## Pull requests

- One theme or one change per pull request.
- Run `python tools/build.py` before you push. It must end with every theme built.
- If you changed a Claude desktop plugin, run `claude plugin validate themes/<slug>/claude-desktop` and `claude plugin test themes/<slug>/claude-desktop`.
- Add a screenshot to the pull request.

By contributing you agree that your work is published under the MIT license of this repository.
