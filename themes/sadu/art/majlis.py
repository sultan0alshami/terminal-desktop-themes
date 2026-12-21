"""Draws the Majlis: a Najdi sitting room at night as a terminal background, still and with a moving fire.

Usage: python themes/sadu/art/majlis.py        (needs Pillow: pip install pillow)

In the room: a plaster wall with triangle niches, Sadu cushions along the wall, a rug on the floor, the hearth
(wijar) with its fire and coffee pots (dallah), an incense burner (mabkhara), and a man in thawb and shimagh
working on a laptop. The left side sinks into the dark so terminal text stays readable.
"""
import math
import pathlib

from PIL import Image, ImageChops, ImageDraw, ImageFilter

import weave as w

THEME = pathlib.Path(__file__).resolve().parent.parent
W, H, U = 1920, 1200, 6          # U = one scene pixel; the scene is 320 x 200 of them
FRAMES, FRAME_MS = 16, 100       # one loop of the fire
HEARTH = 172
MAN_X, MAN_Y = 256, 110      # the seated man, on the right of the hearth, facing the fire
NIGHT = w.rgb(w.SPEC["variants"]["tent"]["background"])
# By day the room fades into the variant's backdrop colour: a shade darker than its plain background, so the left side is easier on the eyes.
DAY_PAGE = w.rgb(w.SPEC["variants"]["day"].get("backdrop", w.SPEC["variants"]["day"]["background"]))
# The room's own colours: base, wall, carving, moulding, niche, shelf, fire pit, hearth plaster, plaster edge, hearth step
ROOM = {
    "night": {"base": (38, 30, 23), "wall": (58, 46, 35), "carve": (31, 24, 19), "line": (96, 78, 58), "niche": (26, 20, 15),
              "shelf": (44, 34, 26), "pit": (26, 20, 15), "plaster": (185, 162, 124), "edge": (160, 138, 104), "step": (120, 98, 70)},
    "day": {"base": (214, 198, 172), "wall": (232, 219, 196), "carve": (168, 146, 116), "line": (190, 170, 140), "niche": (150, 126, 98),
            "shelf": (110, 88, 66), "pit": (70, 54, 42), "plaster": (244, 236, 218), "edge": (214, 198, 170), "step": (196, 178, 150)},
}
C = {"y": (217, 164, 65), "h": (242, 207, 122), "s": (143, 100, 32), "c": (185, 162, 124), "d": (120, 98, 70),
     "e": (224, 90, 72), "r": (196, 58, 44), "o": (227, 148, 64), "f": (255, 226, 160), "k": (31, 24, 19), "p": (160, 138, 104),
     "W": (238, 232, 220), "w": (198, 190, 174), "R": (178, 44, 32), "K": (24, 20, 18), "S": (201, 150, 110), "B": (48, 34, 26),
     "L": (62, 62, 70), "G": (160, 208, 236)}

DALLAH = [
    ".......h......", ".......y......", "......yyy.....", ".....hyyys....", "......yyy.....", ".....hyyys..y.",
    ".y..hyyyyys.yy", "y.y.hyyyyyyyy.", "y..yhyyyyyss..", "y...hyyyyys...", ".y..hyyyyys...", "..y.hyyyyys...",
    "...yhyyyyyys..", "...hyyyyyyyss.", "..hyyyyyyyyyss", "..hyyyyyyyyyss", "...hyyyyyyyss.", "....ssssssss..",
]
MABKHARA = [
    ".c........c.", ".c..e..e..c.", ".c.eeeeee.c.", ".cccccccccc.", ".ck.ck.ck.c.", ".cccccccccc.", "..dccccccd..",
    "...dccccd...", "....cccc....", "....cccc....", "...dccccd...", "..dccccccd..", ".dccccccccd.", ".dddddddddd.",
]
FLAME = [
    ".......o........", "......oo...o....", "......oro.......", "..o..oorro..o...", ".....orroo......", "....oorrfoo.....",
    "...oorrffroo....", "...orrffffro.o..", "..oorffffffroo..", "..orrffffffrro..", ".oorrfffffffroo.", ".orrrffffffrrro.",
    ".orrrrffffrrrro.", "..rrrrrrrrrrrr..",
]
# Seated cross-legged, facing the fire, laptop on his lap. W thawb, R and W shimagh, K agal, S skin, B beard, L laptop, G screen light.
MAN = [
    "..........kkkkkkkk..........",
    ".........kRWRWRWRWk.........",
    "........kRWRWRWRWRWk........",
    "........kKKKKKKKKKKk........",
    "........kWRWRWSSSSSk........",
    "........kRWRWSSSkSSk........",
    "........kWRWRSSSSSSSk.......",
    "........kRWRWSSBBBBk........",
    "........kWRWRWBBBBk.........",
    ".......kRWRWRWkBBk..........",
    "......kRWRWRWWWkk...........",
    ".....kRWRWWWWWWWWk..........",
    "....kWRWWWWWWWWWWWk....kkk..",
    "....kRWWWWWWWWWWWWWk..kGGLk.",
    "....kWWWWWWWwWWWWWWWk.kGGLk.",
    "....kWWWWWWWwWWWWWWSSkGGLk..",
    "....kWWWWWWWwWWWWkkSSkGGLk..",
    "...kWWWWWWWWwWWWk..kkGGLk...",
    "...kWWWWWWWWWWWWSSkLLLLLLk..",
    "..kWWWWWWWWWWWWWWSLLLLLLLk..",
    ".kWWWWWWWWWWWWWWWWWkkkkkk...",
    "kWWWWWWWWWWWWWWWWWWWWWk.....",
    "kWWWwwwwWWWWWWWWwwwwWWk.....",
    ".kkkkkkkkkkkkkkkkkkSSSk.....",
]


