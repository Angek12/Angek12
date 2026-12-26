"""Draws every picture on my GitHub profile.

Text is saved as outlines, so it looks the same on every device.

    npm install
    pip install fonttools
    python draw.py
"""
import base64
from math import sin
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).parent
MODULES, OUT = ROOT / "node_modules", ROOT / "images"
INK, CREAM, BLUE, MUTED = "#0d1117", "#f0f6fc", "#4cb8f5", "#9aa7b4"
RED, EDGE = "#f0604d", "#30363d"

NAME = "UWAYO Ange Kevine"
ROLE = "AI and full-stack software engineer"
LINES = [
    "health forms filled by voice",
    "scam messages caught before you pay",
    "early warnings for small farms",
    "payments that never run twice",
]
STACK = {
    "languages": "python typescript javascript java cplusplus",
    "web": "react nextjs tailwindcss nodejs express django spring",
    "data + ai": "postgresql mysql mongodb prisma scikitlearn opencv",
    "tools": "arduino docker git githubactions figma",
}


def font(package, file):
    return TTFont(MODULES / "@fontsource" / package / "files" / file)


DISPLAY = font("archivo-black", "archivo-black-latin-400-normal.woff")
MONO = font("jetbrains-mono", "jetbrains-mono-latin-400-normal.woff")


def width(face, words, size):
    cmap, glyphs = face.getBestCmap(), face.getGlyphSet()
    return sum(glyphs[cmap[ord(c)]].width for c in words) * size / face["head"].unitsPerEm


def text(face, words, x, y, size, color, center=False):
    if center:
        x -= width(face, words, size) / 2
    cmap, glyphs = face.getBestCmap(), face.getGlyphSet()
    scale = size / face["head"].unitsPerEm
    pen = SVGPathPen(glyphs, lambda n: f"{n:.1f}")
    for char in words:
        glyph = glyphs[cmap[ord(char)]]
        glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += glyph.width * scale
    return f'<path fill="{color}" d="{pen.getCommands()}"/>'


def save(name, w, h, label, body, css="", radius=16, frame=True):
    still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.later{display:none}}"
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
        f"<style>{css}{still}</style>"
        f'<clipPath id="c"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>'
        f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{INK}"/>{body}</g>'
        + (f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{radius}" fill="none" stroke="{EDGE}" stroke-width="2"/>' if frame else "")
        + "</svg>",
        encoding="utf-8",
    )


def banner():
    w, h, slot = 1600, 400, 4.6
    total, part = slot * len(LINES), 100 / len(LINES)
    css = (
        f".l{{opacity:0;animation:l {total}s infinite}}.l0{{opacity:1}}"
        f"@keyframes l{{0%,{part * .99:.2f}%{{opacity:1}}{part:.2f}%,to{{opacity:0}}}}"
        ".k{animation:k .9s steps(1) infinite}@keyframes k{50%{opacity:0}}"
    )
    body = [
        text(DISPLAY, NAME, w / 2, 172, 128, CREAM, center=True),
        text(MONO, ROLE, w / 2, 252, 44, MUTED, center=True),
    ]
    for i, line in enumerate(LINES):
        size, y = 44, 330
        span = width(MONO, line, size)
        x, steps = (w - span) / 2, len(line)
        css += (
            f".t{i}{{animation:t{i} {total}s infinite}}.l{i},.t{i}{{animation-delay:{i * slot:.1f}s}}"
            f"@keyframes t{i}{{0%{{transform:none;animation-timing-function:steps({steps})}}"
            f"{part * .39:.2f}%,{part * .81:.2f}%{{transform:translateX({span:.1f}px)}}"
            f"{part * .81:.2f}%{{animation-timing-function:steps({steps})}}{part * .97:.2f}%,to{{transform:none}}}}"
        )
        body.append(
            f'<g class="l l{i}{" later" if i else ""}">{text(MONO, line, x, y, size, BLUE)}'
            f'<g class="t{i} later"><rect x="{x:.1f}" y="{y - 40}" width="{span + 40:.1f}" height="56" fill="{INK}"/>'
            f'<rect class="k" x="{x + 6:.1f}" y="{y - 34}" width="20" height="42" fill="{CREAM}"/></g></g>'
        )
    save("banner.svg", w, h, f"{NAME}, {ROLE}", "".join(body), css, frame=False)


def card(file, title, caption, art, css=""):
    body = art + text(DISPLAY, title, 40, 408, 60, CREAM) + text(MONO, caption, 40, 456, 34, MUTED)
    save(file, 640, 500, f"{title}: {caption}", body, css, radius=22)


