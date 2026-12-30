---
name: extracao-de-entidades-nlp
description: "Extrai entidades nomeadas (pessoas, organizações, locais, datas, valores, etc.) de textos usando métodos NLP, com calibração em amostra e taxa de erro declarada. Use para estruturar informação de documentos, artigos ou corpus. NÃO use para decisões críticas sem validação humana. Gatilhos: extrair entidades, NER, quem/onde/quando no texto, estruturar nomes e datas."
type: workflow
lifecycle: active
---

# Extração de Entidades NLP

- **Versão:** 1.0
- **Estado:** DOCUMENTED (expandido de placeholder)

## Objetivo
Identificar e estruturar entidades nomeadas em texto livre de forma reproduzível e com evidência de qualidade.

## Quando usar
- Processar documentos, notícias, contratos ou notas para extrair pessoas, organizações, locais, datas, quantias.
- Preparar dados para análise ou base de conhecimento.

## Quando NÃO usar
- Textos muito curtos ou ambíguos sem contexto suficiente.
- Decisões de alto risco (jurídico, médico, financeiro) sem revisão humana.
- Quando o objetivo é resumo ou sentimento (usar skills específicas).

## Procedimento
1. Definir o conjunto de tipos de entidade relevantes para a tarefa.
2. Escolher abordagem: modelo pré-treinado (spaCy, transformers) ou regras + dicionários quando o domínio for restrito.
3. Processar o texto em lotes controlados.
4. Em amostra representativa, calibrar manualmente e medir precisão/recall aproximados.
5. Entregar lista de entidades com tipo, span, confiança (quando disponível) e exemplos de erros.
6. Declarar limitações do modelo e do corpus.

## Checklist
- [ ] Tipos de entidade definidos
- [ ] Amostra de calibração revisada
- [ ] Taxa de erro ou limitações declaradas
- [ ] Saída estruturada e rastreável ao texto original

## Armadilhas comuns
- Confiar cegamente em modelos gerais em domínios específicos (nomes técnicos, siglas).
- Não reportar ambiguidades ou entidades não reconhecidas.
- Perder o contexto de span (posição no texto).
- Tratar extração como verdade absoluta.

## Changelog
- 1.0 (2026-12-30): Criado a partir de placeholder. Poseidon daily audit.
