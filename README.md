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
| `_arquivo/refrigeracao-svelte` | ~/cmms-monorepo/cmms-refrigeracao | backup: arquivo-cmms/refrigeracao-svelte | arquivo |
| `_arquivo/xpaiol` | ~/cmms-monorepo/cmms-paiol | lucianoET/arquivo-cmms (branch xpaiol) | arquivo |
| `_ref/cmms-ReadOnly-ref` | ~/cmms-ReadOnly-ref | referência, só leitura | — |
| `_marca/` | pasta real | identidade (logos, ícones, cartões QR) + tokens | Marca |
| `luctronics-arvore-de-nomes.xlsx` | arquivo real | árvore de nomes, repositório e pasta de cada app | — |

**Pendências: veja `TODO.md`.**

## ⚠ Código que só existe nesta máquina (fazer backup)
O assistente não pôde criar o repositório de backup: o envio de código para fora foi bloqueado pela política de segurança da sessão. Rode você mesmo:
```bash
gh repo create lucianoET/arquivo-cmms --private
U=https://github.com/lucianoET/arquivo-cmms.git
git -C ~/cmms-monorepo                    push $U HEAD:refs/heads/monorepo-raiz
git -C ~/cmms-monorepo/cmms-refrigeracao  push $U HEAD:refs/heads/refrigeracao-svelte
git -C ~/cmms-monorepo/cmms-paiol         push $U HEAD:refs/heads/xpaiol
```
Isso salva só o **histórico** (commits). O `~/cmms-monorepo` também tem **1184 arquivos alterados e não commitados**, que continuam só no disco.

## Commits locais ainda não enviados
- `aguada-web` +1 · `iot/firmware` (branch feat/airq-analisador-ac) +2 · `HAOS-Lucshouse` +1 · `DEV_luctronics` +1
- `erp` (pmoc-overlay): branch `design-system-luctronics`, ainda sem push
