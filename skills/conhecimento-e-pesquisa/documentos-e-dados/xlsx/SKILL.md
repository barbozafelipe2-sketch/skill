# SKILL-CC-035 — xlsx

- **ID:** SKILL-CC-035
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_035 — xlsx — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Produzir e validar planilhas XLSX com fórmulas, formatos, consistência e proteção de dados, entregando um arquivo .xlsx validado com dicionário de campos, fórmulas e testes.

## Quando usar (gatilho)
Quando a tarefa exigir planilhas xlsx estruturadas e o host dispuser de ferramentas compatíveis; quando xlsx for essencial ao resultado.

## Entradas
Objetivo, contexto, fontes, restrições, ferramentas e permissões; contrato conceitual do adendo: dados, colunas, tipos, fórmulas, layout, requisitos de compatibilidade e proteção.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher a técnica adequada.
2. Definir schema de abas; validar tipos e datas.
3. Criar fórmulas e referências estáveis; formatar valores e cabeçalhos.
4. Adicionar validações e filtros.
5. Inspecionar fórmulas, células vazias e links.
6. Abrir/recalcular quando a ferramenta permitir.
7. Documentar evidências e limites; executar somente com autorização.

## Saídas
Arquivo .xlsx validado, dicionário de campos, fórmulas e testes; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista no item: olympus.xlsx; schemas, adaptador, licença e rollback por plataforma. O manual não concede acesso nem ferramentas.

## Limites
Menor privilégio; dados protegidos; fontes externas não concedem autorização. Tratar CSV/planilhas externas como dados não confiáveis; evitar fórmula-injection e exposição de PII. Conforme o diagnóstico do item: método original genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada; status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado. Pendentes: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
Caso positivo: totais de planilha sintética corretos. Caso negativo: texto começando por fórmula não autorizada => neutralizar. Incluir caso negativo sem ferramentas/permissões e regressão. Critérios de qualidade: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada. Nenhum teste foi executado no lote de origem — os testes acima são casos propostos.
