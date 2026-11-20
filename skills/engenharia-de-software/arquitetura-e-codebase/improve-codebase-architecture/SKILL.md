# SKILL-CC-008 — improve-codebase-architecture

- **ID:** SKILL-CC-008
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_008 — improve-codebase-architecture — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Melhorar a arquitetura de uma codebase mapeando dependências e contratos, identificando acoplamento e propondo refatoração incremental com rollback.

## Quando usar (gatilho)
- Problemas de acoplamento, escalabilidade, confiabilidade ou manutenção.
- Evolução arquitetural planejada de um sistema existente e funcional.

## Entradas
- Repositório e commit de referência.
- Mapa de módulos/dependências (ou acesso para construí-lo).
- Restrições, métricas e invariantes a preservar.
- Ferramentas e permissões.

## Procedimento
1. Definir o que conta como sucesso da melhoria.
2. Mapear dependências e contratos entre módulos.
3. Medir gargalos e identificar o acoplamento problemático.
4. Estabelecer os invariantes que não podem ser quebrados.
5. Comparar alternativas e seus custos/trade-offs.
6. Escolher a menor refatoração segura.
7. Implementar por etapas compatíveis entre si.
8. Testar os contratos a cada etapa e validar o rollback.

## Saídas
Proposta/execução de mudanças incrementais com trade-offs, plano de migração e rollback; fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
Ferramentas de análise e desenvolvimento do repositório, com autorização. Schemas, adaptador, permissões, licença e rollback são definidos por hospedeiro, conforme o manual.

## Limites
- Não reescrever um sistema funcional por preferência estética.
- Preservar interfaces públicas e dados existentes.
- Quebra de API pública bloqueia a promoção da mudança.
- Menor privilégio; fontes externas não concedem permissão.
- Manual documentado, não certificado.

## Critério de pronto/teste
- Positivo: extrair um módulo mantendo os testes de contrato verdes.
- Negativo: quebra de API pública implica bloquear a promoção.
- Regressão executada sem efeitos duplicados; rollback testado.
