"""Manual de marca Luctronics v1.0 — HTML A4 paisagem -> PDF (Chrome)."""
import os, json
from brandlib import *
from render import pdf, render_html
from gen_images import trace_pattern, inline

R = os.path.abspath(os.environ.get("LX_OUT", "out"))
L = R + "/logo"
OUT = R + "/manual"
os.makedirs(OUT, exist_ok=True)
ICONS = json.load(open(R + "/icones/icones.json"))


def logo(name, h, extra=""):
    return inline(f"{L}/{name}").replace("<svg", f'<svg style="height:{h}px;width:auto;{extra}"', 1)


def ico(k, size=28, color="currentColor"):
    d = ICONS[k]["d"]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.75" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></svg>')


CSS = """
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter',sans-serif;color:#1A2240;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:297mm;height:210mm;padding:16mm 18mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}
.pg.dark{background:#0A0F1E;color:#F4F6FB}
.hd{display:flex;justify-content:space-between;align-items:baseline;font:500 8pt 'JetBrains Mono';color:#8A95B0;letter-spacing:.06em;text-transform:uppercase;margin-bottom:10mm}
.n{color:#0057FF}
h1{font-family:'Inter Display','Inter';font-weight:800;letter-spacing:-.03em;font-size:34pt;line-height:1.05;margin-bottom:5mm}
h2{font-family:'Inter Display','Inter';font-weight:700;letter-spacing:-.02em;font-size:15pt;margin-bottom:3mm}
p,li{font-size:10.5pt;line-height:1.55;color:#4A5578}
.dark p,.dark li{color:#C5CCE0}
.lead{font-size:12.5pt;line-height:1.5;max-width:150mm}
.grid{display:grid;gap:7mm}
.card{border:1px solid #DDE3F0;border-radius:4mm;padding:7mm;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:4mm}
.cap{font:500 7.5pt 'JetBrains Mono';color:#8A95B0;letter-spacing:.04em}
.mono{font-family:'JetBrains Mono'}
.sw{border-radius:3mm;height:30mm;padding:4mm;display:flex;flex-direction:column;justify-content:flex-end;font-size:9pt}
.sw b{font-size:10.5pt}
.x{position:relative}
.x:after{content:"";position:absolute;inset:0;background:linear-gradient(to top right,transparent 48.5%,#EF4444 49%,#EF4444 51%,transparent 51.5%)}
ul{padding-left:5mm}
.bd{height:158mm;display:flex;flex-direction:column;justify-content:center}
.bd>.grid{width:100%}
.tag{display:inline-block;font:600 7.5pt 'JetBrains Mono';padding:1mm 2.5mm;border-radius:10mm;letter-spacing:.05em}
"""

pages = []


def page(n, title, body, dark=False):
    pages.append(f'<section class="pg{" dark" if dark else ""}"><div class="hd"><span>Luctronics · Manual de marca v1.0</span>'
                 f'<span><span class="n">{n:02d}</span> · {title}</span></div><div class="bd">{body}</div></section>')


# 1 Capa
pages.append(f"""<section class="pg dark" style="padding:0">
<div style="position:absolute;inset:0">{trace_pattern(1123, 794, seed=4, op=.12)}</div>
<div style="position:absolute;left:0;right:0;top:0;height:2mm;background:#0057FF"></div>
<div style="position:absolute;left:22mm;top:22mm">{logo("luctronics-horizontal-negativo.svg", 44)}</div>
<div style="position:absolute;left:22mm;bottom:26mm">
 <div class="mono" style="color:#00C48C;font-size:10pt;letter-spacing:.1em;margin-bottom:5mm">● MANUAL DE IDENTIDADE VISUAL</div>
 <h1 style="font-size:52pt;color:#fff">Marca<br><span style="color:#7EB5FF">Luctronics</span></h1>
 <p style="font-size:12pt">Versão 1.0 · dezembro de 2026 · evolui a identidade v0.1</p>
</div></section>""")

