# SKILL-CC-057 — Scheduled Task Automation (Automação de Tarefas Agendadas)

- **ID:** SKILL-CC-057
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_057 — scheduled-task-automation — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a agendar tarefas de forma confiável, com fuso horário explícito, retries limitados, janelas de execução e controles de pausa/cancelamento, produzindo uma agenda persistida com próxima execução e histórico.

## Quando usar (gatilho)
- Quando a tarefa demandar agendamento confiável e houver ferramentas adequadas (scheduler real disponível).
- Quando `scheduled-task-automation` for essencial ao resultado.

## Quando NÃO usar

- Para prometer agendamento sem um scheduler real disponível.
- Para ação financeira ou pública fora do escopo autorizado.
- Sem fuso IANA explícito e tratamento de DST — "horário local" solto é ambíguo.
- Como capacidade instalada ou certificada — DOCUMENTED / AUDITED_STRUCTURE, não testado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do item: tarefa, fuso IANA, frequência, janela, política de atraso e autorização.

## Saídas
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.
- Agenda persistida com próxima execução, histórico e cancelamento.

## Procedimento
1. Definir o sucesso da tarefa agendada; verificar fontes/licença; escolher a técnica; executar somente com autorização.
2. Definir fuso horário (IANA) e tratar DST explicitamente.
3. Persistir o agendamento, registrando a próxima execução prevista.
4. Evitar execução concorrente duplicada da mesma tarefa.
5. Aplicar retries limitados e jitter.
6. Registrar o resultado de cada execução no histórico.
7. Permitir pausa e cancelamento do agendamento.
8. Testar atrasos e mudanças de horário; documentar evidências e limites.

## Ferramentas/permissões
- Nenhuma ferramenta específica nomeada no item — conhecimento procedimental; integração prevista como `olympus.scheduled-task-automation`, com schemas, adaptador, licença e rollback por plataforma a definir antes da execução.

## Limites e riscos
- Status do item: DOCUMENTADO / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO. O manual original tem objetivo e salvaguardas genéricas, mas carece de contrato operacional validado, fontes externas datadas, licença confirmada e evidências de teste.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não executar ação financeira ou pública sem escopo; não prometer agendamento sem scheduler real.
- Pendências do item: validar fontes e licenças, schemas e exemplos, executar testes positivos/negativos em sandbox, obter revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Caso positivo: execução única em horário de teste, reproduzível.
- Caso negativo: DST e falha de worker => sem duplicação; caso negativo sem ferramentas/permissões; regressão.
- Critérios de qualidade: rastreabilidade; requisitos mensuráveis; dados, versões e custos explicitados; autorização verificada; evidência reproduzível e falhas reportadas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
