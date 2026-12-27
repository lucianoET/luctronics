# luctronics: lista dos projetos

Este repositório guarda a **lista dos projetos**, a marca (`_marca/`), a planilha de nomes e os `.md`. O código fica nos repositórios da coluna GitHub. No lucnote, `~/Dev` é dividido por área: `luctronics/` (produtos e empresa; este repositório fica em `luctronics/marca`), `firmware/`, `bots/`, `games/`, `clientes/cmasm/`, `clientes/casa/` e `_arquivo/` (o que está parado).

Até 27/12/2026 esta pasta era um índice de atalhos (symlinks) gerados por `link.sh` a partir de `links.tsv`. Com tudo em `~/Dev` os atalhos só repetiam o que já está à vista, e foram retirados. Os dois arquivos estão no histórico do git.

| Projeto | O que é | GitHub | Pasta no lucnote | Estado |
|---|---|---|---|---|
| cmms | **plataforma oficial** (ex-`pmoc`); `main` publica a demonstração `luctronics.cmms`, `cmasm-estavel` publica `cmasm.cmms`. Os módulos são subpastas: `refrigeracao`, `maquinas`, `transportes`, `eletrica`, `fonoclama`, `predial`, `reparos`, `gestao`, `calibracao`, `mapa`, `paiois`, `almoxarifado`, `hidraulica`, `energia`, `cameras`, `tic`, `solicitacoes`, `equipes`, `bio`, `geral`, `ficha` | lucianoET/cmms | `~/Dev/luctronics/cmms` | **ativo** |
| Planta Mestre | planta vetorial em camadas | lucianoET/planta-mestre-cmasm | `~/Dev/clientes/cmasm/planta-mestre-cmasm` | **ativo** |
| Aguada | sistema web de telemetria hidráulica (FastAPI + MQTT), produto próprio; o `cmms` cuida da manutenção e do gerenciamento da rede e pode trocar dados com ele | lucianoET/aguada-web | `~/Dev/luctronics/aguada-web` | **ativo** |
| Firmware de sensores | ESP32 (node, gateway, comunicador) e a ponte `aguada-bridge.service` (no lucnote fica desligada; liga-se à mão para testes); começou no Aguada | lucianoET/firmware-sensores (ex-`aguada-firmware`) | `~/Dev/firmware/firmware-sensores` | **ativo** |
| ESPHome | dispositivos ESPHome e a bancada `arduino/sentinela` | lucianoET/esphome-devices | `~/Dev/firmware/esphome-devices` | ativo |
| Home Assistant do CMASM | inclui a pasta `aguada` | lucianoET/ha-cmasm | `~/Dev/clientes/cmasm/ha-cmasm` | **ativo** |
| Home Assistant de casa | | lucianoET/ha-lucshouse | `~/Dev/clientes/casa/ha-lucshouse` | ativo |
| Licita | ferramentas de licitação/PNCP | lucianoET/licita | `~/Dev/luctronics/licita` | **ativo** |
| Site | luctronics.com | lucianoET/luctronics-site | `~/Dev/luctronics/site` | **ativo** |
| Jogos | Capi e CMASM | lucianoET/capi-rpg · lucianoET/game-cmasm | `~/Dev/games/` | ativo |
| Bots | Mochi CYD, HABOT | lucianoET/DEV_BOT | `~/Dev/bots/DEV_BOT` | ativo |
| cmms.erp | núcleo FastAPI + SQLite antigo; o que falta portar está em `cmms/docs/backlog-cmms-erp.md` | lucianoET/cmms.erp (arquivado) | `~/Dev/_arquivo/cmms-erp` | arquivado |
| Paióis, versão anterior | coletor da rede interna; o atual está em `cmms/paiois` | lucianoET/cmms.paiol (arquivado) | `~/Dev/_arquivo/cmms.paiol` | arquivado |
| Monorepo antigo | `cmms-refrigeracao` (Svelte), `cmms-paiol`, `AirQ`, `cmms-servicos`, `cmms-mapa` e outros | lucianoET/arquivo-cmms | `~/Dev/_arquivo/cmms-monorepo` | arquivo |
| SisCalib, predial, fonoclama, CFTV, segurança | versões de antes do cmms | cmms.calibracao · cmms.predial · cmms.fonoclama · cmms.cftv · cmms.seguranca (arquivados) | dentro de `~/Dev/_arquivo/cmms-monorepo` | arquivados |
| Frigate e câmeras | quatro versões, nenhuma oficial | lucianoET/frigate (arquivado) e ramo `lucnote/dev-frigate-2026-12-27` do `arquivo-cmms` | `~/Dev/_arquivo/DEV_Frigate` | parado |
| DEV_luctronics | site antigo, `sentinela` e `fonoclama` repetidos (valem `luctronics-site` e `esphome-devices`) e uma configuração antiga do Home Assistant | lucianoET/DEV_luctronics · ramo `lucnote/dev-luctronics-homeassistant-2026-12-27` do `arquivo-cmms` | `~/Dev/_arquivo/DEV_luctronics` | parado |
| Home Assistant, versões antigas | `haos-master`, `LucHome-main` e dois backups que só existem aí | ramo `lucnote/dev-haos-2026-12-27` do `arquivo-cmms` · lucianoET/LucHome | `~/Dev/_arquivo/DEV_HAOS` | parado |
| Aguada no HA, cópia | igual a `ha-cmasm/aguada` | lucianoET/aguada-ha (arquivado) | | arquivado |
| `_marca/luctronics-identidade/` | identidade **v1.0** (logos, ícones, cartões QR, manual, gerador), fonte única da marca | este repo | | |
| `_marca/luctronics-tokens/` | tokens de cor/tipo e fontes, **fonte**; `cmms/shared/luctronics-tokens.css` e `fonts.css` são cópias | este repo | | |
| `luctronics-arvore-de-nomes.xlsx` | árvore de nomes | este repo | | |

Mapa por frente, com cópias e o que falta: https://claude.ai/artifact/FPgnLQs5BCigMp8yUYTRo3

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
- (noite) lucnote: `cmms-monorepo`, `cmms.paiol`, `DEV_HAOS` e `DEV_Frigate` foram movidas para `~/Dev/_arquivo`. As duas RuView e os zips dos bots foram para `~/Dev/.delete`. Os atalhos deste índice, o `links.tsv` e o `link.sh` foram retirados; ficou a lista acima.
- (noite) lucnote: `~/Dev` dividido por área (`luctronics/`, `firmware/`, `bots/`, `games/`, `clientes/`, `_arquivo/`). `aguada-firmware` foi para `firmware/firmware-sensores` e a ponte foi reinstalada no caminho novo. O Aguada continua produto próprio, não módulo do `cmms`.
- (noite) lucnote: `DEV_luctronics` foi para `~/Dev/_arquivo`. A pasta `homeassistant`, que não estava no git, foi salva no `arquivo-cmms`.

Pendências: ver `TODO.md` §6.

## Backup ✅ (27/10, conferido em 30/10)
`lucianoET/arquivo-cmms` (privado) tem os branches `monorepo-raiz` = `wip-2026-10-27` (inclui os 1184 arquivos que não estavam commitados), `refrigeracao-svelte` e `xpaiol`. Não precisa rodar de novo.
Os repositórios da tabela estão em dia com o GitHub (sem commits locais pendentes).

> Este repositório guarda só a lista, `_marca/`, a planilha e os `.md`. A identidade v0.1 (antiga pasta `luctronics-identidade/` na raiz) foi removida em 09/12/2026; está no histórico do git. O código fica nos repositórios da coluna GitHub.

