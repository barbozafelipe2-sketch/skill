---
name: design-e-branding-contraste-tipografia-e-tokens-apolo
description: Audit and correct product design/branding to guarantee accessible contrast, adequate touch targets, centralized tokens (color, typography, spacing) and visual hierarchy with one highlight per screen so the brand remains coherent across the product. Use when reviewing or building an interface/screen before publishing, detecting illegible text, small mobile buttons or scattered visual values, or documenting tokens and breakpoint scale. Triggers: design branding, contrast audit, touch targets, design tokens, visual hierarchy, WCAG contrast, mobile legibility, breakpoints.
---

# SKILL-CC-REF-12 — Design e Branding: contraste, tipografia e tokens (Apolo)

- **ID:** SKILL-CC-REF-12
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_12_DESIGN_E_BRANDING — Contraste, tipografia e tokens (Apolo).md`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a auditar e corrigir design/branding de um produto garantindo contraste acessível, alvos de toque adequados, tokens centralizados (cor, tipografia e espaçamento) e hierarquia visual com um destaque por tela, para que a marca seja coerente — mesma paleta, mesmos tamanhos e mesmos componentes em todo o produto.

## Quando usar (gatilho)
- Ao revisar ou construir uma interface/tela antes de publicar.
- Ao detectar texto ilegível, botões pequenos no mobile ou valores visuais soltos e inconsistentes espalhados pelo produto.
- Ao documentar tokens e a escala de breakpoints de um projeto.

## Quando NÃO usar

- Aplicando critérios de contraste e tamanho de alvo sem conferir o texto oficial (WCAG 2.2, Human Interface Guidelines, Material Design) — o item é RASCUNHO baseado em conhecimento de treino do Apolo (14/11/2026).
- Como resultado testado — nada foi testado nesta versão; a hipótese de que consolidar tokens reduz regressão visual ainda é a validar.
- Ignorando as pendências declaradas do item: checklist de contraste automatizado no projeto e guia curto de componentes (botão, campo, cartão) com tokens.

## Entradas
- A interface/produto a auditar (telas, pares texto/fundo usados, componentes).
- Acesso para testar em tela pequena.
- Fontes oficiais de referência citadas no item: WCAG 2.2 (W3C), Human Interface Guidelines (Apple) e Material Design (Google).

## Saídas
- Interface auditada/corrigida quanto a contraste, legibilidade, alvos de toque e foco visível.
- Tokens de cor, tipografia e espaçamento documentados em um único lugar, com a escala de breakpoints.

## Procedimento
1. Medir o contraste de cada par texto/fundo usado, conferindo o mínimo de 4.5:1 para texto normal e 3:1 para texto grande (WCAG 2.x; conferir o texto oficial da 2.2).
2. Verificar o tamanho mínimo de texto legível em mobile, evitando corpo abaixo de 12 px.
3. Verificar os alvos de toque nas áreas de ação: pelo menos 44 px (recomendação Apple) ou 48 dp (Material); o critério formal da WCAG 2.2 é 24 px com exceções.
4. Garantir foco visível em todos os elementos interativos.
5. Centralizar os tokens de cor, tipografia e espaçamento em um lugar só, eliminando valores soltos espalhados.
6. Revisar a hierarquia visual: um destaque por tela — muitos destaques equivalem a nenhum.
7. Documentar os tokens e a escala de breakpoints.
8. Testar em tela pequena antes de publicar.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Fontes oficiais citadas: WCAG 2.2 (W3C), Human Interface Guidelines (Apple), Material Design (Google).

## Limites e riscos
- Item marcado como RASCUNHO, com base em conhecimento de treino do Apolo (14/11/2026): critérios de contraste e tamanho de alvo devem ser conferidos no texto oficial.
- Nada foi testado nesta versão específica; a hipótese de que consolidar tokens reduz regressão visual ainda é a validar no próximo refactor.
- Caso real citado no item (não um teste desta skill): a auditoria do front-end do zeus-proxy encontrou inputs a 11,5 px e alvos de 26–38 px no mobile.
- Pendências declaradas: checklist de contraste automatizado no projeto e guia curto de componentes (botão, campo, cartão) com tokens.

## Critérios de aceite
- Checklist do item integralmente verificado: contraste medido em cada par texto/fundo; texto de corpo ≥ 12 px no mobile; alvos de ação ≥ 44 px; foco visível em todos os interativos; teste em tela pequena feito antes de publicar; tokens e breakpoints documentados.

## Verification checklist
- [ ] Contraste medido em cada par texto/fundo (4.5:1 normal, 3:1 grande; conferir WCAG 2.2 oficial).
- [ ] Texto de corpo ≥ 12 px no mobile; alvos de ação ≥ 44 px (ou 48 dp).
- [ ] Foco visível em todos os elementos interativos.
- [ ] Tokens de cor, tipografia e espaçamento centralizados; valores soltos eliminados.
- [ ] Hierarquia visual: um único destaque por tela.
- [ ] Tokens e escala de breakpoints documentados.
- [ ] Teste em tela pequena realizado antes de publicar.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
