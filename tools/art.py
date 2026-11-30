"""All pixel-art sprites (ASCII) + palettes."""
import math
from pixel import R, paint, outline, check, grid, rows_of

# ------------------------------------------------------------------ palette
BASE = {
    "k": "#160f2e",  # outline
    "W": "#ffffff",
    # violet robe / hat
    "1": "#3d1f73", "2": "#5a2fa3", "3": "#7d4fd1",
    # gold
    "G": "#c98a1b", "g": "#f7c948", "y": "#fff1a8",
    # hair
    "H": "#3b2414", "h": "#5c3a21", "j": "#7a4f2e",
    # skin
    "d": "#c97a5c", "s": "#f0a982", "S": "#ffd2b0", "b": "#e9867a", "m": "#9c4a4a",
    # glow
    "c": "#a8f0e6", "t": "#5ef2d6", "T": "#c8fff5",
    # silver
    "L": "#e3e7f0", "l": "#b3b9c9", "x": "#7d8499",
}

ICON_PAL = dict(BASE)
ICON_PAL.update({
    "b": "#9be3ff", "B": "#4aa8f0", "n": "#2a5fa8", "N": "#1b3a73",
    "v": "#6fe08a", "V": "#2f9e52",
    "p": "#ff6ad5", "P": "#b13a99",
    "r": "#ff5a6a", "R": "#b02a44",
    "o": "#ffa940", "O": "#c96a1b",
    "q": "#f4ead5", "Q": "#cbbf9b",
    "u": "#9a6a35", "U": "#5c3a1a",
    "c": "#2b2350", "C": "#3b3170",
    "e": "#3fd17a",
})

# ------------------------------------------------------------------ wizard
WW = 38


def _r(off, *s):
    return R(off, *s, w=WW)


LID = [
    "WWLLLLLLLLLLll",
    "WLLkkkkkkkLLll",
    "LLLktkkkkkLLll",   # lambda sticker
    "LLLkktkkkkLLll",
    "LLLkkktkkkLLll",
    "LLLkktktkkLLll",
    "LLLktkkktkLLll",
    "LLLkkkkkkkLLll",
    "LLLLLLLLLLLLll",
    "llllllllllllxx",
]

WIZARD = check([
    # hat 0..16
    _r(27, "kk"),
    _r(25, "kk3k"),
    _r(23, "kk223k"),
    _r(22, "k2223k"),
    _r(21, "k12233k"),
    _r(20, "k122233k"),
    _r(19, "k1122233k"),
    _r(18, "k11222g333k"),
    _r(17, "k11222gyg33k"),
    _r(16, "k1112222g333k"),
    _r(15, "k111", ("2", 6), "3333k"),
    _r(14, "k111", ("2", 7), "3333k"),
    _r(13, "kGG", ("g", 12), "yyk"),
    _r(12, "kGGG", ("g", 12), "yyk"),
    _r(5, "kk111", ("2", 18), "3333kk"),
    _r(3, "k1111", ("2", 20), ("3", 6), "k"),
    _r(4, "kk", ("1", 26), "kk"),
    # head 17..25
    _r(10, "kHHhhhhjhhhhjhhHHk"),
    _r(9, "kHhhhddhhdddhhdhhhHk"),
    _r(9, "kHhddhhhddddhhhddhHk"),
    _r(9, "kHhss", "Wk", ("s", 6), "Wk", "sshHk"),      # 20: eyes (glint + pupil)
    _r(9, "kHh", "ss", "kk", "sss", "d", "ss", "kk", "ss", "hHk"),
    _r(9, "kHhsbb", ("s", 8), "bbshHk"),
    _r(9, "kHhss", ("s", 4), "mm", ("s", 4), "sshHk"),
    _r(10, "khs", ("S", 12), "shk"),
    _r(11, "k", ("S", 14), "k"),
    # body 26..47
    _r(6, "kk1122", ("k", 14), "2333kk"),
    _r(4, "k1112222G", ("g", 12), "y2223333k"),
    _r(3, "k1111", ("2", 5), "g", ("1", 10), "g", "22", ("3", 7), "k"),
    _r(3, "k1112222t", ("T", 14), "t2223333k"),     # 29: screen light on chest
    _r(3, "k1111222", ("k", 16), "2223333k"),       # 30: lid top
    _r(3, "k112222tk", LID[0], "kt222333k"),
    _r(2, "k1112222tk", LID[1], "kt2223333k"),
    _r(2, "k1112222tk", LID[2], "kt2223333k"),
    _r(2, "k1121222tk", LID[3], "kt2223233k"),
    _r(2, "k1112122tk", LID[4], "kt2232333k"),
    _r(2, "k1112212tk", LID[5], "kt2322333k"),
    _r(2, "k1112222tk", LID[6], "kt2223333k"),
    _r(3, "k112222tk", LID[7], "kt222333k"),
    _r(4, "k1Gggggk", LID[8], "kggggy3k"),
    _r(5, "kGgggSk", LID[9], "kSgggyk"),
    _r(1, "k111kkkk", "sS", ("k", 16), "Ss", "kkkk333k"),
    _r(0, "k1112222", "2", "k", "x", ("l", 16), "x", "k", "2", "2223333k"),
    _r(0, "k11122222", ("k", 20), "22223333k"),
    _r(0, "k111", ("2", 14), "11", ("2", 14), "333k"),
    _r(0, "k11", ("2", 15), "kk", ("2", 14), "333k"),
    _r(0, "kGGG", ("g", 30), "yyyk"),
    _r(1, ("k", 36)),
], "wizard")

