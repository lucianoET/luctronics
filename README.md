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

- (noite) Repositórios parados arquivados no GitHub (só leitura; para desfazer: `gh api -X PATCH repos/lucianoET/<repo> -F archived=false`): `cmms.fonoclama`, `cmms.cftv`, `cmms.seguranca`, `frigate`. Nenhum repositório foi apagado.
- (noite) `cmms`: PR 168 leva `energy/` para `docs/xenergia/`, tira `sentinela/` (a cópia que vale é `esphome-devices/arduino/sentinela`) e atualiza o coletor dos paióis com o que só existia no `cmms.paiol`.
- (noite) Aguada no Home Assistant: `ha-cmasm/aguada` e o repositório `aguada-ha` têm os mesmos 15 arquivos, byte a byte (o `aguada-ha` tem a mais 18 imagens). `esphome-devices/home_assistant` é outro desenho, de um reservatório só. Proposta, ainda não decidida: `ha-cmasm/aguada` fica como a única.
- **lucnote**: as pastas de código foram para `~/Dev` (`~/Dev/cmms`, `~/Dev/cmms-monorepo`, ...). `~/pmoc-overlay` e `~/cmms-monorepo` não existem mais; o `link.sh` acha os clones em `~/Dev` pelo repositório.
- **lucmac**: será formatada e devolvida (passa a `cmasm.mac`). Todo o código dela está no GitHub; os caminhos `/home/luciano/...` deixam de valer.
- (noite) O que só existia no lucnote foi para o `arquivo-cmms`: ramos `lucnote/dev-haos-2026-12-27`, `lucnote/dev-frigate-2026-12-27`, `lucnote/docker-config-2026-12-27`, `lucnote/cmms-paiol-wip-2026-12-27` e `lucnote/cmms-refrigeracao-wip-2026-12-27`, sem segredos nem backups grandes. Alterações pendentes em ramos `wip/lucnote-2026-12-27` de `aguada-firmware`, `aguada-web` e `cmms`.
- (noite) `aguada-firmware`: `main` avançado até `11ae1c4`. `aguada-ha` arquivado no GitHub (igual a `ha-cmasm/aguada`). `LucHome` e `DEV` continuam abertos: têm conteúdo próprio.
- (noite) lucnote: o que pode ser apagado foi movido para `~/Dev/.delete` (clone antigo `xSeguranca`, `vigilancia-integrada-v1.0.0`, instaladores Camlytics, `dev_IA`). Quem esvazia é o dono.
- Mapa por frente (versão que vale, cópias, o que falta): https://claude.ai/artifact/FPgnLQs5BCigMp8yUYTRo3

Pendências: ver `TODO.md` §6.

## Backup ✅ (27/10, conferido em 30/10)
`lucianoET/arquivo-cmms` (privado) tem os branches `monorepo-raiz` = `wip-2026-10-27` (inclui os 1184 arquivos que não estavam commitados), `refrigeracao-svelte` e `xpaiol`. Não precisa rodar de novo.
Os repositórios da tabela estão em dia com o GitHub (sem commits locais pendentes).

> Este repositório guarda só o índice, `_marca/`, a planilha e os `.md`. A identidade v0.1 (antiga pasta `luctronics-identidade/` na raiz) foi removida em 09/12/2026; está no histórico do git. O código fica nos repositórios da coluna GitHub.

## Atalhos em cada máquina
Os atalhos não ficam no git (estão no `.gitignore`): cada máquina gera os seus com `./link.sh`, a partir de `links.tsv`. Rode depois de clonar ou de um `git pull`.
- A segunda coluna do `links.tsv` é o caminho no lucnote, onde tudo fica em `~/Dev` desde 27/12/2026. Em outra máquina, o script procura o clone do mesmo repositório.
Para um atalho novo, acrescente uma linha em `links.tsv` e rode `./link.sh` de novo. O script também apaga os atalhos que saíram do `links.tsv` (só symlinks) e regera o `.gitignore`.
