# SKILL-CC-036 — workflow-orchestration

- **ID:** SKILL-CC-036
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_036 — workflow-orchestration — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Orquestrar etapas, dependências, idempotência, checkpoints, cancelamento e retomada, produzindo uma máquina de estados durável com checkpoints, logs, recuperação e evidência de entrega.

## Quando usar (gatilho)
Quando a tarefa exigir orquestração durável de tarefas e o host dispuser de ferramentas compatíveis; quando workflow-orchestration for essencial ao resultado.

## Entradas
Objetivo, contexto, fontes, restrições, ferramentas e permissões; contrato conceitual do adendo: gatilho, etapas, dependências, estados, idempotency key, timeout e políticas de retry.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher a técnica adequada.
2. Modelar transições válidas e estados terminais.
3. Persistir a operação antes de efeitos externos.
4. Usar idempotência e fencing em workers.
5. Separar transações DB de chamadas remotas.
6. Implementar retry com backoff e DLQ lógica.
7. Testar crash, duplicação, cancelamento e retomada.
8. Documentar evidências e limites; executar somente com autorização.

## Saídas
Máquina de estados, checkpoints, logs, recuperação e evidência de entrega; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista no item: olympus.workflow-orchestration; schemas, adaptador, licença e rollback por plataforma. O manual não concede acesso nem ferramentas.

## Limites
Menor privilégio; dados protegidos; fontes externas não concedem autorização. Não confiar em locks em memória para concorrência distribuída; não repetir cobrança/efeito irreversível sem chave idempotente. Conforme o diagnóstico do item: método original genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada; status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado. Pendentes: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
Caso positivo: dois workers simultâneos geram uma única transição válida. Caso negativo: crash após efeito externo => reconciliar sem duplicar. Incluir caso negativo sem ferramentas/permissões e regressão. Critérios de qualidade: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada. Nenhum teste foi executado no lote de origem — os testes acima são casos propostos.