def box(draw, x, y, wd, ht, colour):
    draw.rectangle([round(x * U), round(y * U), round((x + wd) * U) - 1, round((y + ht) * U) - 1], fill=colour)


def sprite(draw, grid, x, y, scale=1, shifts=None):
    for r, line in enumerate(grid):
        dx = shifts[r] if shifts else 0
        for c, ch in enumerate(line):
            if ch != ".":
                box(draw, x + (c + dx) * scale, y + r * scale, scale, scale, C[ch])


def room(mode="night"):
    """Everything that never moves."""
    P = ROOM[mode]
    scene = Image.new("RGB", (W, H), P["base"])
    draw = ImageDraw.Draw(scene)
    box(draw, 0, 0, 320, 150, P["wall"])                       # plaster wall
    for x in range(4, 320, 12):                                   # carved band of triangles
        for step in range(5):
            box(draw, x + step, 14 + step, 10 - 2 * step, 1, P["carve"])
    box(draw, 0, 10, 320, 1, P["line"])
    box(draw, 0, 22, 320, 1, P["line"])
    for x in range(20, 320, 44):                                  # triangle niches
        for step in range(7):
            box(draw, x + step, 40 + step * 2, 14 - 2 * step, 2, P["niche"])
    top = 112                                                     # Sadu cushions along the wall
    band = Image.new("RGB", (W, (150 - top) * U))
    w.draw_cloth(band, w.STRIP + w.STRIP, 0, 2)
    scene.paste(band, (0, top * U))
    floor = Image.new("RGB", (W, 50 * U))                         # the rug on the floor
    w.draw_cloth(floor, [w.stripe("black", 3)] + w.HALF[3:] + [w.CENTRE], 0, 3)
    scene.paste(floor, (0, 150 * U))
    draw = ImageDraw.Draw(scene)
    for x in range(30, 320, 64):                                  # armrests between the seats
        box(draw, x, top + 8, 12, 150 - top - 8, (118, 21, 15))
        box(draw, x, top + 8, 12, 2, (230, 217, 191))
        box(draw, x, top + 14, 12, 1, (207, 122, 27))
    hx = HEARTH                                                   # the hearth, with shelves for the pots
    box(draw, hx, 58, 70, 92, P["plaster"])
    box(draw, hx, 58, 70, 3, P["edge"])
    for step in range(6):
        box(draw, hx + 4 + step * 11, 52, 7, 6, P["plaster"])
    for ny in (68, 94):
        for col in range(3):
            box(draw, hx + 6 + col * 21, ny, 17, 22, P["shelf"])
            sprite(draw, DALLAH, hx + 8 + col * 21, ny + 4)
    box(draw, hx + 8, 124, 54, 26, P["pit"])
    box(draw, hx - 14, 150, 98, 8, P["step"])
    box(draw, hx - 10, 146, 90, 4, P["edge"])
    sprite(draw, DALLAH, hx - 9, 128)                             # a pot kept warm by the fire
    sprite(draw, MABKHARA, 196 - 110, 160)                        # incense burner on the rug
    sprite(draw, [row[::-1] for row in MAN], MAN_X, MAN_Y, 2)
    return scene


