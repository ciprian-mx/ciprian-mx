"""Pixel UI kit for the README: project icons, section headers, buttons, inventory, footer."""
import os
import random
import sys

import art
from pixel import sprite_svg, text_width, GlyphBank

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
PANEL, BORDER, INK, LAV = "#11163a", "#2c2a5e", "#160f2e", "#a9a3e6"
GOLD = ('<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset=".5" stop-color="#ffc94a"/><stop offset=".5" stop-color="#fff6d8"/></linearGradient>')


def write(rel, svg):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(svg)
    return os.path.getsize(path)


def notched(x, y, w, h, n=4):
    """Rectangle with 1-step pixel corners."""
    return (f"M{x + 2 * n} {y}H{x + w - 2 * n}V{y + n}H{x + w - n}V{y + 2 * n}H{x + w}V{y + h - 2 * n}"
            f"H{x + w - n}V{y + h - n}H{x + w - 2 * n}V{y + h}H{x + 2 * n}V{y + h - n}H{x + n}V{y + h - 2 * n}"
            f"H{x}V{y + 2 * n}H{x + n}V{y + n}H{x + 2 * n}Z")


def frame(w, h, fill=PANEL, border=BORDER, n=4):
    return (f'<path fill="{border}" d="{notched(0, 0, w, h, n)}"/>'
            f'<path fill="{fill}" d="{notched(n, n, w - 2 * n, h - 2 * n, n)}"/>')


def svg(w, h, body, title, defs="", css=""):
    title = title.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>'
            + (f"<style>{css}</style>" if css else "") + (f"<defs>{defs}</defs>" if defs else "")
            + body + "</svg>")


def icon_at(rows, x, y, s, pal=art.ICON_PAL, extra=""):
    return (f'<g transform="translate({x} {y}) scale({s})" shape-rendering="crispEdges"{extra}>'
            f'{sprite_svg(rows, pal)}</g>')


TWINKLE = ".tw{animation:tw 2.4s steps(1) infinite}@keyframes tw{0%{opacity:1}50%{opacity:.15}}" \
          "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


# ---------------------------------------------------------------- project icons
ICONS = {
    "synthetix-alpha": art.ICON_CRYSTAL, "verbascore": art.ICON_BUBBLE, "fmi-os": art.ICON_WINDOW,
    "argpart": art.ICON_SWORDS, "rag": art.ICON_MAGNIFIER, "bayes": art.ICON_BELL,
    "ml-resources": art.ICON_BOOK, "sorting": art.ICON_BARS,
}


def icons():
    sizes = {}
    for name, rows in ICONS.items():
        body = f'<g shape-rendering="crispEdges">{sprite_svg(rows, art.ICON_PAL)}</g>'
        sizes[name] = write(f"icons/{name}.svg",
                            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="80" height="80" '
                            f'role="img" aria-label="{name} icon">{body}</svg>')
    return sizes


# ---------------------------------------------------------------- section headers
HEADERS = {
    "brewing": ("NOW BREWING", "current research", art.ICON_POTION, (2, 2)),
    "projects": ("LEGENDARY ITEMS", "featured projects", art.ICON_CHEST, (0, 0)),
    "side-quests": ("SIDE QUESTS", "smaller builds", art.ICON_STAR, (0, 0)),
    "quests": ("QUEST LOG", "experience & achievements", art.ICON_SCROLL, (0, 0)),
    "inventory": ("INVENTORY", "skills & tools", art.ICON_BAG, (0, 0)),
}


