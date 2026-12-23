---
name: deteccao-de-anomalias
description: "Detecta anomalias estatísticas em séries, logs e métricas (picos, quedas, valores impossíveis) usando métodos robustos (IQR, z-score robusto, baseline contextual). Use quando o usuário pedir para identificar pontos estranhos, picos anormais, auditar série antes de confiar, ou vigiar métrica com critério declarado. NÃO use para decidir incidentes sozinho ou em séries sem histórico."
---

# SKILL-CAP-037 — Detecção de Anomalias em Dados, Logs e Métricas

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 37; cobertura prévia só em guardiões de domínio (caixa, regressão), sem método geral
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.1 · **Estado:** DOCUMENTED (nasce documentada; homologação só com uso real)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap37-deteccao-de-anomalias.json`

## Objetivo
Identificar pontos, períodos e padrões que fogem do comportamento normal de uma série ou conjunto — picos, quedas, valores impossíveis, sequências estranhas em logs — separando anomalia estatística (fato matemático) de incidente (juízo que exige contexto). Esta skill entrega a primeira; a segunda ela alimenta, não decide sozinha.

## Quando usar
- Pedido de "tem algo estranho nesses dados/logs", "identifica os picos anormais", auditoria de série antes de confiar nela, ou vigia de métrica que precise de critério em vez de olhômetro.

## Quando NÃO usar
- Para decidir sozinho se uma anomalia é incidente real (exige triagem humana e contexto externo).
- Em séries muito curtas ou sem histórico suficiente — declare a fragilidade em vez de forçar limiar.
- Para "corrigir" ou remover dados; esta skill é somente leitura.

## Entradas
- Série/conjunto com timestamps quando houver, e o contexto mínimo: o que é normal aqui (sazonalidade, faixa esperada, eventos conhecidos).
- O custo dos dois erros: falso positivo (alarme à toa) × falso negativo (perder o problema) — define a sensibilidade.

## Saídas
- Lista de anomalias candidatas com: posição/período, valor, desvio medido, método que a marcou e uma hipótese de explicação quando os dados a sustentam.
- Declaração de sensibilidade: limiar usado e quantos pontos ele marca — anomalia sem limiar declarado é opinião.

## Ferramentas e permissões
- Executor de código (pandas/NumPy) ou planilha pra conjuntos pequenos.
- Somente leitura sobre os dados; nada é removido ou "corrigido" por esta skill.

## Procedimento
1. **Estabelecer o normal antes de caçar o estranho:** distribuição (mediana, dispersão robusta), padrão temporal (hora/dia/ciclo) e faixa de valores possíveis. Sem modelo de normal, todo ponto vira suspeito ou nenhum vira.
2. **Escolher o método pelo tipo de dado:**
   - Valor pontual em distribuição estável → **IQR** ou **z-score robusto** (mediana ± MAD) — z-score clássico (média/desvio) é contaminado pelos próprios outliers; usar o robusto por padrão.
   - Série temporal → desvio contra a **linha de base do mesmo contexto** (mesma hora/dia da semana) ou resíduo de tendência+sazonalidade; comparar segunda com domingo é fabricar anomalia.
   - Logs/eventos → frequência por tipo/origem: o raro E o subitamente frequente são candidatos; erro que sempre existiu a 0,1% não é anomalia, é característica.
3. **Aplicar com limiar declarado** (ex.: |z robusto| > 3,5 ou fora de 1,5×IQR — ajustado ao custo dos erros definido na entrada) e registrar quantos pontos caem.
4. **Triagem humana das candidatas:** agrupar por causa provável (mesmo período = um evento, não 40 anomalias), separar erro de dado (valor impossível, duplicado) de evento real (pico com explicação no mundo).
5. **Entregar** a lista triada com método, limiar e agrupamento — e o que foi descartado como variação normal, pra calibragem futura.

## Critérios de aceitação
- Método e limiar declarados; contagem de marcadas registrada.
- Série temporal comparada contra contexto equivalente (nunca média global cega).
- Nenhuma anomalia apresentada como incidente confirmado sem a triagem do passo 4.

## Checklist de verificação
- [ ] Modelo de normal e limiar declarados explicitamente
- [ ] Contagem de pontos marcados registrada
- [ ] Comparação contextual para séries temporais (nunca baseline global cega)
- [ ] Triagem humana aplicada; nenhuma candidata apresentada como incidente confirmado
- [ ] Dados originais intocados

## Testes
- **Positivo:** série de acessos com um pico injetado de 10× numa terça às 3h → o método o marca, e a comparação por contexto (terças às 3h) o mantém marcado.
- **Negativo:** pico normal de segunda-feira de manhã comparado contra a média global seria falsamente marcado; o teste passa se o contexto (segundas de manhã) o absolve.

## Limites e riscos
- Anomalia é desvio de um modelo de normal — modelo errado, anomalia errada. Declarar o modelo é parte do resultado.
- Em séries curtas ou sem histórico, o "normal" é chute: declarar a fragilidade e baixar a confiança, não o limiar em silêncio.
- Detecção aponta onde olhar; causa raiz é investigação separada.

## Tratamento de erros
- Marcadas demais (>10% dos pontos) → o limiar ou o modelo de normal está errado; recalibrar antes de entregar lista inútil.
- Nenhuma marcada onde o usuário vê problema → mostrar a distribuição e o que o método enxerga; a divergência é informação, não teimosia.

## Evidências de execução
Nenhuma ainda — item DOCUMENTED. A primeira execução real (com saída conferida) é o teste de homologação.
