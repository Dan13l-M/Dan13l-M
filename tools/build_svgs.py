"""Genera los SVG del perfil "cuadritos" (claro y oscuro).

Solo usa la biblioteca estándar. El nombre sale del grafo de contribuciones y
Mochi está hecho con los mismos cuadritos. Los títulos pixel se dibujan con
cuadros (fuente 5x7 propia), porque GitHub no carga fuentes web dentro de un SVG.
Las animaciones son CSS dentro del SVG y respetan prefers-reduced-motion.

Uso:  python tools/build_svgs.py   (escribe en assets/)
"""

from __future__ import annotations

import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117", "border": "#30363d", "text": "#e6edf3", "muted": "#9198a1",
        "cells": ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
        "role": "#7ee787",
        "rarity": {"leg": "#ffd75e", "epi": "#d2a8ff", "rar": "#79c0ff", "cur": "#ffd75e"},
    },
    "light": {
        "bg": "#ffffff", "border": "#d0d7de", "text": "#1f2328", "muted": "#59636e",
        "cells": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
        "role": "#116329",
        "rarity": {"leg": "#9a6700", "epi": "#8250df", "rar": "#0969da", "cur": "#9a6700"},
    },
}

# ---------------------------------------------------------------- fuente del nombre (5x7)
NAME_FONT = {
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
}

# ---------------------------------------------------------------- fuente pixel para títulos
F = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "10001", "11001", "10101", "10011", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    " ": ["00000"] * 7,
    "?": ["01110", "10001", "00001", "00010", "00100", "00000", "00100"],
    "¿": ["00100", "00000", "00100", "01000", "10000", "10001", "01110"],
    "★": ["00100", "00100", "11111", "01110", "01110", "11011", "10001"],
    "●": ["00000", "01110", "11111", "11111", "11111", "01110", "00000"],
}
ACCENTS = {"É": "E"}


def _px(x: float, y: float, s: float) -> str:
    return f"M{x:g} {y:g}h{s:g}v{s:g}h-{s:g}z"


def pixel_text(s: str, x: float, y: float, px: float, fill: str) -> str:
    """Texto pixel como un solo <path>; y es la parte de arriba de la letra."""
    d = []
    for i, ch in enumerate(s.upper()):
        ox = x + i * 6 * px
        rows = F.get(ACCENTS.get(ch, ch), F[" "])
        for gy, row in enumerate(rows):
            for gx, b in enumerate(row):
                if b == "1":
                    d.append(_px(ox + gx * px, y + gy * px, px))
        if ch in ACCENTS:  # acento agudo encima
            for gx, gy in ((3, -2), (2, -1)):
                d.append(_px(ox + gx * px, y + gy * px, px))
    return f'<path fill="{fill}" d="{"".join(d)}"/>'


def text_width(s: str, px: float) -> float:
    return len(s) * 6 * px - px


def svg(w: float, h: float, body: str, title: str, style: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" '
        f'viewBox="0 0 {w:g} {h:g}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{style}{body}</svg>\n"
    )


# ---------------------------------------------------------------- Mochi (16x14)
MOCHI = [
    ".......CC.......", "......CCCC......", ".....BBBBBB.....", "...BBBDDDDBBB...",
    "..BBDEEEEEEDBB..", ".BBDEEEEEEEEDBB.", ".BDEEEEEEEEEEDB.", ".BDEEAAEEAAEEDB.",
    "BBDEEAAEEAAEEDBB", "BBDFEEEEEEEEFDBB", "BBDEEEEAAEEEEDBB", ".BDEEEEEEEEEEDB.",
    "..BBDDDDDDDDBB..", "...BBBBBBBBBB...",
]
MOCHI_COLORS = {"A": "#1C2A20", "B": "#347658", "C": "#6CBB95", "D": "#74BB93", "E": "#A9D8B7", "F": "#DD7B9D"}

