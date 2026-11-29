# SKILL-CC-037 — deployment-verification

- **ID:** SKILL-CC-037
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_037 — deployment-verification — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Confirmar commit, build, deploy, variáveis, smoke test e rollback, sem confundir publicação com operação, produzindo evidência separada de build, deploy, saúde, smoke tests e rollback.

## Quando usar
Quando a tarefa exigir verificação de publicação e runtime e o host dispuser de ferramentas compatíveis; quando deployment-verification for essencial ao resultado.

## Quando NÃO usar
- Quando não houve deployment a verificar, ou a tarefa é apenas publicar sem etapa de verificação.
- Sem autorização para executar a verificação, sem ferramentas/permissões compatíveis, ou quando seria preciso revelar segredos para checar a configuração.

## Entradas
Objetivo, contexto, fontes, restrições, ferramentas e permissões; contrato conceitual do adendo: commit SHA, ambiente, provedor, pipeline, variáveis esperadas, URL e plano de rollback.

## Saídas
Evidência separada de build, deploy, saúde, smoke tests e rollback; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher a técnica adequada.
2. Confirmar branch e SHA; revisar CI e artefatos.
3. Checar configuração sem revelar segredos.
4. Validar o deploy do SHA correto.
5. Executar smoke tests de auth, rotas e persistência.
6. Verificar logs e métricas.
7. Preparar rollback e comunicar bloqueios.
8. Documentar evidências e limites; executar somente com autorização.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista no item: olympus.deployment-verification; schemas, adaptador, licença e rollback por plataforma. O manual não concede acesso nem ferramentas.

## Limites e riscos
Menor privilégio; dados protegidos; fontes externas não concedem autorização. Não confundir commit com deploy ou HTTP 200 com operação saudável; não expor secrets em logs. Conforme o diagnóstico do item: método original genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada; status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado. Pendentes: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
Caso positivo: SHA implantado coincide com build e smoke tests. Caso negativo: build falhou ou SHA divergente => não declarar publicado. Incluir caso negativo sem ferramentas/permissões e regressão. Critérios de qualidade: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada.

## Evidências e testes
Nenhum teste foi executado no lote de origem — os testes acima são casos propostos.
