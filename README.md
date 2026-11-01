# ~/luctronics: mapa dos projetos

Esta pasta é um **índice**: cada item é um atalho (symlink) para onde o código já está. Nada foi movido, então nenhum caminho antigo quebrou (VS Code, Claude, o `bridge.py` rodando, os submódulos).
Para desfazer: `rm -r ~/luctronics`. Isso apaga só os atalhos.

| Pasta | Aponta para | GitHub | Grupo |
|---|---|---|---|
| `erp` | ~/pmoc-overlay | lucianoET/pmoc (**ao vivo**, pmoc-orcin) | Plataforma |
| `site` | ~/DEV_luctronics/luctronics-site | lucianoET/luctronics-site | Site |
| `core/erp-core` | ~/cmms-monorepo/cmms-erp | lucianoET/cmms.erp | Core |
| `manutencao/predial` | ~/cmms-monorepo/cmms-predial | lucianoET/cmms.predial | Manutenção |
| `manutencao/fonoclama` | ~/cmms-monorepo/cmms-fonoclama | lucianoET/xFonoclama | Manutenção |
| `calibracao/calibracao` | ~/cmms-monorepo/cmms-calibracao | lucianoET/cmms.calibracao | Calibração |
| `bms/aguada-web` | ~/DEV_luctronics/luctronics_firmware/aguada-web | lucianoET/aguada-web | BMS |
| `bms/airq` | ~/cmms-monorepo/AirQ | — (sem git próprio) | BMS |
| `bms/paiol` | ~/cmms-monorepo/cmms.paiol | lucianoET/cmms.paiol | BMS |
| `bms/ha-cmasm` | ~/DEV_HAOS/HAOS-figate-aguada | lucianoET/HAOS-figate-aguada | BMS |
| `seguranca/cftv` | ~/cmms-monorepo/cmms-cftv | lucianoET/xCFTV | Segurança |
| `seguranca/acesso` | ~/cmms-monorepo/cmms-seguranca | lucianoET/xSeguranca | Segurança |
| `seguranca/frigate` | ~/DEV_Frigate | — (sem remoto) | Segurança |
| `iot/firmware` | ~/DEV_luctronics/luctronics_firmware/platformio | lucianoET/aguada-firmware | Produtos IoT |
| `iot/esphome` | ~/DEV_luctronics/luctronics_firmware/esphome | lucianoET/workspace_comunicador (privado) | Produtos IoT |
| `_arquivo/cmms-monorepo` | ~/cmms-monorepo | lucianoET/arquivo-cmms (branch wip-2026-10-27) | arquivo |
| `_arquivo/refrigeracao-svelte` | ~/cmms-monorepo/cmms-refrigeracao | lucianoET/arquivo-cmms (branch refrigeracao-svelte) | arquivo |
| `_arquivo/xpaiol` | ~/cmms-monorepo/cmms-paiol | lucianoET/arquivo-cmms (branch xpaiol) | arquivo |
| `_ref/cmms-ReadOnly-ref` | ~/cmms-ReadOnly-ref | referência, só leitura | — |
| `_marca/` | pasta real | identidade (logos, ícones, cartões QR) + tokens | Marca |
| `luctronics-arvore-de-nomes.xlsx` | arquivo real | árvore de nomes, repositório e pasta de cada app | — |

**Pendências: veja `TODO.md`.**

## Backup ✅ (27/10, conferido em 30/10)
`lucianoET/arquivo-cmms` (privado) tem os branches `monorepo-raiz` = `wip-2026-10-27` (inclui os 1184 arquivos que não estavam commitados), `refrigeracao-svelte` e `xpaiol`. Não precisa rodar de novo.
Os repositórios da tabela estão em dia com o GitHub (sem commits locais pendentes).

> Este repositório guarda só o índice, `_marca/`, a planilha e os `.md`. O código fica nos repositórios da coluna GitHub.

## Atalhos em cada máquina
Os atalhos não ficam no git (estão no `.gitignore`): cada máquina gera os seus com `./link.sh`, a partir de `links.tsv`. Rode depois de clonar ou de um `git pull`.
- **lucnote**: usa os caminhos originais (`~/pmoc-overlay`, `~/cmms-monorepo/…`), então tudo fica como antes.
- **lucmac** (dev/teste CMASM): não tem esses caminhos; o script acha o clone do mesmo repositório em `~/Dev`.
Para um atalho novo, acrescente uma linha em `links.tsv` e rode `./link.sh` de novo.
