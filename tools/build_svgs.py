"""Genera los SVG pixel-art del perfil (claro y oscuro).

Sin dependencias: solo la biblioteca estándar. Las letras se dibujan con
cuadritos (una fuente 5x7 propia), así GitHub no necesita cargar ninguna
fuente externa. Uso:  python tools/build_svgs.py  (escribe en assets/)
"""

from __future__ import annotations

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- fuente 5x7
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
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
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
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000"] * 7,
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ",": ["00000", "00000", "00000", "00000", "01100", "00100", "01000"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "_": ["00000", "00000", "00000", "00000", "00000", "00000", "11111"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "#": ["01010", "01010", "11111", "01010", "11111", "01010", "01010"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
    "·": ["00000", "00000", "00000", "01100", "01100", "00000", "00000"],
    "▸": ["01000", "01100", "01110", "01111", "01110", "01100", "01000"],
    "▶": ["10000", "11000", "11100", "11110", "11100", "11000", "10000"],
    "★": ["00100", "00100", "11111", "01110", "01110", "11011", "10001"],
    "♥": ["00000", "01010", "11111", "11111", "01110", "00100", "00000"],
}
# Acentos: letra base + marca encima (filas -2 y -1).
ACCENTS = {"Á": ("A", "acute"), "É": ("E", "acute"), "Í": ("I", "acute"),
           "Ó": ("O", "acute"), "Ú": ("U", "acute"), "Ñ": ("N", "tilde")}
MARK = {"acute": ["00010", "00100"], "tilde": ["01101", "10110"]}


def glyph(ch: str) -> list[tuple[int, int]]:
    ch = ch.upper()
    mark = None
    if ch in ACCENTS:
        ch, kind = ACCENTS[ch]
        mark = MARK[kind]
    rows = F.get(ch, F[" "])
    pts = [(x, y) for y, row in enumerate(rows) for x, b in enumerate(row) if b == "1"]
    if mark:
        pts += [(x, y - 2) for y, row in enumerate(mark) for x, b in enumerate(row) if b == "1"]
    return pts


def text_width(s: str, px: int) -> int:
    return len(s) * 6 * px - px


def pixel_text(s: str, x: float, y: float, px: int, fill: str, cls: str = "") -> str:
    """Texto pixel como un solo <path>; y es la parte de arriba de la letra."""
    d = []
    for i, ch in enumerate(s):
        ox = x + i * 6 * px
        for gx, gy in glyph(ch):
            d.append(f"M{ox + gx * px:g} {y + gy * px:g}h{px}v{px}h-{px}z")
    c = f' class="{cls}"' if cls else ""
    return f'<path{c} fill="{fill}" d="{"".join(d)}"/>'


# ---------------------------------------------------------------- Mochi
# 16x14. 0 vacío, o contorno, b cuerpo, s sombra, e ojo, k chapeo, l hoja, L hoja oscura
MOCHI = [
    "........lL......",
    ".......lLl......",
    ".....oooooo.....",
    "...oobbbbbboo...",
    "..obbbbbbbbbbo..",
    ".obbbbbbbbbbbbo.",
    ".obbbebbbbebbbo.",
    "obbbbebbbbebbbbo",
    "obkkbbbbbbbbkkbo",
    "obbbbbboobbbbbbo",
    "obbbbbbbbbbbbbbo",
    ".osbbbbbbbbbbso.",
    "..ossssssssssso.",
    "...oooooooooo...",
]


# Dan en pixel art, sacado de su foto de perfil: sudadera café con franjas
# crema y azul marino, mochila, jeans y tenis de suela blanca. 18x35.
# o contorno, h pelo, s piel, e ojos, m boca, S sombra de piel, c sudadera,
# C sombra de sudadera, k tirantes/tenis, w franja clara, n franja oscura,
# p celular, j jeans, J sombra de jeans, W suela
DAN = [
    "......oooooo......",
    ".....ohhhhhho.....",
    "....ohhhhhhhho....",
    "....ohhhhhhhho....",
    "....ohhsshssho....",
    "....osssssssso....",
    "....oSesssseSo....",
    "....oSssssssSo....",
    "....oSssssssSo....",
    ".....oSsmmsSo.....",
    "......oSSSSo......",
    "....ooccSSccoo....",
    "..ooccccccccccoo..",
    ".occckcccccckccco.",
    ".occkwwwwwwwwkcco.",
    ".occknnnnnnnnkcco.",
    ".occknnnnnnnnkcco.",
    ".occkcccccccckcco.",
    ".occcccccccccccco.",
    ".occcccsppsccccco.",
    ".oCccccssssccccCo.",
    "..oCCCCCCCCCCCCo..",
    "...ojjjjjjjjjjo...",
    "...ojjjjjjjjjjo...",
    "...ojjjjJJjjjjo...",
    "...ojjjjoojjjjo...",
    "...ojjjjoojjjjo...",
    "...ojjjo..ojjjo...",
    "...ojjjo..ojjjo...",
    "...ojjJo..oJjjo...",
    "...ojjJo..oJjjo...",
    "...ojjjo..ojjjo...",
    "..okkkko..okkkko..",
    "..oWWWWo..oWWWWo..",
    "...oooo....oooo...",
]
assert all(len(r) == 18 for r in DAN), [len(r) for r in DAN]


def sprite(rows: list[str], x: float, y: float, px: int, pal: dict[str, str]) -> str:
    out = []
    for key, color in pal.items():
        d = "".join(
            f"M{x + cx * px:g} {y + cy * px:g}h{px}v{px}h-{px}z"
            for cy, row in enumerate(rows)
            for cx, c in enumerate(row)
            if c == key
        )
        if d:
            out.append(f'<path fill="{color}" d="{d}"/>')
    return "".join(out)


# ---------------------------------------------------------------- temas
THEMES = {
    "dark": {
        "body": "#1d2b1f", "body_edge": "#0f1a10", "bezel": "#2b2b33",
        "screen": "#0f380f", "ink": "#9bbc0f", "ink2": "#8bac0f", "ink3": "#306230",
        "scan": "#0a2a0a", "led": "#e5484d", "btn": "#a4133c", "pad": "#3a4a3c",
        "label": "#7fc98f", "gold": "#ffd75e", "head": "#a8e6b0", "rule": "#306230",
        "mochi": {"o": "#0f1a10", "b": "#e8f5d0", "s": "#b8d49a", "e": "#0f1a10",
                  "k": "#f2a7b4", "l": "#58a05c", "L": "#306230"},
        "dan": {"o": "#051a05", "h": "#1d2b1f", "s": "#e8f5d0", "S": "#b8d49a", "e": "#051a05",
                "m": "#58a05c", "c": "#8bac0f", "C": "#58a05c", "k": "#1d2b1f", "w": "#e8f5d0",
                "n": "#306230", "p": "#1d2b1f", "j": "#306230", "J": "#1d2b1f", "W": "#e8f5d0"},
    },
    "light": {
        "body": "#d9dccb", "body_edge": "#b9bca8", "bezel": "#6d7263",
        "screen": "#9bbc0f", "ink": "#0f380f", "ink2": "#306230", "ink3": "#8bac0f",
        "scan": "#8bac0f", "led": "#e5484d", "btn": "#a4133c", "pad": "#2b2b33",
        "label": "#4a55a8", "gold": "#b8860b", "head": "#306230", "rule": "#8bac0f",
        "mochi": {"o": "#0f380f", "b": "#f4fae4", "s": "#cfe08a", "e": "#0f380f",
                  "k": "#e88a9c", "l": "#306230", "L": "#0f380f"},
        "dan": {"o": "#0f380f", "h": "#0f380f", "s": "#f4fae4", "S": "#cfe08a", "e": "#0f380f",
                "m": "#58a05c", "c": "#58a05c", "C": "#306230", "k": "#0f380f", "w": "#f4fae4",
                "n": "#0f380f", "p": "#0f380f", "j": "#306230", "J": "#0f380f", "W": "#f4fae4"},
    },
}

MOTION = (
    "<style>@media (prefers-reduced-motion: no-preference){"
    ".blink{animation:b 1.1s steps(1) infinite}"
    ".bob{animation:m 1.6s steps(2) infinite}"
    "@keyframes b{50%{opacity:0}}"
    "@keyframes m{50%{transform:translateY(-4px)}}}</style>"
)


def svg(w: int, h: int, body: str, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{MOTION}{body}</svg>\n"
    )


def banner(t: dict) -> str:
    # Diseño simétrico: zona izquierda (cruceta) y derecha (botones) del mismo ancho,
    # sin texto de 1px ni scanlines, para que se lea bien al encogerse en el celular.
    w, h = 880, 260
    sx, sy, sw, sh = 176, 32, 528, 196          # pantalla
    bx0, bx1 = sx - 20, sx + sw + 20            # bisel 156..724
    left_c = (4 + bx0) // 2                     # centro de la zona izquierda
    right_c = (bx1 + w - 4) // 2                # centro de la zona derecha
    soft = ' shape-rendering="geometricPrecision"'
    p = []
    # carcasa horizontal
    p.append(f'<rect{soft} x="4" y="4" width="{w-8}" height="{h-8}" rx="24" fill="{t["body"]}" stroke="{t["body_edge"]}" stroke-width="4"/>')
    # bisel + pantalla
    p.append(f'<rect{soft} x="{bx0}" y="{sy-16}" width="{bx1-bx0}" height="{sh+32}" rx="14" fill="{t["bezel"]}"/>')
    p.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="{t["screen"]}"/>')
    # LED
    p.append(f'<rect class="blink" x="{bx0+6}" y="{sy+8}" width="8" height="8" fill="{t["led"]}"/>')
    # contenido de pantalla
    tx = sx + 24
    p.append(pixel_text("DANIEL MONTAÑO", tx, sy + 28, 4, t["ink"]))
    p.append(pixel_text("BACKEND PYTHON", tx, sy + 80, 2, t["ink2"]))
    p.append(pixel_text("APPS FLUTTER", tx, sy + 100, 2, t["ink2"]))
    p.append(pixel_text("LLMS EN PRODUCTOS REALES", tx, sy + 120, 2, t["ink2"]))
    p.append(pixel_text("MORELIA, MX", tx, sy + 140, 2, t["ink2"]))
    p.append(pixel_text("▶ PRESS START", tx, sy + 168, 2, t["ink"], "blink"))
    # Dan y Mochi, con los pies en la misma línea
    floor = sy + sh - 16
    dan_x = sx + sw - 24 - 64 - 8 - 72
    p.append(sprite(DAN, dan_x, floor - 35 * 4, 4, t["dan"]))
    p.append(f'<g class="bob">{sprite(MOCHI, dan_x + 72 + 8, floor - 14 * 4, 4, t["mochi"])}</g>')
    # cruceta, centrada en su zona
    cx, cy = left_c, h // 2
    p.append(f'<path fill="{t["pad"]}" d="M{cx-12} {cy-36}h24v24h24v24h-24v24h-24v-24h-24v-24h24z"/>')
    # botones A/B, centrados en su zona y lejos del bisel
    for bx, by, lab in ((right_c + 24, 92, "A"), (right_c - 24, 124, "B")):
        p.append(f'<circle{soft} cx="{bx}" cy="{by}" r="18" fill="{t["btn"]}"/>')
        p.append(pixel_text(lab, bx - 5, by + 24, 2, t["label"]))
    # rótulo, centrado bajo los botones
    for txt, y in (("DAN BOY", 184), ("MATCHA", 206)):
        p.append(pixel_text(txt, right_c - text_width(txt, 2) // 2, y, 2, t["label"]))
    return svg(w, h, "".join(p), "Daniel Montaño en pixel art junto a Mochi · Backend Python y apps Flutter")


def section(t: dict, label: str) -> str:
    w, h = 880, 44
    p = [pixel_text("▸ " + label, 2, 12, 3, t["head"])]
    x0 = text_width("▸ " + label, 3) + 18
    p.append(f'<rect x="{x0}" y="22" width="{w-x0-2}" height="3" fill="{t["rule"]}"/>')
    for i in range(0, w - x0 - 2, 24):
        p.append(f'<rect x="{x0+i}" y="28" width="12" height="3" fill="{t["rule"]}" opacity=".5"/>')
    return svg(w, h, "".join(p), label.title())


def quest(t: dict, rarity: str, title: str, status: str, color: str) -> str:
    w, h = 420, 86
    p = [f'<rect x="2" y="2" width="{w-4}" height="{h-4}" fill="none" stroke="{t["rule"]}" stroke-width="3"/>',
         f'<rect x="2" y="2" width="8" height="{h-4}" fill="{color}"/>',
         pixel_text("★ " + rarity, 22, 14, 2, color),
         pixel_text(status, w - 16 - text_width(status, 2), 14, 2, t["ink2"] if t is THEMES["light"] else t["label"]),
         pixel_text(title, 22, 42, 4, t["head"])]
    return svg(w, h, "".join(p), f"{title}, misión {rarity.lower()}, {status.lower()}")


def footer(t: dict) -> str:
    w, h = 880, 60
    p = [pixel_text("▶ PRESS START", 2, 22, 3, t["head"], "blink"),
         pixel_text("ABIERTO A COLABORAR EN OPEN SOURCE", 300, 26, 2, t["ink2"] if t is THEMES["light"] else t["label"]),
         f'<g class="bob">{sprite(MOCHI, 820, 6, 3, t["mochi"])}</g>']
    return svg(w, h, "".join(p), "Press start: abierto a colaborar en open source")


RARITY = {
    "dark": {"leg": "#ffd75e", "epi": "#b388ff", "rar": "#54c5f8", "side": "#7fc98f"},
    "light": {"leg": "#b8860b", "epi": "#6a3fc4", "rar": "#1f6fb2", "side": "#347658"},
}

SECTIONS = {
    "ficha": "FICHA DEL PERSONAJE",
    "misiones": "REGISTRO DE MISIONES",
    "inventario": "INVENTARIO",
    "logros": "LOGROS DESBLOQUEADOS",
    "mapa": "MAPA DE AVENTURA",
}

QUESTS = {
    "mochi": ("leg", "LEGENDARIA", "MOCHI", "EN CURSO"),
    "todofit": ("epi", "ÉPICA", "TODO-FIT PLUS", "BACKEND EN VIVO"),
    "edumaestro": ("rar", "RARA", "EDUMAESTRO", "EN CURSO"),
    "opensource": ("side", "SIDE QUEST", "OPEN SOURCE", "2 PRS ABIERTOS"),
}


def avatar(t: dict) -> str:
    """Retrato cuadrado: Dan y Mochi en la pantalla matcha, para usar como foto de perfil."""
    w = h = 240
    p = [f'<rect width="{w}" height="{h}" fill="{t["screen"]}"/>',
         f'<rect x="0" y="206" width="{w}" height="34" fill="{t["ink3"]}" opacity=".6"/>',
         sprite(DAN, 48, 30, 5, t["dan"]),
         sprite(MOCHI, 150, 136, 5, t["mochi"])]
    return svg(w, h, "".join(p), "Daniel Montaño en pixel art junto a Mochi")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        files = {f"banner-{mode}.svg": banner(t), f"footer-{mode}.svg": footer(t),
                 f"avatar-{mode}.svg": avatar(t)}
        for key, label in SECTIONS.items():
            files[f"sec-{key}-{mode}.svg"] = section(t, label)
        for key, (r, rarity, title, status) in QUESTS.items():
            files[f"quest-{key}-{mode}.svg"] = quest(t, rarity, title, status, RARITY[mode][r])
        for name, content in files.items():
            (OUT / name).write_text(content, encoding="utf-8", newline="\n")
    print(f"listo: {len(list(OUT.glob('*.svg')))} SVG en {OUT}")


if __name__ == "__main__":
    main()
