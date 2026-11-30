"""Tiny pixel-art toolkit: ASCII sprites -> compact SVG paths, fonts -> SVG text/paths."""
import base64
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FONT_FILES = {
    "ps2p": os.path.join(FONT_DIR, "press-start-2p.woff2"),   # Press Start 2P (OFL)
    "vt": os.path.join(FONT_DIR, "vt323.woff2"),              # VT323 (OFL)
}
FONT_FAMILY = {"ps2p": "PixelTitle", "vt": "PixelTerm"}
_fonts = {}


def font(key):
    if key not in _fonts:
        _fonts[key] = TTFont(FONT_FILES[key])
    return _fonts[key]


def font_face(key):
    data = base64.b64encode(open(FONT_FILES[key], "rb").read()).decode()
    return (f"@font-face{{font-family:'{FONT_FAMILY[key]}';"
            f"src:url(data:font/woff2;base64,{data}) format('woff2');}}")


def text_width(text, key, size):
    f = font(key)
    upm = f["head"].unitsPerEm
    cmap = f.getBestCmap()
    hm = f["hmtx"]
    return sum(hm[cmap.get(ord(c), cmap[ord("?")])][0] for c in text) * size / upm


def text_path_d(text, key, size, x, y):
    """Glyph outlines for `text` with baseline at (x, y). Returns SVG path data."""
    f = font(key)
    upm = f["head"].unitsPerEm
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    s = size / upm
    pen = SVGPathPen(gs)
    cx = x
    for ch in text:
        gname = cmap.get(ord(ch), cmap[ord("?")])
        tp = TransformPen(pen, (s, 0, 0, -s, cx, y))
        gs[gname].draw(tp)
        cx += gs[gname].width * s
    return pen.getCommands()


# ---------------------------------------------------------------- sprites
def R(off, *segs, w=None):
    """Row builder: R(3, 'k', ('2', 5), 'k') -> '...k22222k' padded to w."""
    s = "." * off + "".join(x if isinstance(x, str) else x[0] * x[1] for x in segs)
    if w is not None:
        assert len(s) <= w, (s, len(s), w)
        s += "." * (w - len(s))
    return s


def grid(rows):
    w = max(len(r) for r in rows)
    return [list(r.ljust(w, ".")) for r in rows]


def rows_of(g):
    return ["".join(r) for r in g]


def paint(rows, pts, ch=None):
    """pts: iterable of (x, y) or (x, y, ch)."""
    g = grid(rows)
    for p in pts:
        x, y = p[0], p[1]
        c = p[2] if len(p) > 2 else ch
        if 0 <= y < len(g) and 0 <= x < len(g[0]):
            g[y][x] = c
    return rows_of(g)


def outline(rows, ch="k", diag=False):
    g = grid(rows)
    h, w = len(g), len(g[0])
    out = [r[:] for r in g]
    nb = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    if diag:
        nb += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    for y in range(h):
        for x in range(w):
            if g[y][x] != ".":
                continue
            for dx, dy in nb:
                xx, yy = x + dx, y + dy
                if 0 <= xx < w and 0 <= yy < h and g[yy][xx] not in ".k":
                    out[y][x] = ch
                    break
    return rows_of(out)


def mirror(rows):
    return [r[::-1] for r in rows]


def check(rows, name):
    w = len(rows[0])
    for i, r in enumerate(rows):
        assert len(r) == w, f"{name}: row {i} has {len(r)} chars, expected {w}: {r!r}"
    return rows


def sprite_paths(rows, pal, ox=0, oy=0):
    """-> list of (color, d) with horizontal runs merged; coordinates in art pixels."""
    by = {}
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            c = row[x]
            if c in ". ":
                x += 1
                continue
            x2 = x
            while x2 < len(row) and row[x2] == c:
                x2 += 1
            col = pal[c]
            by.setdefault(col, []).append(f"M{x + ox} {y + oy}h{x2 - x}v1h{x - x2}z")
            x = x2
    return [(c, "".join(v)) for c, v in by.items()]


def sprite_svg(rows, pal, ox=0, oy=0, extra=""):
    return "".join(f'<path fill="{c}" d="{d}"{extra}/>' for c, d in sprite_paths(rows, pal, ox, oy))


def size(rows):
    return len(rows[0]), len(rows)


def text_d(text, key):
    """Outline of `text` in font units (integers), baseline at 0, y up. Returns (d, advance_units, upm)."""
    f = font(key)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    pen = SVGPathPen(gs)
    cx = 0
    for ch in text:
        gname = cmap.get(ord(ch), cmap[ord("?")])
        gs[gname].draw(TransformPen(pen, (1, 0, 0, 1, cx, 0)))
        cx += gs[gname].width
    return pen.getCommands(), cx, f["head"].unitsPerEm


def text_path(text, key, size, x, y, extra=""):
    """Pixel-font text as a single <path>, baseline at (x, y) in the current user space."""
    d, adv, upm = text_d(text, key)
    s = size / upm
    return (f'<path transform="translate({x:g} {y:g}) scale({s:g} {-s:g})" d="{d}"{extra}/>')


class GlyphBank:
    """Pixel-font text as <use> references to one shared outline per glyph (keeps files small)."""

    def __init__(self, prefix="g"):
        self.prefix = prefix
        self.used = {}

    def text(self, text, key, size, x, y, extra=""):
        f = font(key)
        gs = f.getGlyphSet()
        cmap = f.getBestCmap()
        s = size / f["head"].unitsPerEm
        parts, cx = [], 0
        for ch in text:
            gname = cmap.get(ord(ch), cmap[ord("?")])
            gid = f"{self.prefix}{key}{ord(ch):x}"
            if gid not in self.used:
                pen = SVGPathPen(gs)
                gs[gname].draw(pen)
                self.used[gid] = pen.getCommands()
            if self.used[gid]:
                parts.append(f'<use href="#{gid}" x="{cx}"/>' if cx else f'<use href="#{gid}"/>')
            cx += gs[gname].width
        return f'<g transform="translate({x:g} {y:g}) scale({s:g} {-s:g})"{extra}>{"".join(parts)}</g>'

    def defs(self):
        return "".join(f'<path id="{k}" d="{v}"/>' for k, v in self.used.items() if v)
