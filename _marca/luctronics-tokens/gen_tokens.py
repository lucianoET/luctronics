"""Fonte única dos tokens Luctronics -> tokens.json (DTCG) + luctronics-tokens.css + tokens.js"""
import json, os
OUT = '/mnt/user-data/outputs/luctronics-tokens'
os.makedirs(OUT, exist_ok=True)

# ---------- valores ----------
THEMES = {
  'escuro': {  # padrão (:root) — operação, monitoramento, HA
    'bg': '#0A0F1E', 'surface': '#121A33', 'surface-2': '#1A2240', 'border': '#2A3458',
    'text': '#F4F6FB', 'text-2': '#C5CCE0', 'text-3': '#8A95B0',
    'brand': '#7EB5FF', 'brand-hover': '#A9CDFF', 'on-brand': '#0A0F1E', 'focus': '#7EB5FF',
    'ok': '#00C48C', 'warn': '#F5A524', 'crit': '#FF6B5E', 'info': '#7EB5FF', 'off': '#8A95B0',
    'on-accent': '#0A0F1E',
  },
  'claro': {  # gestão, escritório, impressão
    'bg': '#F4F6FB', 'surface': '#FFFFFF', 'surface-2': '#EEF3FF', 'border': '#DDE3F0',
    'text': '#0A0F1E', 'text-2': '#4A5578', 'text-3': '#5B6478',
    'brand': '#0057FF', 'brand-hover': '#0046CC', 'on-brand': '#FFFFFF', 'focus': '#0057FF',
    'ok': '#00805C', 'warn': '#9A5B00', 'crit': '#C8231B', 'info': '#0046CC', 'off': '#5B6478',
    'on-accent': '#FFFFFF',
  },
}
# grupos: cor de acento (texto/borda, muda com o tema) e cor sólida do tile (fundo de ícone, texto branco)
GROUPS = {
  'core':       {'nome': 'Core',              'claro': '#1A2240', 'escuro': '#AAB6D8', 'tile': '#1A2240', 'tile-escuro': '#33407A'},
  'manutencao': {'nome': 'Manutenção (CMMS)', 'claro': '#C2410C', 'escuro': '#FB923C', 'tile': '#C2410C', 'tile-escuro': '#C2410C'},
  'calibracao': {'nome': 'Calibração',        'claro': '#6D28D9', 'escuro': '#A78BFA', 'tile': '#6D28D9', 'tile-escuro': '#6D28D9'},
  'bms':        {'nome': 'BMS',               'claro': '#0E7490', 'escuro': '#2BC4DC', 'tile': '#0E7490', 'tile-escuro': '#0E7490'},
  'seguranca':  {'nome': 'Segurança',         'claro': '#9F1239', 'escuro': '#FB7185', 'tile': '#9F1239', 'tile-escuro': '#9F1239'},
  'iot':        {'nome': 'Produtos IoT',      'claro': '#0057FF', 'escuro': '#7EB5FF', 'tile': '#0057FF', 'tile-escuro': '#0057FF'},
}
FONT = {'sans': "'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
        'mono': "'JetBrains Mono', ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace"}
TYPE = {  # tamanho / altura de linha / peso / tracking
  'display': ('56px', '60px', 800, '-0.03em'), 'h1': ('36px', '44px', 700, '-0.02em'), 'h2': ('24px', '32px', 700, '-0.01em'),
  'h3': ('18px', '26px', 600, '0'), 'corpo': ('16px', '24px', 400, '0'), 'pequeno': ('14px', '20px', 400, '0'),
  'rotulo': ('12px', '16px', 600, '0.08em'), 'mono': ('14px', '20px', 500, '0'),
}
SPACE = {'1': '4px', '2': '8px', '3': '12px', '4': '16px', '5': '20px', '6': '24px', '8': '32px', '10': '40px', '12': '48px', '16': '64px'}
RADIUS = {'sm': '8px', 'md': '12px', 'lg': '16px', 'xl': '20px', 'tile': '25%', 'pill': '999px'}
SHADOW = {'1': '0 1px 2px rgba(10,15,30,.08)', '2': '0 4px 16px rgba(10,15,30,.10)', '3': '0 12px 32px rgba(10,15,30,.16)'}
SIZE = {'toque': '44px', 'icone': '24px', 'traco-icone': '1.75'}