# Burbuja ¡HOLA! en mini fuente 3x5
TINY = {
    "¡": ["#", ".", "#", "#", "#"], "!": ["#", "#", "#", ".", "#"],
    "H": ["#.#", "#.#", "###", "#.#", "#.#"], "O": ["###", "#.#", "#.#", "#.#", "###"],
    "L": ["#..", "#..", "#..", "#..", "###"], "A": [".#.", "#.#", "###", "#.#", "#.#"],
}

# ---------------------------------------------------------------- banner
U = 12            # un cuadro = 10 px + 2 px de separación, como el grafo de GitHub
CELL, R = 10, 2
COLS, ROWS = 53, 7
GUT, TOPU, GAPC, MW, MH = 2.6, 1.9, 3, 16, 14
HU = 15.4
PAD, HEAD, FOOT = 16, 30, 34


def banner(t: dict) -> str:
    w = (GUT + COLS + GAPC + MW) * U + 2 * PAD
    h = PAD + HEAD + HU * U + FOOT + PAD - 6
    ox, oy = PAD, PAD + HEAD                    # origen de la rejilla
    mx, my = ox + (GUT + COLS + GAPC) * U, oy + (HU - MH - 0.4) * U
    rnd = random.Random(20261223)
    cells = t["cells"]

    word = "DANIEL"
    lit = set()
    xoff = (COLS - (len(word) * 6 - 1)) // 2
    for i, ch in enumerate(word):
        for r, row in enumerate(NAME_FONT[ch]):
            for c, b in enumerate(row):
                if b == "#":
                    lit.add((r, xoff + i * 6 + c))

    def sq(x: float, y: float, color: str, extra: str = "") -> str:
        return f'<rect x="{x:g}" y="{y:g}" width="{CELL}" height="{CELL}" rx="{R}" fill="{color}"{extra}/>'

    def label(x: float, y: float, txt: str, size: float, anchor: str = "start") -> str:
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        return (f'<text x="{x:g}" y="{y:g}"{a} font-family="{SANS}" font-size="{size:g}" '
                f'fill="{t["muted"]}">{txt}</text>')

    p: list[str] = []
    p.append(f'<rect x=".5" y=".5" width="{w-1:g}" height="{h-1:g}" rx="6" fill="{t["bg"]}" stroke="{t["border"]}"/>')
    p.append(f'<text x="{PAD}" y="{PAD+14}" font-family="{SANS}" font-size="14" fill="{t["text"]}">'
             f'<tspan font-weight="600">Contribuciones</tspan> en el último año</text>')
    p.append(label(w - PAD, PAD + 14, "2026", 12, "end"))

    months = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    for m, name in enumerate(months):
        p.append(label(ox + (GUT + m * COLS / 12) * U, oy + (TOPU - 0.5) * U, name, 11))
    for r, name in ((1, "Lun"), (3, "Mié"), (5, "Vie")):
        p.append(label(ox + (GUT - 0.4) * U, oy + (TOPU + r) * U + 9, name, 11, "end"))

    last = 0.0
    for r in range(ROWS):
        for c in range(COLS):
            x, y = ox + (GUT + c) * U, oy + (TOPU + r) * U
            if (r, c) in lit:
                lvl = 3 if rnd.random() < 0.28 else 4
                delay = c * 14 + r * 22 + rnd.random() * 60
                last = max(last, delay)
                p.append(sq(x, y, cells[0]))
                p.append(sq(x, y, cells[lvl], f' class="on" style="animation-delay:{delay:.0f}ms"'))
            else:
                v = rnd.random()
                quiet = 0.06 if r in (0, 6) else 0
                lvl = 0 if v < 0.87 + quiet else 1 if v < 0.97 else 2
                p.append(sq(x, y, cells[lvl]))
    ignite = last + 300

    # subtítulo: aparece cuando termina de encenderse el nombre
    sx = ox + GUT * U
    p.append(f'<g class="sub" style="animation-delay:{ignite:.0f}ms">'
             f'<text x="{sx:g}" y="{oy + (TOPU + ROWS + 2.7) * U:g}" font-family="{MONO}" font-size="21" '
             f'font-weight="700" fill="{t["role"]}">Daniel Montaño Arreola</text>'
             f'<text x="{sx:g}" y="{oy + (TOPU + ROWS + 4.9) * U:g}" font-family="{MONO}" font-size="15.5" '
             f'fill="{t["muted"]}">@Dan13l-M · Morelia, MX</text></g>')

    # Mochi, armado de abajo hacia arriba con los mismos cuadros del grafo
    mrnd = random.Random(424242)
    for r, row in enumerate(MOCHI):
        for c, ch in enumerate(row):
            if ch == ".":
                continue
            delay = 220 + (len(MOCHI) - r) * 34 + mrnd.random() * 170
            p.append(sq(mx + c * U, my + r * U, MOCHI_COLORS[ch], f' class="on" style="animation-delay:{delay:.0f}ms"'))
    # párpados: tapan la fila de arriba de cada ojo un instante
    lids = "".join(sq(mx + c * U, my + 7 * U, MOCHI_COLORS["E"]) for c in (5, 6, 9, 10))
    p.append(f'<g class="lid" opacity="0">{lids}</g>')

    # burbuja ¡HOLA!: debajo del grafo, a la izquierda de Mochi, con la colita hacia su boca
    word2 = "¡HOLA!"
    tw = sum(len(TINY[ch][0]) + 1 for ch in word2) - 1
    bw, bh, bp = tw + 6, 11, U / 2
    bx = mx - 0.3 * U - (bw + 2) * bp
    by = oy + (TOPU + ROWS + 0.8) * U
    grid: dict[tuple[int, int], str] = {}
    for y in range(bh):
        for x in range(bw):
            if x in (0, bw - 1) and y in (0, bh - 1):
                continue
            grid[(x, y)] = "ink" if (x in (0, bw - 1) or y in (0, bh - 1)) else "paper"
    grid.update({(bw - 1, 5): "paper", (bw - 1, 6): "paper", (bw, 4): "ink",
                 (bw, 5): "paper", (bw, 6): "ink", (bw + 1, 5): "ink"})
    cx = 3
    for ch in word2:
        g = TINY[ch]
        for gy, row in enumerate(g):
            for gx, b in enumerate(row):
                if b == "#":
                    grid[(cx + gx, 3 + gy)] = "ink"
        cx += len(g[0]) + 1
    paper_d = "".join(_px(bx + x * bp, by + y * bp, bp) for (x, y), k in grid.items() if k == "paper")
    ink_d = "".join(_px(bx + x * bp, by + y * bp, bp) for (x, y), k in grid.items() if k == "ink")
    p.append(f'<g class="bub" style="animation-delay:{ignite:.0f}ms">'
             f'<path fill="#e0f8d0" d="{paper_d}"/><path fill="#0f380f" d="{ink_d}"/></g>')

    # pie: frase y leyenda Menos/Más
    fy = oy + HU * U + 22
    p.append(label(PAD, fy, "Cada cuadrito es un día programando.", 12))
    lx = w - PAD - 5 * 14 - 28
    p.append(label(lx - 6, fy, "Menos", 11, "end"))
    for i in range(5):
        p.append(sq(lx + i * 14, fy - 9.5, cells[i]))
    p.append(label(lx + 5 * 14 + 2, fy, "Más", 11))

    style = (
        "<style>@media (prefers-reduced-motion:no-preference){"
        ".on{transform-box:fill-box;transform-origin:center;animation:pop .32s cubic-bezier(.22,1,.36,1) both}"
        ".sub{animation:fade .6s ease-out both}"
        ".bub{transform-box:fill-box;transform-origin:right center;animation:pop .35s cubic-bezier(.22,1,.36,1) both}"
        f".lid{{animation:blink 3.4s steps(1) {ignite + 900:.0f}ms infinite}}"
        "@keyframes pop{0%{opacity:0;transform:scale(.3)}70%{opacity:1;transform:scale(1.15)}100%{opacity:1;transform:scale(1)}}"
        "@keyframes fade{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}"
        "@keyframes blink{0%{opacity:0}95%{opacity:1}100%{opacity:0}}}</style>"
    )
    title = "Grafo de contribuciones del que se enciende el nombre Daniel, con Mochi hecho de cuadritos saludando: ¡Hola!"
    return svg(w, h, "".join(p), title, style)