def cards():
    # Ijwi: a voice becomes a filled form
    bars = "".join(
        f'<rect class="b" style="animation-delay:{-i * .23:.2f}s" x="{44 + i * 24}" y="{180 - v:.0f}" width="12" height="{2 * v:.0f}" rx="6" fill="{BLUE}"/>'
        for i, v in enumerate(22 + 62 * abs(sin(i * 1.15 + .5)) for i in range(11))
    )
    form = f'<rect x="352" y="62" width="244" height="236" rx="12" fill="{CREAM}"/>'
    for i, length in enumerate((120, 84, 136)):
        y = 98 + i * 62
        form += (
            f'<rect x="378" y="{y}" width="34" height="34" rx="6" fill="{INK}"/>'
            f'<path class="v" style="animation-delay:{i * .5}s" d="M386 {y + 17}l7 8l12-15" fill="none" stroke="{CREAM}" stroke-width="5"/>'
            f'<rect x="430" y="{y + 10}" width="{length}" height="14" rx="7" fill="{MUTED}"/>'
        )
    card("ijwi.svg", "Ijwi", "voice to health form", bars + form,
         ".b{transform-box:fill-box;transform-origin:center;animation:b 1.5s ease-in-out infinite alternate}@keyframes b{to{transform:scaleY(.35)}}"
         ".v{animation:v 5s infinite both}@keyframes v{0%,12%{opacity:0}16%,to{opacity:1}}")

    # Scam SMS Checker: the suspicious words stand out
    message = f'<path d="M64 56h512a22 22 0 0 1 22 22v176a22 22 0 0 1-22 22H150l-54 40v-40H64a22 22 0 0 1-22-22V78a22 22 0 0 1 22-22z" fill="{CREAM}"/>'
    for x, y, length, flagged in ((78, 96, 190, 0), (286, 96, 250, 0), (78, 150, 110, 0), (206, 150, 200, 1), (424, 150, 90, 0), (78, 204, 250, 0), (346, 204, 130, 1)):
        look = f'class="f" fill="{RED}"' if flagged else 'fill="#cbd5df"'
        message += f'<rect x="{x}" y="{y}" width="{length}" height="28" rx="6" {look}/>'
    card("checker.svg", "Scam Checker", "spots mobile money scams", message,
         ".f{animation:f 3s infinite}@keyframes f{0%,20%{fill:#cbd5df}35%,to{fill:" + RED + "}}")

    # AgroHaven: the reading leaves the safe band
    line = "M44 170L92 158L140 178L188 164L236 176L284 160L332 172L380 168L428 186L476 222L524 252L572 288"
    art = (
        f'<rect x="44" y="96" width="552" height="140" fill="#17293a"/>'
        f'<path d="M44 96H596M44 236H596" stroke="{MUTED}" stroke-width="3" stroke-dasharray="12 10"/>'
        f'<path class="g" pathLength="100" stroke-dasharray="100" d="{line}" fill="none" stroke="{CREAM}" stroke-width="8" stroke-linejoin="round"/>'
        f'<circle class="p" cx="572" cy="288" r="16" fill="{RED}"/>'
    )
    card("agrohaven.svg", "AgroHaven", "early warnings for farms", art,
         ".g{animation:g 6s infinite}@keyframes g{0%{stroke-dashoffset:100}45%,to{stroke-dashoffset:0}}"
         ".p{animation:p 6s infinite}@keyframes p{0%,43%{opacity:0}46%,to{opacity:1}}")

    # KivuBank: money moves between two accounts, once
    account = lambda x, y, color: (
        f'<rect x="{x}" y="{y}" width="216" height="136" rx="16" fill="{color}"/>'
        f'<rect x="{x + 24}" y="{y + 26}" width="42" height="30" rx="6" fill="{INK}" opacity=".85"/>'
        f'<path d="M{x + 24} {y + 104}h34m16 0h34m16 0h34" stroke="{INK}" stroke-width="10" opacity=".55"/>'
    )
    art = (
        f'<path d="M260 130H410a40 40 0 0 1 40 40v10" fill="none" stroke="{MUTED}" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>'
        + account(44, 62, CREAM) + account(380, 180, BLUE)
        + f'<circle class="m" cx="0" cy="0" r="15" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
    )
    card("kivubank.svg", "KivuBank", "simulated digital bank", art,
         ".m{offset-path:path('M260 130H410a40 40 0 0 1 40 40v10');animation:m 3.6s ease-in-out infinite both}"
         "@keyframes m{0%{offset-distance:0%;opacity:0}12%{opacity:1}60%{offset-distance:100%;opacity:1}70%,to{offset-distance:100%;opacity:0}}")


def stack():
    tile, gap, left, row = 84, 16, 300, 112
    w, h = 1040, 40 + row * len(STACK)
    body = ""
    for r, (label, names) in enumerate(STACK.items()):
        y = 34 + r * row
        body += text(MONO, label, 40, y + 53, 32, MUTED)
        for i, name in enumerate(names.split()):
            folder, x = MODULES / "devicon/icons" / name, left + i * (tile + gap)
            icon = next(f for kind in ("original", "plain") if (f := folder / f"{name}-{kind}.svg").exists())
            data = base64.b64encode(icon.read_bytes()).decode()
            body += (
                f'<rect x="{x}" y="{y}" width="{tile}" height="{tile}" rx="14" fill="{CREAM}"/>'
                f'<image x="{x + 15}" y="{y + 15}" width="54" height="54" href="data:image/svg+xml;base64,{data}"/>'
            )
    label = "; ".join(f"{k}: {v.replace(' ', ', ')}" for k, v in STACK.items())
    save("stack.svg", w, h, label, body)


def buttons():
    for name, main in (("portfolio", True), ("cv", False), ("email", False)):
        label = {"portfolio": "Portfolio", "cv": "CV", "email": "Email"}[name]
        w = round(width(DISPLAY, label, 30) + 72)
        fill, ink = (BLUE, INK) if main else (INK, CREAM)
        (OUT / f"{name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * .62:.0f}" height="40" viewBox="0 0 {w} 64" role="img" aria-label="{label}">'
            f'<rect x="1" y="1" width="{w - 2}" height="62" rx="10" fill="{fill}" stroke="{BLUE}" stroke-width="2"/>{text(DISPLAY, label, w / 2, 43, 30, ink, center=True)}</svg>')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    banner(), cards(), stack(), buttons()