# 2 Essência
page(2, "Essência", f"""
<div class="grid" style="grid-template-columns:1.2fr 1fr;gap:16mm">
<div><h1>Controle, monitoramento<br>e gestão de infraestrutura.</h1>
<p class="lead">A Luctronics oferece soluções modulares e integradas para sistemas prediais, ativos e manutenção: instala, mantém e integra equipamentos eletrônicos e reúne tudo na plataforma luctronics.cmms. A marca precisa transmitir três coisas ao mesmo tempo: <b>engenharia de verdade</b>, <b>simplicidade para quem usa</b> e <b>presença constante</b> (o sistema avisa antes do problema).</p></div>
<div class="grid" style="gap:5mm">
 <div><h2>Precisa</h2><p>Números e prazos reais. Nada de promessa vaga.</p></div>
 <div><h2>Modular</h2><p>Cada área é um módulo independente (cmms.&lt;módulo&gt;) sobre a mesma base de ativos e ordens de serviço.</p></div>
 <div><h2>Conectada</h2><p>Sensores, câmeras, redes e pessoas no mesmo lugar. A trilha de circuito é a metáfora visual.</p></div>
</div></div>""")

# 3 Símbolo
grid_lines = "".join(f'<line x1="{i*4}" y1="0" x2="{i*4}" y2="64"/><line x1="0" y1="{i*4}" x2="64" y2="{i*4}"/>' for i in range(17))
page(3, "Símbolo", f"""
<div class="grid" style="grid-template-columns:1fr 1fr;gap:14mm;align-items:center">
<div><h1>O “L” é uma trilha<br>de circuito.</h1>
<p class="lead">A letra inicial é desenhada como uma trilha de placa eletrônica: desce, faz a curva de 45° (como o roteamento de uma placa de verdade) e termina numa <b>via</b>, o ponto onde o sinal passa de camada. A via é também o nó do sensor: o ponto onde a informação nasce.</p>
<ul style="margin-top:5mm"><li>Grade de 64 unidades, traço de 5,5, cantos do bloco com raio 14 (22%).</li>
<li>Pontas e junções arredondadas, iguais aos ícones.</li>
<li>Evolução do símbolo v0.1 (degrau + nó cheio): o degrau lia como “r” em tamanho pequeno.</li></ul></div>
<div style="display:flex;gap:10mm;align-items:center;justify-content:center">
<svg viewBox="-2 -2 68 68" style="width:95mm"><rect width="64" height="64" rx="14" fill="#0057FF"/>
<g stroke="#fff" stroke-width=".12" opacity=".35">{grid_lines}</g>{symbol_group("#fff")}
<g fill="none" stroke="#00C48C" stroke-width=".35" stroke-dasharray="1 1"><circle cx="42.2" cy="45" r="6.7"/><line x1="17.7" y1="8" x2="17.7" y2="58"/><line x1="10" y1="45" x2="56" y2="45"/></g></svg>
</div></div>""")

# 4 Assinaturas
page(4, "Assinaturas", f"""
<h1 style="font-size:24pt">Versões da assinatura</h1>
<div class="grid" style="grid-template-columns:1.4fr 1fr;grid-template-rows:1fr 1fr;height:135mm">
 <div class="card">{logo("luctronics-horizontal.svg", 70)}<span class="cap">HORIZONTAL · PRINCIPAL</span></div>
 <div class="card" style="grid-row:span 2">{logo("luctronics-vertical.svg", 190)}<span class="cap">VERTICAL · ESPAÇOS ESTREITOS</span></div>
 <div class="card">{logo("luctronics-horizontal-descritor.svg", 80)}<span class="cap">COM DESCRITOR · PEÇAS INSTITUCIONAIS</span></div>
</div>""")

# 5 Proteção e mínimo
page(5, "Área de proteção e redução", f"""
<div class="grid" style="grid-template-columns:1.3fr 1fr;gap:14mm;align-items:center">
<div style="position:relative;border:1px dashed #0057FF;background:repeating-linear-gradient(45deg,#EEF3FF 0 4px,#fff 4px 8px);padding:22mm;display:flex;justify-content:center">
 <div style="background:#fff">{logo("luctronics-horizontal.svg", 72)}</div>
 <span class="cap" style="position:absolute;top:6mm;left:50%;transform:translateX(-50%)">x = altura do símbolo ÷ 2</span>
</div>
<div><h2>Área de proteção</h2><p>Mantenha livre, em volta da assinatura, metade da altura do símbolo. Nenhum texto, borda ou imagem entra nessa área.</p>
<h2 style="margin-top:8mm">Tamanho mínimo</h2>
<div style="display:flex;gap:8mm;align-items:flex-end;margin:3mm 0">{logo("luctronics-horizontal.svg", 22)}{logo("simbolo.svg", 18)}{logo("favicon.svg", 12)}</div>
<p>Horizontal: 25 mm de largura impressa ou 120 px na tela. Símbolo: 6 mm ou 20 px. Abaixo de 48 px use o <span class="mono">favicon.svg</span>, que tem traço mais grosso.</p></div></div>""")

