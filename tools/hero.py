"""Animated pixel-art hero banner: a wizard codes on a laptop while projects fly out of it."""
import math
import random
import sys

from pixel import sprite_svg, text_width, GlyphBank

BANK = GlyphBank()


def text_path(text, key, size, x, y, extra=''):
    return BANK.text(text, key, size, x, y, extra)
import art

S = 4                       # SVG units per art pixel
GW, GH = 240, 100           # art grid
W, H = GW * S, GH * S       # 960 x 400

WX, WY = 22, 32             # wizard origin (art px)
BX, BY = 21, 80             # books
STX, STY = 13, 31           # staff
CX, CY = 64, 83             # cat
MX, MY = 219, 6             # moon
GROUND = 94

LAPTOP = ((WX + 18.5) * S, (WY + 30) * S)     # top-centre of the lid, units

NAME = "CIPRIAN MITOCEANU"
SUBTITLE = "AI/ML · Computer Science @ University of Bucharest"
PHRASES = [
    "building LLM agents that actually ship",
    "researching argument mining & RAG",
    "founder since high school · ex-VC analyst",
]
TX = 300

# (label, icon rows, accent colour, centre x, centre y)
ITEMS = [
    ("Synthetix Alpha", art.ICON_CRYSTAL, "#4aa8f0", 420, 202),
    ("VerbaScore", art.ICON_BUBBLE, "#ff6ad5", 612, 202),
    ("FMI-OS", art.ICON_WINDOW, "#ffa940", 804, 202),
    ("ArgPart", art.ICON_SWORDS, "#e3e7f0", 510, 302),
    ("Bayes TAN", art.ICON_BELL, "#f7c948", 702, 302),
    ("ML Resources", art.ICON_BOOK, "#ff5a6a", 886, 302),
]

SKY = ["#090b1f", "#0d1130", "#121840", "#182051", "#1f2862", "#29306f"]
SKY_ROWS = [0, 16, 34, 52, 68, 80]       # band start rows

rnd = random.Random(7)


