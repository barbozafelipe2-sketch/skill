# Skills Market — auditoria de segurança da integração pré-40/40

Data: 19/11/2026 (America/New_York). Responsável: Athena/ChatGPT. **Revisão própria, não auditoria independente.**

## Fontes e escopo

- Original fornecido pelo proprietário: Drive ID `1NoPZq1yZaqrQn2GAWhn7Z7A3vkl0FKJj`, ZIP SHA256 `28c1a0d90cd647a0da091578f1d3a13dec7c35ec0d8c88f81d8259e60672e076`.
- Originais preservados byte a byte na pasta `skill_trust_step33/`, verificador independente `scripts/check_original_files.py`.
- Extensões originais de referência 34–39 preservadas em `candidate_34_39_reference/` com seu banco próprio, não fundidas no SQLite stage33.

## Mudanças desta rodada

1. **P0 — Pipes e limite de saída do worker verdadeiro:** `supervised_worker.py` original somente conferia saída após o processo terminar e podia ficar bloqueado se filho preenchesse stdout/stderr. Novo `hardened_supervised_worker.py` drena ambos com `selectors`, limite por stream, relógio monotônico, verificação contínua de revogação e cleanup do process group. Novo `bounded_worker_launcher.py` configura limites antes de executar worker.py, sem `preexec_fn` no processo com heartbeat thread. Testes: sucesso, flood, limite inválido.
2. **P1 — Falta de entrada autenticada por tenant:** `host_authenticated_gateway.py` exige tokens internos HMAC com audience, issuer, scopes, tenant, realm, iat/exp e revogação em SQLite. A API nunca permite selecionar outro tenant no método. Não é OIDC/JWKS nem login público; aplicação hospedeira deve fornecer identidade comprovada e custodiar segredo. Testes: cross-tenant, cross-realm, token adulterado/expirado/revogado, permissões.
3. **P1 — Transporte de verdade para confirmação assinada:** `stage33_tls_transport.py` fornece cliente TLS com CA+hostname validados, sem redirects, corpo limitado, destinatário durável com deduplicação por delivery_key, nonce persistente e resposta HMAC. Destinatário atrela credencial de staging a tenant. Testes com handshake HTTPS real no loopback e certificado autoassinado temporário; recuperação após perda de confirmação local sem reenvio. **NÃO é homologação contra fornecedor externo.**
4. **P1 — Concorrência e restore:** `test_multiworker_sqlite.py` usa processos separados contra um mesmo arquivo SQLite e verifica no máximo uma conclusão e um recibo; `staging_backup_restore.py` faz backup online para caminho novo, verifica PRAGMA quick_check/foreign_key_check e ensaia restore somente em diretório temporário. **NÃO é multi-host, failover distribuído ou DR de staging externo.**
5. **P1 — Pré-CI e cadeia de custódia:** workflow `.github/workflows/verify-skills-market.yml`, arquivos `requirements-stage33.txt`, scripts de comparação da origem e gate de release BLOCKED. O YAML é artefato local; não houve execução de GitHub Actions, commit ou deploy.

## Defeitos preexistentes e riscos que permanecem

- **GATE P0:** Nenhum repositório GitHub ou site Netlify específico "Skills Market" foi identificado. Não vincular ao Zeus Proxy, Olympus Hub ou outros projetos sem confirmação de contexto.
- **GATE P0:** Ausência de autenticação real OIDC/JWKS e controle de permissão de cliente no aplicativo host. Tokens HMAC demonstram apenas um mecanismo interno, não end-to-end customer auth.
- **GATE P0:** SQLite stage33 é local; dois processos na mesma máquina não são servidores separados. Multi-host precisa de DB compartilhado (PostgreSQL recomendado), locks, migrações, falhas de rede e testes de fencing/lease.
- **GATE P0:** Nenhum destinatário HTTPS externo com credenciais reais, CA real, política de retenção e autenticação verificados. A revogação local não pode desfazer transmissões já iniciadas.
- **GATE P1:** No receptor, credenciais por tenant precisam ser provisionadas separadamente e rotacionadas por infraestrutura real; o teste usa chaves efêmeras. O payload está em texto no SQLite de demonstração, inadequado para dados sensíveis sem política de criptografia/retencão.
- **GATE P1:** Rotas legadas ainda existem na base histórica; somente a API segura nova as exclui. O produto hospedeiro precisa bloquear chamadas diretas a SignedUnifiedWorker e outras rotas inseguras antes da feature flag.
- **GATE P1:** O exemplo de manifest da origem declara output contribution:number e o módulo emite string decimal. Os testes novos geram versão de fixture coerente; a versão distribuída terá de ser corrigida via nova assinatura/versão.
- **GATE P1:** O ZIP original no Drive foi observado com permissão anyone:writer. Não modificado; alterar compartilhamento exige autorização porque afeta colaboradores atuais.
- **GATE P1:** Secret Manager/KMS, rate limiting, observabilidade privada, backup/restore real de staging, CI remoto, rollback do aplicativo e auditoria independente não foram verificados.

## Qualidade das evidências

Não somar 208, 241 e 213 como funcionalidades únicas: são contagens de execuções de teste, algumas repetidas por herança e entre suítes. Exames de TLS e multi-processo usam somente staging local, não produção. **Etapa 40/40 não iniciada; gate de liberação bloqueado.**
