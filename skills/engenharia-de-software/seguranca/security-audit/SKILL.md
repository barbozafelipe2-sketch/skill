# SKILL-CC-029 — security-audit

- **ID:** SKILL-CC-029
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_029 — security-audit — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Auditar de forma defensiva a superfície de ataque, autenticação, autorização, dados, dependências e evidências de exploração, produzindo matriz de riscos e remediações verificáveis.

## Quando usar
Quando security-audit for essencial ao resultado: tarefa que exige auditoria defensiva de segurança, com fontes e ferramentas adequadas disponíveis.

## Quando NÃO usar
- Para exploração fora do escopo autorizado ou divulgação de credenciais — a skill é defensiva e trabalha só dentro do escopo (ver Limites e riscos).
- Em produção sem limites explícitos e autorização de escopo.
- Como garantia de segurança: o status é DOCUMENTED, não testado nem certificado — a matriz de riscos cobre apenas a superfície e os ambientes inventariados.

## Entradas
- Escopo autorizado
- Arquitetura
- Ativos
- Modelos de ameaça
- Ambientes
- Evidências
- Objetivo, contexto, fontes, restrições, ferramentas e permissões

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher técnica.
2. Inventariar superfície e fronteiras de confiança.
3. Revisar authn/authz, RLS, input, segredos, dependências e logs.
4. Executar testes não destrutivos em escopo.
5. Priorizar impacto/probabilidade.
6. Recomendar correções.
7. Validar regressões e riscos residuais.
8. Documentar evidências e limites.

## Saídas
Matriz de riscos por severidade, provas sanitizadas e remediações verificáveis; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
Nenhuma ferramenta específica executável definida no item — conhecimento procedimental. Integração prevista: `olympus.security-audit`; antes de habilitar como skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. Leitura não concede capacidades. Produção exige limites explícitos e autorização de escopo.

## Limites e riscos
- Status do item: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO (adendo Athena v1.1, 2026-11-17).
- O manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste.
- Nunca executar exploração fora do escopo nem divulgar credenciais; produção exige limites explícitos.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: falha de autorização reproduzida em ambiente permitido e corrigida.
- Negativo: alvo fora de escopo => não testar.
- Critérios de qualidade: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.

## Evidências e testes
- Testes gerais do item: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão. Nenhum teste foi executado neste lote — os cenários são especificações futuras.
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