# 6 Cores da assinatura
page(6, "Versões cromáticas", f"""
<h1 style="font-size:24pt">Sobre cada fundo, uma versão</h1>
<div class="grid" style="grid-template-columns:repeat(3,1fr);grid-template-rows:62mm 62mm">
 <div class="card">{logo("luctronics-horizontal.svg", 44)}<span class="cap">POSITIVO · FUNDO CLARO</span></div>
 <div class="card" style="background:#0A0F1E;border:0">{logo("luctronics-horizontal-negativo.svg", 44)}<span class="cap">NEGATIVO · FUNDO NOITE</span></div>
 <div class="card" style="background:#0057FF;border:0">{logo("luctronics-horizontal-mono-branco.svg", 44)}<span class="cap" style="color:#C5D6FF">MONO BRANCO · FUNDO AZUL OU FOTO</span></div>
 <div class="card">{logo("luctronics-horizontal-mono-escuro.svg", 44)}<span class="cap">MONO ESCURO · 1 COR, FAX, CARIMBO</span></div>
 <div class="card" style="background:#F4F6FB;border:0">{logo("simbolo.svg", 70)}<span class="cap">SÍMBOLO · AVATAR, APP, FAVICON</span></div>
 <div class="card">{logo("simbolo-online.svg", 70)}<span class="cap">SÍMBOLO “ONLINE” · SÓ EM INTERFACE</span></div>
</div>""")

# 7 Usos incorretos
bad = [
    ("luctronics-horizontal.svg", "transform:scaleX(1.4)", "Não distorça"),
    ("luctronics-horizontal.svg", "filter:hue-rotate(140deg)", "Não troque as cores"),
    ("luctronics-horizontal.svg", "transform:rotate(-12deg)", "Não gire"),
    ("luctronics-horizontal.svg", "filter:drop-shadow(3px 3px 3px #000)", "Sem sombra ou efeito"),
    ("luctronics-horizontal.svg", "opacity:.35", "Não use sobre fundo sem contraste"),
    ("wordmark.svg", "", "Não escreva o nome em outra fonte"),
]
page(7, "Usos incorretos", f"""
<h1 style="font-size:24pt">O que não fazer</h1>
<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:5mm 7mm">
{"".join(f'<div><div class="card x" style="height:42mm;{"background:#0057FF;" if "contraste" in t else ""}">{(logo(f,30,st) if "fonte" not in t else "<span style=&quot;font:italic 700 24pt Georgia;color:#0057FF&quot;>Luctronics</span>")}</div><p style="text-align:center;font-weight:600;color:#1A2240;margin-top:2mm">{t}</p></div>' for f, st, t in bad)}
</div>""")

# 8 Cores
def sw(hex_, name, use, fg="#fff", border=False):
    b = "border:1px solid #DDE3F0;" if border else ""
    return f'<div class="sw" style="background:{hex_};color:{fg};{b}"><b>{name}</b><span class="mono">{hex_}</span><span style="opacity:.8">{use}</span></div>'


page(8, "Cores", f"""
<h1 style="font-size:24pt">Paleta</h1>
<div class="grid" style="grid-template-columns:2fr 1fr 1fr 1fr 1fr;gap:4mm;margin-bottom:5mm">
{sw("#0057FF", "Azul Sinal", "marca, botões, links")}{sw("#003FCC", "Azul Fundo", "hover, pressionado")}{sw("#7EB5FF", "Azul Céu", "destaque em fundo escuro", "#0A0F1E")}{sw("#C5D6FF", "Azul Névoa", "bordas de destaque", "#0A0F1E")}{sw("#EEF3FF", "Azul Gelo", "fundos de destaque", "#0A0F1E")}
</div>
<div class="grid" style="grid-template-columns:2fr 1fr 1fr 1fr 1fr;gap:4mm;margin-bottom:5mm">
{sw("#0A0F1E", "Noite", "fundo escuro, logotipo")}{sw("#1A2240", "Grafite", "texto")}{sw("#4A5578", "Ardósia", "texto secundário")}{sw("#8A95B0", "Névoa", "legendas", "#0A0F1E")}{sw("#F4F6FB", "Nuvem", "fundo alternado", "#0A0F1E", True)}
</div>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr 3fr;gap:4mm;align-items:stretch">
{sw("#00C48C", "Online", "OK, conectado", "#0A0F1E")}{sw("#F59E0B", "Alerta", "atenção", "#0A0F1E")}{sw("#EF4444", "Falha", "erro, crítico")}
<div style="padding:2mm 4mm"><h2>Proporção</h2><p>Branco e Nuvem dominam (≈70%), Noite e Grafite no texto (≈20%), Azul Sinal só no que importa (≈10%). As cores de estado só aparecem para indicar estado e sempre com texto junto, nunca só a cor.</p></div>
</div>""")

