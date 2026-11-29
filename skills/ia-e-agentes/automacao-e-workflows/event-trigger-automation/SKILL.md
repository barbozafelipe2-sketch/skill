# SKILL-CC-056 — event-trigger-automation

- **ID:** SKILL-CC-056
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_056 — event-trigger-automation — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Disparar fluxos por eventos autenticados, com verificação de assinatura, validação de schema, deduplicação por chave de idempotência, processamento idempotente e trilha de execução reconciliável.

## Quando usar (gatilho)
- Quando a tarefa demandar automação por eventos (webhooks/gatilhos) e houver ferramentas adequadas.
- Quando event-trigger-automation for essencial ao resultado pretendido.

## Quando NÃO usar

- Para webhook não autenticado ou com assinatura inválida — o evento é rejeitado, nunca processado.
- Para efeito que duplica cobrança ou notificação em reentrega — o processamento é idempotente por chave.
- Como capacidade instalada ou certificada — DOCUMENTED / AUDITED_STRUCTURE; o adendo de auditoria registra contrato não validado e nenhum teste executado.

## Entradas
- Origem autenticada do evento
- Tipo de evento
- Payload
- Assinatura do evento
- Chave de idempotência (idempotency key)
- Destino/fluxo a disparar

## Saídas
- Fluxo rastreável com deduplicação, retries e estado persistido

## Procedimento
1. Definir o que conta como sucesso e verificar fontes e licenças aplicáveis.
2. Verificar a assinatura e o timestamp do evento.
3. Validar o schema do payload.
4. Persistir o evento com chave única.
5. Processar de modo idempotente (reentregas não duplicam efeitos).
6. Separar efeitos externos de transações.
7. Tratar reentregas e falhas (retries).
8. Reconciliar o estado final.
9. Documentar evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. A leitura do manual não instala skill nem concede acesso; aplicar menor privilégio e proteger dados.

## Limites e riscos
- Não confiar em webhooks não autenticados; assinatura inválida implica rejeição do evento.
- Não duplicar cobranças ou notificações por reentrega de evento.
- Manual original com salvaguardas genéricas; o adendo de auditoria (Athena, 2026-11-17, v1.1) registra: sem contrato operacional validado, fontes externas datadas e licença não confirmada, sem evidências de teste; status DOCUMENTED / AUDITED_STRUCTURE — não testado, não certificado, não instalado.
- Pendências do item: validar fontes e licenças, schemas e exemplos, executar testes positivos/negativos em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Caso positivo: evento duplicado gera um único efeito.
- Caso negativo: assinatura inválida ⇒ evento rejeitado.
- Qualidade: rastreabilidade, requisitos mensuráveis, dados/versões/custos explicitados, autorização verificada, evidência reproduzível e falhas reportadas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
