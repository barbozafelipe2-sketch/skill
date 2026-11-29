# SKILL-CC-REF-02 — Ads: operação de mídia paga (Apolo)

- **ID:** SKILL-CC-REF-02
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_02_ADS — Operação de mídia paga (Apolo).md`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a estruturar e operar campanhas de mídia paga seguindo a hierarquia comum das plataformas (campanha → conjunto/grupo → anúncio), com objetivo e KPI definidos antes do gasto, mensuração confirmada e testes de uma variável por vez.

## Quando usar (gatilho)
- Ao criar ou revisar uma campanha no Meta Ads Manager, Google Ads ou TikTok for Business.
- Ao decidir a métrica principal de uma campanha conforme o objetivo (alcance, tráfego, conversão ou vídeo).
- Antes de gastar em campanha nova, para validar pixel/tag e critério de parada.

## Quando NÃO usar
- Sem objetivo e KPI principal definidos, ou sem pixel/tag e eventos de conversão confirmados — o próprio procedimento exige essas validações antes de qualquer gasto.
- Como garantia de resultado ou capacidade certificada: o item é um rascunho DOCUMENTED, não testado em conta real (ver Limites e riscos).
- Com números marcados [a verificar] no item tratados como fato — eles não entram como fato até a verificação (ver Limites e riscos).

## Entradas
- Objetivo da campanha e KPI principal definidos.
- Pixel/tag instalado e eventos de conversão a confirmar.
- Orçamento e critério de parada (ex.: pausar após X de gasto sem conversão — número a definir pelo gestor).
- Landing page correspondente ao anúncio.

## Saídas
- Campanha estruturada com objetivo, KPI, hipótese, critério de parada e mensuração verificada, pronta para teste controlado.

## Procedimento
1. Definir objetivo e KPI principal antes de abrir a campanha, seguindo a correspondência do item: alcance = CPM; tráfego = CPC/CTR; conversão = CPA/ROAS; vídeo = CPV.
2. Registrar a hipótese e o critério de parada antes de gastar.
3. Confirmar pixel/tag e eventos de conversão funcionando antes de qualquer gasto.
4. Estruturar na hierarquia campanha (objetivo) → conjunto/grupo (público, orçamento, posicionamento) → anúncio (criativo), consolidando conjuntos em vez de criar muitos pequenos — campanhas novas precisam de volume de dados e a fragmentação atrapalha o aprendizado do algoritmo.
5. Testar uma variável por vez (criativo, público ou oferta).
6. Revisar a política de anúncios: criativo, público e landing page são revisados juntos; anúncios de crédito, saúde, político e atributos pessoais têm regras próprias.
7. Conferir se o preço do anúncio bate com a landing page.
8. Preferir Ads Manager/Google Ads (ferramenta completa) ao boost (atalho).

## Ferramentas/permissões
- Meta Ads Manager / Meta Business Help Center e Meta Blueprint; Google Ads (Help); TikTok for Business — fontes oficiais citadas no item, com URLs e datas ainda a verificar.

## Limites e riscos
- O item é um RASCUNHO baseado em conhecimento de treino do Apolo (Claude), 14/11/2026: nada foi testado em conta real.
- Números marcados [a verificar] no item não entram como fato; o número de eventos de otimização por semana para sair da fase de aprendizado é consistente em fontes de indústria, mas a fonte oficial da Meta ainda precisa ser localizada (classificar como INDÚSTRIA).
- A hipótese "consolidar conjuntos melhora custo por resultado" exige teste A/B com orçamento definido.

## Critérios de aceite
- Checklist do item integralmente marcado: objetivo/KPI definidos, hipótese e critério de parada registrados, pixel/tag e eventos confirmados, conjuntos consolidados, uma variável por teste, política revisada e preço coerente com a landing page.
- Conversão do rascunho em versão validada só após o primeiro teste controlado (pendência do item: teste de 2 criativos com orçamento fixo e métrica única).

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- A conversão do rascunho em versão validada depende do primeiro teste controlado (pendência registrada no item: teste de 2 criativos com orçamento fixo e métrica única) — caso proposto, não evidência.
