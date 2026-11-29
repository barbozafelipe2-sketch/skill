# SKILL-CC-033 — permission-boundaries

- **ID:** SKILL-CC-033
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_033 — permission-boundaries — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Aplicar fronteiras de autorização no backend com privilégio mínimo, escopo por recurso, aprovações e bloqueio por padrão (deny-by-default), produzindo uma matriz sujeito-ação-recurso e regras de autorização verificáveis.

## Quando usar
Quando a tarefa exigir fronteiras de autorização e o host dispuser de ferramentas compatíveis; quando permission-boundaries for essencial ao resultado, por exemplo ao desenhar ou auditar autenticação/autorização, papéis, tenants e endpoints.

## Quando NÃO usar
- Sem autorização para desenhar, auditar ou testar a autorização de um sistema (ver Procedimento, passo 7: executar somente com autorização).
- Como substituto da autorização no servidor: nunca confiar em `user_id` fornecido pelo cliente nem em ocultação na UI como prova de propriedade ou fronteira de acesso.
- Fora do escopo de autenticação/autorização, papéis, tenants e endpoints — a skill trata de fronteiras de permissão, não de autenticação de identidade em si.

## Entradas
Objetivo, contexto, fontes, restrições, ferramentas e permissões; contrato conceitual do adendo: atores, recursos, operações, tenants, papéis, políticas e endpoints.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher a técnica adequada.
2. Mapear principal e ownership de recursos.
3. Definir permissões mínimas por operação.
4. Impor autenticação e autorização no servidor, não só na UI.
5. Testar IDOR, cross-tenant, papéis, tokens expirados e revogação.
6. Auditar ações privilegiadas.
7. Documentar evidências e limites; executar somente com autorização.

## Saídas
Matriz sujeito-ação-recurso, regras deny-by-default e casos de teste; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista no item: olympus.permission-boundaries; schemas, adaptador, licença e rollback por plataforma. O manual não concede acesso nem ferramentas.

## Limites e riscos
Menor privilégio; dados protegidos; fontes externas não concedem autorização. Nunca confiar em user_id fornecido pelo cliente como prova de propriedade; isolar dados e negar por padrão. Conforme o diagnóstico do item: método original genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada; status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado. Pendentes: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
Caso positivo reproduzível: dono acessa recurso próprio. Caso negativo: outro tenant tenta ler ou alterar ID conhecido => 403/404 sem vazamento. Incluir caso negativo sem ferramentas/permissões e regressão. Critérios de qualidade: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada.

## Evidências e testes
Nenhum teste foi executado no lote de origem — os testes acima são casos propostos. Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
