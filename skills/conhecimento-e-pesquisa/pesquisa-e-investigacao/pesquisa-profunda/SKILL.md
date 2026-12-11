---
name: pesquisa-profunda
description: >
  Conduct deep general research (market, product, person, technology, decision) that ends in an auditable dossier: answer first, evidence table with confidence seals, declared conflicts, and "what would change this conclusion". Use for high-stakes or conflicting-source questions. Triggers: "deep dive on", "research this thoroughly", "dossiê sobre", "what would change this".
---

# SKILL-HERMES-PESQ-003 — Pesquisa Profunda (dossiê com evidência auditável)

- **ID:** SKILL-HERMES-PESQ-003
- **Versão:** 1.1 (2026-12-11)
- **Status:** DOCUMENTED (aguarda primeiro dossiê real de homologação)

## Ideia central
Pesquisa geral profunda que termina num dossiê auditável. A skill é dona do enquadramento, triangulação e classificação; motores de coleta são ferramentas, não substitutos.

## Quando usar
- Decisão cara ou difícil de reverter que depende de entender um tema.
- Tema com fontes em conflito ou muito material de segunda mão.
- Pergunta "me explica X de verdade" em que busca simples seria rasa.

## Quando NÃO usar
- Pergunta factual pontual → pesquisa-rapida.
- Pergunta científica/acadêmica → mesa-de-pesquisa-cientifica.
- Due diligence legal/médica/financeira regulada (organiza evidência; palavra final é de profissional).

## Entradas
Pergunta/decisão do Felipe + contexto que muda a resposta.

## Método
1. Enquadramento: decisão exata, escopo, fora de escopo, orçamento de profundidade.
2. Mapa de fontes por camada (primárias, primeira mão, especialistas, imprensa).
3. Coleta com disciplina de captura (arquivar bruto antes de analisar).
4. Triangulação: claim estrutural com 2 fontes independentes ou 1 primária; conflitos reportados.
5. Classificação: VERIFIED / DOCUMENTED / HYPOTHESIS / OUTDATED / BLOCKED.
6. Dossiê no contrato de saída.
7. Modo acadêmico: acionar mesa-de-pesquisa-cientifica se virar científico.

## Saídas (contrato)
```
# <Pergunta>
**Resposta:** <conclusão direta>
## Tabela de evidências
| Claim | Selo | Fonte(s) | Data |
## Conflitos e perguntas abertas
## O que mudaria esta conclusão
## Fora de escopo / premissas declaradas
```
Arquivo Markdown em pasta própria do tema.

## Motores de coleta
Pode delegar a deep_research ou wide-research; a skill continua dona do enquadramento, triangulação, classificação e dossiê final. Saída de motor nunca é entregue crua.

## Regras
- Nenhum claim estrutural sem selo.
- Conflito declarado é resultado, não falha.
- Data em tudo.
- Escopo é contrato.
- Identificadores copiados caractere a caractere.

## Limites honestos
Fontes atrás de paywall/login viram BLOCKED. Triangulação reduz erro, não elimina. Dossiê é retrato datado.

## Relação com outras
Recebe escalonamento da pesquisa-rapida. Usa pesquisa-rapida para sub-perguntas. Ciência → mesa-de-pesquisa-cientifica. Material de criadores → captura-do-radar.

## Critérios de homologação
1 dossiê real com as 7 etapas, tabela auditável, pelo menos 1 conflito ou declaração explícita de nenhum, seção "o que mudaria" substantiva.

## Checklist
- [ ] Enquadramento feito (escopo + fora de escopo)
- [ ] Mapa de fontes por camada
- [ ] Claims estruturais com selo e fontes independentes
- [ ] Conflitos declarados
- [ ] Seção "o que mudaria esta conclusão" presente
- [ ] Datas de acesso registradas

## Evidências
(vazia — aguardando primeiro dossiê real de homologação)
