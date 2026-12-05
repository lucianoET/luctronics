"""Imagens de marca: padrão de trilhas, OG, GitHub, LinkedIn, Instagram, avatar, assinatura de e-mail."""
import os, random
from brandlib import *
from render import render_html

ROOT = os.environ.get("LX_OUT", "out")
OUT = ROOT + "/imagens"
os.makedirs(OUT, exist_ok=True)
LOGO = ROOT + "/logo"


def trace_pattern(w, h, seed=7, color="#7EB5FF", op=0.14, step=40, n=None):
    """Trilhas de circuito: segmentos retos + curvas de 45°, terminando em vias."""
    rnd = random.Random(seed)
    n = n or int(w * h / 9000)
    out = []
    for _ in range(n):
        x = rnd.randrange(0, w // step + 1) * step
        y = rnd.randrange(0, h // step + 1) * step
        pts = [(x, y)]
        d = rnd.choice([(1, 0), (0, 1), (-1, 0), (0, -1)])
        for _ in range(rnd.randint(2, 4)):
            L = rnd.randint(1, 4) * step
            x, y = x + d[0] * L, y + d[1] * L
            pts.append((x, y))
            # curva de 45°
            if d[0] == 0:
                nd = (rnd.choice([-1, 1]), d[1])
            else:
                nd = (d[0], rnd.choice([-1, 1]))
            x, y = x + nd[0] * step / 2, y + nd[1] * step / 2
            pts.append((x, y))
            d = (nd[0], 0) if d[0] == 0 else (0, nd[1])
        p = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
        out.append(f'<path d="{p}"/>')
        ex, ey = pts[-1]
        out.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="5"/>')
        sx, sy = pts[0]
        out.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="3" fill="{color}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<g fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity="{op}">'
            + "".join(out) + "</g></svg>")


def inline(path):
    s = open(path).read()
    return s[s.index("<svg"):]


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}
.dark{background:radial-gradient(120% 120% at 85% 10%,#13265e 0%,#0A0F1E 55%);color:#fff}
.frame{position:relative;overflow:hidden}
.pat{position:absolute;inset:0}
.eyebrow{font:600 22px 'JetBrains Mono';letter-spacing:.08em;text-transform:uppercase;color:#00C48C;display:flex;align-items:center;gap:12px}
.eyebrow i{width:12px;height:12px;border-radius:50%;background:#00C48C;box-shadow:0 0 0 6px rgba(0,196,140,.18)}
h1{font-family:'Inter Display','Inter';font-weight:800;letter-spacing:-.03em;line-height:1.02}
h1 em{font-style:normal;color:#7EB5FF}
.sub{color:#C5CCE0}
.chips{display:flex;gap:12px;flex-wrap:wrap}
.chip{font:500 20px 'Inter';color:#C5CCE0;border:1.5px solid #2A3458;background:rgba(18,26,51,.7);padding:8px 16px;border-radius:999px}
.url{font:500 22px 'JetBrains Mono';color:#8A95B0}
.bar{position:absolute;left:0;top:0;right:0;height:6px;background:#0057FF}
"""


def page(w, h, body, extra_css=""):
    return f"<html><head><meta charset='utf-8'><style>{CSS}{extra_css}</style></head><body style='width:{w}px;height:{h}px'>{body}</body></html>"


def build(name, w, h, body, css=""):
    p = f"/tmp/img-{name}.html"
    open(p, "w").write(page(w, h, body, css))
    render_html(p, f"{OUT}/{name}.png", w, h)


logo_neg = inline(f"{LOGO}/luctronics-horizontal-negativo.svg")
logo_desc_neg = inline(f"{LOGO}/luctronics-horizontal-descritor-negativo.svg")
logo_pos = inline(f"{LOGO}/luctronics-horizontal.svg")
sym = inline(f"{LOGO}/simbolo.svg")

# padrão de trilhas reutilizável
for nm, (pw, ph) in {"padrao-trilhas-escuro": (1600, 900)}.items():
    open(f"{OUT}/{nm}.svg", "w").write(trace_pattern(pw, ph))
open(f"{OUT}/padrao-trilhas-claro.svg", "w").write(trace_pattern(1600, 900, color="#0057FF", op=0.08))


def hero(w, h, title_px, pad, logo_h, chips=True, seed=3):
    pat = trace_pattern(w, h, seed=seed)
    return f"""<div class="frame dark" style="width:{w}px;height:{h}px;padding:{pad}px;display:flex;flex-direction:column;justify-content:space-between">
<div class="pat">{pat}</div><div class="bar"></div>
<div style="position:relative;height:{logo_h}px">{logo_neg.replace('<svg', f'<svg style="height:{logo_h}px;width:auto"', 1)}</div>
<div style="position:relative">
 <div class="eyebrow" style="margin-bottom:18px;color:#7EB5FF"><i style="background:#7EB5FF;box-shadow:0 0 0 6px rgba(126,181,255,.18)"></i>luctronics.cmms</div>
 <h1 style="font-size:{title_px}px">Controle, monitoramento e gestão de <em>infraestrutura</em></h1>
 <p class="sub" style="font-size:{title_px*0.42:.0f}px;margin-top:18px">Soluções modulares e integradas para sistemas prediais, ativos e manutenção.</p>
</div>
<div style="position:relative;display:flex;justify-content:space-between;align-items:center">
 <span class="url">luctronics.com.br</span>
 {'<div class="chips"><span class="chip">Gestão da manutenção</span><span class="chip">Sensores IoT</span><span class="chip">Automação predial</span></div>' if chips else ''}
</div></div>"""


build("og-site-1200x630", 1200, 630, hero(1200, 630, 64, 64, 48))
build("github-social-preview-1280x640", 1280, 640, hero(1280, 640, 68, 68, 52, seed=5))

# LinkedIn banner (zona segura: avatar cobre o canto inferior esquerdo)
w, h = 1584, 396
build("linkedin-banner-1584x396", w, h, f"""<div class="frame dark" style="width:{w}px;height:{h}px">
<div class="pat">{trace_pattern(w, h, seed=11)}</div><div class="bar"></div>
<div style="position:absolute;right:90px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;text-align:right;width:900px">
 <h1 style="font-size:54px">Controle, monitoramento e<br>gestão de <em>infraestrutura</em></h1>
 <p class="sub" style="font-size:22px;margin-top:16px">Soluções modulares e integradas para sistemas prediais, ativos e manutenção</p>
 <span class="url" style="margin-top:20px">luctronics.com.br</span>
</div></div>""")

# Avatar (seguro para recorte circular)
w = h = 800
build("avatar-perfil-800", w, h, f"""<div style="width:800px;height:800px;background:#0057FF;display:flex;align-items:center;justify-content:center">
{inline(f"{LOGO}/simbolo.svg").replace('<svg', '<svg style="width:560px;height:560px"', 1)}</div>""")

# Post quadrado (Instagram / LinkedIn)
w = h = 1080
build("post-quadrado-1080", w, h, f"""<div class="frame dark" style="width:{w}px;height:{h}px;padding:90px;display:flex;flex-direction:column;justify-content:space-between">
<div class="pat">{trace_pattern(w, h, seed=21)}</div><div class="bar"></div>
<div style="position:relative">{logo_neg.replace('<svg', '<svg style="height:64px;width:auto"', 1)}</div>
<div style="position:relative">
 <div class="eyebrow" style="margin-bottom:26px;font-size:26px;color:#7EB5FF"><i style="background:#7EB5FF"></i>luctronics.cmms</div>
 <h1 style="font-size:92px">Gestão da manutenção com <em>rastreabilidade</em> e controle.</h1>
</div>
<div style="position:relative;display:flex;justify-content:space-between;align-items:center"><span class="url" style="font-size:28px">luctronics.com.br</span>
<span class="chip" style="font-size:24px">Agende uma demonstração</span></div></div>""")

# Story 1080x1920
w, h = 1080, 1920
build("story-1080x1920", w, h, f"""<div class="frame dark" style="width:{w}px;height:{h}px;padding:120px 90px;display:flex;flex-direction:column;justify-content:space-between">
<div class="pat">{trace_pattern(w, h, seed=31)}</div><div class="bar"></div>
<div style="position:relative">{logo_neg.replace('<svg', '<svg style="height:72px;width:auto"', 1)}</div>
<div style="position:relative">
 <div class="eyebrow" style="margin-bottom:30px;font-size:28px;color:#7EB5FF"><i style="background:#7EB5FF"></i>luctronics.cmms</div>
 <h1 style="font-size:104px">Controle, monitoramento e gestão de <em>infraestrutura</em></h1>
 <p class="sub" style="font-size:38px;margin-top:30px;line-height:1.35">Soluções modulares e integradas para sistemas prediais, ativos e manutenção.</p>
</div>
<div style="position:relative"><span class="chip" style="font-size:32px;padding:18px 30px">Agende uma demonstração → luctronics.com.br</span></div></div>""")

# Assinatura de e-mail 600x140 (fundo branco)
w, h = 600, 140
build("assinatura-email-600x140", w, h, f"""<div style="width:{w}px;height:{h}px;background:#fff;display:flex;align-items:center;gap:22px;padding:0 20px;border-left:5px solid #0057FF">
<div style="height:46px">{logo_pos.replace('<svg', '<svg style="height:46px;width:auto"', 1)}</div>
<div style="border-left:1px solid #DDE3F0;padding-left:20px;font-size:14px;color:#4A5578;line-height:1.55">
<b style="color:#0A0F1E;font-size:15px">Controle · monitoramento · gestão</b><br>luctronics.com.br<br><span style="font-family:'JetBrains Mono';font-size:13px">luctronics@gmail.com</span></div></div>""")

print(sorted(os.listdir(OUT)))
