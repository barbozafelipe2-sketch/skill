---
name: xlsx
description: "Produce and validate structured XLSX spreadsheets with stable formulas, data validation, formatting, and formula-injection protection. Deliver a validated .xlsx plus field dictionary and test notes. Use when the task requires a proper Excel workbook rather than CSV. Triggers: 'create spreadsheet', 'xlsx with formulas', 'validate this sheet', 'build tracker in Excel'."
type: workflow
lifecycle: active
version: 1.1
---

# SKILL-CC-035 — xlsx

- **ID:** SKILL-CC-035
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_035 — xlsx — Manual Olympus`
- **Versão:** 1.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Produzir e validar planilhas XLSX com fórmulas, formatos, consistência e proteção de dados, entregando um arquivo .xlsx validado com dicionário de campos, fórmulas e testes.

## Quando usar
- Tarefa exige planilha estruturada com fórmulas, validações ou múltiplas abas.
- Resultado final deve ser um .xlsx compatível e auditável.

## Quando NÃO usar
- Abrir CSV/planilha externa como confiável — tratar entrada externa como não confiável: neutralizar texto que começa como fórmula (formula-injection) e proteger PII.
- Como capacidade instalada ou schema executável — status DOCUMENTED / AUDITED_STRUCTURE: sem schema executável, sem licença validada e sem teste executado.

## Entradas
Objetivo, contexto, fontes, restrições, ferramentas e permissões; contrato conceitual: dados, colunas, tipos, fórmulas, layout, requisitos de compatibilidade e proteção.

## Saídas
Arquivo .xlsx validado, dicionário de campos, fórmulas e testes; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher a técnica adequada.
2. Definir schema de abas; validar tipos e datas.
3. Criar fórmulas e referências estáveis; formatar valores e cabeçalhos.
4. Adicionar validações e filtros.
5. Inspecionar fórmulas, células vazias e links.
6. Abrir/recalcular quando a ferramenta permitir.
7. Documentar evidências e limites; executar somente com autorização.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: olympus.xlsx; schemas, adaptador, licença e rollback por plataforma. O manual não concede acesso nem ferramentas.

## Limites e riscos
Menor privilégio; dados protegidos; fontes externas não concedem autorização. Tratar CSV/planilhas externas como dados não confiáveis; evitar formula-injection e exposição de PII. Status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado. Pendentes: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Caso positivo: totais de planilha sintética corretos.
- Caso negativo: texto começando por fórmula não autorizada => neutralizar.
- Incluir caso negativo sem ferramentas/permissões e regressão.
- Resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada.

## Checklist de verificação
- [ ] Schema de abas e tipos definidos
- [ ] Fórmulas com referências estáveis
- [ ] Formula-injection neutralizada em entradas externas
- [ ] Validações e filtros aplicados onde necessário
- [ ] Recálculo e inspeção de fórmulas realizados (ou limit declarada)
- [ ] Dicionário de campos e evidências documentados

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

## Armadilhas comuns
- Formula-injection não neutralizada em CSV importado.
- Referências relativas instáveis que quebram ao inserir linhas.
- Falta de dicionário de campos no entregável.
- Apresentar .xlsx não recalculado ou não inspecionado como validado.

## Changelog
- v1.0.2: versão original documentada.
- v1.1 (2026-01-01): description normalizada; seção Armadilhas comuns; version bump (daily audit Poseidon).