# ---------------------------------------------------------------- títulos de sección
def section(t: dict, label: str) -> str:
    w, h = 880, 40
    p = [f'<rect x="{2 + i * 13}" y="12" width="10" height="10" rx="2" fill="{t["cells"][i + 1]}"/>' for i in range(4)]
    p.append(pixel_text(label, 66, 7, 3, t["text"]))
    p.append(f'<rect x="0" y="{h - 2}" width="{w}" height="1" fill="{t["border"]}"/>')
    return svg(w, h, "".join(p), label.capitalize())


# ---------------------------------------------------------------- encabezados de misión
def quest(t: dict, title: str, rarity_key: str, rarity: str) -> str:
    w, h = 420, 44
    color = t["rarity"][rarity_key]
    p = [pixel_text(title, 2, 14, 3, t["text"])]
    cw = text_width(rarity, 2) + 20
    cx = w - 2 - cw
    p.append(f'<rect x="{cx:g}" y="9.5" width="{cw:g}" height="25" rx="12.5" fill="{color}" '
             f'fill-opacity=".13" stroke="{color}" stroke-opacity=".6"/>')
    p.append(pixel_text(rarity, cx + 10, 15, 2, color))
    return svg(w, h, "".join(p), f"{title.capitalize()}, misión {rarity.strip('★● ').lower()}")