# eyes / blink overlay (wizard-local coords): skin over the eye pixels
BLINK = [(14, 20, "d"), (15, 20, "d"), (22, 20, "d"), (23, 20, "d")]
HEAD_ROWS = (0, 26)        # hat + head move together for the "typing nod"
LID_TOP = (11, 30)         # wizard-local: left x of lid outline, top row

# ------------------------------------------------------------------ books
BW = 40


def _b(off, *s):
    return R(off, *s, w=BW)


BOOK_PAL = dict(BASE)
BOOK_PAL.update({"r": "#c0394f", "R": "#7f1f35", "e": "#2f9e8f", "E": "#1c5f57",
                 "o": "#b0703a", "O": "#6e4420", "q": "#f4ead5", "Q": "#cbbf9b"})
BOOKS = check([
    _b(3, ("k", 34)),
    _b(3, "kR", ("r", 4), "g", ("r", 20), "g", ("r", 4), "Rk"),
    _b(3, "kR", ("r", 4), "g", ("r", 8), "yyyy", ("r", 8), "g", ("r", 4), "Rk"),
    _b(3, "kR", ("R", 4), "G", ("R", 20), "G", ("R", 4), "Rk"),
    _b(1, ("k", 38)),
    _b(1, "kE", ("e", 34), "Ek"),
    _b(1, "ke", ("q", 34), "ek"),
    _b(1, "ke", ("Q", 34), "ek"),
    _b(1, "ke", ("q", 34), "ek"),
    _b(1, "kE", ("E", 34), "Ek"),
    _b(0, ("k", 40)),
    _b(0, "kO", ("o", 3), "gg", ("o", 26), "gg", ("o", 3), "Ok"),
    _b(0, "kO", ("o", 3), "gg", ("o", 9), ("y", 8), ("o", 9), "gg", ("o", 3), "Ok"),
    _b(0, "kO", ("O", 3), "GG", ("O", 26), "GG", ("O", 3), "Ok"),
    _b(0, ("k", 40)),
], "books")

# ------------------------------------------------------------------ staff
STAFF_PAL = dict(ICON_PAL)
STAFF_PAL.update({"n": "#ffc2f0"})


def staff(height):
    top = [
        "..kkk..",
        ".knppk.",
        "knWpppk",
        "kppppPk",
        "kpppPPk",
        "kUpPPUk",
        ".kUkUk.",
        "..kuUk.",
    ]
    shaft = []
    for i in range(height - len(top) - 1):
        shaft.append("..kgGk." if i in (4, 5, 30, 31) else "..kuUk.")
    return check(top + shaft + ["..kkkk."], "staff")


ORB_CENTER = (3, 3)  # staff-local

# ------------------------------------------------------------------ moon
MOON_PAL = {"M": "#fff3cf", "N": "#e3cf95", "O": "#c4a865"}
MOON = check([
    "....MMMMMM....",
    "..MMMMMMMMMM..",
    ".MMMMMMMNNMMM.",
    ".MMMMMMNOONMM.",
    "MMMNNMMMNNMMMN",
    "MMNOONMMMMMMMN",
    "MMNOONMMMMMMNN",
    "MMMNNMMMMMMNNN",
    "MMMMMMMMNNMNNN",
    "MMMMMMMNOONNNN",
    ".MMMMMMMNNNNN.",
    ".MMMMMMMMNNNN.",
    "..MMMMMNNNNN..",
    "....MNNNNN....",
], "moon")

