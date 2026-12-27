# TODO: luc (gerado em 27/10/2026)

O que já foi feito automaticamente está no fim deste arquivo. O que falta precisa de você porque envolve **enviar código para o GitHub**, **publicar no ar** ou **uma decisão sua**. Esse tipo de ação foi bloqueado para o assistente.

## 1. Backup do que só existe nesta máquina — ✅ FEITO (27/10)
- [x] `lucianoET/arquivo-cmms` (privado) com os branches: `monorepo-raiz`, `refrigeracao-svelte` (80 commits), `xpaiol` e `wip-2026-10-27`.
- [x] Os 1184 arquivos do `~/cmms-monorepo` foram commitados no branch `wip-2026-10-27` e enviados. Eram 1169 remoções de `.reference_readonly` (o conteúdo continua no histórico), 2 alterações e 13 arquivos novos (plantas do mapa, 6,9 MB). A pasta local ficou nesse branch.
- [x] Remotos mortos agora apontam para `arquivo-cmms` (monorepo e cmms-paiol).

## 2. Publicar o que foi commitado aqui
- [ ] **ERP** (`~/luctronics/erp` = pmoc-overlay), branch `design-system-luctronics`, 2 commits (tokens + portal + login):
```bash
cd ~/pmoc-overlay && git push -u origin design-system-luctronics
gh pr create --base main --title "Design system Luctronics: tokens, portal ERP, login"
```
  ⚠ O branch parte de `transportes-ux-manutencao`: faça o merge do PR de Transportes **antes**.
- [x] **Site**: commit rebaseado sobre o ImgBot e enviado (`b37f1cb`).
- [x] **Deploy do site** (27/10): os 4 endereços `/q/*` respondem 302 e chegam ao destino com 200.
- [x] **ERP**: PRs #77 (Transportes) e #78 (design system) com merge feito; o portal novo está no ar em pmoc-orcin. A pasta local voltou para a `main` e os branches já mesclados foram apagados.
- [x] Commits antigos enviados. O `aguada-web` teve conflito no `dashboard.html`, já resolvido: banner com os alarmes do backend + contagem de offline (`d981389`). **Abra o dashboard uma vez para conferir.**

## 3. Segurança — decidir
- [x] Os 5 repositórios com dados do CMASM agora são **privados** (pmoc, cmms.erp, cmms.calibracao, cmms.predial, DEV_luctronics).
- [ ] Revisar se há chaves no histórico do `pmoc` (`supabase-config.js`). A chave anônima do Supabase pode ficar pública; a `service_role`, nunca.

## 4. Arrumação
- [x] `iot/esphome`: o remoto está certo. A pasta é o próprio repositório `workspace_comunicador` (privado, mesmo histórico, em dia); só o nome da pasta é diferente. O `secrets.yaml` está no .gitignore.
- [ ] Repositórios duplicados (mesmo remoto em pastas diferentes) para conferir e apagar a cópia velha:
  - `aguada-firmware` ×3: `DEV_ESP32 firmwares/.delete/…`, `DEV_luctronics/.reference/…` e `iot/firmware`
  - `xCFTV` ×2: `DEV_Frigate/xCFTV` (07/2026) e `cmms-monorepo/cmms-cftv` (08/2026)
  - `xSeguranca` ×2 · `cmms.calibracao` ×3 · `workspace_comunicador` ×3
- [ ] Paiol: `xpaiol` está arquivado. Restam duas versões vivas que divergiram: `pmoc/paiois` (nuvem) e `cmms.paiol` (rede interna, tem `cadastro.py`, `gerar_inventario.py` e `inventario.json` a mais no coletor). Decidir se ficam as duas (nuvem + local) ou se uma absorve a outra.
- [ ] Opcional: mover as pastas de verdade para `~/luctronics/…` (hoje são atalhos). Antes, pare o `bridge.py`, que roda de dentro de `iot/firmware`.

