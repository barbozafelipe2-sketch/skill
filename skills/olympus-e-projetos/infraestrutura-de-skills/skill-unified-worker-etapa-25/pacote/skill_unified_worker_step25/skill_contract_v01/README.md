# Skill Contract v0.1 — Etapa 6/40

Contrato inicial para o catálogo de 182 manuais. **Proposta de especificação**, não instalação nem homologação.

## Regras operacionais

1. `skill_id` é estável e único por capacidade; `version` usa SemVer.
2. `kind` separa conhecimento (`knowledge`), processo (`workflow`) e ferramenta (`tool`).
3. `input_schema` e `output_schema` usam JSON Schema; validar em runtime antes e depois de cada execução.
4. `permissions.scopes` define menor privilégio. `approval_required` não substitui autorização por usuário/projeto/tenant no servidor.
5. Efeitos externos exigem idempotência apropriada, registro durável e confirmação; `best_effort` nunca garante exactly-once.
6. `max_cost_usd` é teto configurado; valor zero significa execução sem gasto externo permitido, não custo real zero.
7. `dependencies` deve apontar para IDs existentes; detectar ciclos e versões incompatíveis antes da ativação.
8. Status são estados declarativos, **não evidência**: promover a `tested`/`certified` somente com relatórios reproduzíveis e aprovação.
9. Um manifesto não é código executável; instalador, adaptador, credenciais e auditoria são componentes separados.
10. Não usar URLs do domínio `example.invalid` como endpoint real; `$id` do schema é apenas identificador provisório.

## Gate mínimo para implementação

- Manifesto validado contra schema
- Testes positivo, negativo e regressão definidos
- Contratos de entrada/saída testados
- Identidade, tenant e escopo checados server-side
- Timeouts, retries e custos limitados
- Auditoria sem segredos e rollback documentado

## Fontes conceituais

Manuais 039 e 105 para o exemplo de economia unitária; 029–033 e 179 para governança; 036 e 056–060 para execução e automação. O schema é desenho novo, não extração literal dos manuais.
