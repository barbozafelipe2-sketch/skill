---
name: conversao-de-formatos
description: "Converte arquivos entre formatos de dados e documentos (CSV↔JSON, JSON↔planilha, HTML→Markdown, Markdown→PDF/DOCX, DOCX↔PDF, XML↔JSON, codificações) provando fidelidade por contagens, amostragem e validação no destino. Use para 'converte isso pra…', migração de base ou preparação de arquivo para outra ferramenta. Gatilhos: conversão de formatos, CSV para JSON, HTML para Markdown, planilha para JSON, fidelidade de conversão."
---

# SKILL-CAP-078 — Conversão de Formatos de Dados e Documentos (com verificação de fidelidade)

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 78; cobertura prévia só de nicho (conversao-de-formatos-3d, ffmpeg, arquivos-zip)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.1 · **Estado:** DOCUMENTED (nasce documentada; homologação só com uso real)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap78-conversao-de-formatos.json`

## Objetivo
Converter arquivos entre formatos de dados e documentos (CSV↔JSON, JSON↔planilha, HTML→Markdown, Markdown→PDF/DOCX, DOCX↔PDF, XML↔JSON, codificações de texto) provando que a conversão preservou o conteúdo — converter é fácil; converter sem perder nem inventar é o trabalho.

## Quando usar
Pedido de "converte isso pra…", "passa essa planilha pra JSON", "transforma o HTML em Markdown", migração de base entre formatos, ou preparação de arquivo pro formato que outra ferramenta exige.

## Quando NÃO usar
- PDF escaneado como origem (é extração/OCR, não conversão direta).
- Formatos proprietários sem biblioteca no ambiente — declarar limitação em vez de improvisar.
- Conversão com perda zero prometida entre formatos de riqueza diferente.

## Entradas
- Arquivo(s) de origem com formato identificado (pela assinatura/extensão conferida, não presumida).
- Formato de destino e o uso final (quem/o quê vai consumir) — o uso decide as escolhas ambíguas da conversão.

## Saídas
- Arquivo convertido + relatório de fidelidade: contagens antes/depois (linhas, registros, campos), perdas declaradas e escolhas tomadas nos pontos ambíguos.
- O arquivo original intacto, sempre.

## Ferramentas e permissões
- Ferramentas do ambiente conforme o par de formatos: Python (pandas, json, bibliotecas de documento), pandoc quando disponível, ffmpeg pra mídia (skill própria), conversores de escritório em modo headless.
- Execução local; arquivo do usuário não sobe pra conversor online.

## Procedimento
1. **Identificar os dois formatos de verdade:** origem (tipo, codificação — UTF-8 × Latin-1 é a pegadinha nº 1 em PT-BR — delimitador e separador decimal em CSV) e destino (o que ele suporta e o que ele NÃO suporta: JSON não tem data nativa; CSV não tem tipos nem hierarquia).
2. **Mapear as perdas antes de converter:** listar o que o destino não representa (formatação, aninhamento, tipos, metadados) e decidir com o uso final: achata, descarta com declaração, ou muda o destino. Perda descoberta depois da entrega é defeito; perda declarada antes é decisão.
3. **Converter em cópia**, com as escolhas registradas (codificação de saída, delimitador, tratamento de nulos/vazios, achatamento de aninhados e a chave usada).
4. **Verificar a fidelidade por contagem e amostragem:** registros de entrada × saída; soma de uma coluna numérica dos dois lados; amostra de linhas conferida campo a campo, incluindo os casos feios (acentos, aspas, quebras de linha dentro de campo, valores vazios).
5. **Validar o destino no destino:** o arquivo convertido ABRE na ferramenta de destino (parser JSON não reclama, planilha abre, PDF renderiza)? Arquivo que só "foi gerado" sem abrir é conversão não verificada.
6. **Entregar** convertido + relatório (contagens, perdas, escolhas) + original preservado.

## Critérios de aceitação
- Contagens de registros batem ou a diferença está explicada no relatório.
- Amostra conferida inclui os casos com acento, aspas e vazio.
- Arquivo de destino validado pela abertura/parser, não só pela existência.

## Testes
- **Positivo:** CSV em Latin-1 com separador ";" e decimais com vírgula → JSON em UTF-8 com números reais, contagem e soma idênticas, acentos intactos.
- **Negativo:** JSON aninhado → CSV sem declarar o achatamento: o teste reprova a entrega se a perda da hierarquia não estiver no relatório.

## Limites e riscos
- Conversão com perda zero entre formatos de riqueza diferente não existe: o trabalho é tornar a perda explícita e aceita, não prometê-la zero.
- PDF como ORIGEM é extração, não conversão (ver OCR, capacidade 61): PDF gerado de documento editável converte; PDF escaneado precisa de OCR antes.
- Formatos proprietários sem biblioteca no ambiente: declarar a limitação em vez de improvisar conversor caseiro não verificado.

## Tratamento de erros
- Erro de codificação no meio do arquivo (caracteres trocados) → parar, identificar a codificação real e reconverter do original; nunca "corrigir" o arquivo já convertido.
- Parser do destino rejeita → o erro aponta a linha/campo; corrigir a causa na conversão, não editar o destino à mão.

## Checklist de verificação
- [ ] Formatos de origem e destino identificados de verdade (codificação, delimitador, limitações).
- [ ] Perdas mapeadas e declaradas antes da conversão.
- [ ] Conversão em cópia com escolhas registradas.
- [ ] Fidelidade verificada por contagens + amostragem (incluindo acentos, aspas, vazios).
- [ ] Arquivo de destino validado por abertura/parser.
- [ ] Original preservado; relatório de fidelidade entregue.

## Evidências de execução
Nenhuma ainda — item DOCUMENTED. A primeira execução real (com saída conferida) é o teste de homologação.
