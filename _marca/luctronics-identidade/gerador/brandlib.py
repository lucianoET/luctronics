"""Gerador de ativos da marca Luctronics (texto em curvas, sem depender de fonte)."""
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONTS = "/usr/share/fonts/opentype/inter/"

# ---------- Paleta ----------
BLUE = "#0057FF"      # Azul Sinal (primária, herdada do site)
BLUE_DEEP = "#003FCC"
NAVY = "#0A0F1E"      # Noite (fundo escuro / texto)
NAVY2 = "#1A2240"     # Grafite azulado
SLATE = "#4A5578"
MIST = "#8A95B0"
ICE = "#EEF3FF"
CLOUD = "#F4F6FB"
GREEN = "#00C48C"     # Verde Online (status OK)
AMBER = "#F59E0B"     # Âmbar Alerta
RED = "#EF4444"

# ---------- Símbolo ----------
# Grade 64x64. "L" desenhado como trilha de circuito impresso (curva de 45°)
# terminando numa via/nó de sensor.
SYMBOL_STROKE = 5.5
SYMBOL_PATH = "M17.7 15V38L24.7 45H35.7"
VIA = (42.2, 45, 4.9, 3.6)  # cx, cy, r, stroke


import os as _os
VARIANT = _os.environ.get("LX_SIMBOLO", "B")  # B = refinado (45° + via) · A = v0.1 (degrau + nó)
V01_PATH = "M8.408 25.157 L8.431 25.312 L8.469 25.464 L8.522 25.612 L8.589 25.754 L8.67 25.889 L8.763 26.015 L8.869 26.131 L8.985 26.237 L9.111 26.33 L9.246 26.411 L9.388 26.478 L9.536 26.531 L9.688 26.569 L9.843 26.592 L10 26.6 L18 26.6 L18.157 26.592 L18.312 26.569 L18.464 26.531 L18.612 26.478 L18.754 26.411 L18.889 26.33 L19.015 26.237 L19.131 26.131 L19.237 26.015 L19.33 25.889 L19.411 25.754 L19.478 25.612 L19.531 25.464 L19.569 25.312 L19.592 25.157 L19.6 25 L19.6 18.6 L21 18.6 L21.157 18.592 L21.312 18.569 L21.464 18.531 L21.612 18.478 L21.754 18.411 L21.889 18.33 L21.987 18.257 L21.999 18.283 L22.042 18.367 L22.089 18.45 L22.137 18.531 L22.189 18.611 L22.243 18.689 L22.299 18.765 L22.358 18.84 L22.42 18.912 L22.483 18.982 L22.549 19.051 L22.618 19.117 L22.688 19.18 L22.76 19.242 L22.835 19.301 L22.911 19.357 L22.989 19.411 L23.069 19.463 L23.15 19.511 L23.233 19.558 L23.317 19.601 L23.403 19.642 L23.49 19.679 L23.578 19.714 L23.668 19.746 L23.758 19.775 L23.849 19.801 L23.941 19.824 L24.034 19.844 L24.128 19.861 L24.221 19.875 L24.316 19.886 L24.41 19.894 L24.505 19.898 L24.6 19.9 L24.695 19.898 L24.79 19.894 L24.884 19.886 L24.979 19.875 L25.072 19.861 L25.166 19.844 L25.259 19.824 L25.351 19.801 L25.442 19.775 L25.532 19.746 L25.622 19.714 L25.71 19.679 L25.797 19.642 L25.883 19.601 L25.967 19.558 L26.05 19.511 L26.131 19.463 L26.211 19.411 L26.289 19.357 L26.365 19.301 L26.44 19.242 L26.512 19.18 L26.582 19.117 L26.651 19.051 L26.717 18.982 L26.78 18.912 L26.842 18.84 L26.901 18.765 L26.957 18.689 L27.011 18.611 L27.063 18.531 L27.111 18.45 L27.158 18.367 L27.201 18.283 L27.242 18.197 L27.279 18.11 L27.314 18.022 L27.346 17.932 L27.375 17.842 L27.401 17.751 L27.424 17.659 L27.444 17.566 L27.461 17.472 L27.475 17.379 L27.486 17.284 L27.494 17.19 L27.498 17.095 L27.5 17 L27.498 16.905 L27.494 16.81 L27.486 16.716 L27.475 16.621 L27.461 16.528 L27.444 16.434 L27.424 16.341 L27.401 16.249 L27.375 16.158 L27.346 16.068 L27.314 15.978 L27.279 15.89 L27.242 15.803 L27.201 15.717 L27.158 15.633 L27.111 15.55 L27.063 15.469 L27.011 15.389 L26.957 15.311 L26.901 15.235 L26.842 15.16 L26.78 15.088 L26.717 15.018 L26.651 14.949 L26.582 14.883 L26.512 14.82 L26.44 14.758 L26.365 14.699 L26.289 14.643 L26.211 14.589 L26.131 14.537 L26.05 14.489 L25.967 14.442 L25.883 14.399 L25.797 14.358 L25.71 14.321 L25.622 14.286 L25.532 14.254 L25.442 14.225 L25.351 14.199 L25.259 14.176 L25.166 14.156 L25.072 14.139 L24.979 14.125 L24.884 14.114 L24.79 14.106 L24.695 14.102 L24.6 14.1 L24.505 14.102 L24.41 14.106 L24.316 14.114 L24.221 14.125 L24.128 14.139 L24.034 14.156 L23.941 14.176 L23.849 14.199 L23.758 14.225 L23.668 14.254 L23.578 14.286 L23.49 14.321 L23.403 14.358 L23.317 14.399 L23.233 14.442 L23.15 14.489 L23.069 14.537 L22.989 14.589 L22.911 14.643 L22.835 14.699 L22.76 14.758 L22.688 14.82 L22.618 14.883 L22.549 14.949 L22.483 15.018 L22.42 15.088 L22.358 15.16 L22.299 15.235 L22.243 15.311 L22.189 15.389 L22.137 15.469 L22.089 15.55 L22.042 15.633 L21.999 15.717 L21.987 15.743 L21.889 15.67 L21.754 15.589 L21.612 15.522 L21.464 15.469 L21.312 15.431 L21.157 15.408 L21 15.4 L18 15.4 L17.843 15.408 L17.688 15.431 L17.536 15.469 L17.388 15.522 L17.246 15.589 L17.111 15.67 L16.985 15.763 L16.869 15.869 L16.763 15.985 L16.67 16.111 L16.589 16.246 L16.522 16.388 L16.469 16.536 L16.431 16.688 L16.408 16.843 L16.4 17 L16.4 23.4 L11.6 23.4 L11.6 7 L11.592 6.843 L11.569 6.688 L11.531 6.536 L11.478 6.388 L11.411 6.246 L11.33 6.111 L11.237 5.985 L11.131 5.869 L11.015 5.763 L10.889 5.67 L10.754 5.589 L10.612 5.522 L10.464 5.469 L10.312 5.431 L10.157 5.408 L10 5.4 L9.843 5.408 L9.688 5.431 L9.536 5.469 L9.388 5.522 L9.246 5.589 L9.111 5.67 L8.985 5.763 L8.869 5.869 L8.763 5.985 L8.67 6.111 L8.589 6.246 L8.522 6.388 L8.469 6.536 L8.431 6.688 L8.408 6.843 L8.4 7 L8.4 25Z"