# ------------------------------------------------------------------ cat
CAT_PAL = {"k": "#160f2e", "w": "#efeaf8", "a": "#b2abcc", "p": "#ff9ab8", "e": "#5ef2a0"}
CAT = check([
    ".k......k...",
    "kpk....kpk..",
    "kwpk..kpwk..",
    "kwwwkkwwwk..",
    "kwekwwkewk..",
    "kwwwwppwwk..",
    ".kwwwwwwk...",
    ".kwwwwwwk...",
    "kwwwwwwwwk..",
    "kwwawwawwk..",
    "kwwawwawwk..",
    ".kkkkkkkk...",
], "cat")
CAT_EYES_CLOSED = [(2, 4, "w"), (7, 4, "w"), (2, 4, "k"), (7, 4, "k")]
CAT_TAIL_A = check([   # placed at cat-local (8, 4)
    "..kk",
    ".kwk",
    ".kwk",
    "kwk.",
    "kwk.",
    "kwk.",
    "kwwk",
    ".kk.",
], "tailA")
CAT_TAIL_B = check([
    "....",
    "....",
    "kk..",
    "kwk.",
    ".kwk",
    ".kwk",
    "kwwk",
    ".kk.",
], "tailB")

# ------------------------------------------------------------------ fx
SPARKLE = ["..W..", "..y..", "WyWyW", "..y..", "..W.."]
PLUS = [".W.", "WyW", ".W."]
GLYPHS = {
    "{": [".tt", ".t.", "t..", ".t.", ".tt"],
    "}": ["tt.", ".t.", "..t", ".t.", "tt."],
    "<": ["..t", ".t.", "t..", ".t.", "..t"],
    ">": ["t..", ".t.", "..t", ".t.", "t.."],
    "/": ["..t", "..t", ".t.", "t..", "t.."],
    "0": ["ttt", "t.t", "t.t", "t.t", "ttt"],
    "1": [".t.", "tt.", ".t.", ".t.", "ttt"],
    ";": ["...", ".t.", "...", ".t.", "t.."],
    "=": ["...", "ttt", "...", "ttt", "..."],
}

# ------------------------------------------------------------------ project icons (16x16)
E16 = ["." * 16 for _ in range(16)]

ICON_CRYSTAL = check([
    "................",
    ".....kkkkkk.....",
    "...kkbbbbbBkk...",
    "..kbWWbbbbbBBk..",
    ".kbWbbbbbbbBBnk.",
    ".kbbbbbbbbbBBnk.",
    "kbbbbbbbbbbBBnnk",
    "kbbbbbbbbbBBBnnk",
    "kbbbbbbbbBBBBnnk",
    ".kbbbbbBBBBBnnk.",
    ".kBBBBBBBBBnnnk.",
    "..kBBBBBBBnnnk..",
    "...kknnnnnnkk...",
    "...kGggggggyk...",
    "..kGGggggggyyk..",
    "..kkkkkkkkkkkk..",
], "crystal")
ICON_CRYSTAL = paint(ICON_CRYSTAL, [(3, 10), (4, 9), (5, 8), (6, 9), (7, 9), (8, 8), (9, 7), (10, 6),
                                    (11, 5), (12, 4), (11, 4), (12, 5)], "v")


def _bubble():
    g = [list(r) for r in E16]
    for y in range(1, 12):
        for x in range(1, 15):
            if (y in (1, 11) and x in (1, 14)):
                continue
            g[y][x] = "q"
    for x, y in [(3, 12), (4, 12), (3, 13)]:
        g[y][x] = "q"
    heights = {3: 2, 5: 4, 7: 7, 9: 5, 11: 3, 12: 0}
    cols = {3: "p", 5: "p", 7: "P", 9: "p", 11: "p"}
    for x, h in heights.items():
        if not h:
            continue
        top = 6 - h // 2
        for y in range(top, top + h):
            g[y][x] = cols[x]
    rows = outline(rows_of(g))
    return rows


ICON_BUBBLE = check(_bubble(), "bubble")

