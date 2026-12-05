"""Brochura comercial Luctronics — A4 retrato, 4 páginas -> PDF."""
import os, json
from render import pdf
from gen_images import trace_pattern, inline

R = os.path.abspath(os.environ.get("LX_OUT", "out"))
L = R + "/logo"
OUT = R + "/brochura"
os.makedirs(OUT, exist_ok=True)
ICONS = json.load(open(R + "/icones/icones.json"))


def logo(name, h):
    return inline(f"{L}/{name}").replace("<svg", f'<svg style="height:{h}px;width:auto"', 1)


def ico(k, size=26, color="currentColor"):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.75" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[k]["d"]}"/></svg>')


CSS = """
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter',sans-serif;color:#1A2240;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;height:297mm;padding:18mm 16mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}
.dark{background:#0A0F1E;color:#F4F6FB}
.eb{font:600 8.5pt 'JetBrains Mono';letter-spacing:.1em;text-transform:uppercase;color:#0057FF;margin-bottom:4mm}
.dark .eb{color:#00C48C}
h1{font-family:'Inter Display','Inter';font-weight:800;letter-spacing:-.03em;line-height:1.03}
h2{font-family:'Inter Display','Inter';font-weight:800;letter-spacing:-.025em;font-size:24pt;line-height:1.1;margin-bottom:4mm}
h3{font-size:11.5pt;font-weight:700;margin-bottom:1.5mm}
p,li{font-size:10pt;line-height:1.5;color:#4A5578}
.dark p{color:#C5CCE0}
em{font-style:normal;color:#0057FF}
.dark em{color:#7EB5FF}
.mono{font-family:'JetBrains Mono'}
.tile{width:12mm;height:12mm;border-radius:25%;display:flex;align-items:center;justify-content:center;flex-shrink:0;color:#fff}
.st{display:inline-block;font:600 7pt 'JetBrains Mono';letter-spacing:.06em;padding:.8mm 2.2mm;border-radius:10mm;text-transform:uppercase}
.ok{background:#E6F9F3;color:#00865F}.teste{background:#FEF3E2;color:#B45309}.dev{background:#EEF3FF;color:#003FCC}.plan{background:#F4F6FB;color:#4A5578}
.foot{position:absolute;left:16mm;right:16mm;bottom:10mm;display:flex;justify-content:space-between;font:500 7.5pt 'JetBrains Mono';color:#8A95B0}
"""
P = []

# 1 — Capa
P.append(f"""<section class="pg dark" style="padding:0">
<div style="position:absolute;inset:0">{trace_pattern(794, 1123, seed=14, op=.13)}</div>
<div style="position:absolute;inset:0;background:radial-gradient(90% 60% at 90% 0%,rgba(0,87,255,.35),transparent 70%)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:2.2mm;background:#0057FF"></div>
<div style="position:absolute;left:18mm;top:20mm">{logo("luctronics-horizontal-descritor-negativo.svg", 52)}</div>
<div style="position:absolute;left:18mm;right:18mm;bottom:40mm">
 <div class="eb" style="color:#7EB5FF">Apresentação institucional</div>
 <h1 style="font-size:44pt;color:#fff">Controle, monitoramento e gestão de <em>infraestrutura.</em></h1>
 <p style="font-size:13pt;margin-top:7mm;max-width:155mm">Soluções modulares e integradas para sistemas prediais, ativos e manutenção: plataforma de gestão, sensoriamento, automação e segurança eletrônica sob uma mesma arquitetura.</p>
</div>
<div class="foot" style="color:#8A95B0"><span>luctronics.com.br</span><span>Rio de Janeiro, RJ</span></div></section>""")