# ---------- tokens.json (formato W3C Design Tokens / DTCG) ----------
def col(v, d=''): return {'$type': 'color', '$value': v, **({'$description': d} if d else {})}
tj = {
  '$description': 'Luctronics design tokens v0.1 — fonte: gen_tokens.py. Não edite à mão.',
  'tema': {t: {k: col(v) for k, v in vals.items()} for t, vals in THEMES.items()},
  'grupo': {g: {'nome': {'$type': 'string', '$value': v['nome']},
                'acento-claro': col(v['claro']), 'acento-escuro': col(v['escuro']),
                'tile': col(v['tile'], 'fundo do ícone, glifo branco'), 'tile-escuro': col(v['tile-escuro'])}
            for g, v in GROUPS.items()},
  'fonte': {k: {'$type': 'fontFamily', '$value': v} for k, v in FONT.items()},
  'tipo': {k: {'$type': 'typography', '$value': {'fontSize': a, 'lineHeight': b, 'fontWeight': c, 'letterSpacing': d,
                                                  'fontFamily': '{fonte.mono}' if k == 'mono' else '{fonte.sans}'}}
           for k, (a, b, c, d) in TYPE.items()},
  'espaco': {k: {'$type': 'dimension', '$value': v} for k, v in SPACE.items()},
  'raio': {k: {'$type': 'dimension', '$value': v} for k, v in RADIUS.items()},
  'sombra': {k: {'$type': 'shadow', '$value': v} for k, v in SHADOW.items()},
  'tamanho': {k: {'$type': 'dimension', '$value': v} for k, v in SIZE.items()},
}
json.dump(tj, open(f'{OUT}/tokens.json', 'w'), ensure_ascii=False, indent=2)

# ---------- CSS ----------
def theme_block(t):
    v = THEMES[t]; L = []
    for k, x in v.items(): L.append(f'  --lx-{k}: {x};')
    for g, gv in GROUPS.items():
        L.append(f'  --g-{g}: {gv[t]};')
        L.append(f'  --g-{g}-tile: {gv["tile-escuro" if t == "escuro" else "tile"]};')
    return '\n'.join(L)

COMPAT = """  /* ── compatibilidade com shared/pmoc.css (nomes antigos → tokens novos) ── */
  --bg: var(--lx-bg); --surface: var(--lx-surface); --surface2: var(--lx-surface-2); --border: var(--lx-border);
  --text: var(--lx-text); --text2: var(--lx-text-2); --text3: var(--lx-text-3);
  --green: var(--lx-ok); --yellow: var(--lx-warn); --red: var(--lx-crit); --blue: var(--lx-info);
  --orange: var(--g-manutencao);
  --accent-texto: var(--accent);
  --on-accent: var(--lx-on-accent);
  --ff: var(--lx-font-sans);"""

static = ['  --lx-font-sans: ' + FONT['sans'] + ';', '  --lx-font-mono: ' + FONT['mono'] + ';']
for k, (a, b, c, d) in TYPE.items():
    static.append(f'  --lx-t-{k}: {c} {a}/{b} var(--lx-font-{"mono" if k == "mono" else "sans"}); --lx-t-{k}-ls: {d};')
static += [f'  --lx-s-{k}: {v};' for k, v in SPACE.items()]
static += [f'  --lx-r-{k}: {v};' for k, v in RADIUS.items()]
static += [f'  --lx-sh-{k}: {v};' for k, v in SHADOW.items()]
static += ['  --lx-toque: 44px;', '  --lx-icone-traco: 1.75;']
static += ['  --accent: var(--lx-brand); /* cada app sobrescreve com o grupo: --accent: var(--g-manutencao) */']