def symbol_group(fg="#fff", via_fill="none", x=0, y=0, s=1.0, bold=False):
    if VARIANT == "A":
        return (f'<g transform="translate({x} {y}) scale({s})"><path transform="scale(2)" fill="{fg}" '
                f'fill-rule="evenodd" d="{V01_PATH}"/></g>')
    cx, cy, r, sw = VIA
    path, stw = SYMBOL_PATH, SYMBOL_STROKE
    if bold:  # versão de tamanhos pequenos (favicon <= 48px)
        path, stw, cx, cy, r, sw = "M18 14V37.5L25 44.5H33.5", 8, 41.5, 44.5, 5.6, 5
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="{path}" fill="none" stroke="{fg}" stroke-width="{stw}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{via_fill}" stroke="{fg}" stroke-width="{sw}"/></g>')


def symbol_tile(bg=BLUE, fg="#fff", x=0, y=0, s=1.0, rx=14, via_fill="none", bold=False):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect width="64" height="64" rx="{rx}" fill="{bg}"/>'
            + symbol_group(fg, via_fill, bold=bold) + '</g>')


# ---------- Texto em curvas ----------
_cache = {}


def _font(name):
    if name not in _cache:
        path = FONTS + name
        blob = hb.Blob.from_file_path(path)
        face = hb.Face(blob)
        _cache[name] = (TTFont(path), hb.Font(face), face.upem)
    return _cache[name]


def text_path(text, size, font="InterDisplay-Bold.otf", tracking=0.0, x=0, y=0):
    """Retorna (d, largura, (xmin,ymin,xmax,ymax)) com baseline em y."""
    tt, hfont, upem = _font(font)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hfont, buf, {"kern": True, "liga": True})
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    sc = size / upem
    pen = SVGPathPen(gs)
    bp = BoundsPen(gs)
    cur = 0
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        g = order[info.codepoint]
        t = (sc, 0, 0, -sc, x + (cur + pos.x_offset) * sc, y - pos.y_offset * sc)
        gs[g].draw(TransformPen(pen, t))
        gs[g].draw(TransformPen(bp, t))
        cur += pos.x_advance + (tracking * upem if i < n - 1 else 0)
    return pen.getCommands(), cur * sc, bp.bounds


def svg(w, h, body, bg=None, title="Luctronics"):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{b}{body}</svg>\n')
