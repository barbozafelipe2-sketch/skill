# SKILL-CC-060 — Self-Healing Automation (Automação de Autorrecuperação)

- **ID:** SKILL-CC-060
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_060 — self-healing-automation — Manual Olympus`
- **Versão:** 1.0.2
- **Status:** TESTED (homologada em 2026-12-08 — ver Evidências e testes)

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

## Padrão de fallback (quando o caminho principal cai)

Toda dependência externa cai um dia. A diferença entre sistema robusto e sistema frágil é se a queda vira degradação controlada ou vira erro pro usuário. Este padrão define a degradação ANTES da queda.

**Desenho (por dependência crítica, escrito na automação):**
1. **Ordem de tentativa declarada:** principal → alternativa 1 → alternativa 2 → degradação mínima (fila pra depois / resposta parcial declarada / parar com mensagem honesta). Ordem decidida na hora da falha é ordem decidida mal.
2. **Critério de troca objetivo:** o que conta como "caiu" — erro 5xx, timeout acima de X, resposta inválida, cota estourada (429 é queda pra este fim, com a regra da casa: 429 é parada dura naquele provedor, sem martelar). Critério subjetivo ("parece lento") não dispara fallback.
3. **Equivalência verificada:** a alternativa entrega o MESMO contrato (formato, qualidade mínima)? Fallback que devolve formato diferente quebra quem consome — a troca inclui a adaptação, testada antes.
4. **Teto e circuito:** N tentativas no total, depois degradação mínima; e circuit breaker — dependência caída é testada de tempos em tempos (uma sondagem), não a cada pedido, pra não transformar falha dela em tempestade nossa.

**Durante a operação:**
- **Registro de cada troca:** quando, por qual critério, pra qual alternativa, e quando o principal voltou. Fallback silencioso esconde dependência morta por meses.
- **Volta ao principal é decisão, não acidente:** principal de volta se prova com sondagens boas consecutivas antes de retomar o tráfego — flapping entre principal e fallback é pior que ficar no fallback.
- **Custo entra na conta:** alternativa mais cara usada por uma semana aparece no relatório de custos (capacidade 96) como linha própria, não diluída.

**Critério de aceitação:** toda dependência crítica tem ordem de fallback escrita e testada (teste = derrubar o principal de propósito uma vez); nenhum fallback sem registro; nenhuma troca por critério não declarado.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 97:** seção incorporada de `capacidades-100/melhorias/EMENDA-self-healing-automation--cap97-fallback-inteligente.md`, mescla aprovada pelo Felipe.

## Evidências e testes
- TESTED em 2026-12-08 (teste horário de skills): sandbox local com worker fictício e contrato pré-definido (sinais: heartbeat, PID com checagem de zumbi, avanço de contador; allowlist reversível; breaker 3 tentativas + cooldown). Positivo PASS (crash SIGKILL detectado SEV1, restart allowlisted, pós-checagem saudável contador 3→6, snapshot pré-reparo = rollback possível); negativo PASS (worker que morre ao nascer: breaker abriu após 3 tentativas, sem loop); negativo sem permissão PASS (ação destrutiva fora da allowlist escalada, nada executado); rotate_log reversível PASS (conteúdo idêntico). Falha real do harness (zumbi passava no kill(pid,0)) exposta pelo procedimento multi-sinal, corrigida e regressão PASS. Relatório: ~/workspace/skill-testing/self-healing-automation-test/REPORT.md