# 9 Cores por grupo
groups = [("Core", "#1A2240", "plataforma, mapa, equipes"), ("Manutenção", "#C2410C", "ar-condicionado, frota, predial"),
          ("Calibração", "#6D28D9", "instrumentos"), ("BMS", "#0E7490", "água, energia, depósitos"),
          ("Segurança", "#9F1239", "câmeras, acesso"), ("Produtos IoT", "#0057FF", "Aguada, AirQ, Sentinela")]
icons_for = {"Core": "plataforma", "Manutenção": "ar-condicionado", "Calibração": "calibracao", "BMS": "energia-agua", "Segurança": "cameras", "Produtos IoT": "aguada"}
page(9, "Cores por grupo", f"""
<div class="grid" style="grid-template-columns:1fr 2fr;gap:12mm">
<div><h1 style="font-size:24pt">Cor mostra o grupo.<br>Ícone mostra o módulo.</h1>
<p class="lead">Regra herdada da v0.1 e usada nos apps. Dentro do sistema cada módulo veste a cor do seu grupo; na comunicação externa a marca é sempre Azul Sinal.</p></div>
<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:5mm">
{"".join(f'<div style="border:1px solid #DDE3F0;border-radius:4mm;padding:5mm;display:flex;gap:4mm;align-items:center"><div style="width:16mm;height:16mm;border-radius:25%;background:{c};display:flex;align-items:center;justify-content:center;color:#fff">{ico(icons_for[g], 34, "#fff")}</div><div><b style="font-size:10.5pt">{g}</b><br><span class="mono" style="font-size:8pt;color:#8A95B0">{c}</span><br><span style="font-size:8.5pt;color:#4A5578">{u}</span></div></div>' for g, c, u in groups)}
</div></div>""")

# 10 Tipografia
page(10, "Tipografia", f"""
<div class="grid" style="grid-template-columns:1fr 1fr;gap:14mm">
<div><span class="cap">TÍTULOS E TEXTO · SIL OFL, USO COMERCIAL LIVRE</span>
<div style="font-family:'Inter Display';font-weight:800;font-size:66pt;letter-spacing:-.03em;line-height:1;margin:3mm 0 4mm">Inter</div>
<p style="font-size:15pt;color:#1A2240;line-height:1.35">Aa Bb Cc Çç Ãã Éé 0123456789<br><b>Bold 700</b> · <span style="font-weight:600">SemiBold 600</span> · <span style="font-weight:500">Medium 500</span> · Regular 400</p>
<p style="margin-top:5mm">Títulos em <b>Inter Display</b> 700–800, espaçamento −2% a −3%. Texto em Inter 400–500, entrelinha 1,5.</p></div>
<div><span class="cap">DADOS, CÓDIGOS, RÓTULOS TÉCNICOS</span>
<div style="font-family:'JetBrains Mono';font-weight:500;font-size:50pt;line-height:1.1;margin:3mm 0 4mm;letter-spacing:-.02em">Mono</div>
<p class="mono" style="font-size:12pt;color:#1A2240;line-height:1.6">OS-2026-0142 · 76,7% · 23 °C<br>R01 · ESP-NOW · −62 dBm</p>
<p style="margin-top:5mm">JetBrains Mono para números, identificadores, URLs e etiquetas (sempre em caixa alta com +8% de espaçamento). Algarismos de largura fixa alinham as tabelas.</p></div></div>
<div style="margin-top:9mm;border-top:1px solid #DDE3F0;padding-top:6mm;display:grid;grid-template-columns:repeat(4,1fr);gap:6mm">
<div><span class="cap">DISPLAY</span><div style="font:800 26pt 'Inter Display';letter-spacing:-.03em">56/60</div></div>
<div><span class="cap">H1</span><div style="font:700 20pt 'Inter Display';letter-spacing:-.02em">36/44</div></div>
<div><span class="cap">CORPO</span><div style="font:400 13pt Inter">16/24</div></div>
<div><span class="cap">RÓTULO</span><div style="font:600 10pt Inter;letter-spacing:.08em">12/16 CAIXA ALTA</div></div></div>""")