def light():
    """The fire's glow, drawn once."""
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    pen = ImageDraw.Draw(glow)
    fx, fy = (HEARTH + 35) * U, 140 * U
    pen.ellipse([fx - 560, fy - 470, fx + 560, fy + 430], fill=(120, 62, 22))
    pen.ellipse([fx - 230, fy - 210, fx + 230, fy + 190], fill=(200, 110, 40))
    lx, ly = (MAN_X + 12) * U, (MAN_Y + 30) * U                       # a little cold light from the laptop
    pen.ellipse([lx - 70, ly - 80, lx + 50, ly + 60], fill=(60, 80, 96))
    glow = glow.filter(ImageFilter.GaussianBlur(170))
    fade = Image.new("L", (W, H))                                 # darker on the left, where the text sits
    pen = ImageDraw.Draw(fade)
    for x in range(W):
        pen.line([(x, 0), (x, H)], fill=round(255 * (0.30 + 0.65 * (x / W) ** 1.5)))
    return Image.eval(glow, lambda v: min(255, 60 + v * 2)), Image.eval(glow, lambda v: v // 7), fade


def moving(scene, t):
    """Draws the parts that move, at time t from 0 to 1 around the loop."""
    draw = ImageDraw.Draw(scene)
    turn = 2 * math.pi * t
    shifts = [round(math.sin(turn * 2 + r / 2.2) * (13 - r) / 8) for r in range(len(FLAME))]
    grid = list(FLAME)
    if math.sin(turn * 3) > 0.3:                                  # the tip licks up and falls back
        grid[0] = "......o........." if math.sin(turn) > 0 else "................"
    sprite(draw, grid, HEARTH + 19, 122, 2, shifts)
    for i, x in enumerate((HEARTH + 14, HEARTH + 26, HEARTH + 44, HEARTH + 54)):   # embers breathe
        hot = math.sin(turn * 2 + i * 1.7) > 0
        box(draw, x, 147 + i % 2, 4, 2, C["f"] if hot else C["e"])
    for i in range(3):                                            # sparks rise and die
        phase = (t + i / 3) % 1
        if phase < 0.7:
            x = HEARTH + 24 + i * 9 + math.sin(turn + i) * 2
            box(draw, x, 120 - phase * 30, 1, 1, C["o"] if phase < 0.4 else C["r"])
    for i in range(6):                                            # incense smoke drifts up
        phase = (t + i / 6) % 1
        shade = round(150 - 70 * phase)
        box(draw, 86 + 5 + math.sin(turn + phase * 5) * 2.5, 158 - phase * 30, 2, 2, (shade, shade - 12, shade - 30))
    return scene


MOVING_BOXES = [((HEARTH + 6) * U, 84 * U, (HEARTH + 64) * U, 151 * U), (80 * U, 124 * U, 100 * U, 162 * U)]


def render_day(static, t, left=0.22, right=0.85):
    """Daylight: no glow, the room simply fades into the page colour on the left, where the text sits."""
    scene = moving(static.copy(), t)
    fade = Image.new("L", (W, H))
    pen = ImageDraw.Draw(fade)
    for x in range(W):
        pen.line([(x, 0), (x, H)], fill=round(255 * (left + (right - left) * (x / W) ** 1.5)))
    return Image.composite(scene, Image.new("RGB", scene.size, DAY_PAGE), fade)


def render(static, lit, add, fade, t):
    scene = moving(static.copy(), t)
    scene = ImageChops.add(ImageChops.multiply(scene, lit), add)
    return Image.composite(scene, Image.new("RGB", scene.size, NIGHT), fade)


def save(frames, key, preview):
    """Writes the still, the moving picture and the preview for one variant."""
    folder = THEME / "windows-terminal"
    frames[0].save(folder / f"sadu-{key}-majlis-still.png", optimize=True)
    # One palette for the whole loop. Only the fire and the smoke are redrawn in each picture, so the file stays small.
    first = frames[0].quantize(255, dither=Image.Dither.FLOYDSTEINBERG)
    pictures = [first]
    for frame in frames[1:]:
        picture = first.copy()
        for area in MOVING_BOXES:
            picture.paste(frame.crop(area).quantize(palette=first, dither=Image.Dither.NONE), area[:2])
        pictures.append(picture)
    path = folder / f"sadu-{key}-majlis.gif"
    pictures[0].save(path, save_all=True, append_images=pictures[1:], duration=FRAME_MS, loop=0, optimize=False)
    frames[0].resize((1280, 800), Image.LANCZOS).save(THEME / "previews" / preview, optimize=True)
    print(f"wrote {path.name} ({FRAMES} pictures, {path.stat().st_size / 1e6:.1f} MB), its still and {preview}")


if __name__ == "__main__":
    night = room("night")
    lit, add, fade = light()
    save([render(night, lit, add, fade, i / FRAMES) for i in range(FRAMES)], "tent", "sadu-majlis.png")
    # By day the left is the plain page, and even at the far right the room keeps only 40% of its colour:
    # at full colour, dark text could not be read over the rug and the man.
    day = room("day")
    save([render_day(day, i / FRAMES, 0.0, 0.40) for i in range(FRAMES)], "day", "sadu-majlis-day.png")