# ---------------------------------------------------------------- colaborar
def collab(t: dict) -> str:
    w, h = 880, 96
    p = [
        '<defs><linearGradient id="g" x1="0" y1="0" x2=".35" y2="1">'
        '<stop offset="0" stop-color="#123d10"/><stop offset=".55" stop-color="#0f380f"/></linearGradient></defs>',
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="url(#g)" stroke="#306230" stroke-width="2"/>',
        pixel_text("¿QUIERES COLABORAR?", 40, 34, 4, "#e0f8d0"),
    ]
    for r, row in enumerate(MOCHI):  # Mochi chiquito en la esquina
        for c, ch in enumerate(row):
            if ch != ".":
                p.append(f'<rect x="{w - 40 - 64 + c * 4}" y="{20 + r * 4}" width="4" height="4" fill="{MOCHI_COLORS[ch]}"/>')
    return svg(w, h, "".join(p), "¿Quieres colaborar? Mándame un correo")


SECTIONS = {"misiones": "MISIONES", "inventario": "INVENTARIO", "logros": "LOGROS"}
QUESTS = {
    "mochi": ("MOCHI", "leg", "★ LEGENDARIA"),
    "todofit": ("TODO FIT PLUS", "epi", "ÉPICA"),
    "edumaestro": ("EDUMAESTRO", "rar", "RARA"),
    "opensource": ("OPEN SOURCE", "cur", "● EN CURSO"),
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        files = {f"banner-{mode}.svg": banner(t), f"colaborar-{mode}.svg": collab(t)}
        for key, label in SECTIONS.items():
            files[f"sec-{key}-{mode}.svg"] = section(t, label)
        for key, (title, rk, rarity) in QUESTS.items():
            files[f"quest-{key}-{mode}.svg"] = quest(t, title, rk, rarity)
        for name, body in files.items():
            (OUT / name).write_text(body, encoding="utf-8")
            print("escrito", name)


if __name__ == "__main__":
    main()
