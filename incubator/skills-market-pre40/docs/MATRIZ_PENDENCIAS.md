# Skills Market — matriz atual de saneamento pré-40/40

| Ação | Estado | Prova / próximo requisito |
|---|---|---|
| Recuperar ZIP original etapa 33 | FEITO | ID Drive e hash fixado; 91 arquivos originais byte a byte |
| Regressão original + bridge | FEITO LOCAL | Logs de suíte anterior 241/241; novos testes neste pacote |
| Limite stdout/stderr e cancelamento | FEITO LOCAL | HardenedSignedWorker e fixtures; não executa código hostil |
| Tenant/auth internal service | FEITO LOCAL | HMAC token, revogação, scoping; **OIDC público pendente** |
| Envio+consulta HTTPS idempotentes | FEITO LOCAL | TLS loopback com CA/hostname e receiver SQLite; **externo pendente** |
| Multi-processo e fencing no SQLite | FEITO LOCAL | spawn de workers separados; **multi-host pendente** |
| Backup/restore | FEITO LOCAL | cópia segura, quick_check, FK; **DR staging externo pendente** |
| Manifests e provenance | FEITO LOCAL COM DEFEITO DOCUMENTADO | fixture output schema corrigida; publicar versão assinada em novo ID/versão |
| Workflow CI | PREPARADO | YAML completo; **GitHub Actions real sem repo identificado** |
| Segredos KMS/Secret Manager | PENDENTE | Configurar aplicativo e provedor de segredos reais sem compartilhar credenciais no chat |
| Controle de acesso real e autorização por cliente | PENDENTE | Sessão real do host, testes A/B e política por tenant |
| PostgreSQL distribuído | PENDENTE | Escolha de arquitetura do host, migration, CI e testes multihost reais |
| HTTPS externo receptor | PENDENTE | Domínio, CA, autorização, retenção e ambiente de staging do parceiro |
| Auditoria independente | PENDENTE | Outra pessoa/agente sem viés de implementação deve reproduzir e revisar |
| Compartilhamento Drive | AÇÃO REQUER APROVAÇÃO | anyone:writer observado no ZIP fonte; restringir edição afetará colaboradores |
| Commit/Deploy | PENDENTE | Não há repo/site de Skills Market identificado; não publicar sistemas aleatórios |
| 40/40 | NÃO INICIADO | Depende de todos os gates externos aprovados |