def header(key):
    title, sub, rows, _ = HEADERS[key]
    bank = GlyphBank("h")
    W, H = 880, 60
    ic = icon_at(rows, 18, 14, 2) if len(rows) == 16 else icon_at(rows, 16, 12, 3)
    t = bank.text(title, "ps2p", 18, 66, 39)
    tw = text_width(title, "ps2p", 18)
    sw = text_width(sub, "vt", 24)
    sx = W - 24 - sw
    sub_svg = bank.text(sub, "vt", 24, sx, 38, f' fill="{LAV}"')
    dots = "".join(f"M{x} 29h4v4h-4z" for x in range(int(66 + tw + 20), int(sx - 16), 12))
    spark = (f'<g class="tw" transform="translate(48 6) scale(2)" shape-rendering="crispEdges">'
             f'{sprite_svg(art.PLUS, art.BASE)}</g>')
    body = (frame(W, H) + f'<rect x="8" y="4" width="{W - 16}" height="4" fill="#1b2150"/>' + ic + spark
            + f'<g fill="{INK}" transform="translate(3 3)">{t}</g><g fill="url(#gold)">{t}</g>'
            + f'<path fill="{BORDER}" d="{dots}"/>' + sub_svg)
    return write(f"headers/{key}.svg", svg(W, H, body, f"{title.title()}: {sub}", GOLD + bank.defs(), TWINKLE))


# ---------------------------------------------------------------- buttons
BUTTONS = {
    "linkedin": ("LINKEDIN", art.ICON_BRIEF, "#4aa8f0", "#1b4f86"),
    "email": ("EMAIL ME", art.ICON_MAIL, "#ff6ad5", "#8a2f78"),
}


def button(key):
    label, rows, accent, dark = BUTTONS[key]
    bank = GlyphBank("b")
    tw = text_width(label, "ps2p", 14)
    W, H, D = int(64 + tw + 24), 56, 6
    body = (f'<path fill="{dark}" d="{notched(0, D, W, H)}"/>'
            f'<path fill="{accent}" d="{notched(0, 0, W, H)}"/>'
            f'<path fill="{PANEL}" d="{notched(4, 4, W - 8, H - 8)}"/>'
            f'<rect x="10" y="8" width="{W - 20}" height="4" fill="#1b2150"/>'
            + icon_at(rows, 14, 10, 3)
            + f'<g fill="{INK}" transform="translate(2 2)">{bank.text(label, "ps2p", 14, 62, 35)}</g>'
            + bank.text(label, "ps2p", 14, 62, 35, ' fill="#fff6d8"'))
    return write(f"buttons/{key}.svg", svg(W, H + D, body, label.title(), bank.defs()))


# ---------------------------------------------------------------- inventory
INVENTORY = [
    ("LANGUAGES", "#4aa8f0", ["Python", "C++", "TypeScript", "JavaScript", "SQL", "PHP", "Prolog", "x86 Assembly"]),
    ("AI & DATA", "#ff6ad5", ["LLM agents", "RAG", "scikit-learn", "pandas", "NumPy", "Matplotlib", "Jupyter",
                              "gs-quant"]),
    ("BUILD & SHIP", "#6fe08a", ["FastAPI", "Next.js", "React", "AWS Amplify", "Docker", "Git", "Linux / Bash",
                                 "Jest"]),
]


def inventory():
    bank = GlyphBank("i")
    W, PAD = 880, 24
    out, y = [], 24
    for label, accent, chips in INVENTORY:
        out.append(f'<rect x="{PAD}" y="{y + 2}" width="8" height="8" fill="{accent}"/>')
        out.append(bank.text(label, "ps2p", 12, PAD + 16, y + 12, f' fill="{accent}"'))
        y += 24
        x = PAD
        for c in chips:
            tw = text_width(c, "vt", 24)
            cw = int(tw + 22)
            if x + cw > W - PAD:
                x, y = PAD, y + 44
            out.append(f'<path fill="{accent}" d="{notched(x, y, cw, 36, 2)}"/>'
                       f'<path fill="#0b0f2a" d="{notched(x + 2, y + 2, cw - 4, 32, 2)}"/>')
            out.append(bank.text(c, "vt", 24, x + (cw - tw) / 2, y + 25, ' fill="#f1ecff"'))
            x += cw + 8
        y += 36 + 26
    H = y - 4
    body = frame(W, H) + "".join(out)
    alt = "; ".join(f"{l.title()}: {', '.join(c)}" for l, _, c in INVENTORY)
    return write("inventory.svg", svg(W, H, body, "Skills. " + alt, bank.defs()))


