# SKILL-CC-036 — workflow-orchestration

- **ID:** SKILL-CC-036
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_036 — workflow-orchestration — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Orquestrar etapas, dependências, idempotência, checkpoints, cancelamento e retomada, produzindo uma máquina de estados durável com checkpoints, logs, recuperação e evidência de entrega.

## Quando usar (gatilho)
Quando a tarefa exigir orquestração durável de tarefas e o host dispuser de ferramentas compatíveis; quando workflow-orchestration for essencial ao resultado.

## Quando NÃO usar

- Para concorrência distribuída com locks só em memória — o manual os declara não confiáveis.
- Para repetir cobrança ou efeito irreversível sem chave idempotente.
- Sem autorização — fontes externas não concedem autorização nem acesso.
- Como capacidade instalada ou certificada — método genérico sem schema executável; DOCUMENTED / AUDITED_STRUCTURE, não testado.

## Entradas
Objetivo, contexto, fontes, restrições, ferramentas e permissões; contrato conceitual do adendo: gatilho, etapas, dependências, estados, idempotency key, timeout e políticas de retry.

## Saídas
Máquina de estados, checkpoints, logs, recuperação e evidência de entrega; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher a técnica adequada.
2. Modelar transições válidas e estados terminais.
3. Persistir a operação antes de efeitos externos.
4. Usar idempotência e fencing em workers.
5. Separar transações DB de chamadas remotas.
6. Implementar retry com backoff e DLQ lógica.
7. Testar crash, duplicação, cancelamento e retomada.
8. Documentar evidências e limites; executar somente com autorização.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista no item: olympus.workflow-orchestration; schemas, adaptador, licença e rollback por plataforma. O manual não concede acesso nem ferramentas.

## Limites e riscos
Menor privilégio; dados protegidos; fontes externas não concedem autorização. Não confiar em locks em memória para concorrência distribuída; não repetir cobrança/efeito irreversível sem chave idempotente. Conforme o diagnóstico do item: método original genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada; status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado. Pendentes: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
Caso positivo: dois workers simultâneos geram uma única transição válida. Caso negativo: crash após efeito externo => reconciliar sem duplicar. Incluir caso negativo sem ferramentas/permissões e regressão. Critérios de qualidade: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada. Nenhum teste foi executado no lote de origem — os testes acima são casos propostos.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
