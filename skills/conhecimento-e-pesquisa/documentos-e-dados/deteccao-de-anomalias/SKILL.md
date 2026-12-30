---
name: deteccao-de-anomalias
description: "Detecta anomalias estatísticas em séries, logs e métricas (picos, quedas, valores impossíveis) usando métodos robustos (IQR, z-score robusto, baseline contextual). Use quando o usuário pedir para identificar pontos estranhos, picos anormais, auditar série antes de confiar, ou vigiar métrica com critério declarado. NÃO use para decidir incidentes sozinho ou em séries sem histórico."
type: workflow
lifecycle: active
---

# SKILL-CAP-037 — Detecção de Anomalias

- **Fonte:** Programa 100 Capacidades — capacidade 37
- **Versão:** 1.3
- **Estado:** DOCUMENTED

## Objetivo
Identificar pontos e padrões que fogem do comportamento normal, separando anomalia estatística (fato) de incidente (juízo). Entrega a primeira; a segunda é alimentada, não decidida sozinha.

## Quando usar
Pedido de "tem algo estranho", "identifica os picos", auditoria de série ou vigia de métrica com critério.

## Quando NÃO usar
- Decidir sozinho se é incidente real.
- Séries muito curtas ou sem histórico suficiente.
- Corrigir ou remover dados (somente leitura).

## Entradas
- Série com timestamps e contexto mínimo (sazonalidade, faixa, eventos conhecidos).
- Custo de falso positivo vs falso negativo (define sensibilidade).

## Saídas
- Lista de candidatas com posição, valor, desvio, método e hipótese quando sustentada.
- Declaração de sensibilidade: limiar e quantos pontos marca.

## Procedimento
1. Estabelecer o normal: distribuição (mediana, MAD), padrão temporal, faixa possível. Sem modelo de normal, todo ponto é suspeito ou nenhum é.
2. Escolher método:
   - Pontual estável → IQR ou z-score robusto (mediana ± MAD). Z clássico é contaminado.
   - Temporal → desvio contra baseline do mesmo contexto (mesma hora/dia da semana). Nunca média global cega.
   - Logs → frequência por tipo/origem. Raro e subitamente frequente são candidatos.
3. Aplicar limiar declarado (ex. |z robusto| > 3,5 ou 1,5×IQR) e registrar contagem.
4. Triagem humana: agrupar por causa provável, separar erro de dado de evento real.
5. Entregar lista triada + o que foi descartado como normal.

## Critérios de aceitação
- Método e limiar declarados; contagem registrada.
- Temporal comparada contra contexto equivalente.
- Nenhuma candidata apresentada como incidente confirmado sem triagem.

## Checklist
- [ ] Modelo de normal e limiar declarados
- [ ] Contagem de marcadas registrada
- [ ] Comparação contextual para temporais
- [ ] Triagem humana aplicada
- [ ] Dados originais intocados

## Armadilhas comuns
- Usar média/desvio padrão global em séries sazonais (gera falsos picos).
- Não declarar o limiar ou a contagem de pontos marcados.
- Tratar anomalia estatística como incidente confirmado.
- Forçar detecção em séries com menos de 20-30 pontos sem alertar fragilidade.
- Alterar ou filtrar os dados originais em vez de apenas reportar.

## Testes
- Positivo: pico 10× injetado em terça 3h é marcado e mantido por contexto.
- Negativo: pico normal de segunda manhã é absolvido por contexto, não por média global.

## Limites
- Anomalia é desvio de modelo. Modelo errado = anomalia errada.
- Série curta: declarar fragilidade, não forçar limiar em silêncio.
- Aponta onde olhar; causa-raiz é investigação separada.

## Tratamento de erros
- >10% marcadas: limiar ou modelo errado; recalibrar.
- Nenhuma marcada onde usuário vê problema: mostrar distribuição; divergência é informação.

## Changelog
- 1.3 (2026-12-30): Adicionada seção Armadilhas comuns. Versão bump. Poseidon daily audit.
- 1.2: Versão anterior documentada.