# 2 — O que fazemos
servicos = [
    ("manutencao", "#C2410C", "Gestão de manutenção", "Plano preventivo, ordens de serviço, fiscalização e histórico para auditoria, num sistema só."),
    ("sinal", "#0057FF", "Sensoriamento e telemetria", "Sensores sem fio medem nível, temperatura, umidade e consumo, e avisam quando algo sai do normal."),
    ("cameras", "#9F1239", "Segurança e CFTV com IA", "As câmeras que você já tem passam a reconhecer e contar pessoas e veículos, e a avisar de ocorrências."),
    ("energia-agua", "#0E7490", "Eficiência energética", "Painel de consumo de energia e água, com metas, para enxergar desperdício e agir."),
    ("domotica", "#0057FF", "Domótica e automação predial", "Iluminação, climatização e alarmes integrados, inclusive com Home Assistant, Alexa e Google Home."),
    ("controle-industrial", "#1A2240", "Controle industrial", "Leitura e comando de máquinas e painéis, com registro de horas de uso e falhas."),
    ("redes", "#1A2240", "Redes", "Cabeamento, Wi-Fi e redes de sensores que funcionam mesmo onde não há Wi-Fi."),
    ("aviso-sonoro", "#C2410C", "Áudio e vídeo", "Sonorização, aviso sonoro e alertas de voz enviados pela rede, com testes periódicos."),
]
cards = "".join(f'<div style="display:flex;gap:4mm;padding:5mm 0;border-top:1px solid #DDE3F0"><div class="tile" style="background:{c}">{ico(k, 24, "#fff")}</div><div><h3>{t}</h3><p>{d}</p></div></div>' for k, c, t, d in servicos)
P.append(f"""<section class="pg">
<div class="eb">O que fazemos</div>
<h2>Soluções modulares e integradas.</h2>
<p style="font-size:11.5pt;max-width:160mm;margin-bottom:7mm">Instalação, manutenção e integração de equipamentos eletrônicos, do sensor em campo ao painel de gestão. Arquitetura aberta (open-source), sem dependência de fornecedor único.</p>
<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:9mm">{cards}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:66mm;background:#F4F6FB;padding:10mm 16mm">
<div class="eb">Por que a Luctronics</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:7mm">
<div><h3>Do jeito que a equipe já trabalha</h3><p style="font-size:9pt">Contratação por ata, fiscalização, aceite do serviço, baixa de estoque. O processo real, levado para a tela.</p></div>
<div><h3>Feito junto com quem usa</h3><p style="font-size:9pt">Nasceu dentro de uma rotina de manutenção real, testado por quem pede, fiscaliza e presta contas.</p></div>
<div><h3>Fale direto com quem fez</h3><p style="font-size:9pt">Suporte com a própria equipe que desenvolve. Sem central de atendimento, sem fila de chamados.</p></div>
</div></div>
<div class="foot"><span>luctronics.com.br</span><span>02</span></div></section>""")

# 3 — Sistema e sensores
IDS = {'Ar-condicionado (PMOC)': 'cmms.refrigeracao', 'Calibração': 'cmms.calibracao', 'Vistoria predial': 'cmms.predial', 'Elétrica': 'cmms.eletrica', 'Máquinas': 'cmms.maquinas', 'Frota': 'cmms.frota', 'Aviso sonoro': 'cmms.fonoclama', 'Gestão e qualidade': 'cmms.gestao'}
modulos = [("ar-condicionado", "Ar-condicionado (PMOC)", "170+ aparelhos no plano", "ok", "Em uso"),
           ("calibracao", "Calibração", "instrumentos e certificados", "ok", "Em uso"),
           ("predial", "Vistoria predial", "200+ itens pelas normas ABNT", "ok", "Em uso"),
           ("eletrica", "Elétrica", "geradores, quadros, nobreaks", "ok", "Em uso"),
           ("maquinas", "Máquinas", "25+ revisadas pelas horas de uso", "ok", "Em uso"),
           ("frota", "Frota", "40+ veículos acompanhados", "ok", "Em uso"),
           ("aviso-sonoro", "Aviso sonoro", "amplificadores e sirenes", "ok", "Em uso"),
           ("gestao", "Gestão e qualidade", "indicadores e plano de ação", "dev", "Em implantação")]
mod = "".join(f'<div style="display:flex;gap:3mm;align-items:center;padding:3.6mm 0;border-bottom:1px solid #EEF1F7"><span style="color:#0057FF">{ico(k, 20)}</span><div style="flex:1"><b style="font-size:9.5pt">{t}</b> <span class="mono" style="font-size:7.5pt;color:#0057FF">{IDS[t]}</span><br><span style="font-size:8.5pt;color:#8A95B0">{d}</span></div><span class="st {c}">{s}</span></div>' for k, t, d, c, s in modulos)
produtos = [("aguada", "Aguada", "Nível das caixas d'água e estado das bombas em tempo real, sem fio. Instala em horas.", "ok", "Disponível"),
            ("airq", "AirQ", "Mede o ar do ambiente e mostra se o ar-condicionado está trabalhando direito.", "dev", "Em desenvolvimento"),
            ("sentinela", "Sentinela", "Câmeras com IA: detecta pessoas, fogo e drones nas câmeras que você já tem.", "dev", "Em desenvolvimento"),
            ("rastreador", "Rastreador", "Grava o trajeto dos veículos mesmo sem sinal e envia quando encontra rede.", "dev", "Em desenvolvimento")]