def g(content, x=0, y=0, cls=None, style=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    st = f' style="{style}"' if style else ""
    tr = f' transform="translate({x} {y})"' if (x or y) else ""
    return f"<g{a}{st}{tr}{extra}>{content}</g>"


def art_group(rows, pal, ax, ay, cls=None, style=None):
    """Sprite placed at art coords (ax, ay); drawn in art units inside a scale(S) group."""
    inner = sprite_svg(rows, pal, ax, ay)
    return g(inner, cls=cls, style=style)


def disc(cx, cy, r):
    """Stepped pixel disc (art units) as a path."""
    d = []
    for yy in range(-r, r + 1):
        half = int(math.floor(math.sqrt(max(r * r - yy * yy, 0)) + 0.35))
        d.append(f"M{cx - half} {cy + yy}h{2 * half + 1}v1h{-(2 * half + 1)}z")
    return "".join(d)


def sky():
    out = []
    for i, (row, col) in enumerate(zip(SKY_ROWS, SKY)):
        end = SKY_ROWS[i + 1] if i + 1 < len(SKY_ROWS) else GROUND
        out.append(f'<rect x="0" y="{row}" width="{GW}" height="{end - row}" fill="{col}"/>')
        if i + 1 < len(SKY_ROWS):   # dithered seam: checker row below the boundary
            nxt = SKY[i + 1]
            out.append(f'<rect x="0" y="{end - 1}" width="{GW}" height="1" fill="url(#dith{i})"/>')
            out.append(f'<rect x="0" y="{end}" width="{GW}" height="1" fill="url(#dith{i}b)"/>')
    return "".join(out)


def dither_defs():
    out = []
    for i in range(len(SKY) - 1):
        a, b = SKY[i], SKY[i + 1]
        out.append(f'<pattern id="dith{i}" width="2" height="1" patternUnits="userSpaceOnUse">'
                   f'<rect width="1" height="1" fill="{a}"/><rect x="1" width="1" height="1" fill="{b}"/></pattern>')
        out.append(f'<pattern id="dith{i}b" width="2" height="1" patternUnits="userSpaceOnUse">'
                   f'<rect width="1" height="1" fill="{b}"/><rect x="1" width="1" height="1" fill="{a}"/></pattern>')
    return "".join(out)


def hills():
    far, rim = "#141a3d", "#1d2552"
    d_far, d_rim = [], []
    for x in range(GW):
        h = 7 + 3.2 * math.sin(x / 13.0) + 2.2 * math.sin(x / 5.3 + 1.7) + 1.4 * math.sin(x / 29.0 + 0.4)
        top = int(GROUND - h)
        d_far.append(f"M{x} {top}h1v{GROUND - top}h-1z")
        d_rim.append(f"M{x} {top}h1v1h-1z")
    # a tiny far-away wizard tower on the right hill
    tower = [(196, 78, 3, 9), (195, 76, 5, 2), (196, 74, 3, 2), (197, 72, 1, 2)]
    d_far += [f"M{x} {y}h{w}v{h}h{-w}z" for x, y, w, h in tower]
    win = '<rect x="197" y="80" width="1" height="1" fill="#f7c948" class="tw" style="animation-duration:3.1s"/>'
    return (f'<path fill="{far}" d="{"".join(d_far)}"/><path fill="{rim}" d="{"".join(d_rim)}"/>' + win)


def ground():
    out = [f'<rect x="0" y="{GROUND}" width="{GW}" height="{GH - GROUND}" fill="#13202f"/>',
           f'<rect x="0" y="{GROUND}" width="{GW}" height="1" fill="#2f6b5e"/>',
           f'<rect x="0" y="{GROUND + 1}" width="{GW}" height="1" fill="#1d4241"/>']
    tufts = []
    for x in range(2, GW - 2, 1):
        if rnd.random() < 0.28:
            tufts.append(f"M{x} {GROUND - 1}h1v1h-1z")
    out.append(f'<path fill="#2f6b5e" d="{"".join(tufts)}"/>')
    pebbles = []
    for _ in range(46):
        x, y = rnd.randrange(0, GW), rnd.randrange(GROUND + 2, GH)
        pebbles.append(f"M{x} {y}h{rnd.choice([1, 1, 2])}v1h-1z")
    out.append(f'<path fill="#0e1824" d="{"".join(pebbles)}"/>')
    return "".join(out)


def stars():
    out = []
    keep_out = [(72, 8, 212, 37),       # title text
                (216, 2, 238, 23)]      # moon
    for x0, y0, x1, y1 in [((c - 80) // S, (cy - 48) // S, (c + 80) // S, (cy + 62) // S)
                           for _, _, _, c, cy in ITEMS]:
        keep_out.append((x0, y0, x1, y1))

    def ok(x, y):
        return not any(a <= x <= c and b <= y <= d for a, b, c, d in keep_out)

    singles, n = [], 0
    while n < 70:
        x, y = rnd.randrange(2, GW - 2), rnd.randrange(2, 78)
        if not ok(x, y) or (WX - 2 <= x <= WX + 40 and y >= WY - 2):
            continue
        n += 1
        col = rnd.choice(["#ffffff", "#fff1a8", "#c8fff5", "#c9c3ff"])
        dur = rnd.choice([2.2, 2.9, 3.6, 4.4])
        delay = -round(rnd.random() * dur, 2)
        cls = "tw" if rnd.random() < 0.6 else ""
        st = f' class="{cls}" style="animation-duration:{dur}s;animation-delay:{delay}s"' if cls else ""
        singles.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{col}"{st}/>')
    out.append("".join(singles))
    for (x, y, d) in [(8, 12, 3.1), (64, 6, 2.7), (150, 4, 3.8), (178, 44, 2.4), (206, 34, 3.3), (98, 3, 4.1)]:
        out.append(g(sprite_svg(art.PLUS, art.BASE, x, y), cls="tw", style=f"animation-duration:{d}s"))
    for (x, y, d) in [(40, 6, 3.4), (190, 12, 4.6)]:
        out.append(g(sprite_svg(art.SPARKLE, art.BASE, x, y), cls="spark",
                     style=f"animation-delay:-{d}s"))
    return "".join(out)


def moon():
    halo = (f'<path fill="#fff3cf" opacity=".07" d="{disc(MX + 7, MY + 7, 12)}"/>'
            f'<path fill="#fff3cf" opacity=".08" d="{disc(MX + 7, MY + 7, 9)}"/>')
    return halo + sprite_svg(art.MOON, art.MOON_PAL, MX, MY)


def wizard():
    rows = art.WIZARD
    head = rows[:art.HEAD_ROWS[1]]
    body = ["." * len(rows[0])] * art.HEAD_ROWS[1] + rows[art.HEAD_ROWS[1]:]
    blink = "".join(f'<rect x="{WX + x}" y="{WY + y}" width="1" height="1" fill="{art.BASE[c]}"/>'
                    for x, y, c in art.BLINK)
    glint = g(sprite_svg(art.PLUS, art.BASE, WX + 23, WY + 7), cls="glint")
    # mint light spilling from the screen onto face + chest
    light = (f'<path class="screen" fill="#5ef2d6" d="M{WX + 12} {WY + 22}h14v7h-14z M{WX + 10} {WY + 27}h18v3h-18z"/>')
    headg = g(sprite_svg(head, art.BASE, WX, WY) + g(blink, cls="blink") + glint, cls="nod")
    return g(sprite_svg(body, art.BASE, WX, WY) + headg + light, cls="wizard")


def staff_and_orb():
    st = art.staff(GROUND - STY + 1)
    ox, oy = STX + art.ORB_CENTER[0], STY + art.ORB_CENTER[1]
    glow = (f'<path class="orb" fill="#ff6ad5" opacity=".18" d="{disc(ox, oy, 6)}"/>'
            f'<path class="orb o2" fill="#ff6ad5" opacity=".14" d="{disc(ox, oy, 4)}"/>')
    return glow + sprite_svg(st, art.STAFF_PAL, STX, STY)


def cat():
    body = sprite_svg(art.CAT, art.CAT_PAL, CX, CY)
    tail_a = g(sprite_svg(art.CAT_TAIL_A, art.CAT_PAL, CX + 9, CY + 3), cls="tailA")
    tail_b = g(sprite_svg(art.CAT_TAIL_B, art.CAT_PAL, CX + 9, CY + 3), cls="tailB")
    blink = g("".join(f'<rect x="{CX + x}" y="{CY + 4}" width="1" height="1" fill="#efeaf8"/>' for x in (2, 7)),
              cls="catblink")
    return body + tail_a + tail_b + blink


def code_particles():
    out = []
    glyphs = ["{", "1", "/", "}", "0", ">"]
    for i, ch in enumerate(glyphs):
        x = WX + 25 + (i * 3) % 6
        y = WY + 27 + (i % 2)
        out.append(g(sprite_svg(art.GLYPHS[ch], art.BASE, x, y), cls=f"code c{i % 3}",
                     style=f"animation-delay:{-round(i * 4.2 / len(glyphs), 2)}s"))
    return "".join(out)


def fireflies():
    out = []
    for i, (x, y) in enumerate([(70, 76), (88, 86), (120, 90), (152, 84), (178, 89), (226, 82), (8, 80)]):
        out.append(f'<rect class="fly-bug" x="{x}" y="{y}" width="1" height="1" fill="#d9ff7a" '
                   f'style="animation-delay:-{i * 1.37:.2f}s,-{i * 0.71:.2f}s"/>')
    return "".join(out)


def shooting_star():
    d = "".join(f"M{150 + i} {10 - i}h1v1h-1z" for i in range(0, 7))
    return f'<path class="shoot" fill="#fff1a8" d="{d}"/><path class="shoot" fill="#ffffff" d="M149 11h1v1h-1z"/>'


# ------------------------------------------------------------------ text & items (unit space)
def typing():
    fs, cw = 26, 0.4 * 26
    y = 136
    px = TX + 2 * cw
    type_t, del_t, hold, pause = 0.065, 0.025, 2.4, 0.45
    timeline, t = [], 0.6
    for p in PHRASES:
        n = len(p)
        start = t
        t += n * type_t + hold
        dstart = t
        t += n * del_t + pause
        timeline.append((start, dstart, t, n))
    T = round(t, 3)

    def anim(events, attr, base=0.0):
        # events: list of (time, value) -> discrete SMIL animate
        events = sorted(events)
        if events[0][0] > 0:
            events = [(0.0, base)] + events
        kt = ";".join(f"{min(e[0] / T, 1):.5f}" for e in events)
        vals = ";".join(f"{e[1]:.1f}" for e in events)
        return (f'<animate attributeName="{attr}" dur="{T}s" repeatCount="indefinite" '
                f'calcMode="discrete" keyTimes="{kt}" values="{vals}"/>')

    clips, texts, cursor_ev = [], [], [(0.0, px)]
    for i, (p, (start, dstart, end, n)) in enumerate(zip(PHRASES, timeline)):
        ev = [(0.0, 0.0)]
        for k in range(1, n + 1):
            ev.append((start + k * type_t, k * cw))
            cursor_ev.append((start + k * type_t, px + k * cw))
        for k in range(1, n + 1):
            ev.append((dstart + k * del_t, (n - k) * cw))
            cursor_ev.append((dstart + k * del_t, px + (n - k) * cw))
        full = n * cw if i == 0 else 0
        clips.append(f'<clipPath id="tc{i}"><rect x="{px}" y="{y - 24}" width="{full}" height="32">'
                     f'{anim(ev, "width")}</rect></clipPath>')
        texts.append(f'<g clip-path="url(#tc{i})" fill="#5ef2d6">{text_path(p, "vt", fs, px, y)}</g>')
    cursor = (f'<rect class="caret" x="{px + len(PHRASES[0]) * cw}" y="{y - 17}" width="{cw}" height="20" '
              f'fill="#5ef2d6">{anim(cursor_ev, "x")}</rect>')
    prompt = text_path(">", "vt", fs, TX, y, ' fill="#5ef2d6"')
    return "".join(clips), prompt + "".join(texts) + cursor


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def title():
    name = text_path(NAME, "ps2p", 28, TX, 76, ' id="nm"')
    return (f'<defs>{name}</defs>'
            f'<use href="#nm" x="4" y="4" fill="#2a1b55"/>'
            f'<use href="#nm" fill="url(#gold)"/>'
            + text_path(SUBTITLE, "vt", 26, TX, 106, ' fill="#7fe9ff"'))


def items_svg():
    lx, ly = LAPTOP
    out = []
    for i, (label, rows, accent, cx, cy) in enumerate(ITEMS):
        x0, y0 = cx - 32, cy - 32
        icon = f'<g transform="translate({x0} {y0}) scale({S})" shape-rendering="crispEdges">' \
               f'{sprite_svg(rows, art.ICON_PAL)}</g>'
        halo = (f'<g transform="translate({cx} {cy}) scale({S})" shape-rendering="crispEdges">'
                f'<path class="halo" fill="{accent}" d="{disc(0, 0, 10)}" '
                f'style="animation-delay:-{i * 0.6:.1f}s" transform="translate(-0.5 -0.5)"/></g>')
        lw = text_width(label, "vt", 22)
        lab = (f'<g fill="#160f2e" transform="translate(2 2)">{text_path(label, "vt", 22, cx - lw / 2, cy + 54)}</g>'
               f'<g fill="#f1ecff">{text_path(label, "vt", 22, cx - lw / 2, cy + 54)}</g>')
        bob = g(halo + icon + lab, cls="bob", style=f"animation-duration:{2.2 + (i % 3) * 0.35:.2f}s;"
                                                    f"animation-delay:-{i * 0.5:.1f}s")
        delay = 0.55 + i * 0.32
        dx, dy = lx - cx, ly - cy
        fly = (f'<g class="fly" style="animation-name:fly{i};animation-delay:{delay:.2f}s">{bob}</g>')
        # landing burst
        burst = "".join(
            f'<rect class="burst" x="{cx - 2}" y="{cy - 2}" width="4" height="4" fill="{c}" '
            f'style="animation-delay:{delay + 0.95:.2f}s;animation-name:b{i}{j}"/>'
            for j, (bx, by, c) in enumerate([(-46, 0, "#ffffff"), (46, 0, "#ffffff"), (0, -46, accent),
                                              (0, 46, accent), (-32, -32, "#fff1a8"), (32, -32, "#fff1a8")]))
        out.append((cy, fly + burst))
    # lower row first so upper-row labels sit on top of lower-row halos
    return "".join(s for _, s in sorted(out, key=lambda t: -t[0]))


def item_keyframes():
    lx, ly = LAPTOP
    out = []
    for i, (label, rows, accent, cx, cy) in enumerate(ITEMS):
        dx, dy = lx - cx, ly - cy
        mx, my = dx * 0.45, dy * 0.45 - 70
        out.append(f"@keyframes fly{i}{{0%{{transform:translate({dx}px,{dy}px) scale(.12);opacity:0}}"
                   f"12%{{opacity:1}}"
                   f"55%{{transform:translate({mx:.0f}px,{my:.0f}px) scale(.7)}}"
                   f"100%{{transform:translate(0,0) scale(1);opacity:1}}}}")
        for j, (bx, by) in enumerate([(-46, 0), (46, 0), (0, -46), (0, 46), (-32, -32), (32, -32)]):
            out.append(f"@keyframes b{i}{j}{{0%{{transform:translate(0,0);opacity:1}}"
                       f"100%{{transform:translate({bx}px,{by}px);opacity:0}}}}")
    return "".join(out)


CSS = """
.caret{animation:caret 1s steps(1) infinite}
@keyframes caret{50%{opacity:0}}
.tw{animation:tw 3s steps(1) infinite}
@keyframes tw{0%{opacity:1}50%{opacity:.25}}
.spark,.glint{transform-box:fill-box;transform-origin:center}.spark{animation:spark 4s steps(1) infinite}
@keyframes spark{0%{opacity:1;transform:scale(1)}20%{opacity:.4;transform:scale(.6)}40%{opacity:1;transform:scale(1)}}
.nod{animation:nod 1.8s steps(1) infinite}
@keyframes nod{0%{transform:translateY(0)}50%{transform:translateY(1px)}}
.blink{opacity:0;animation:blink 4.6s steps(1) infinite}
@keyframes blink{0%{opacity:0}94%{opacity:1}97%{opacity:0}}
.glint{animation:glint 3.2s steps(1) infinite;opacity:0}
@keyframes glint{0%{opacity:0}80%{opacity:1;transform:scale(1)}86%{opacity:.6;transform:scale(.6)}92%{opacity:0}}
.screen{opacity:.1;animation:screen 2.6s steps(3) infinite alternate}
@keyframes screen{0%{opacity:.06}100%{opacity:.16}}
.orb{animation:orb 2.4s ease-in-out infinite alternate}
.o2{animation-delay:-1.2s}
@keyframes orb{0%{opacity:.06}100%{opacity:.26}}
.tailA{animation:tail 1.6s steps(1) infinite}
.tailB{opacity:0;animation:tail 1.6s steps(1) infinite reverse}
@keyframes tail{0%{opacity:1}50%{opacity:0}}
.catblink{opacity:0;animation:blink 5.3s steps(1) infinite;animation-delay:-2s}
.code{opacity:0;animation:4.2s steps(20) infinite}
.c0{animation-name:code0}.c1{animation-name:code1}.c2{animation-name:code2}
@keyframes code0{0%{opacity:0;transform:translate(0,0)}12%{opacity:1}75%{opacity:.8}100%{opacity:0;transform:translate(34px,-16px)}}
@keyframes code1{0%{opacity:0;transform:translate(0,0)}12%{opacity:1}75%{opacity:.8}100%{opacity:0;transform:translate(42px,-9px)}}
@keyframes code2{0%{opacity:0;transform:translate(0,0)}12%{opacity:1}75%{opacity:.8}100%{opacity:0;transform:translate(30px,-22px)}}
.fly-bug{animation:bug 5s ease-in-out infinite alternate,tw 2.3s steps(1) infinite}
@keyframes bug{0%{transform:translate(0,0)}50%{transform:translate(3px,-4px)}100%{transform:translate(-2px,-7px)}}
.shoot{opacity:0;animation:shoot 9s linear infinite;animation-delay:2.5s}
@keyframes shoot{0%{opacity:0;transform:translate(0,0)}1%{opacity:1}7%{opacity:1;transform:translate(-70px,35px)}8%{opacity:0;transform:translate(-80px,40px)}100%{opacity:0}}
.fly{animation-duration:1.1s;animation-timing-function:cubic-bezier(.25,.8,.35,1);animation-fill-mode:both;transform-box:fill-box;transform-origin:center}
.bob{animation:bob 2.4s steps(1) infinite}
@keyframes bob{0%{transform:translateY(0)}50%{transform:translateY(-4px)}}
.halo{opacity:.16;animation:halo 2.8s ease-in-out infinite alternate}
@keyframes halo{0%{opacity:.08}100%{opacity:.24}}
.burst{opacity:0;animation-duration:.6s;animation-timing-function:steps(6);animation-fill-mode:both}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.blink,.glint,.code,.shoot,.burst,.tailB,.catblink{opacity:0}}
"""


def build(path):
    clips, typed = typing()
    title_svg, items = title(), items_svg()
    defs = (dither_defs() + clips + BANK.defs() +
            '<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset=".5" stop-color="#ffc94a"/><stop offset=".5" stop-color="#fff6d8"/></linearGradient>'
            f'<clipPath id="frame"><path d="M8 0H{W - 8}V4H{W - 4}V8H{W}V{H - 8}H{W - 4}V{H - 4}H{W - 8}V{H}'
            f'H8V{H - 4}H4V{H - 8}H0V8H4V4H8Z"/></clipPath>')
    world = (sky() + stars() + moon() + shooting_star() + hills() + ground() + fireflies() + staff_and_orb()
             + sprite_svg(art.BOOKS, art.BOOK_PAL, BX, BY) + cat() + wizard() + code_particles())
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'role="img" aria-labelledby="t d">'
           f'<title id="t">Ciprian Mitoceanu: AI/ML, Computer Science @ University of Bucharest</title>'
           f'<desc id="d">Pixel-art wizard coding on a laptop at night while his projects fly out of the screen: '
           f'{", ".join(i[0] for i in ITEMS)}.</desc>'
           f'<style>{CSS}{item_keyframes()}</style>'
           f'<defs>{defs}</defs>'
           f'<g clip-path="url(#frame)">'
           f'<g transform="scale({S})" shape-rendering="crispEdges">{world}</g>'
           f'{title_svg}{typed}{items}'
           f'</g>'
           f'<path fill="#2c2a5e" d="M8 0H{W - 8}V4H8Z M8 {H - 4}H{W - 8}V{H}H8Z M0 8H4V{H - 8}H0Z M{W - 4} 8H{W}V{H - 8}H{W - 4}Z'
           f' M4 4H8V8H4Z M{W - 8} 4H{W - 4}V8H{W - 8}Z M4 {H - 8}H8V{H - 4}H4Z M{W - 8} {H - 8}H{W - 4}V{H - 4}H{W - 8}Z"/>'
           f'</svg>')
    open(path, "w").write(svg)
    return len(svg)


if __name__ == "__main__":
    import os
    default = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "hero.svg")
    print(build(sys.argv[1] if len(sys.argv) > 1 else default), "bytes")
