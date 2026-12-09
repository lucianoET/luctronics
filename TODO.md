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
- [ ] Calibração: o `pmoc/calibracao` tem 38 instrumentos; o SisCalib (`cmms.calibracao`) tinha 496 e a decisão de 10/2026 era instalar localmente. Confirmar qual é o oficial.
- [ ] No lucnote: rodar `git pull && ./link.sh` aqui e conferir que `~/pmoc-overlay/<módulo>` existe para cada atalho de `manutencao/`.

## 5. Design system — falta aplicar
- [ ] **Refrigeração v2.8, Calibração e Mapa** não usam os tokens novos. Isso é decisão registrada nos testes (D-04, D-05, D-01): esses módulos não podem referenciar `shared/`. Se quiser os tokens neles, a decisão precisa mudar primeiro.
- [ ] Nome definitivo da plataforma: hoje é "ERP". Candidatos: Aty, Arandu, Ordo, Vigil.
- [ ] Decisões em aberto na planilha: Estoque, Acesso e BMS.
- [ ] Imprimir os cartões QR: liberado, os redirecionamentos estão no ar.

---
## Já feito (27/10)
- **ERP:** tokens Luctronics, fontes locais, portal agrupado por sistema, acento de cada módulo pela cor do grupo, login com tile do grupo e sem "PMOC/CMASM". Testes: 1633/1633. Commits `b563dbd` e `0983cf3`.
- **Site:** redirecionamentos `/q/aguada`, `/q/cmms`, `/q/refrigeracao` e `/q/*` no `netlify.toml`. Commit `7416a91`.
- **`~/luctronics`:** índice por grupo (atalhos), `_marca/` (identidade e tokens), planilha de nomes, README e este TODO.
