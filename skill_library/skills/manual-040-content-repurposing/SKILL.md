---
name: manual-040-content-repurposing
description: "Manual interno Olympus: content-repurposing. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1RWmEaG3Y0j-iDMzPrn9vzh4xj-YZRFnZ1v6CTBhvR28/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 40 — content-repurposing
OBJETIVO: Objetivo e playbook: Transformar uma peça original em formatos diferentes, adaptando gancho e contexto sem duplicação cega.
ATIVAÇÃO: quando content-repurposing for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.content-repurposing; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.content-repurposing | Domínio: Reaproveitamento editorial multicanal
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: manual original descreve objetivo, mas método genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada. Conteúdo anterior preservado.
ATIVAÇÃO: usar quando a tarefa exigir reaproveitamento editorial multicanal e o host dispuser de ferramentas compatíveis.
ENTRADAS — CONTRATO CONCEITUAL: conteúdo original, licença, público, canais, tom, objetivos e formatos.
SAÍDAS — CONTRATO CONCEITUAL: pacote de versões adaptadas com rastreabilidade e checklist de publicação.
PROCEDIMENTO ESPECIALIZADO: Extrair ideias e evidências do original; selecionar formatos e ganchos por canal; adaptar duração, ritmo, legendas e CTA; preservar contexto e atribuição; revisar consistência, acessibilidade e direitos; comparar versões antes de programar publicação.
SEGURANÇA E FALHA SEGURA: Não copiar conteúdo sem direitos; não inventar citações; publicação e agendamento exigem autorização.
TESTES DE ACEITE A EXECUTAR: Positivo: vídeo longo convertido em roteiro curto e post com contexto preservado. Negativo: trecho fora de contexto ou sem licença => não publicar.
CRITÉRIOS DE QUALIDADE: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada.
INTEGRAÇÃO: criar JSON Schemas de entrada/saída, adaptadores específicos, permissões mínimas, limites de custo, tratamento de erros e rollback antes de executar como skill. Manual não concede acesso nem ferramentas.
PROVENIÊNCIA E LICENÇA: documento interno Olympus consultado em 2026-11-17; fontes externas oficiais, versões e direitos de redistribuição ainda requerem auditoria individual.
TESTES EXECUTADOS: nenhum neste lote; os testes acima são casos propostos.
ROLLBACK: reverter somente este adendo por revisão controlada; preservar texto original; runtime inalterado.
PENDÊNCIAS: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
