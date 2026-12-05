import os
from brandlib import *

OUT = os.environ.get("LX_OUT", "out") + "/logo"
os.makedirs(OUT, exist_ok=True)

WORD = "luctronics"
WFONT = "InterDisplay-Bold.otf"
TRACK = -0.025
DESC = "CONTROLE · MONITORAMENTO · GESTÃO"


def knockout_tile(color, x=0, y=0, s=1.0, mid="m"):
    """Bloco de 1 cor com o símbolo vazado (para versões monocromáticas)."""
    return (f'<defs><mask id="{mid}"><rect width="64" height="64" fill="#fff"/>{symbol_group("#000")}</mask></defs>'
            f'<g transform="translate({x} {y}) scale({s})"><rect width="64" height="64" rx="14" fill="{color}" mask="url(#{mid})"/></g>')


def horizontal(tile_svg, text_color, desc=False):
    size = 56
    d, w, (x0, y0, x1, y1) = text_path(WORD, size, WFONT, TRACK)
    h_text = y1 - y0  # topo do "l" até baseline (sem descendentes)
    gap = 18
    tx = 64 + gap - x0
    ty = 32 - (y0 + y1) / 2  # centraliza no bloco
    body = tile_svg + f'<path transform="translate({tx:.2f} {ty:.2f})" d="{d}" fill="{text_color}"/>'
    W = 64 + gap + (x1 - x0)
    H = 64
    if desc:
        dd, dw, (a0, b0, a1, b1) = text_path(DESC, 11.2, "Inter-SemiBold.otf", 0.16)
        # ajusta largura do descritor à largura da palavra
        k = (x1 - x0) / (a1 - a0)
        body += (f'<path transform="translate({64 + gap:.2f} {ty + y1 + 22:.2f}) scale({k:.4f}) translate({-a0:.2f} 0)" '
                 f'd="{dd}" fill="{text_color}" opacity=".62"/>')
        H = 64 + 22
        # descritor fica abaixo: recentraliza palavra no topo
    return W, H, body


def vertical(tile_svg_fn, text_color):
    size = 44
    d, w, (x0, y0, x1, y1) = text_path(WORD, size, WFONT, TRACK)
    tw = x1 - x0
    W = max(tw, 96)
    tile = tile_svg_fn((W - 96) / 2, 0, 1.5)
    ty = 96 + 22 - y0
    body = tile + f'<path transform="translate({(W - tw) / 2 - x0:.2f} {ty:.2f})" d="{d}" fill="{text_color}"/>'
    return W, ty + y1, body


def pad(W, H, body, p, bg=None, title="Luctronics"):
    return svg(round(W + 2 * p, 2), round(H + 2 * p, 2), f'<g transform="translate({p} {p})">{body}</g>', bg, title)


files = {}
P = 8
# Horizontal
W, H, b = horizontal(symbol_tile(), NAVY)
files["luctronics-horizontal.svg"] = pad(W, H, b, P)
W, H, b = horizontal(symbol_tile(), "#FFFFFF")
files["luctronics-horizontal-negativo.svg"] = pad(W, H, b, P)
W, H, b = horizontal(knockout_tile(NAVY), NAVY)
files["luctronics-horizontal-mono-escuro.svg"] = pad(W, H, b, P)
W, H, b = horizontal(knockout_tile("#FFFFFF"), "#FFFFFF")
files["luctronics-horizontal-mono-branco.svg"] = pad(W, H, b, P)
W, H, b = horizontal(symbol_tile(), NAVY, desc=True)
files["luctronics-horizontal-descritor.svg"] = pad(W, H, b, P)
W, H, b = horizontal(symbol_tile(), "#FFFFFF", desc=True)
files["luctronics-horizontal-descritor-negativo.svg"] = pad(W, H, b, P)
# Vertical
W, H, b = vertical(lambda x, y, s: symbol_tile(x=x, y=y, s=s), NAVY)
files["luctronics-vertical.svg"] = pad(W, H, b, P)
W, H, b = vertical(lambda x, y, s: symbol_tile(x=x, y=y, s=s), "#FFFFFF")
files["luctronics-vertical-negativo.svg"] = pad(W, H, b, P)
# Símbolo
files["simbolo.svg"] = svg(64, 64, symbol_tile())
files["simbolo-escuro.svg"] = svg(64, 64, symbol_tile(bg=NAVY))
files["simbolo-branco.svg"] = svg(64, 64, symbol_tile(bg="#FFFFFF", fg=BLUE))
files["simbolo-mono-escuro.svg"] = svg(64, 64, knockout_tile(NAVY))
files["simbolo-traco-azul.svg"] = svg(64, 64, symbol_group(BLUE))
files["simbolo-traco-escuro.svg"] = svg(64, 64, symbol_group(NAVY))
files["simbolo-traco-branco.svg"] = svg(64, 64, symbol_group("#FFFFFF"))
files["simbolo-online.svg"] = svg(64, 64, symbol_tile(via_fill=GREEN))
# Wordmark só
d, w, (x0, y0, x1, y1) = text_path(WORD, 56, WFONT, TRACK)
files["wordmark.svg"] = pad(x1 - x0, y1 - y0, f'<path transform="translate({-x0:.2f} {-y0:.2f})" d="{d}" fill="{NAVY}"/>', 4)
files["wordmark-branco.svg"] = pad(x1 - x0, y1 - y0, f'<path transform="translate({-x0:.2f} {-y0:.2f})" d="{d}" fill="#FFFFFF"/>', 4)
# Favicon (cantos um pouco maiores em tamanhos pequenos)
files["favicon.svg"] = svg(64, 64, symbol_tile(rx=16, bold=True))

for k, v in files.items():
    open(os.path.join(OUT, k), "w").write(v)
print("\n".join(files))
