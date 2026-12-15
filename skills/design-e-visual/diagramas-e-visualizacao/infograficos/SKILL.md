---
name: infograficos
description: Transform sources (text, PDF, link, transcript) into a one-page visual infographic as editable HTML then JPG. Use when Felipe asks for infográfico, resumo visual, página de dados or CV visual. Triggers: infográfico, resumo visual, transforma isso numa página.
---

# Infográficos — SKILL-HERMES-INFO-001

- **Status:** TESTED (criada em 2026-12-08 a pedido do Felipe, a partir da função de infográficos do NotebookLM; referências visuais dele arquivadas em `references/`. Homologação 2026-12-08: infográfico "Café de cogumelo: o que vale a pena" montado dos dados reais da conversa, renderizado e conferido visualmente — sem overflow, números rastreáveis às fontes; entregue em `~/workspace/infograficos/cafe-de-cogumelo/`)
- **Ideia central:** fazer o que o NotebookLM faz — transformar fontes (texto, PDF, link, vídeo, dados soltos) num infográfico de uma página — com uma vantagem: o texto é renderizado de verdade em HTML, então **nunca sai letra errada**, e o arquivo-fonte fica editável.

## Quando usar / Quando NÃO usar

- Use quando Felipe pede um infográfico, um "resumo visual", uma página de dados, um CV infográfico, ou manda material dizendo "transforma isso numa página".
- NÃO usar para gráficos científicos precisos, resumos de vídeo sem transcrição, ou quando a fonte é fraca demais (avisar antes).

## Entradas

- Fonte(s): texto colado, arquivo (PDF/doc/txt), link, transcrição, ou tema com dados já verificados na conversa.
- Formato: padrão retrato 1080×1350; 1080×1920 se o conteúdo for longo; A4 sob pedido.
- Paleta: uma das 3 de `references/estilo.md` (perguntar só se o tema não sugerir nenhuma).

## Procedimento

1. **Ler o DNA visual** em `references/estilo.md` antes de montar (obrigatório — é o gosto dele, não template genérico).
2. **Síntese da fonte:** extrair do material SOMENTE o que está nele: título, 4–8 blocos, cada bloco com (número herói OU título curto) + explicação de 1–2 linhas + ícone. Número sem fonte não entra; dado que falta não se inventa — se a fonte for fraca, avisar antes de montar.
3. **Escolher o layout pelo tipo de conteúdo:**
   - Dados/estatísticas → **Stat Cards** (cartões com número gigante, modelo "Who Are Refugees?")
   - Pessoa/CV/perfil → **Sidebar** (coluna escura com foto circular + coluna principal, modelo ref-01)
   - Passos/hábitos/processo → **Passos Numerados** (modelo Runrun.it) ou **Funil** (modelo Handle)
   - Misto/comparativo → **Grade de Seções** com mini-gráficos (barras, donut, timeline — modelo Business Infographics)
4. **Montar o HTML** a partir de `assets/template-base.html` (copiar, nunca editar o template no lugar), preenchendo os blocos. Ícones: SVG inline simples (flat, traço ou sólido de uma cor) — nada de emoji como ícone.
5. **Renderizar** com o Chromium headless:
   ```sh
   ~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell \
     --headless --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
     --window-size=1080,1350 --screenshot=saida.png file:///caminho/infografico.html
   ```
   (ajustar `--window-size` ao formato escolhido; scale-factor 2 = nitidez de retina)
6. **Converter pra JPG** (o app iOS dele não renderiza WebP e JPG é o padrão de entrega dele): `ffmpeg -i saida.png -q:v 3 saida.jpg`
7. **QC visual obrigatório:** ler a imagem renderizada (`muse.read` no JPG) e conferir: texto sem corte/overflow, números conferem com a fonte, blocos alinhados, nenhum bloco vazio. Falhou → corrigir o HTML e renderizar de novo. Nunca entregar sem olhar o render.
8. **Entregar** o JPG anexado na conversa + guardar HTML e JPG em `~/workspace/infograficos/<slug-do-tema>/`.

## Checklist de verificação

- [ ] Todo número da página existe na fonte (rastreável)
- [ ] Título + subtítulo em ≤ 2 linhas cada
- [ ] 4–8 blocos, cada um com ícone e no máximo 2 linhas de explicação
- [ ] Uma paleta só, das aprovadas em `references/estilo.md`
- [ ] Render conferido visualmente, sem overflow nem corte
- [ ] Entrega em JPG (nunca WebP/PNG solto pro Felipe)
- [ ] HTML fonte preservado e editável

## Limites

- Não resume vídeo sem transcrição acessível; link que não abre = pedir o conteúdo.
- Não é ferramenta de chart preciso (gráfico científico) — é página de comunicação.
- Foto de pessoa só no layout CV/perfil, e só foto que o Felipe fornecer.

### Changelog
- 2026-12-15 — Poseidon daily: added YAML frontmatter with strong description and triggers, explicit When NOT to use, renamed checklist to Checklist de verificação.
