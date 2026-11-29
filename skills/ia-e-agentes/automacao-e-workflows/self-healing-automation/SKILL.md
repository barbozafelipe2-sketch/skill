# SKILL-CC-060 — Self-Healing Automation (Automação de Autorrecuperação)

- **ID:** SKILL-CC-060
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_060 — self-healing-automation — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a detectar falhas, classificar severidade/impacto, aplicar reparos reversíveis previamente permitidos e escalar quando necessário, produzindo diagnóstico, intervenção reversível, validação pós-ação e escalonamento.

## Quando usar (gatilho)
- Quando a tarefa demandar recuperação automática segura e houver ferramentas adequadas.
- Quando `self-healing-automation` for essencial ao resultado.

## Quando NÃO usar

- Para reparo destrutivo ou loop de reinício — só reparo allowlisted e reversível.
- Para mudança irreversível sem aprovação — escalar, não executar.
- Como capacidade instalada ou certificada — DOCUMENTED / AUDITED_STRUCTURE, não testado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do item: sinais de saúde, limiares, ações permitidas, orçamento e política de rollback.

## Saídas
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.
- Diagnóstico, intervenção reversível, validação pós-ação e escalonamento.

## Procedimento
1. Definir o sucesso da recuperação; verificar fontes/licença; escolher a técnica; executar somente com autorização.
2. Detectar a falha com múltiplos sinais de saúde.
3. Classificar o impacto/severidade da falha.
4. Escolher reparo allowlisted e reversível.
5. Aplicar circuit breaker, limites de tentativas e cooldown.
6. Verificar a saúde após a intervenção.
7. Reverter (rollback) ou escalar se não melhorar; documentar evidências e limites.

## Ferramentas/permissões
- Nenhuma ferramenta específica nomeada no item — conhecimento procedimental; integração prevista como `olympus.self-healing-automation`, com schemas, adaptador, licença e rollback por plataforma a definir antes da execução.

## Limites e riscos
- Status do item: DOCUMENTADO / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO. O manual original tem objetivo e salvaguardas genéricas, mas carece de contrato operacional validado, fontes externas datadas, licença confirmada e evidências de teste.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não autorreparar destrutivamente nem criar loops de reinício; exigir aprovação para mudanças irreversíveis.
- Pendências do item: validar fontes e licenças, schemas e exemplos, executar testes positivos/negativos em sandbox, obter revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Caso positivo: falha simulada recuperada com rollback possível, de forma reproduzível.
- Caso negativo: reparo piora a métrica => reverter e escalar; caso negativo sem ferramentas/permissões; regressão.
- Critérios de qualidade: rastreabilidade; requisitos mensuráveis; dados, versões e custos explicitados; autorização verificada; evidência reproduzível e falhas reportadas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
