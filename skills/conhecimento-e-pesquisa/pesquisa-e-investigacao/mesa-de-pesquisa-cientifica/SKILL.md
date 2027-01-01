---
name: mesa-de-pesquisa-cientifica
description: "Answer 'what does the science actually say about X?' via literature funnel: consensus first, field map, broad scan, always ending in primary sources read beyond abstract. Output a claim sheet with permitted/forbidden statements. Use for health, training, nutrition, longevity, or technical scientific claims. Triggers: 'what does the research say', 'scientific consensus on', 'ficha de claim', 'literature on'."
type: workflow
lifecycle: active
version: 1.2
---

# SKILL-HERMES-PESQ-001 — Mesa de Pesquisa Científica (consenso · mapa · fonte primária)

- **ID:** SKILL-HERMES-PESQ-001
- **Versão:** 1.2 (2026-01-01)
- **Status:** TESTED (2026-12-08 — funil completo em claim real de creatina + treino; ficha entregue, 2 primárias lidas, QC 19/19)
- **Fonte:** ferramentas Elicit, Consensus, Semantic Scholar, Connected Papers, SciSpace sob disciplina Olympus de fonte primária.

## Propósito
Responder o que a ciência realmente diz com funil de literatura. Saída: ficha de claim (o que pode ser afirmado, o que não pode, com citação).

## Quando usar
- Claim de saúde, treino, nutrição, longevidade ou performance para Hercules Hub ou decisão do Felipe.
- Claim técnico/científico em material de criador antes de skill ou post.
- Pergunta de curso que exige literatura.
- Comparar lados de debate científico com fontes dos dois.

## Quando NÃO usar
- Pergunta factual simples resolvida por docs oficiais ou busca comum.
- Conselho médico individual (informa literatura; aplicação é do profissional).
- Como substituto de ler o estudo (resumo de IA é rascunho, nunca citação final).
- Fontes piratas para contornar paywall.

## Ferramentas
consensus.app (consenso), connectedpapers.com (mapa), semanticscholar.org (varredura), elicit.com (extração), scispace.com (leitura assistida). Só leitura pública. Sem login em nome do Felipe, sem plano pago, sem upload sem aprovação.

## Entradas
Pergunta como afirmação testável; destino do resultado; prazo/escopo (rápida ou profunda).

## Saídas
Ficha de claim: pergunta, classificação do consenso (CONSENSO FORTE / DEBATIDO / EVIDÊNCIA FRACA / SEM EVIDÊNCIA), afirmação permitida, afirmação proibida, citações primárias lidas, lacunas e COI. Mapa do campo quando profunda.

## Procedimento
1. Formular pergunta testável (população, exposição, desfecho).
2. Consenso primeiro (Consensus).
3. Mapa do campo (Connected Papers).
4. Varredura e extração (Semantic Scholar + Elicit); registrar tipos de estudo.
5. Fonte primária: abrir e ler 2–3 além do abstract.
6. Montar ficha no grau de certeza que a evidência paga.

## Travas de evidência
- Abstract não é prova.
- Correlação não é causa; estudo isolado não derruba consenso.
- Preprint rotulado; retração derruba na hora.
- Resumo de IA não se cita.
- COI de financiamento interessado entra na ficha.
- Número sem fonte não entra.

## Checklist
- [ ] Pergunta testável formulada
- [ ] Consenso consultado e classificado
- [ ] Mapa ou dispensa justificada
- [ ] Tipos de estudo registrados
- [ ] 2–3 primárias lidas além do abstract
- [ ] Afirmação permitida × proibida escritas
- [ ] Lacunas, paywalls e COI declarados

## Critérios de aceite
Ficha com classificação de consenso e pelo menos uma citação primária lida (ou declaração de inacessível). Nenhuma trava violada.

## Limites
Melhor indexação em inglês e biomédico. Cotas gratuitas. Classifica evidência; não decide nem substitui profissional para aplicação individual.

## Evidências de homologação
2026-12-08: TESTED — claim creatina + treino de resistência; CONSENSO FORTE; primárias Kreider 2017 e Chilibeck 2017 lidas; QC 19/19. Entregáveis em ~/workspace/skill-testing/mesa-de-pesquisa-cientifica-test/.

## Armadilhas comuns
- Citar abstract ou resumo de IA como prova.
- Ignorar COI ou retração.
- Classificar consenso sem consultar Consensus ou equivalente.
- Ler menos de 2 primárias além do abstract em claim relevante.

## Changelog
- v1.0 (2026-12-04): criação.
- 2026-12-08: promovida a TESTED.
- v1.1 (2026-12-11): frontmatter YAML, estrutura densificada (daily audit Poseidon).
- v1.2 (2026-01-01): seção Armadilhas comuns; description normalizada (daily audit Poseidon).