- [x] (09/12) Índice reorganizado: módulos vivos apontam para as subpastas do `pmoc`; repositórios parados (`cmms.calibracao`, `cmms.predial`, `cmms.fonoclama`, `cmms.cftv`, `cmms.seguranca`, `frigate`, `arquivo-cmms`) foram para `_arquivo/` no índice e em `~/Dev/_arquivo/` na lucmac. Novos atalhos: `mapa/planta-mestre`, `compras/licita`.
- [x] Calibração (10/12): o oficial é o `/calibracao` do `cmms`, que recebeu os 496 instrumentos. O SisCalib (`cmms.calibracao`) foi descontinuado e está arquivado no GitHub.
- [ ] No lucnote: rodar `git pull && ./link.sh` aqui e conferir que `~/pmoc-overlay/<módulo>` existe para cada atalho de `manutencao/`.

## 5. Design system — falta aplicar
- [x] Calibração (11/12) e Refrigeração (13/12) passaram ao layout padrão da plataforma. O Mapa continua com a pele escura própria (D-01).
- [ ] Nome definitivo da plataforma: hoje é "ERP". Candidatos: Aty, Arandu, Ordo, Vigil.
- [ ] Decisões em aberto na planilha: Estoque, Acesso e BMS.
- [ ] Imprimir os cartões QR: liberado, os redirecionamentos estão no ar.

## 6. Arrumação de 27/12/2026
Plano: https://claude.ai/artifact/5ev2yXMbcspVGP9KMS3QEh. Etapas 1 a 3 aprovadas (salvar, ramos, índice). Mover e apagar pastas não foi aprovado.
- [x] `cmms`: 103 ramos remotos mesclados apagados (lista em `~/Dev/ramos-apagados-cmms-2026-12-27.tsv`, lucmac).
- [x] lucmac: `aguada-firmware` (`7a00a2b`), `aguada-web` (`d175485`) e `luctronics` (`ea59cf4`) salvos em ramos `wip/lucmac-2026-12-27`.
- [ ] `cmms`: decidir o ramo `explore_new_task` (1 commit de 04/09, rascunho da Onda B de Gestão que o `main` refez de outro jeito): apagar ou guardar.
- [ ] `cmms.erp`: o ramo `claude/project-thread-5c94a5` tem 19 commits da revisão de 12/2026 fora do `main`. O merge é limpo; exige desarquivar, mesclar e arquivar de novo.
- [x] lucnote: `cmms-ReadOnly-ref` inteiro enviado ao `arquivo-cmms` (ramos `pmoc-readonly-ref`, `pmoc-readonly-ref-wip` e `readonly-ref/lucnote-2026-12-27`) e a pasta apagada. O `.env` da cópia antiga do Aguada ficou em `~/aguada.env.de-cmms-ReadOnly-ref-2026-12-27`.
- [x] lucmac: Anet A8, capi-assets, nano-oled-test e capturas do Yeti enviados a ramos `lucmac/…` do `arquivo-cmms` e apagados.
- [ ] `arquivo-cmms` continua aberto (não arquivado) enquanto recebe material antigo. Arquivar quando não houver mais nada a guardar.
- [ ] `~/cmms-backup.key` (lucmac): chave que abre os backups do banco. Manter uma segunda cópia fora da máquina.
- [ ] `~/homelab` (lucmac): em uso pelo Frigate e pelo Mosquitto. `secrets.yaml`, `.jwt_secret` e o estado do Home Assistant não têm cópia.
- [ ] `aguada-firmware/firmware/field_terminal/secrets.ini` e a alteração local do `aguada-web/.env` (lucmac): credenciais, só nessa máquina.
- [ ] Os fontes antigos de firmware no ramo `readonly-ref/lucnote-2026-12-27` trazem senha de Wi-Fi no código: trocar a senha se ainda estiver em uso.
- [ ] Descrição deste repositório no GitHub diz "Monorepo for luctronics apps"; o certo é "Índice dos projetos Luctronics (atalhos, marca e nomes)".

---
## Já feito (27/10)
- **ERP:** tokens Luctronics, fontes locais, portal agrupado por sistema, acento de cada módulo pela cor do grupo, login com tile do grupo e sem "PMOC/CMASM". Testes: 1633/1633. Commits `b563dbd` e `0983cf3`.
- **Site:** redirecionamentos `/q/aguada`, `/q/cmms`, `/q/refrigeracao` e `/q/*` no `netlify.toml`. Commit `7416a91`.
- **`~/luctronics`:** índice por grupo (atalhos), `_marca/` (identidade e tokens), planilha de nomes, README e este TODO.
