"""A small pixel-art-to-SVG kit for the scenes behind the Claude desktop app and the terminal.

A scene is 320 x 200 pixels, shown at 5 units each on a 1600 x 1000 page. Every colour has a name and a (day, night)
pair, so one drawing serves both modes. Layers are painted in order; each one is stored as merged rectangles per colour.
"""
GW, GH, PX = 320, 200, 5


class Layer:
    def __init__(self):
        self.cells = {}

    def box(self, x, y, w, h, key):
        for yy in range(round(y), round(y + h)):
            for xx in range(round(x), round(x + w)):
                if 0 <= xx < GW and 0 <= yy < GH:
                    self.cells[xx, yy] = key

    def sprite(self, grid, x, y, keys, scale=1, shifts=None):
        for r, line in enumerate(grid):
            dx = shifts[r] if shifts else 0
            for c, ch in enumerate(line):
                if ch not in ". ":
                    self.box(x + (c + dx) * scale, y + r * scale, scale, scale, keys.get(ch, ch))

    def disc(self, cx, cy, r, key):
        for yy in range(int(cy - r) - 1, int(cy + r) + 2):
            for xx in range(int(cx - r) - 1, int(cx + r) + 2):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r + 0.4 * r:
                    self.box(xx, yy, 1, 1, key)

    def line(self, x0, y0, x1, y1, key, w=1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(int(n) + 1):
            self.box(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), w, w, key)

    def poly(self, points, key):
        """Fills a polygon by scan lines."""
        ys = [p[1] for p in points]
        for y in range(int(min(ys)), int(max(ys)) + 1):
            xs = []
            for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                self.box(round(a), y, max(1, round(b) - round(a)), 1, key)

    def svg(self):
        """One path per colour, from greedily merged rectangles."""
        by_key = {}
        for (x, y), key in self.cells.items():
            by_key.setdefault(key, set()).add((x, y))
        out = []
        for key in sorted(by_key):
            left, d = by_key[key], []
            for x, y in sorted(left, key=lambda p: (p[1], p[0])):
                if (x, y) not in left:
                    continue
                w = 1
                while (x + w, y) in left:
                    w += 1
                h = 1
                while all((x + i, y + h) in left for i in range(w)):
                    h += 1
                for yy in range(y, y + h):
                    for xx in range(x, x + w):
                        left.discard((xx, yy))
                d.append(f"M{x} {y}h{w}v{h}h-{w}z")
            out.append(f'<path class="{key}" d="{"".join(d)}"/>')
        return "".join(out)


class Scene:
    """palette: name -> (day, night) or one colour for both. parts: SVG strings in paint order."""

    def __init__(self, palette, page):
        self.palette, self.page = dict(palette), page
        self.parts, self.defs, self.css = [], [], []

    def add(self, layer, cls=None, style=None):
        attrs = (f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "")
        self.parts.append(f'<g transform="scale({PX})"><g{attrs}>{layer.svg()}</g></g>')

    def raw(self, text):
        self.parts.append(text)

    def radial(self, name, cx, cy, r, stops):
        s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
        self.defs.append(f'<radialGradient id="{name}" gradientUnits="userSpaceOnUse" cx="{cx * PX}" cy="{cy * PX}" r="{r * PX}">{s}</radialGradient>')

    def linear(self, name, x0, y0, x1, y1, stops):
        s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
        self.defs.append(f'<linearGradient id="{name}" gradientUnits="userSpaceOnUse" x1="{x0 * PX}" y1="{y0 * PX}" x2="{x1 * PX}" y2="{y1 * PX}">{s}</linearGradient>')

    def wash(self, name, cls=""):
        self.parts.append(f'<rect{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} width="1600" height="1000" fill="url(#{name})"/>')

    def frames(self, layers, seconds, name):
        """Flip-book: the first drawing is the resting one, so a still scene looks finished."""
        n = len(layers)
        self.css.append(f"@keyframes {name}{{0%{{opacity:1}}{100 / n:.3f}%{{opacity:0}}}}")
        for i, layer in enumerate(layers):
            rest = "" if i == 0 else "opacity:0;"
            self.add(layer, style=f"{rest}animation:{name} {seconds}s steps(1,end) {-seconds * (n - i) / n:.2f}s infinite")

    def svg(self, mode=None):
        pair = {k: (v if isinstance(v, tuple) else (v, v)) for k, v in self.palette.items()}
        pair["page"] = self.page if isinstance(self.page, tuple) else (self.page, self.page)
        day = "".join(f".{k}{{fill:{v[0]}}}" for k, v in pair.items()) + ".n{display:none}"
        night = "".join(f".{k}{{fill:{v[1]}}}" for k, v in pair.items() if v[0] != v[1]) + ".n{display:inline}.d{display:none}"
        colours = {None: f"{day}@media (prefers-color-scheme: dark){{{night}}}", "day": day, "night": day + night}[mode]
        css = colours + "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" shape-rendering="crispEdges">'
                f'<style>{css}</style><defs>{"".join(self.defs)}</defs><rect class="page" width="1600" height="1000"/>{"".join(self.parts)}</svg>')