ICON_WINDOW = check([
    "................",
    "kkkkkkkkkkkkkkkk",
    "kBBBBBBBBBBBBBBk",
    "kBrBoBvBBbbbbBBk",
    "kBBBBBBBBBBBBBBk",
    "kkkkkkkkkkkkkkkk",
    "kLLLLLLLLLLLLLLk",
    "kLooLLLLLLLLLLLk",
    "kLOooooLLLrrrrLk",
    "kLOooooLLLqqqqLk",
    "kLOooooLLLqxqxLk",
    "kLLLLLLLLLqqqqLk",
    "kLLLLLLLLLLLLLLk",
    "kvvxxxxxxxxxLLLk",
    "kkkkkkkkkkkkkkkk",
    "................",
], "window")


def _swords():
    g = [list(r) for r in E16]

    def put(x, y, c, mirror=False):
        if mirror:
            x = 15 - x
        if 0 <= x < 16 and 0 <= y < 16:
            g[y][x] = c

    for m in (False, True):
        put(1, 1, "W", m)
        for i in range(2, 10):
            put(i, i, "L", m)
            put(i + 1, i, "l", m)
        for x, y in [(7, 12), (8, 11), (9, 10), (10, 9), (11, 8)]:
            put(x, y, "g", m)
        put(8, 12, "G", m)
        put(12, 8, "y", m)
        put(10, 11, "u", m)
        put(11, 12, "U", m)
        put(11, 11, "u", m)
        put(12, 12, "U", m)
        put(13, 13, "r", m)
    return outline(rows_of(g))


ICON_SWORDS = check(_swords(), "swords")


def _bell():
    g = [list(r) for r in E16]
    for y in range(1, 15):
        for x in range(0, 16):
            g[y][x] = "u" if (y in (1, 14) or x in (0, 15)) else "c"
    tops = {}
    for x in range(1, 15):
        h = 8.6 * math.exp(-((x - 7.5) ** 2) / (2 * 2.7 ** 2))
        tops[x] = 12 - round(h)
    for x, top in tops.items():
        for y in range(top + 1, 13):
            g[y][x] = "n"
    for x, top in tops.items():          # continuous curve line
        nb = [tops.get(x - 1, top), tops.get(x + 1, top)]
        lo = max(nb + [top])
        for y in range(top, max(top, min(lo, 12)) + 1):
            if y == top or y < lo:
                g[y][x] = "y" if y == top else "g"
    for x in range(1, 15):
        g[13][x] = "L"
    rows = rows_of(g)
    rows[0] = "." * 16
    rows[15] = "." * 16
    return outline(rows)


ICON_BELL = check(_bell(), "bell")

ICON_BOOK = check(outline([
    "................",
    "................",
    "..............y.",
    ".............yWy",
    "..RRRRR..RRRRRy.",
    ".RqqqqqR.RqqqqqR",
    ".RqxxxqR.RqxxqqR",
    ".RqqqqqR.RqqqqqR",
    ".RqxxqqR.RqxxxqR",
    ".RqqqqqRrRqqqqqR",
    ".RqxxxqRrRqxxqqR",
    ".RqqqqqRrRqqqqqR",
    ".RRRRRRrrrRRRRRR",
    "..RRRRRRrRRRRRR.",
    "................",
    "................",
]), "book")

ICON_POTION = check(outline([
    "................",
    "......uuuU......",
    "......LLLl......",
    "......LLLl......",
    ".....LLLLLl.....",
    "....LLvvvvLl....",
    "...LvvvTvvvvl...",
    "..LvvvvvvvTvvl..",
    "..LvTvvvvvvvvl..",
    "..LvvvvvvvvvVl..",
    "..LvvvvvvvvVVl..",
    "...lVvvvvvVVl...",
    "....llllllll....",
    "................",
    "................",
    "................",
]), "potion")


def _bars():
    g = [list(r) for r in E16]
    spec = [(1, 3, "b", "B"), (4, 5, "v", "V"), (7, 7, "y", "g"), (10, 9, "o", "O"), (13, 11, "r", "R")]
    for x, h, c1, c2 in spec:
        for y in range(14 - h, 14):
            g[y][x] = c1
            g[y][x + 1] = c2
    rows = outline(rows_of(g))
    rows[15] = "k" * 16
    return rows


ICON_BARS = check(_bars(), "bars")


