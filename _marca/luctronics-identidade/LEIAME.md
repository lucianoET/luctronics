# Luctronics — identidade v1.0 (dez/2026)

## O que mudou da v0.1
- **Símbolo:** o "L" virou uma trilha de circuito com curva de 45° terminando numa via (anel). O desenho v0.1 (degrau + nó cheio) lia como "Lr" em tamanho pequeno. Aprovado em 05/12/2026.
- **Logotipo:** mesmo nome, Inter Display Bold em curvas, uma cor só. No negativo o bloco fica Azul Sinal.
- **Favicon** com traço mais grosso para 16–48 px, mais `favicon.ico` e `apple-touch-icon.png`.
- **Novas versões:** com descritor ("CONTROLE · MONITORAMENTO · GESTÃO"), vertical negativo, mono branco, símbolo "online" (via verde, só em interface).
- **3 ícones novos** de serviço em `icones/traco/`, `sprite.svg` e `icones.json`: `domotica`, `redes`, `controle-industrial`. Ainda faltam em `contorno/` e `app/`.
- **`imagens/`:** OG do site, prévia do GitHub, banner LinkedIn, post, story, avatar, assinatura de e-mail e o padrão de trilhas em SVG.
- **`docs/`:** manual de marca (PDF, 15 págs., inclui arquitetura de nomes luctronics.cmms / cmms.<módulo>) e brochura comercial (PDF, 4 págs.).
- **`gerador/`:** scripts Python + Chrome headless que geram logos, imagens, manual e brochura. `LX_SIMBOLO=A` regera com o símbolo v0.1.
- Cores, fontes e tokens: **sem mudança**.

### Pendente
- Os cartões QR (`cartoes-qr/`) ainda têm o símbolo v0.1 no centro: regerar antes da próxima impressão.

---

## Base: identidade v0.1

Todos os SVGs vêm com o texto e os traços já **convertidos em contorno**: não precisam de fonte instalada e importam direto no fatiador, no plotter de recorte ou na gravação a laser.

## Pastas
- `logos/`: símbolo (preto, branco, azul), favicon, horizontal (cor, negativo, mono), wordmark, vertical, mais os lockups de Aguada, CMMS, Refrigeração e dos grupos (Core, BMS, Segurança, Calibração). Os PNGs ficam em `logos/png/`.
- `icones/traco/`: ícones de 24 px com traço 1,75, em `currentColor`. São os que vão nos apps.
- `icones/contorno/`: os mesmos ícones já preenchidos, para impressão, laser e 3D.
- `icones/app/`: app icons de 512 px na cor do grupo. Os PNGs ficam em `app-png/`.
- `icones/sprite.svg`: todos os ícones como `<symbol id="lux-…">`, para usar com `<svg><use href="sprite.svg#lux-aguada"/></svg>`.
- `icones/icones.json`: os paths, a família e a cor de cada ícone.
- `cartoes-qr/`: 4 cartões de 60 × 94 mm.

## Cores por grupo
A cor mostra o grupo; o ícone mostra o módulo.

| Grupo | Cor |
|---|---|
| Core | #1A2240 |
| Manutenção (CMMS) | #C2410C |
| Calibração | #6D28D9 |
| BMS | #0E7490 |
| Segurança | #9F1239 |
| Produtos IoT / marca | #0057FF |

## Cartões QR
| Cartão | Conteúdo do QR | Versão | Módulo |
|---|---|---|---|
| luctronics | https://luctronics.com.br | 4 (33×33) | 1,33 mm |
| aguada | https://luctronics.com.br/q/aguada | 4 | 1,33 mm |
| cmms | https://luctronics.com.br/q/cmms | 4 | 1,33 mm |
| refrigeracao | https://luctronics.com.br/q/refrigeracao | 5 (37×37) | 1,19 mm |

- Correção de erro nível **H** (até ~30% de dano). O logo central ocupa menos de 9% da área do código.
- Todos os códigos foram testados com leitor (zxing), tanto no adesivo quanto na prévia 3D, inclusive com a imagem reduzida a 25%.
- **Crie os redirecionamentos antes de distribuir os cartões.** Já configurado no site (Netlify, `luctronics-site/netlify.toml`, commit 7416a91). Equivalente em formato Vercel:
  ```json
  { "redirects": [
    { "source": "/q/aguada", "destination": "/produtos/aguada", "permanent": false },
    { "source": "/q/cmms", "destination": "https://pmoc-orcin.vercel.app/", "permanent": false },
    { "source": "/q/refrigeracao", "destination": "https://pmoc-orcin.vercel.app/refrigeracao", "permanent": false }
  ] }
  ```
  Use `permanent: false` (307): assim dá para trocar o destino depois sem o navegador guardar o antigo em cache.

### Adesivo
- `folha-A4-adesivos.pdf`: 4 cartões na escala 100%, com a linha de corte magenta (`CutContour`, padrão de plotter e de gráfica).
- Material: vinil branco fosco com laminação. O brilho atrapalha a leitura do QR sob luz direta.
- Não reduza abaixo de 40 mm de lado no QR, o que equivale a cerca de 1,1 mm por módulo.

### Impressão 3D (2 cores)
Cada cartão tem dois arquivos com **a mesma caixa (60 × 94 mm)**. A moldura escura vai até a borda justamente para os dois importarem alinhados:
- `*-3d-base.svg`: a placa. Extrudar 2,0 mm em filamento **branco**.
- `*-3d-topo.svg`: QR, logo, título e moldura. Extrudar 0,6 mm (3 camadas de 0,2 mm) em filamento **preto**, apoiado sobre a base em Z = 2,0 mm.

No Bambu Studio ou no Orca:
1. Importe a base e escale para 60 mm.
2. Clique com o botão direito na base, escolha *Adicionar peça*, depois *Carregar* e selecione o topo. Ajuste Z = 2 mm e cor 2.
3. Sem AMS: mantenha tudo numa peça só e insira uma *pausa/troca de filamento* na altura de 2,0 mm.

No PrusaSlicer, use *Adicionar peça* e depois *Importar SVG*, com o mesmo procedimento.

Recomendações:
- Bico de 0,4 mm e camadas de 0,2 mm.
- Primeira camada lisa, de preferência sobre placa texturizada PEI.
- Faça um teste de leitura com o celular antes de imprimir em lote.

Na versão 3D o subtítulo e a URL foram retirados de propósito: ficariam finos demais para o bico de 0,4 mm.

## Fontes
Inter e JetBrains Mono, ambas com licença SIL OFL (uso comercial livre). Nos apps, empacote os arquivos `.woff2` junto com o código: a rede do CMASM não tem internet.
