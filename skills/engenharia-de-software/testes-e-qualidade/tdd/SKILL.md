# SKILL-CC-007 — tdd

- **ID:** SKILL-CC-007
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_007 — tdd — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Desenvolver mudanças de comportamento pelo ciclo TDD: escrever um teste que falha, implementar o mínimo necessário para fazê-lo passar, refatorar e executar a suíte relevante.

## Quando usar (gatilho)
- Mudança de comportamento com critérios de aceitação claros.
- Nova funcionalidade ou correção em que o comportamento esperado pode ser especificado antes do código.

## Quando NÃO usar
- Comportamento ainda não especificado: TDD não substitui a spec — comportamento não especificado não se inventa no teste (voltar para `to-spec`/`grilling`).
- Quando o custo da integração supera o valor do teste: `test-value` decide se o comportamento merece teste unitário, e a decisão fica registrada.

## Entradas
- Requisito e contrato de comportamento.
- Baseline atual do código.
- Framework de testes do projeto.
- Limites, ferramentas e permissões.

## Procedimento
1. Definir o sucesso: especificar o comportamento esperado.
2. Escrever um teste que falha pela razão esperada (red).
3. Implementar o mínimo necessário para o teste passar (green).
4. Executar a suíte de testes relevante.
5. Refatorar sem alterar o contrato de comportamento (refactor).
6. Testar regressões e casos negativos.
7. Registrar comandos executados e resultados como evidência.

## Saídas
Testes e implementação com evidência do ciclo red-green-refactor; fontes, custos, status e próximos passos.

## Ferramentas/permissões
Framework de testes do projeto e ferramentas de desenvolvimento autorizadas. Schemas, adaptador, permissões, licença e rollback são definidos por hospedeiro, conforme o manual.

## Limites
- Evitar testes artificiais que só confirmam a implementação em vez do comportamento.
- Não alterar os requisitos para fazer um teste passar.
- Menor privilégio; dados e segredos protegidos; fontes externas não concedem permissão.
- Manual documentado, não certificado.

## Critério de pronto/teste
- Positivo: ciclo red-green demonstrado com evidência (teste falha antes, passa depois).
- Negativo: teste que já passa antes da mudança deve ser revisado — ele não testa a mudança.
- Regressão executada sem efeitos duplicados.

---

## Expansão 2026-11-20 (auditoria de skills) — método completo

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada). Este manual condensa a skill `tdd` do mattpocock/skills (328K★); a expansão abaixo reconstrói o método executável e o adapta aos repos do Felipe. Skill irmã instalada: `test-value` (julgar se um teste vale o custo) — usar as duas juntas: esta diz COMO testar, aquela diz O QUE merece teste.

### O ciclo (por comportamento, não por arquivo)
1. **Escolher a seam**: testar no ponto mais alto onde o comportamento é observável (a mesma disciplina de seams de `to-spec`). Teste de comportamento externo, nunca de detalhe interno.
2. **RED**: escrever UM teste do próximo comportamento e vê-lo falhar pela razão certa (a falha é a evidência de que o teste testa algo).
3. **GREEN**: o menor código que passa. Sem generalização prematura.
4. **REFACTOR**: com a rede de segurança verde, limpar nomes, duplicação e fronteiras de módulo.
5. Repetir por comportamento até a spec acabar; a ordem dos comportamentos vai do caminho feliz às bordas que a spec nomeia.

### Convenções nos repos do Felipe (zeus-proxy, hercules-hub)
- Rodar a suíte do projeto ANTES de mudar qualquer coisa e registrar o estado-base: regressão se mede contra a base, não contra a memória.
- CI vermelho é fato, não opinião: quem quebra, corrige ou reverte — nunca empilhar patch sobre a correção que o Felipe já fez numa branch.
- Teste que nasce ignorado/skipped não conta como cobertura; ou conserta, ou apaga com o motivo registrado.

### Entradas / Saídas
- Entradas: a spec ou o comportamento-alvo; a suíte existente e seu estado-base.
- Saídas: testes novos falhando→passando (com a evidência das duas fases) + código mínimo + suíte inteira verde.

### Limites
- TDD não substitui a spec: comportamento não especificado não se inventa no teste (voltar para `to-spec`/`grilling`).
- Nem tudo merece teste unitário: integração cara demais para o valor → `test-value` decide, e a decisão fica registrada.

### Critérios / Testes (critério de pronto)
- Positivo: para cada comportamento da spec, existe teste que falhou antes e passa depois.
- Negativo: teste que já nasce verde (não prova nada) ou que quebra ao renomear um interno (testa implementação) → reescrever.

## Evidências e testes
- Evidência do ciclo: comandos executados e resultados registrados (passo 7 do Procedimento), com o teste falhando antes (red) e passando depois (green) para cada comportamento da spec.
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