prod = "".join(f'<div style="background:#fff;border-radius:3mm;padding:5mm;display:flex;flex-direction:column;gap:2mm"><div style="display:flex;justify-content:space-between;align-items:center"><div class="tile" style="background:#0057FF;width:10mm;height:10mm">{ico(k, 20, "#fff")}</div><span class="st {c}">{s}</span></div><h3 style="margin:1mm 0 0">{t}</h3><p style="font-size:9pt">{d}</p></div>' for k, t, d, c, s in produtos)
P.append(f"""<section class="pg">
<div class="eb">Plataforma</div>
<h2><em>luctronics.cmms</em> — gestão da manutenção modular</h2>
<p style="font-size:11pt;max-width:168mm;margin-bottom:5mm">Sistema Computadorizado de Gestão da Manutenção (CMMS) organizado em módulos independentes, que compartilham cadastro de ativos, ordens de serviço e indicadores. Em operação contínua numa instituição, com 13 áreas de manutenção. Demonstração mediante agendamento.</p>
<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:9mm">{mod}</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:10mm 16mm 20mm;background:#F4F6FB">
<div class="eb">Equipamentos e sensores</div>
<h3 style="font-size:15pt;font-family:'Inter Display';letter-spacing:-.02em;margin-bottom:4mm">Sensoriamento e monitoramento em tempo real</h3>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm">{prod}</div>
<p style="font-size:8.5pt;margin-top:4mm">Os sensores conversam entre si sem fio e não precisam de Wi-Fi no local. Situação de cada um conforme dezembro de 2026.</p></div>
<div class="foot"><span>luctronics.com.br</span><span>03</span></div></section>""")

# 4 — Para quem + como funciona + contato
publico = [("plataforma", "Órgãos públicos", "Histórico para auditoria e prestação de contas, sem o custo de um sistema de grande empresa."),
           ("maquinas", "Pequenas indústrias", "Equipamentos, pedidos de serviço e preventiva num sistema só, fácil de usar."),
           ("predial", "Condomínios e administradoras", "Caixas d'água, ar-condicionado e vistoria do prédio com histórico, sem planilha.")]
pub = "".join(f'<div style="border:1px solid #DDE3F0;border-radius:3mm;padding:5mm"><span style="color:#0057FF">{ico(k, 26)}</span><h3 style="margin-top:3mm">{t}</h3><p style="font-size:9pt">{d}</p></div>' for k, t, d in publico)
passos = [("1", "Conversa", "Entendemos a instalação e o que mais dá trabalho hoje."),
          ("2", "Demonstração", "Com dados de exemplo ou com uma amostra dos seus."),
          ("3", "Implantação", "Cadastro, sensores onde vale a pena medir, treinamento da equipe."),
          ("4", "Acompanhamento", "Suporte direto com quem desenvolve. Mudanças em dias, não em meses.")]
pas = "".join(f'<div><div class="mono" style="font-size:20pt;font-weight:500;color:#0057FF">0{n}</div><h3>{t}</h3><p style="font-size:9pt">{d}</p></div>' for n, t, d in passos)
P.append(f"""<section class="pg" style="padding-bottom:0">
<div class="eb">Para quem</div>
<h2>Aplicações</h2>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin:5mm 0 12mm">{pub}</div>
<div class="eb">Como funciona</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6mm;margin-bottom:10mm">{pas}</div>
<div class="eb">Conversa com o que você já usa</div>
<div style="display:flex;gap:3mm;flex-wrap:wrap">{''.join(f'<span style="border:1px solid #DDE3F0;border-radius:10mm;padding:2mm 4.5mm;font-size:9.5pt;font-weight:600">{x}</span>' for x in ['Home Assistant','Alexa','Google Home','Planilhas e ERPs','Câmeras IP existentes','Redes sem fio ESP-NOW'])}</div>
<div class="dark" style="position:absolute;left:0;right:0;bottom:0;height:98mm;padding:14mm 16mm;overflow:hidden">
 <div style="position:absolute;inset:0">{trace_pattern(794, 370, seed=8, op=.12)}</div>
 <div style="position:relative;display:grid;grid-template-columns:1.25fr 1fr;gap:10mm;align-items:end;height:100%">
  <div><div class="eb">Fale com a gente</div><h2 style="color:#fff;font-size:26pt">Agende uma <em>demonstração técnica.</em></h2>
  <p style="font-size:10.5pt">Apresentação com dados de exemplo ou com uma amostra da sua instalação, conduzida pela equipe de desenvolvimento. Retorno em até 1 dia útil.</p></div>
  <div style="font-size:11pt;line-height:2;color:#F4F6FB">
   <div class="mono" style="font-size:8pt;color:#8A95B0;letter-spacing:.08em">SITE</div><div style="font-weight:700;font-size:14pt;margin-bottom:2mm">luctronics.com.br</div>
   <div class="mono" style="font-size:8pt;color:#8A95B0;letter-spacing:.08em">E-MAIL · WHATSAPP</div><div class="mono">luctronics@gmail.com</div><div class="mono">+55 21 99139-8668</div>
   <div style="margin-top:5mm">{logo("luctronics-horizontal-negativo.svg", 34)}</div></div>
 </div></div></section>""")

html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
open(OUT + "/brochura.html", "w").write(html)
pdf(OUT + "/brochura.html", OUT + "/luctronics-brochura.pdf")
print("ok")