def _magnifier():
    g = [list(r) for r in E16]
    for y in range(1, 13):
        for x in range(1, 10):
            g[y][x] = "q"
    for y in (3, 5, 7, 9):
        for x in range(2, 8 if y != 7 else 6):
            g[y][x] = "x"
    cx, cy = 9.5, 8.5
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d < 2.6:
                g[y][x] = "b"
            elif d < 3.7:
                g[y][x] = "l" if (x + y) % 5 else "L"
    g[7][8] = "W"
    g[8][8] = "W"
    for i, (x, y) in enumerate([(12, 12), (13, 13), (14, 14)]):
        g[y][x] = "u" if i < 2 else "U"
    return outline(rows_of(g))


ICON_MAGNIFIER = check(_magnifier(), "magnifier")

# ------------------------------------------------------------------ small UI icons (12x12)
ICON_HAT = check(outline([
    "............",
    "........kk..",
    ".......k3k..",
    "......k23k..",
    ".....k1g3k..",
    ".....k2yg3k.",
    "....k12g33k.",
    "....kGgggyk.",
    ".kk12222333k",
    "k1112222233k",
    ".kkkkkkkkkk.",
    "............",
]), "hat")

ICON_CHEST = check(outline([
    "............",
    "............",
    "..uuuuuuuu..",
    ".uUUUUUUUUu.",
    ".uUUUUUUUUu.",
    ".gggggggggg.",
    ".uuuuyGuuuu.",
    ".uUUUgGUUUu.",
    ".uUUUUUUUUu.",
    ".gggggggggg.",
    "............",
    "............",
]), "chest")

ICON_SCROLL = check(outline([
    "............",
    "..qqqqqqqqQ.",
    ".QqqqqqqqqQQ",
    "..qxxxxxqQ..",
    "..qqqqqqqQ..",
    "..qxxxxqqQ..",
    "..qqqqqqqQ..",
    "..qxxxxxqQ..",
    "..qqqqqqqQ..",
    ".QQqqqqqqqQ.",
    "..QQQQQQQQ..",
    "............",
]), "scroll")

ICON_TROPHY = check(outline([
    "............",
    "..gggggggy..",
    ".g.ggggyg.g.",
    ".g.gggggg.g.",
    "..ggggggyg..",
    "...Gggggg...",
    "....Gggy....",
    ".....gg.....",
    ".....Gg.....",
    "...GGgggg...",
    "...uuuuuu...",
    "............",
]), "trophy")

ICON_BAG = check(outline([
    "............",
    "....uuuu....",
    "...u....u...",
    "..UuuuuuuU..",
    ".UuuuuuuuuU.",
    ".UuugggguuU.",
    ".UuugyGguuU.",
    ".UuuuggguuU.",
    ".UuuuuuuuuU.",
    ".UUuuuuuuUU.",
    "..UUUUUUUU..",
    "............",
]), "bag")

ICON_MAIL = check(outline([
    "............",
    "............",
    ".LLLLLLLLLL.",
    ".lLLLLLLLLl.",
    ".LlLLLLLLlL.",
    ".LLlLLLLlLL.",
    ".LLLlLLlLLL.",
    ".LLLLllLLLL.",
    ".LLLLLLLLLL.",
    ".xxxxxxxxxx.",
    "............",
    "............",
]), "mail")

ICON_BRIEF = check(outline([
    "............",
    "....uuuu....",
    "...u....u...",
    ".UUUUUUUUUU.",
    ".UuuuuuuuuU.",
    ".UuuuuuuuuU.",
    ".gggggggggg.",
    ".Uuuuyguuu U".replace(" ", "u"),
    ".UuuuuuuuuU.",
    ".UUUUUUUUUU.",
    "............",
    "............",
]), "brief")

ICON_GLOBE = check(outline([
    "............",
    "....bbbb....",
    "..bBvvbbBb..",
    ".bvvvvbBBBb.",
    ".bvvvbbBvvb.",
    ".BbvbbBvvvB.",
    ".BBbbBBvvBB.",
    ".BBBBBBvBBB.",
    "..nBBvvBBn..",
    "...nnnnnn...",
    "............",
    "............",
]), "globe")

ICON_STAR = check(outline([
    "............",
    ".....yy.....",
    ".....gy.....",
    "....ggyy....",
    ".gggggggggy.",
    "..Gggggggy..",
    "...Gggggy...",
    "...GgggGg...",
    "..GGg..Ggg..",
    "..GG....gg..",
    "............",
    "............",
]), "star")
