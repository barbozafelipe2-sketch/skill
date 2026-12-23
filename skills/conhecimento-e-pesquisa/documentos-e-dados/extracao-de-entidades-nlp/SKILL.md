---
name: extracao-de-entidades-nlp
description: "Extrai entidades nomeadas, datas, valores e relações de textos não estruturados (e-mails, contratos, notícias) em dados estruturados auditáveis com trecho-fonte. Use quando pedir para extrair nomes/datas/valores, estruturar textos ou preparar base a partir de documentos. NÃO use para inventar informação ausente ou resolver ambiguidades em silêncio."
---

# SKILL-CAP-040 — Mineração de Texto: Extração de Entidades e Estrutura (NLP)

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 40, sem cobertura prévia no catálogo (635) nem nas instaladas (349)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.1 · **Estado:** DOCUMENTED (nasce documentada; homologação só com uso real)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap40-extracao-de-entidades-nlp.json`

## Objetivo
Transformar texto não estruturado (e-mails, contratos, notícias, transcrições, avaliações) em dados estruturados: entidades nomeadas (pessoas, organizações, locais), datas e prazos, valores monetários, e relações simples entre elas — com cada extração rastreável ao trecho de origem. Texto entra, tabela sai, e a tabela pode ser auditada linha a linha.

## Quando usar
- Pedido de "extrai nomes/datas/valores disso", "estrutura esses textos", "quem são as pessoas e prazos neste documento", preparação de base a partir de documentos, ou triagem de volume textual por entidade.

## Quando NÃO usar
- Para inventar datas, valores ou entidades que não estão no texto (sinalize ausência).
- Para resolver ambiguidades sem contexto suficiente — marque como ambíguo.
- Em textos com dados sensíveis sem tratamento de privacidade adequado (ver capacidade 81).

## Entradas
- Texto(s) com origem declarada e o esquema de saída desejado: quais tipos de entidade importam (pessoa, organização, local, data, valor, produto…) e em que formato (tabela, JSON, lista).
- Regras do domínio quando existirem (ex.: datas relativas contam a partir de qual referência?).

## Saídas
- Tabela/arquivo estruturado: uma linha por entidade (ou por menção), com tipo, valor normalizado, documento de origem e o trecho exato de onde saiu.
- Relatório de cobertura: quantos documentos processados, quantas entidades por tipo, e os casos ambíguos sinalizados em vez de resolvidos em silêncio.

## Ferramentas e permissões
- Extração pelo próprio modelo de linguagem sobre o texto fornecido, ou biblioteca de NLP (spaCy e similares) quando instalada — método declarado na entrega.
- Dados pessoais extraídos ficam no escopo do pedido do dono dos textos; nada é enriquecido com fontes externas sem pedido explícito.

## Procedimento
1. **Fixar o esquema antes de extrair:** tipos de entidade, formato de normalização (data → ISO, valor → número + moeda, nome → forma completa) e o que fazer com ambiguidade (sinalizar, nunca chutar). Esquema definido depois da extração vira remendo.
2. **Normalizar o texto de entrada:** corrigir codificação, unir quebras artificiais (PDF), separar documentos — registrar o que foi alterado na preparação.
3. **Extrair por documento**, guardando pra cada entidade o trecho-fonte literal. Extração sem trecho-fonte não é auditável e volta pra revisão.
4. **Normalizar valores:** datas relativas ("próxima sexta") resolvidas contra a data de referência DECLARADA do documento; valores com moeda e escala ("1,5 mi") convertidos com a regra registrada; nomes variantes da mesma entidade agrupados com a forma canônica declarada (e a variante preservada).
5. **Desambiguar com freio:** mesma grafia, entidades diferentes (ex.: "Amazon" empresa × rio) — o contexto decide; contexto insuficiente = flag de ambiguidade na linha, não decisão silenciosa.
6. **Conferência por amostragem:** reler ~10% das linhas contra os trechos e medir acerto; erro dominante (tipo trocado, data errada) corrige o procedimento e reprocessa o lote afetado.
7. **Entregar** a tabela + relatório de cobertura + lista de ambíguos.

## Critérios de aceitação
- 100% das entidades com trecho-fonte rastreável.
- Normalizações (datas, valores, nomes canônicos) com regra declarada.
- Ambiguidades sinalizadas; nenhuma resolvida por chute silencioso.

## Checklist de verificação
- [ ] Esquema de entidades e normalização definido antes da extração
- [ ] 100% das entidades com trecho-fonte literal
- [ ] Datas relativas e valores com regra de referência declarada
- [ ] Ambiguidades sinalizadas (nunca resolvidas em silêncio)
- [ ] Relatório de cobertura e amostragem de conferência incluídos

## Testes
- **Positivo:** ata de reunião → tabela com pessoas, organizações, datas ISO e valores, cada linha conferível no trecho original.
- **Negativo:** texto com data relativa sem data de referência disponível → a extração deve sinalizar a data como não-resolvida em vez de inventar o dia.

## Limites e riscos
- Extração é leitura, não verdade: o texto pode estar errado, e a entidade extraída herda o erro — a tabela registra o que o texto DIZ.
- Volume grande degrada consistência entre lotes; o esquema fixo e a conferência por amostragem são a defesa, e o erro medido é declarado.
- Textos com dados sensíveis: o produto estruturado é tão sensível quanto a fonte — tratar com o mesmo cuidado (ver capacidade 81, anonimização).

## Tratamento de erros
- Documento ilegível/OCR ruim → extrair o que dá com flag de baixa confiança por documento, sem deixar o lote inteiro refém de um arquivo.
- Esquema pedido muda no meio → reprocessar do passo 1; não remendar a tabela existente.

## Evidências de execução
Nenhuma ainda — item DOCUMENTED. A primeira execução real (com saída conferida) é o teste de homologação.