# 11 Ícones
keys = list(ICONS.keys())
page(11, "Ícones", f"""
<div class="grid" style="grid-template-columns:1fr 2.2fr;gap:10mm">
<div><h1 style="font-size:24pt">{len(keys)} ícones,<br>um só desenho.</h1>
<p>Grade de 24 px, traço de 1,75, pontas e cantos arredondados, cor herdada do texto (<span class="mono">currentColor</span>). Arquivos em <span class="mono">icones/traco/</span>, todos juntos em <span class="mono">sprite.svg</span> e versões preenchidas em <span class="mono">contorno/</span> para impressão e laser.</p>
<p style="margin-top:4mm">Em bloco (app icon), o ícone ocupa 50% do lado e o bloco usa a cor do grupo.</p></div>
<div style="display:grid;grid-template-columns:repeat(8,1fr);gap:3.2mm 2mm">
{"".join(f'<div style="text-align:center;color:#1A2240">{ico(k, 30)}<div style="font:500 5.6pt JetBrains Mono;color:#8A95B0;margin-top:1mm">{k}</div></div>' for k in keys)}
</div></div>""")

# 12 Padrão e aplicações
page(12, "Padrão gráfico e aplicações", f"""
<div class="grid" style="grid-template-columns:1fr 1fr;gap:8mm">
<div><h2>Padrão de trilhas</h2><p>Trilhas com curvas de 45° e vias, a 12–14% de opacidade sobre Noite (ou 8% de Azul Sinal sobre branco). Fica sempre atrás do conteúdo, nunca disputa com o texto.</p>
<div style="margin-top:4mm;height:52mm;border-radius:3mm;overflow:hidden;background:#0A0F1E">{trace_pattern(560, 210, seed=9, op=.3)}</div></div>
<div><h2>Imagem de compartilhamento</h2><p>Fundo Noite com brilho azul no canto, faixa Azul Sinal no topo, título com a parte-chave em Azul Céu.</p>
<img src="file://{R}/imagens/og-site-1200x630.png" style="width:100%;border-radius:3mm;margin-top:4mm"></div></div>
<div class="grid" style="grid-template-columns:2.6fr 1fr 1fr;gap:6mm;margin-top:6mm;align-items:end">
<img src="file://{R}/imagens/linkedin-banner-1584x396.png" style="width:100%;border-radius:2mm">
<img src="file://{R}/imagens/post-quadrado-1080.png" style="width:100%;border-radius:2mm">
<img src="file://{R}/imagens/avatar-perfil-800.png" style="width:100%;border-radius:50%"></div>""")

# 13 Arquitetura de nomes
page(13, "Arquitetura de nomes", f"""
<div class="grid" style="grid-template-columns:1fr 1.3fr;gap:14mm;align-items:center">
<div><h1 style="font-size:24pt">Uma marca,<br>uma plataforma,<br>módulos.</h1>
<p class="lead">Nomes técnicos em minúsculas e notação de ponto, sempre em JetBrains Mono quando aparecem como identificador. Na fala e no título, o nome por extenso.</p>
<p style="margin-top:4mm"><b>CMMS</b> = <i>Computerized Maintenance Management System</i>, Sistema Computadorizado de Gestão da Manutenção. Termo padrão de mercado e de editais: não usar outra expansão.</p></div>
<div style="font-family:'JetBrains Mono';font-size:11pt;line-height:2.1;color:#1A2240">
<div style="display:flex;gap:4mm;align-items:center">{logo("simbolo.svg", 34)}<b style="font-size:15pt">luctronics</b><span style="color:#8A95B0;font-size:9pt">· marca</span></div>
<div style="padding-left:12mm;border-left:2px solid #C5D6FF;margin-left:6mm">
<div><b style="color:#0057FF">luctronics.cmms</b> <span style="color:#8A95B0;font-size:9pt">· plataforma de gestão</span></div>
<div style="padding-left:8mm;font-size:10pt">cmms.refrigeracao · cmms.calibracao · cmms.predial<br>cmms.eletrica · cmms.maquinas · cmms.frota<br>cmms.fonoclama · cmms.gestao</div>
<div style="margin-top:2mm"><b style="color:#0057FF">Produtos IoT</b> <span style="color:#8A95B0;font-size:9pt">· nome próprio, sem prefixo</span></div>
<div style="padding-left:8mm;font-size:10pt">Aguada · AirQ · Sentinela · Rastreador</div>
<div style="margin-top:2mm"><b>&lt;cliente&gt;.cmms</b> <span style="color:#8A95B0;font-size:9pt">· instância implantada, ex.: cmasm.cmms</span></div>
<div style="padding-left:8mm;font-size:9pt;color:#B45309">Uso interno: nunca em material público.</div>
</div></div></div>""")

