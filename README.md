# ~/luctronics: mapa dos projetos

Esta pasta é um **índice**: cada item é um atalho (symlink) para onde o código já está. Nada foi movido, então nenhum caminho antigo quebrou (VS Code, Claude, o `bridge.py` rodando, os submódulos).
Para desfazer: `rm -r ~/luctronics`. Isso apaga só os atalhos.

| Pasta | O que é | GitHub | Estado |
|---|---|---|---|
| `erp` | **plataforma oficial `cmms`** (ex-`pmoc`; instâncias `cmasm.cmms` e `luctronics.cmms`) | lucianoET/cmms | **ativo** (produção na Cloudflare) |
| `manutencao/{refrigeracao,maquinas,transportes,eletrica,fonoclama,predial,reparos,gestao}` | módulos do cmms | lucianoET/cmms (subpastas) | **ativo** |
| (sem atalho) | módulos novos do cmms desde 12/2026: `almoxarifado`, `hidraulica`, `energia`, `cameras`, `tic`, `solicitacoes`, `equipes`, `bio`, `geral`, `ficha` | lucianoET/cmms (subpastas) | **ativo**; abrir por `erp/<módulo>` |
| `calibracao/calibracao` | módulo de calibração do cmms | lucianoET/cmms:calibracao | **ativo** |
| `mapa/mapa` · `mapa/planta-mestre` | mapa Leaflet do pmoc · planta vetorial | cmms:mapa · lucianoET/planta-mestre-cmasm | **ativo** |
| `bms/aguada-web` | supervisório Aguada | lucianoET/aguada-web | **ativo** |
| `bms/ha-cmasm` | Home Assistant do CMASM | lucianoET/ha-cmasm | **ativo** |
| `bms/paiol-pmoc` | paióis na nuvem (Supabase) | lucianoET/cmms:paiois | **ativo** — ver TODO §4 |
| `bms/paiol-local` | paióis na rede interna (coletor + SE-10) | lucianoET/cmms.paiol | **ativo** — ver TODO §4 |
| `iot/firmware` | firmware ESP32 (node, gateway, comunicador) | lucianoET/aguada-firmware | **ativo** |
| `iot/esphome` | dispositivos ESPHome | lucianoET/esphome-devices | ativo |
| `compras/licita` | ferramentas de licitação/PNCP | lucianoET/licita | **ativo** |
| `site` | luctronics.com | lucianoET/luctronics-site | **ativo** |
| `_arquivo/erp-core` | núcleo FastAPI + SQLite antigo; backlog em `cmms/docs/backlog-cmms-erp.md` | lucianoET/cmms.erp (**arquivado no GitHub**) | arquivado em 09/12/2026 |
| `_arquivo/calibracao-siscalib` | SisCalib standalone (496 instrumentos) | lucianoET/cmms.calibracao | parado desde 08/2026 |
| `_arquivo/predial-antigo` · `fonoclama-antigo` | versões antes do cmms | cmms.predial · cmms.fonoclama | substituídos pelo pmoc |
| `_arquivo/cftv` · `seguranca-acesso` · `frigate` | CFTV, controle de acesso, Frigate | cmms.cftv · cmms.seguranca · frigate | parados |
| `_arquivo/cmms-monorepo` · `refrigeracao-svelte` · `xpaiol` · `airq` | monorepo antigo e seus restos | lucianoET/arquivo-cmms | arquivo |
| `_marca/luctronics-identidade/` | identidade **v1.0** (logos, ícones, cartões QR, manual, gerador) — fonte única da marca | este repo | — |
| `_marca/luctronics-tokens/` | tokens de cor/tipo e fontes — **fonte**; `cmms/shared/luctronics-tokens.css` e `fonts.css` são cópias | este repo | — |
| `luctronics-arvore-de-nomes.xlsx` | árvore de nomes | este repo | — |

A fonte da tabela é o `links.tsv`. Na lucmac, os repositórios parados ficam em `~/Dev/_arquivo/` (o `link.sh` acha os clones lá).

**Pendências: veja `TODO.md`.**

## Arrumação de 27/12/2026
Plano completo: https://claude.ai/artifact/5ev2yXMbcspVGP9KMS3QEh. Feito até aqui:
- `cmms`: 103 ramos remotos já mesclados foram apagados. Restam `main`, `cmasm-estavel`, `explore_new_task` (1 commit de rascunho fora do `main`) e os ramos de trabalho em andamento. A lista apagada, com o sha de cada um, está em `~/Dev/ramos-apagados-cmms-2026-12-27.tsv` na lucmac; para restaurar: `git push origin <sha>:refs/heads/<ramo>`.
- Trabalho que só existia na lucmac foi enviado em ramos `wip/lucmac-2026-12-27` de `aguada-firmware`, `aguada-web` e deste repositório (dois HTML de `_arquivo/`).
- Nenhuma pasta foi movida ou apagada. Os caminhos de `links.tsv` continuam os de antes.

- (tarde) O material de referência do lucnote (`cmms-ReadOnly-ref`: 126 documentos, bancos antigos, `aguada.db`) e pastas avulsas da lucmac (Anet A8, capi-assets, testes) foram para ramos `readonly-ref/…` e `lucmac/…` do `arquivo-cmms`, conferidos por hash, e as pastas locais foram apagadas. O `~/homelab` da lucmac fica: Frigate e Mosquitto rodam dele (configuração no ramo `lucmac/homelab-2026-12-27`).

Pendências: ver `TODO.md` §6.

## Backup ✅ (27/10, conferido em 30/10)
`lucianoET/arquivo-cmms` (privado) tem os branches `monorepo-raiz` = `wip-2026-10-27` (inclui os 1184 arquivos que não estavam commitados), `refrigeracao-svelte` e `xpaiol`. Não precisa rodar de novo.
Os repositórios da tabela estão em dia com o GitHub (sem commits locais pendentes).

> Este repositório guarda só o índice, `_marca/`, a planilha e os `.md`. A identidade v0.1 (antiga pasta `luctronics-identidade/` na raiz) foi removida em 09/12/2026; está no histórico do git. O código fica nos repositórios da coluna GitHub.

## Atalhos em cada máquina
Os atalhos não ficam no git (estão no `.gitignore`): cada máquina gera os seus com `./link.sh`, a partir de `links.tsv`. Rode depois de clonar ou de um `git pull`.
- **lucnote**: usa os caminhos originais (`~/pmoc-overlay`, `~/cmms-monorepo/…`), então tudo fica como antes.
- **lucmac** (dev/teste CMASM): não tem esses caminhos; o script acha o clone do mesmo repositório em `~/Dev`.
Para um atalho novo, acrescente uma linha em `links.tsv` e rode `./link.sh` de novo. O script também apaga os atalhos que saíram do `links.tsv` (só symlinks) e regera o `.gitignore`.
