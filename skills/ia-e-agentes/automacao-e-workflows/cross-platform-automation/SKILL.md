# SKILL-CC-059 — Cross-Platform Automation (Automação Entre Plataformas)

- **ID:** SKILL-CC-059
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_059 — cross-platform-automation — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacita a integrar sistemas entre plataformas com autenticação por escopo, mapeamento de dados e reconciliação, produzindo um contrato de integração com trilha de sincronização, erros e reconciliação de divergências.

## Quando usar (gatilho)
- Quando a tarefa demandar integração entre plataformas e houver ferramentas adequadas.
- Quando `cross-platform-automation` for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do item: sistemas, credenciais com escopo, mapeamento de dados, IDs e limites.

## Procedimento
1. Definir o sucesso da integração; verificar fontes/licença; escolher a técnica; executar somente com autorização.
2. Mapear schemas e identidade entre os sistemas.
3. Aplicar autenticação por escopo (menor privilégio).
4. Usar paginação e respeitar rate limits das APIs.
5. Deduplicar eventos.
6. Persistir checkpoints da sincronização.
7. Reconciliar divergências entre os sistemas.
8. Testar falha parcial e revogação de acesso; documentar evidências e limites.

## Saídas
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.
- Contrato de integração, trilha de sincronização, erros e reconciliação.

## Ferramentas/permissões
- Nenhuma ferramenta específica nomeada no item — conhecimento procedimental; integração prevista como `olympus.cross-platform-automation`, com schemas, adaptador, licença e rollback por plataforma a definir antes da execução. Credenciais sempre com escopo definido.

## Limites
- Status do item: DOCUMENTADO / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO. O manual original tem objetivo e salvaguardas genéricas, mas carece de contrato operacional validado, fontes externas datadas, licença confirmada e evidências de teste.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não transferir dados além do consentido nem registrar tokens; respeitar limites de API.
- Pendências do item: validar fontes e licenças, schemas e exemplos, executar testes positivos/negativos em sandbox, obter revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Caso positivo: sincronização idempotente de teste, reproduzível.
- Caso negativo: token revogado => parar e sinalizar; caso negativo sem ferramentas/permissões; regressão.
- Critérios de qualidade: rastreabilidade; requisitos mensuráveis; dados, versões e custos explicitados; autorização verificada; evidência reproduzível e falhas reportadas.
