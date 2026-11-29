# SKILL-CC-012 — webapp-testing

- **ID:** SKILL-CC-012
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_012 — webapp-testing — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Executar jornadas ponta a ponta em browsers e tamanhos de tela, registrando screenshots e regressões, para validar fluxos críticos de uma webapp com evidências por fluxo.

## Quando usar (gatilho)
- Quando webapp-testing for essencial ao resultado.
- Somente quando a tarefa exigir jornadas ponta a ponta em navegador e o host tiver ferramentas adequadas.

## Quando NÃO usar
- Sem ferramentas de browser adequadas no host ou sem autorização para executar no ambiente-alvo: o próprio gatilho exige os dois.
- Para disparar compras, e-mails ou mutações reais: a skill valida fluxos com dados fictícios em ambiente de teste, salvo escopo explícito em contrário (ver Limites).

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: URL/build, contas de teste, fluxos críticos, viewports e permissões.

## Procedimento
1. Definir sucesso e verificar fontes/licença.
2. Escolher a técnica e estabelecer a baseline.
3. Mapear navegação, formulários, loading/erro/vazio, sessão e acessibilidade.
4. Executar com autorização, em desktop e mobile, com dados fictícios.
5. Observar rede e console durante a execução.
6. Reproduzir falhas encontradas.
7. Registrar steps, ambiente e severidade, documentando evidências e limites.

## Saídas
- Evidências por fluxo, screenshots sanitizadas e bugs reproduzíveis.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica citada — conhecimento procedimental (browser). Integração prevista: olympus.webapp-testing; schemas, adaptador, licença e rollback por plataforma (pendentes).

## Limites
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não disparar compras, e-mails ou mutações reais sem escopo explícito; evitar capturar PII.
- Manual original breve e genérico, auditado apenas na estrutura textual (v1.1, Athena, 2026-11-17): sem contrato técnico validado, sem fontes externas datadas, sem licença verificada e sem evidências de execução. Manual não concede execução nem acesso.

## Critério de pronto/teste
- Positivo: cadastro fictício em ambiente de teste funciona, de forma reproduzível.
- Negativo: sessão expirada e rede offline exibem recuperação adequada; caso negativo sem ferramentas/permissões também registrado.
- Saída rastreável, critério de sucesso explícito e registro de ferramenta, versão, ambiente, custos e falhas.

## Evidências e testes
- Evidência por fluxo: steps executados, ambiente, severidade e screenshots sanitizadas (sem PII), conforme Procedimento e Saídas.
- Os casos positivo/negativo do "Critério de pronto/teste" são casos propostos do manual; nenhum teste foi executado nesta auditoria e o status permanece DOCUMENTED.
