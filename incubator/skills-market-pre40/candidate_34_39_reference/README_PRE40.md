# Skills Market — saneamento ANTES da etapa 40/40

**Estado:** pacote de referência local. **Não homologado. Não implantado. Não constitui conclusão de todas as pendências.**

**Data de preparação:** 19/11/2026 (America/New_York).

## O que este pacote entrega nesta execução

1. Preserva o projeto de referência testado nas etapas 34–39; os testes anteriores foram reexecutados sem alterações no código das suítes herdadas.
2. Adiciona `secure_reconciliation.py`: caminho de confirmação de evidências com a **mesma base SQLite** para entrega, confiança do publicador e política de chaves. Não usa `ATTACH` entre bancos, separação que inviabilizaria a checagem transacional de confiança.
3. Usa `PolicyBoundSignedEvidenceAdapter` e `SignedEnvelopeLookup` para transportar os dados da resposta **assinada** até a transação final. A finalização recalcula o HMAC com segredo obtido fora do banco, revalida conteúdo, digest, destinatário, idempotência, nonce, lease e estados atuais de chave/publicador.
4. Introduz `confirmed_response_nonces` por migração aditiva idempotente. Um nonce de resposta só é consumido dentro da transação do commit; segunda utilização retorna quarentena.
5. `SecuredReconciliationStore.finish_reconciliation` bloqueia a finalização antiga sem assinatura. `secure_reconcile_one` aceita somente um store seguro e um adaptador com políticas persistentes no mesmo arquivo SQLite.
6. Testa conexão TLS **real e local** com um servidor temporário, certificado SAN válido para domínio de teste e confiança por CA temporária. O certificado e a chave privada são **gerados durante o teste** e não são incluídos no ZIP. HTTPS externo ainda não foi testado.
7. Testa corrida de finalização por threads e por processos Python independentes compartilhando o mesmo arquivo SQLite; só uma confirmação prevalece. Também executa backup/restore com a API SQLite, verificação de integridade e recuperação do recibo/auditoria.

## Como testar

```bash
python -W error -m unittest discover -s tests -q
python -m compileall -q .
python check_stage33_zip.py /caminho/do/skill_trust_step33.zip
```

A suíte TLS local usa `openssl` na criação de certificado temporário. **Não** use segredos ou chaves de teste em produção.

## Limites de segurança relevantes

- O antigo `ReconciliationStore` ainda consta no pacote como artefato histórico; **não é uma API de produção**. É necessário auditar todas as rotas/handlers reais, retirar referências a `reconcile_one` e impedir uso de `OutboxStore.delivered` fora do fluxo autorizado. Sem a base original isso não pode ser comprovado.
- Um processo com controle total sobre código, SQLite e acesso aos segredos não é neutralizado por HMAC ou triggers; são necessários isolamento operacional, autorização por principal, observabilidade e ancoragem externa confiável.
- A transação atômica demonstrada vale **somente** para SQLite em um arquivo e um domínio de concorrência. Não prova coordenação entre servidores, regiões, banco remoto ou serviços de terceiros.
- Uma transmissão externa já iniciada não pode ser desfeita. Em caso de incerteza: quarentena + consulta autenticada somente leitura + reconciliação manual, sem reenvio automático.
- Falta a base original da etapa 33 e seu conjunto de 208 testes reportados; não foi possível verificar compatibilidade nem executar migrações no sistema real.
- O endpoint HTTPS de homologação, a custódia/rotação real de credenciais, isolamento multi-tenant, recuperação entre hosts, ancoragem externa, CI e backup real dependem de infraestrutura/autorização ainda não fornecidas.

## Artefatos

- `secure_reconciliation.py` — gateway de reconciliação com commit atômico local.
- `signed_evidence_adapter.py` e `rotating_evidence_client.py` — evidências autenticadas com envelope verificável.
- `tests/test_secure_reconciliation.py` — testes adicionais de confiança, HMAC, corrida, backup/restore.
- `tests/test_local_tls_interoperability.py` — TLS real local, assinatura, replay e certificado incorreto.
- `PENDENCIAS_ANTES_40.md` — estado verificado e critérios de aceite.
- `REGRESSAO_PRE40.txt` — saída de testes desta execução.
- `MANIFEST.sha256` — integridade dos arquivos, **sem** assinar o manifesto (não é assinatura de distribuição).

## Release gate

**BLOCKED / NOT READY FOR 40/40.** Esta entrega é um ensaio local; nenhuma alteração na etapa 40 foi iniciada. Nenhum commit, deploy ou upload do ZIP para o Google Drive foi realizado.

## Revisão de segurança V2 (19/11/2026)

- **211/211 testes locais** (197 anteriores + 14 regressões de supply-chain) no pacote atualizado; arquivo `REGRESSAO_PRE40_V2.txt`.
- O intake usa limites de tamanho de arquivo ZIP, leitura SHA-256 em streaming e CRC de **todos** os membros; recusa caminhos ambíguos e tipos especiais.
- O gate faz intake estático quando o hash declarado bate com o ZIP, evitando qualificar um arquivo arbitrário como base original. Isso **não verifica autoria/origem**: sem checksum assinado ou origem independente, o sistema original segue não homologado.
- O arquivo `SKILL_PRE40_HARDENING_PENDENCIAS_PARCIAL.zip` anterior permanece preservado. Esta V2 é um novo artefato, não substituição do sistema real.

**Resultado final V2:** 213/213 testes aprovados (197 herdados e 16 novos). O gate de liberação exige ZIP íntegro, membros de código e teste com palavras-chave coerentes com a etapa 33; é apenas pré-triagem, não homologação nem prova de origem.
