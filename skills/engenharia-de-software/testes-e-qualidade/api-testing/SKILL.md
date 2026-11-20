# SKILL-CC-011 — api-testing

- **ID:** SKILL-CC-011
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_011 — api-testing — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Testar contratos, autenticação, limites, erros, idempotência e respostas de APIs HTTP, sem expor segredos, produzindo evidência verificável do comportamento da API.

## Quando usar (gatilho)
- Quando api-testing for essencial ao resultado.
- Somente quando a tarefa exigir API HTTP e contratos e o host tiver ferramentas adequadas.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: endpoint, método, OpenAPI/schema, credenciais de teste, limites, ambiente.

## Procedimento
1. Definir sucesso e verificar fontes/licença.
2. Escolher a técnica e mapear rotas e autenticação.
3. Definir casos 2xx/4xx/5xx, validação, expiração de token, rate limit e idempotency key.
4. Executar com autorização e com dados sintéticos.
5. Conferir resposta, persistência e efeitos colaterais.
6. Guardar logs sanitizados.
7. Documentar evidências e limites, com relatório de regressão.

## Saídas
- Matriz de status/corpo/headers, evidência e relatório de regressão.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica citada — conhecimento procedimental. Integração prevista: olympus.api-testing; schemas, adaptador, licença e rollback por plataforma (pendentes).

## Limites
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não testar endpoints de terceiros sem autorização nem usar tokens reais em logs.
- Manual original breve e genérico, auditado apenas na estrutura textual (v1.1, Athena, 2026-11-17): sem contrato técnico validado, sem fontes externas datadas, sem licença verificada e sem evidências de execução. Manual não concede execução nem acesso.

## Critério de pronto/teste
- Positivo: requisição válida retorna o contrato esperado, de forma reproduzível.
- Negativo: token inválido, payload malformado e retry repetido não criam efeitos duplicados; caso negativo sem ferramentas/permissões também registrado.
- Saída rastreável, critério de sucesso explícito e registro de ferramenta, versão, ambiente, custos e falhas.