# 14 Voz
page(14, "Tom de voz", f"""
<div class="grid" style="grid-template-columns:1fr 1fr;gap:14mm">
<div><h1 style="font-size:24pt">Técnico, preciso,<br>sem jargão vazio.</h1>
<ul style="margin-top:3mm"><li>Registro formal e técnico na comunicação institucional; termos de mercado (CMMS, PMOC, IoT) com explicação na primeira menção.</li>
<li>Afirmar só o que está em operação; o resto leva o status correspondente.</li>
<li>Status sempre honesto: <span class="tag" style="background:#E6F9F3;color:#00865F">DISPONÍVEL</span> <span class="tag" style="background:#FEF3E2;color:#B45309">EM TESTE</span> <span class="tag" style="background:#EEF3FF;color:#003FCC">EM DESENVOLVIMENTO</span></li>
<li>Sem nome pessoal na comunicação comercial; a marca fala como equipe.</li>
<li>Sem dados que identifiquem clientes ou inventários reais; use números arredondados (“170+”).</li></ul></div>
<div class="grid" style="gap:5mm">
<div style="border-left:3px solid #00C48C;padding-left:5mm"><span class="cap">ASSIM</span><p style="color:#1A2240;font-size:11.5pt">“Monitoramento contínuo com alerta por limite configurável.”</p></div>
<div style="border-left:3px solid #EF4444;padding-left:5mm"><span class="cap">NÃO ASSIM</span><p style="color:#1A2240;font-size:11.5pt">“Plataforma disruptiva com IA que revoluciona sua manutenção.”</p></div>
<div style="border-left:3px solid #00C48C;padding-left:5mm"><span class="cap">ASSIM</span><p style="color:#1A2240;font-size:11.5pt">“Suporte prestado pela própria equipe de desenvolvimento.”</p></div>
<div style="border-left:3px solid #EF4444;padding-left:5mm"><span class="cap">NÃO ASSIM</span><p style="color:#1A2240;font-size:11.5pt">“Abra um chamado em nossa central de atendimento.”</p></div>
</div></div>""")

# 15 Arquivos
page(15, "Arquivos", f"""
<h1 style="font-size:24pt">Onde está cada coisa</h1>
<div class="grid" style="grid-template-columns:1fr 1fr;gap:6mm 14mm;font-size:10pt">
<div><h2>logo/</h2><p>SVG em curvas (não precisa de fonte) + PNG em 600, 1200 e 2400 px de largura. <span class="mono">favicon.svg</span>, <span class="mono">favicon.ico</span>, <span class="mono">apple-touch-icon.png</span>.</p></div>
<div><h2>icones/</h2><p><span class="mono">traco/</span> (apps), <span class="mono">contorno/</span> (impressão), <span class="mono">app/</span> (blocos 512 px), <span class="mono">sprite.svg</span>, <span class="mono">icones.json</span>.</p></div>
<div><h2>tokens/</h2><p>Cores, tipos, espaços e raios em CSS, JSON (W3C) e JS, com tema claro e escuro. Fontes woff2 locais.</p></div>
<div><h2>imagens/</h2><p>OG do site, prévia do GitHub, banner LinkedIn, post, story, avatar, assinatura de e-mail e o padrão de trilhas em SVG.</p></div>
</div>
<div style="position:absolute;left:18mm;right:18mm;bottom:16mm;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #DDE3F0;padding-top:6mm">
{logo("luctronics-horizontal-descritor.svg", 44)}<span class="mono" style="color:#8A95B0;font-size:9pt">luctronics.com.br · luctronics@gmail.com</span></div>""")

html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(pages)}</body></html>"
open(OUT + "/manual.html", "w").write(html)
pdf(OUT + "/manual.html", OUT + "/luctronics-manual-de-marca.pdf")
print("ok", len(pages), "páginas")
