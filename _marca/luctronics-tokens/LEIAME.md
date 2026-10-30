# Tokens Luctronics v0.1

A fonte única é `gen_tokens.py`. Ele gera tudo nesta pasta, então **edite o script e rode de novo**, nunca os arquivos gerados.

| Arquivo | Para quê |
|---|---|
| `tokens.json` | Formato W3C Design Tokens (DTCG). Serve para Style Dictionary, Figma Tokens ou outra ferramenta. |
| `luctronics-tokens.css` | Variáveis CSS. O tema **escuro** é o padrão (`:root`); `[data-theme="claro"]` troca as cores. |
| `tokens.js` | Os mesmos valores para JS/Svelte (gráficos, canvas, cards do HA). |
| `fonts.css` + `fonts/` | Inter e JetBrains Mono em woff2 local, um arquivo variável cobrindo todos os pesos. |

## Uso rápido
```html
<link rel="stylesheet" href="fonts.css">
<link rel="stylesheet" href="luctronics-tokens.css">
<section data-grupo="manutencao">          <!-- --accent e --tile do grupo -->
  <span class="lx-tile" style="width:44px;height:44px">…svg…</span>
  <span class="lx-status" data-s="warn">Vence em 7 dias</span>
  <span class="lx-mono">OS-2026-0142</span>
</section>
```
Svelte: `import { corGrupo } from './tokens.js'` e depois `corGrupo('bms', tema)`.

## Nomes
- `--lx-*`: tokens base. Exemplos: `--lx-bg`, `--lx-text-2`, `--lx-ok`, `--lx-r-lg`, `--lx-s-4`, `--lx-t-h1`.
- `--g-<grupo>` e `--g-<grupo>-tile`: grupos `core`, `manutencao`, `calibracao`, `bms`, `seguranca`, `iot`.
- Apelidos antigos do `pmoc.css` (`--bg`, `--green`, `--accent-texto`, `--ff`…) continuam valendo. Assim, nenhum módulo quebra na troca.

## Regras
- **Cor = grupo, ícone = módulo.**
- **Status sempre com texto junto,** nunca só a cor.
- **Texto passa de 4,5:1** nos dois temas; o script de geração confere isso.
- **Números e identificadores em Mono** (`.lx-mono`, algarismos de largura fixa).
