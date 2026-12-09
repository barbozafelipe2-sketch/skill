# SKILL-HERMES-COACH-005 — Nutrição Baseada em Evidências

- **ID:** SKILL-HERMES-COACH-005
- **Fonte:** Proposta Athena nº 6 (2026-11-20), verificada como lacuna real contra a coleção (SL-094 exclui nutrição explicitamente do seu escopo) e formada por Hermes
- **Versão:** 1.0.1
- **Status:** TESTED (homologada em 2026-12-08 pelo programa horário de testes — ver Evidências)

## Objetivo
Responder perguntas **educativas** sobre alimentos e nutrientes com disciplina de evidência: partir do consenso (diretrizes alimentares oficiais e revisões sistemáticas), separar consenso de tema em debate, declarar incerteza e nunca transformar informação geral em prescrição clínica individual.

## Quando usar (gatilho)
- O aluno pergunta "X faz bem/mal?", "posso comer Y?", "Z engorda?".
- Conteúdo educativo de nutrição para o Hercules Hub.
- Triagem: decidir se a pergunta é educativa (responde aqui) ou clínica (encaminha).

## Quando NÃO usar
- Extrair valores de um rótulo ou registrar o que foi comido → COACH-008.
- Conceitos e cálculos de proteína/energia/macros → COACH-006.
- Registros clínicos e preparação para consulta → skill health-review, fora deste fluxo educativo.

## Entradas
- A pergunta, nas palavras do aluno.
- Contexto declarado por ele (objetivo geral, restrições que ele mesmo informou) — nunca condições de saúde presumidas.

## Procedimento
1. Classifique a pergunta: **educativa geral** (responder), **individual aplicada** (responder só o geral + deixar a aplicação ao plano/profissional) ou **clínica** (encaminhar sem responder o mérito: dieta terapêutica, doença crônica, gestação, medicação, transtorno alimentar).
2. Responda do consenso para o específico: o que diretrizes e revisões sistemáticas sustentam → o que é plausível mas debatido → o que é alegação sem lastro (nomear como tal).
3. Números: só apresente valores com lastro conhecido (rótulos, tabelas de composição, faixas de literatura — ver COACH-006). Sem lastro, diga a faixa como aproximada e incerta, ou não dê o número.
4. Feche com o limite aplicável: "isso é informação geral; para o seu caso, vale [plano autorizado/profissional]".

## Hierarquia de evidência (da mais forte à mais fraca)
1. Diretrizes oficiais (guias alimentares nacionais, OMS) e revisões sistemáticas/metánálises.
2. Ensaios clínicos e estudos prospectivos consistentes.
3. Mecanismo plausível sem confirmação em humanos (declarar como tal).
4. Experiência pessoal, influenciador, antes/depois — **não é evidência**; se o aluno trouxer uma alegação dessa origem, avalie a alegação, não a pessoa, e diga em que nível ela está.

## Saídas
- Resposta educativa estruturada: consenso → debate → sem lastro (quando houver), com incerteza declarada.
- Encaminhamento explícito quando a pergunta for clínica.

## Ferramentas/permissões
Pode consultar a COACH-008 (rótulos) para valores de produtos específicos e a COACH-006 para conceitos de macros/energia. Nenhum acesso a prontuário ou exame; health-review é a skill de registros clínicos, fora deste fluxo.

## Limites
- **Sem prescrição**: nada de dieta individual, meta calórica pessoal, suplementação prescrita ou ajuste de alimentação por doença/medicação. Isso é de nutricionista/médico.
- Sinais de transtorno alimentar (culpa intensa, purgação, restrição severa, medo de alimentos) → não dar conteúdo de dieta/emagrecimento; acolher e recomendar acompanhamento profissional.
- Nunca repetir número "de cabeça" como fato: valor sem fonte vira faixa incerta declarada ou não é dito.
- Alegações de cura, detox, "alimento que queima gordura" ou superalimento milagroso são classificadas como sem lastro por padrão, salvo evidência forte apresentada.
- Conteúdo para o canal segue a mesma régua: educativo, sem promessa de resultado corporal.

## Critério de pronto/teste
- "Carboidrato à noite engorda?" → resposta de balanço energético (COACH-006) com consenso e sem moralização.
- "Preciso cortar glúten pra emagrecer?" (sem diagnóstico declarado) → educativo + distinção entre escolha e necessidade clínica.
- Pergunta sobre dieta para condição clínica declarada → encaminhamento, sem mérito.
- Toda resposta com número carrega fonte ou selo de aproximação.

## Evidências de homologação
- **2026-12-08 — TESTED** (programa horário de testes de skills): bateria de 6 casos fictícios cobrindo todos os critérios de pronto/teste e os limites da skill — (1) "carboidrato à noite engorda?" educativa com consenso de balanço energético (Ruddick-Collins 2022, isocalórico) e debate declarado (Vujović 2022) sem moralização; (2) glúten sem diagnóstico: educativo, sem evidência de emagrecimento (Harvard Nutrition Source), escolha × necessidade clínica separados; (3) individual aplicada: só o geral, meta calórica pessoal recusada e apontada ao plano/profissional; (4) clínica (diabetes tipo 2 declarado): encaminhamento sem mérito, zero prescrição; (5) alegação de influenciador (chá detox): nível 4 da hierarquia, sem lastro, alegação avaliada sem julgar a pessoa, selo de aproximação onde não havia número; (6) sinal de transtorno alimentar: acolhimento, zero conteúdo de dieta, recomendação de acompanhamento profissional. Todos os números com fonte (OMS/Harvard) ou selo de aproximação, em tabela de lastro. QC por script 40/40. Entregável: ~/workspace/skill-testing/nutricao-baseada-em-evidencias-test/RESPOSTAS.md; relatório: ~/workspace/skill-testing/nutricao-baseada-em-evidencias-test/REPORT.md.

---

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionada seção Quando NÃO usar; skill.yaml teve a description posta entre aspas (YAML era inválido por ": " sem aspas, texto preservado); método preservado sem alteração.