css = f"""/* ══════════════════════════════════════════════════════════════════
   luctronics-tokens.css — v0.1 · GERADO por gen_tokens.py (não edite à mão)
   Tema escuro é o padrão (:root); [data-theme="claro"] redefine as cores.
   Mesma convenção de shared/tema.js (localStorage 'pmoc-tema').
   Cor = GRUPO. Ícone = MÓDULO. Status nunca só por cor (sempre texto junto).
   ══════════════════════════════════════════════════════════════════ */

:root {{
{chr(10).join(static)}
{theme_block('escuro')}
{COMPAT}
  color-scheme: dark;
}}

[data-theme="claro"] {{
{theme_block('claro')}
  color-scheme: light;
}}

/* Sem JS: segue o sistema */
@media (prefers-color-scheme: light) {{
  :root:not([data-theme]) {{
{theme_block('claro')}
    color-scheme: light;
  }}
}}

/* Grupo por atributo: <section data-grupo="bms"> muda o --accent do trecho */
{chr(10).join(f'[data-grupo="{g}"] {{ --accent: var(--g-{g}); --tile: var(--g-{g}-tile); }}' for g in GROUPS)}

/* Utilitários mínimos */
.lx-mono {{ font-family: var(--lx-font-mono); font-variant-numeric: tabular-nums; }}
.lx-rotulo {{ font: var(--lx-t-rotulo); letter-spacing: var(--lx-t-rotulo-ls); text-transform: uppercase; color: var(--lx-text-3); }}
.lx-tile {{ display: inline-flex; align-items: center; justify-content: center; border-radius: var(--lx-r-tile);
           background: var(--tile, var(--lx-brand)); color: #fff; flex-shrink: 0; }}
.lx-status {{ display: inline-flex; align-items: center; gap: 6px; font-size: 12px; font-weight: 600; }}
.lx-status::before {{ content: ""; width: 8px; height: 8px; border-radius: 50%; background: currentColor; }}
.lx-status[data-s="ok"]   {{ color: var(--lx-ok); }}
.lx-status[data-s="warn"] {{ color: var(--lx-warn); }}
.lx-status[data-s="crit"] {{ color: var(--lx-crit); }}
.lx-status[data-s="info"] {{ color: var(--lx-info); }}
.lx-status[data-s="off"]  {{ color: var(--lx-off); }}
:focus-visible {{ outline: 2px solid var(--lx-focus); outline-offset: 2px; }}
"""
open(f'{OUT}/luctronics-tokens.css', 'w').write(css)

fonts = """/* Fontes locais (rede sem internet). Inter e JetBrains Mono — SIL Open Font License 1.1.
   Subconjunto latino (inclui ç, ã, é, º…). Variáveis: um arquivo cobre todos os pesos. */
@font-face { font-family: 'Inter'; font-style: normal; font-weight: 100 900; font-display: swap;
  src: url('./fonts/Inter-latin-var.woff2') format('woff2'); }
@font-face { font-family: 'JetBrains Mono'; font-style: normal; font-weight: 100 800; font-display: swap;
  src: url('./fonts/JetBrainsMono-latin-var.woff2') format('woff2'); }
"""
open(f'{OUT}/fonts.css', 'w').write(fonts)

# ---------- JS (para Svelte/JS) ----------
js = '// GERADO por gen_tokens.py — tokens para uso em JS/Svelte (gráficos, canvas, HA)\n'
js += 'export const TEMAS = ' + json.dumps(THEMES, ensure_ascii=False, indent=2) + '\n'
js += 'export const GRUPOS = ' + json.dumps(GROUPS, ensure_ascii=False, indent=2) + '\n'
js += "export const corGrupo = (g, tema = 'escuro') => (GRUPOS[g] || GRUPOS.iot)[tema]\n"
js += "export const tileGrupo = (g, tema = 'escuro') => (GRUPOS[g] || GRUPOS.iot)[tema === 'escuro' ? 'tile-escuro' : 'tile']\n"
open(f'{OUT}/tokens.js', 'w').write(js)
print('ok')