# ---------------------------------------------------------------- footer
def footer():
    bank = GlyphBank("f")
    S, GW, GH = 4, 220, 32
    W, H = GW * S, GH * S
    rnd = random.Random(3)
    sky = ["#090b1f", "#0d1130", "#121840", "#182051"]
    world = []
    for i, c in enumerate(sky):
        world.append(f'<rect y="{i * 7}" width="{GW}" height="{7 if i < 3 else GH}" fill="{c}"/>')
    stars = []
    for _ in range(40):
        x, y = rnd.randrange(2, GW - 2), rnd.randrange(2, 22)
        if 40 <= x <= 180 and 4 <= y <= 22:
            continue
        cls = ' class="tw"' if rnd.random() < .6 else ""
        stars.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="#fff1a8"{cls} '
                     f'style="animation-delay:-{rnd.random() * 2.4:.2f}s"/>')
    world += stars
    world.append(f'<rect y="{GH - 5}" width="{GW}" height="5" fill="#13202f"/>'
                 f'<rect y="{GH - 5}" width="{GW}" height="1" fill="#2f6b5e"/>'
                 f'<rect y="{GH - 4}" width="{GW}" height="1" fill="#1d4241"/>')
    tufts = "".join(f"M{x} {GH - 6}h1v1h-1z" for x in range(1, GW - 1) if rnd.random() < .3)
    world.append(f'<path fill="#2f6b5e" d="{tufts}"/>')
    cx, cy = 196, GH - 5 - 11
    world.append(sprite_svg(art.CAT, art.CAT_PAL, cx, cy))
    world.append(f'<g class="ta">{sprite_svg(art.CAT_TAIL_A, art.CAT_PAL, cx + 9, cy + 3)}</g>'
                 f'<g class="tb">{sprite_svg(art.CAT_TAIL_B, art.CAT_PAL, cx + 9, cy + 3)}</g>')
    world.append(f'<g>{sprite_svg(art.ICON_HAT, art.ICON_PAL, 12, GH - 5 - 11)}</g>')
    msg = "PRESS START TO COLLABORATE"
    mw = text_width(msg, "ps2p", 16)
    mx = (W - mw) / 2 + 12
    arrow = f'<path class="blink" fill="#ffc94a" d="M{mx - 26} 38h4v16h-4zM{mx - 22} 42h4v8h-4zM{mx - 18} 45h4v2h-4z"/>'
    sub = "thanks for visiting, traveler - click to send a quest"
    sw = text_width(sub, "vt", 22)
    text = (f'<g fill="{INK}" transform="translate(3 3)">{bank.text(msg, "ps2p", 16, mx, 54)}</g>'
            f'<g class="blink" fill="url(#gold)">{bank.text(msg, "ps2p", 16, mx, 54)}</g>'
            + bank.text(sub, "vt", 22, (W - sw) / 2, 80, f' fill="{LAV}"'))
    clip = (f'<clipPath id="fc"><path d="{notched(4, 4, W - 8, H - 8)}"/></clipPath>')
    css = (TWINKLE + ".blink{animation:bl 1.2s steps(1) infinite}@keyframes bl{60%{opacity:0}}"
           ".ta{animation:tail 1.6s steps(1) infinite}.tb{opacity:0;animation:tail 1.6s steps(1) infinite reverse}"
           "@keyframes tail{0%{opacity:1}50%{opacity:0}}")
    body = (frame(W, H) + f'<g clip-path="url(#fc)"><g transform="scale({S})" shape-rendering="crispEdges">'
            f'{"".join(world)}</g>{arrow}{text}</g>')
    return write("footer.svg", svg(W, H, body, "Press start to collaborate: click to email me", GOLD + clip + bank.defs(), css))


def build_all():
    icons()
    for k in HEADERS:
        header(k)
    for k in BUTTONS:
        button(k)
    inventory()
    footer()


if __name__ == "__main__":
    print(icons())
    print({k: header(k) for k in HEADERS})
    print({k: button(k) for k in BUTTONS})
    print("inventory", inventory())
    print("footer", footer())
