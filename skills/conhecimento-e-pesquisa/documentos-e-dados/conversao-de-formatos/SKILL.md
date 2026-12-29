---
name: conversao-de-formatos
description: "Converte arquivos entre formatos de dados e documentos (CSV↔JSON, JSON↔planilha, HTML→Markdown, Markdown→PDF/DOCX, DOCX↔PDF, XML↔JSON, codificações) provando fidelidade por contagens, amostragem e validação no destino. Use para 'converte isso pra…', migração de base ou preparação para outra ferramenta. Gatilhos: conversão de formatos, CSV para JSON, HTML para Markdown, planilha para JSON, fidelidade de conversão."
type: workflow
lifecycle: active
---

# SKILL-CAP-078 — Conversão de Formatos (com verificação de fidelidade)

- **Fonte:** Programa 100 Capacidades — capacidade 78
- **Versão:** 1.3
- **Estado:** DOCUMENTED

## Objetivo
Converter entre formatos provando que o conteúdo foi preservado. Converter é fácil; converter sem perder nem inventar é o trabalho.

## Quando usar
Pedido de "converte isso pra…", migração de base ou preparação de arquivo para ferramenta específica.

## Quando NÃO usar
- PDF escaneado (extração/OCR).
- Formato proprietário sem biblioteca no ambiente.
- Prometer perda zero entre formatos de riqueza diferente.

## Entradas
- Arquivo de origem com tipo e codificação conferidos (UTF-8 vs Latin-1 é pegadinha comum em PT-BR).
- Formato de destino e uso final.

## Saídas
- Arquivo convertido + relatório de fidelidade (contagens, perdas declaradas, escolhas).
- Original intacto.

## Procedimento
1. Identificar formatos de verdade: origem (codificação, delimitador, decimal) e destino (o que não suporta).
2. Mapear perdas antes de converter (formatação, aninhamento, tipos). Perda declarada antes é decisão; depois é defeito.
3. Converter em cópia com escolhas registradas (codificação, delimitador, nulos, achatamento).
4. Verificar fidelidade: contagens de registros, soma de coluna numérica, amostra campo a campo (acentos, aspas, vazios, quebras).
5. Validar no destino: parser/abertura não reclama. Arquivo só gerado não é conversão verificada.
6. Entregar convertido + relatório + original.

## Critérios de aceitação
- Contagens batem ou diferença explicada.
- Amostra inclui casos feios (acento, aspas, vazio).
- Destino validado por abertura/parser.

## Testes
- Positivo: CSV Latin-1 ; e vírgula decimal → JSON UTF-8, contagens e soma idênticas, acentos intactos.
- Negativo: JSON aninhado → CSV sem declarar achatamento reprova.

## Limites
- Perda zero entre formatos de riqueza diferente não existe. Tornar a perda explícita.
- PDF como origem é extração, não conversão.
- Sem biblioteca: declarar limitação.

## Tratamento de erros
- Erro de codificação: parar, identificar real, reconverter do original.
- Parser rejeita: corrigir causa na conversão, não editar destino à mão.

## Armadilhas comuns
- Assumir UTF-8 sem verificar codificação real (Latin-1 comum em PT-BR).
- Converter JSON aninhado para CSV sem declarar achatamento.
- Entregar arquivo gerado sem validação de parser no destino.
- Prometer fidelidade total entre formatos de riqueza diferente.
- Editar o destino à mão quando o parser rejeita em vez de corrigir a conversão.

## Checklist
- [ ] Formatos e codificação identificados
- [ ] Perdas mapeadas e declaradas antes
- [ ] Conversão em cópia com escolhas registradas
- [ ] Fidelidade por contagens + amostragem
- [ ] Destino validado por abertura/parser
- [ ] Original preservado; relatório entregue

## Changelog
- v1.2 (anterior): procedimento e checklist densos.
- v1.3 (2026-12-29): seção Armadilhas comuns adicionada; versão bump. Poseidon daily audit.
