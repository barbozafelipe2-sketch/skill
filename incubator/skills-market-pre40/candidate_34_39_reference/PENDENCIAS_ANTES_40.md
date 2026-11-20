# Pré-40/40 — Matriz de pendências e evidências

**Regra:** uma referência local testada não equivale a sistema integrado, implantado ou homologado. A última etapa *reportada* como concluída na base original é 33/40; o relatório anterior menciona 208 testes, mas esses testes não puderam ser reproduzidos nesta sessão.

| Pendência | Situação nesta execução | Evidência / condição de fechamento |
|---|---|---|
| Recuperar o ZIP original da etapa 33 | **BLOQUEADA** | `skill_trust_step33.zip` e `SKILL_PERSISTENT_TRUST_ETAPA_33.zip` não localizados na sessão, Drive acessível ou biblioteca pesquisada. É preciso obter bytes e hash do artefato canônico. |
| Revisar arquitetura, migração e executar os 208 testes da base 33 | **BLOQUEADA** | Requer código original, ambiente e testes originais; não inventar compatibilidade. |
| Confirmar blueprint oficial das 40 etapas, incluindo escopo 34–39 | **BLOQUEADA** | Evidência formal ainda não recuperada. As etapas 35–39 permanecem rotuladas candidatas. |
| Cancelamento de jobs após revogação (heartbeat/processos) | **TESTADO EM REFERÊNCIA** | Módulo herdado `revocable_jobs.py` e testes repetidos; faltam integração e validação com worker real. |
| Outbox, idempotência, quarentena e recuperação de crashes | **TESTADO EM REFERÊNCIA** | `durable_outbox.py` e regressão herdada; fornecedor externo não verificado. |
| Reconciliação sem reenvio automático | **TESTADO EM REFERÊNCIA** | Consulta somente leitura, quarentena e fencing local; não desfaz ação externa já ocorrida. |
| Evidências criptográficas assinadas e proteção contra replay | **REFORÇADA E TESTADA LOCALMENTE** | HMAC de resposta é revalidado na transação final; ledger SQLite de nonces; TLS local real. |
| Revogação de chave/publicador no momento do commit | **REFORÇADA E TESTADA LOCALMENTE** | `secure_reconciliation.py` consulta políticas e publisher no mesmo BEGIN IMMEDIATE. |
| Caminho legado de `reconcile_one` e finalização permissiva | **BLOQUEADO NO NOVO STORE; INTEGRAÇÃO PENDENTE** | `SecuredReconciliationStore` rejeita finalização direta, mas módulos legados permanecem para regressão. Exige proibir rotas legadas no app real. |
| Concorrência entre processos | **TESTADA EM MESMO HOST** | Quatro processos com SQLite: um único commit. Não comprova multi-host. |
| HTTPS com receptor autenticado | **TESTADO LOCALMENTE; EXTERNO PENDENTE** | Handshake TLS, CA/hostname e HMAC locais reais; falta receptor de staging independente configurado. |
| Segredos, perfis autorizados, rotação operacional, tenant isolation | **BLOQUEADA POR AMBIENTE REAL** | Resolver/authorizer são dependências explícitas; não constituem IAM/Vault/RLS corporativos. |
| Backup/restore e rollback | **ENSAIO LOCAL TESTADO; PRODUÇÃO PENDENTE** | SQLite backup API + integrity_check + restauração de recibo e cadeia de auditoria. Faltam snapshot/restore de staging com perda/downtime medidos. |
| Integridade forense e ancoragem externa confiável | **AUDITOR LOCAL; ÂNCORA EXTERNA PENDENTE** | Hash chain local detecta adulterações simples. Não impede reescrita por administrador do banco. |
| CI, verificações distribuídas, aprovação independente, deploy | **NÃO EXECUTADOS** | Requer base original, credenciais autorizadas, ambiente de staging e critérios de aceite verificados. |
| Upload de artefatos ao Drive | **NÃO EXECUTADO** | Pacote preparado localmente. Não declarar compartilhamento inexistente. |

## Critérios de desbloqueio anteriores à 40/40

1. Recuperar a etapa 33 original de fonte verificável, inspecionar com `check_stage33_zip.py`, verificar SHA-256, identificar schema, API, handlers, runners e testes reais.
2. Executar os 208 testes originais (ou reconciliar o número real) **sem excluir os herdados**, adicionar os testes de segurança a um projeto único e rodar testes de regressão/CI, sem skips silenciosos.
3. Integrar por migração idempotente; eliminar caminhos permissivos que contornem o gateway assinado; testar rollback da migração com dados reais de staging preservados.
4. Comprovar autorização por principal e tenant, custódia de segredos e rotação real de chaves, TLS/CA/hostname em receptor de staging independente, comportamento sob timeouts e respostas assíncronas.
5. Validar concorrência multi-host sobre banco/infraestrutura apropriados. SQLite local não é prova de segurança distribuída.
6. Executar ensaio de backup/restore com medição, validar auditoria independente, checkpoint externo e liberar somente mediante aprovação humana específica.

**Decisão atual:** **BLOCKED / NÃO iniciar 40/40**. Nenhum sistema de produção foi modificado.

## Atualização adversarial V2 — scanner e gate de distribuição

**FECHADO NO PACOTE DE REFERÊNCIA:** o intake agora rejeita path aliases (`./` e `//`), caminhos Unicode não canônicos, arquivos especiais e ZIPs com CRC inválido inclusive além dos primeiros 256 KiB ou em ativos binários. O gate não aceita mais dados arbitrários com checksum próprio como ZIP original. A verificação continua estática e **não** atesta quem publicou o pacote.

**AINDA BLOQUEADO:** origem/autenticidade de um ZIP canônico; o hash fornecido pelo mesmo distribuidor não é evidência independente de proveniência. É necessário verificar hash/assinatura contra publicação confiável de origem e executar a suite original em ambiente isolado. Nenhum teste v2 valida a aplicação real.

**Regressão adicional:** 14 testes novos, total 211/211 testes locais com warning-as-error (incluindo os 197 anteriores).

**Evidência final de regressão V2:** 16 testes novos relativos a ZIP intake e liberação (10 de inspeção, 6 de release gate); total **213/213**. O gate rejeita ZIP vazio e ZIP sem pelo menos um candidato de teste e um candidato de confiança/SQLite/revogação. O código original da etapa 33 **continua indisponível**.
