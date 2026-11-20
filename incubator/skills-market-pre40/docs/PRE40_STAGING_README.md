# Skills Market — gates anteriores à etapa 40/40

**Estado atual: referência integrada à base real e testada localmente; não existe comprovação de produto conectado ou deploy.**

## Conteúdo

- `ORIGINAL_ETAPA_33_PRESERVADO.zip`: arquivo de origem, nunca sobrescrito; SHA256 fixado em `scripts/check_original_files.py`.
- `skill_trust_step33/`: 91 arquivos originais intactos mais os módulos opt-in das etapas 34–39 e hardening.
- `hardened_supervised_worker.py`: lançador POSIX separado de threads, leitura incremental de pipes com limites; kills process group.
- `host_authenticated_gateway.py`: autenticação HMAC interna de serviço (não é login público nem OIDC); scoping tenant/realm.
- `stage33_tls_transport.py`: cliente HTTPS CA/hostname verificado e destinatário durável idempotente para staging.
- `staging_backup_restore.py`: snapshot SQLite para novo arquivo e ensaio de restore isolado, sem sobrescrever DB ativo.
- `test_multiworker_sqlite.py`: disputa entre processos no mesmo volume; **não representa testes multi-host**.
- `candidate_34_39_reference/`: documentação e 213 testes de referência; esquema diferente de stage33, não deve ser instalado no banco real.
- `.github/workflows/verify-skills-market.yml`: workflow PREPARADO, **não executado em GitHub Actions** (não foi encontrado repo específico).

## Como testar

```bash
python -m pip install -r requirements-stage33.txt
python scripts/check_original_files.py
cd skill_trust_step33
python -m unittest discover -p 'test_*.py' -q
cd ../candidate_34_39_reference
python -W error -m unittest discover -s tests -q
cd ..
python scripts/check_release_block.py
```

O certificado usado pelos testes TLS é temporário, com SAN localhost. **Não faz parte do ZIP.** Não há chaves reais no pacote; segredos em arquivos ou variáveis de produção são obrigatórios, nunca os literais de testes. Em um host real, use o Secret Manager/KMS, OIDC/JWKS para usuários, armazenamento protegido, logs e quotas. O endpoint externo ainda precisa ser configurado e certificado de forma independente.

## Requisitos externos ainda abertos

1. Apontar repositório e aplicativo hospedeiro comercial e fazer migração aditiva sem cortar integrações existentes.
2. Integrar IAM/OIDC real, vínculo de tenant/realm à sessão, autorização em cada endpoint e testes de ataque contra dois clientes reais.
3. Validar destino HTTPS externo com chaves/CA reais de staging e política de retenção do payload no destinatário.
4. Multi-host requer mudar SQLite local para banco transacional compartilhado (p.ex. PostgreSQL), com locks/fencing de verdade, outbox/idempotência distribuída, migrações e testes de falhas.
5. Executar GitHub Actions real (não apenas YAML) e backup/restore e rollback no staging da hospedagem, com logs verificáveis.
6. Auditoria independente por outra pessoa/agente com evidência antes de qualquer liberação; aprovação do proprietário.
7. ZIP original compartilhado com permissão anyone:writer: restringir apenas após decisão explícita, para não interromper colaboradores.

**Gate de produção: BLOQUEADO. A etapa 40/40 não foi iniciada.**
