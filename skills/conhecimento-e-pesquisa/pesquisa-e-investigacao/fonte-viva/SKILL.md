---
name: fonte-viva
description: "Re-verify existing citations and links in reports, dossiers, or decisions by reopening the source today and comparing it to the original claim. Classify as VIVA, MUDOU, MORTA, or VENCIDA and apply declared corrections. Use before reusing old citations for new decisions. Triggers: 'check if this source is still valid', 're-verify citations', 'fonte viva', 'is this link still good'."
type: workflow
lifecycle: active
version: 1.4
---

# SKILL-HERMES-PESQ-004 — Fonte Viva

- **ID:** SKILL-HERMES-PESQ-004
- **Versão:** 1.4 (2026-01-01)
- **Status:** TESTED (2026-12-09 — pipeline completo; re-verificação de 5 citações reais: 2 VIVA, 3 MUDOU com providência declarada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09.

## Propósito
Re-verificar citações e links já usados: abrir a fonte na data da checagem, comparar com o que foi citado, e marcar VIVA / MUDOU / MORTA / VENCIDA. Corrigir, rebaixar ou substituir — nunca deixar circulando como viva se não for.

## Quando usar
- Antes de reutilizar relatório/dossiê antigo numa decisão nova.
- Em revisão periódica de documentos vivos.
- Quando uma citação sustenta dinheiro, prazo ou segurança.
- Quando um link falha ou há divergência reportada.

## Quando NÃO usar
- Para pesquisar fato novo → pesquisa-rapida ou pesquisa-profunda.
- Fontes primárias internas recém-geradas na mesma sessão.
- Citação histórica explicitamente datada como tal.

## Relação com outras skills
- pesquisa-rapida / pesquisa-profunda: produzem resposta nova; esta re-verifica fontes já citadas.
- source-verification-fact-checking: verifica no ato da pesquisa; Fonte Viva é re-verificação temporal.
- mesa-de-pesquisa-cientifica: use esta para validade de citação antiga; a mesa para pergunta nova com funil de literatura.

## Ferramentas e permissões
Abrir fonte (browser/CLI), documento citante, registrar checagem com data. Permissão para marcar/corrigir citação no documento (com registro da troca). Não altera fonte externa.

## Entradas
Documento citante, citação (fonte, trecho/fato, data original), uso pretendido.

## Saídas
Veredito por citação (VIVA / MUDOU / MORTA / VENCIDA) + registro de checagem (citação × veredito × data × providência).

## Procedimento
1. Inventariar citações sustentadoras (com data original).
2. Reabrir fonte hoje; comparar trecho; checar validade temporal.
3. Aplicar providência: registrar VIVA com data; corrigir/aposentar MUDOU/VENCIDA; substituir ou rebaixar MORTA.

## Travas
- Reutilizar sem reabrir é proibido para citações acima do gatilho.
- Correção sempre declarada (o que mudou, quando, por quê).
- Data da checagem acompanha o veredito.
- Snippet não é fonte: abrir a fonte.

## Checklist
- [ ] Citações inventariadas com data original
- [ ] Fontes reabertas hoje (ou tentativa registrada)
- [ ] Trecho comparado e validade temporal checada
- [ ] Veredito datado por citação
- [ ] Providência declarada para não-vivas

## Critérios de aceite
Toda citação reutilizada tem veredito datado. Zero fatos sustentados por MORTA/VENCIDA sem rebaixe declarado. Correções rastreáveis.

## Limites
Veredito vale na data da checagem. Fonte atrás de login = NÃO VERIFICÁVEL NESTA SESSÃO. Divergência sem histórico antigo registrada sem acusar erro original.

## Evidências de homologação
2026-12-09: TESTED — 5 citações reais, 2 VIVA, 3 MUDOU. Entregável em ~/workspace/hades-10-skills/testes/fonte-viva/REPORT.md.

## Armadilhas comuns
- Confiar em snippet ou cache em vez de reabrir a fonte.
- Marcar VIVA sem comparar o trecho citado.
- Esquecer de registrar a data da checagem.
- Deixar MORTA/VENCIDA circulando sem providência declarada.

## Changelog
- v1.0 (2026-12-09): criação.
- v1.1 (2026-12-09): auditoria Fase 2.
- v1.2 (2026-12-10): poda de descrição, lições do teste.
- v1.3 (2026-12-11): frontmatter YAML, estrutura densificada, checklist reforçado (daily audit Poseidon).
- v1.4 (2026-01-01): seção Armadilhas comuns; description normalizada (daily audit Poseidon).
