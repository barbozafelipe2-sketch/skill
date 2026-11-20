---
name: manual-035-xlsx
description: "Manual interno Olympus: xlsx. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1BciCkBLo72hB3J621KR5gwEMuF7Dx1OOglXVksrIZEs/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 35 — xlsx
OBJETIVO: Objetivo e playbook: Produzir e validar planilhas com fórmulas, formatos, consistência e proteção de dados.
ATIVAÇÃO: quando xlsx for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.xlsx; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.xlsx | Domínio: Planilhas XLSX estruturadas
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: manual original descreve objetivo, mas método genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada. Conteúdo anterior preservado.
ATIVAÇÃO: usar quando a tarefa exigir planilhas xlsx estruturadas e o host dispuser de ferramentas compatíveis.
ENTRADAS — CONTRATO CONCEITUAL: dados, colunas, tipos, fórmulas, layout, requisitos de compatibilidade e proteção.
SAÍDAS — CONTRATO CONCEITUAL: arquivo .xlsx validado, dicionário de campos, fórmulas e testes.
PROCEDIMENTO ESPECIALIZADO: Definir schema de abas; validar tipos e datas; criar fórmulas e referências estáveis; formatar valores e cabeçalhos; adicionar validações e filtros; inspecionar fórmulas, células vazias e links; abrir/recalcular quando ferramenta permitir.
SEGURANÇA E FALHA SEGURA: Tratar CSV/planilhas externas como dados não confiáveis; evitar fórmula-injection e exposição de PII.
TESTES DE ACEITE A EXECUTAR: Positivo: totais de planilha sintética corretos. Negativo: texto começando por fórmula não autorizada => neutralizar.
CRITÉRIOS DE QUALIDADE: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada.
INTEGRAÇÃO: criar JSON Schemas de entrada/saída, adaptadores específicos, permissões mínimas, limites de custo, tratamento de erros e rollback antes de executar como skill. Manual não concede acesso nem ferramentas.
PROVENIÊNCIA E LICENÇA: documento interno Olympus consultado em 2026-11-17; fontes externas oficiais, versões e direitos de redistribuição ainda requerem auditoria individual.
TESTES EXECUTADOS: nenhum neste lote; os testes acima são casos propostos.
ROLLBACK: reverter somente este adendo por revisão controlada; preservar texto original; runtime inalterado.
PENDÊNCIAS: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
