# SKILL-HERMES-COACH-002 — Mapa Músculo–Exercício–Objetivo

- **ID:** SKILL-HERMES-COACH-002
- **Fonte:** Proposta Athena nº 2 (2026-11-20), verificada como lacuna real contra a coleção e formada por Hermes
- **Versão:** 1.0.1
- **Status:** TESTED (homologada em 2026-12-08 — ver Evidências de homologação)

## Objetivo
Traduzir o objetivo que o aluno expressa em linguagem comum ("quero o braço maior", "quero definir as costas", "quero o bumbum mais firme") para os grupos musculares correspondentes e, deles, para opções de exercícios **do banco aprovado** (SL-094) — com a nota honesta obrigatória sobre gordura localizada.

## Quando usar (gatilho)
- O aluno declara um objetivo estético ou de região corporal.
- O coach monta ou ajusta a seleção de exercícios de um bloco a partir de um objetivo declarado.
- O aluno pergunta "que exercício faço pra [região]?"

## Quando NÃO usar
- Dosagem, séries, carga ou programação do bloco → SL-094 (esta skill só mapeia objetivo → músculo → exercícios).
- Meta de peso, dieta ou composição corporal → COACH-005/006.
- Dor, lesão ou reabilitação → profissional de saúde; o mapa não é conduta clínica.

## Entradas
- Objetivo declarado pelo aluno, nas palavras dele.
- Equipamentos disponíveis e restrições do documento de teto do bloco (SL-094): movimentos excluídos nunca entram no mapa.

## Procedimento
1. Traduza o objetivo para grupos musculares usando a COACH-001 (ex.: "braço maior" → bíceps braquial, tríceps braquial, braquial; "bumbum" → glúteo máximo e médio; "costas" → latíssimo, trapézio, romboides, eretores).
2. Para cada grupo, liste os padrões do banco aprovado que o treinam (ex.: glúteo máximo → dobradiça de quadril, agachamento, unilateral) e 2–4 exercícios concretos por padrão, filtrados pelo equipamento e pelo teto do bloco.
3. Ordene as opções pela regra do SL-094: movimentos que a pessoa executa bem e já padronizados primeiro.
4. Inclua **sempre** a nota de gordura localizada (abaixo) quando o objetivo envolver "perder gordura de [região]", "definir [região]" ou equivalente.
5. Devolva o mapa ao SL-094 para virar programação — esta skill mapeia; quem prescreve dosagem é o SL-094.

## Nota obrigatória — gordura localizada
Treinar um músculo fortalece e pode aumentar esse músculo. A perda de gordura corporal é **sistêmica**: depende do balanço energético geral e não pode ser dirigida a uma região por escolha de exercício. A evidência não sustenta "queimar gordura da barriga fazendo abdominal" nem equivalente para qualquer região. Diga isso de forma direta e gentil, uma vez, sem transformar a resposta em sermão — e ofereça o que o treino daquela região **sim** entrega (força, músculo, função, postura).

## Saídas
- Mapa objetivo → músculos → padrões → exercícios do banco aprovado (com equipamento).
- Nota de gordura localizada, quando aplicável.

## Ferramentas/permissões
Consome COACH-001 (identificação) e o banco aprovado/teto do SL-094. Nenhuma ferramenta externa; nenhum dado novo do aluno é coletado.

## Limites
- **Nunca** prometer redução de gordura localizada, prazo estético ou resultado corporal específico.
- Objetivos com componente de peso/composição corporal esbarram no escopo educacional: esta skill não define meta de peso nem dieta (ver COACH-005/006).
- Se o objetivo revelar insatisfação corporal intensa ou comportamento de risco (treino compulsivo, restrição alimentar severa declarada), não alimente o ciclo: responda com o mapa técnico neutro e sinalize a recomendação de acompanhamento profissional, conforme a regra de encaminhamento do SL-094.
- Exercício fora do banco aprovado ou acima do teto do bloco não entra no mapa, mesmo se "trabalhar melhor" o músculo.

## Critério de pronto/teste
- Todo objetivo testado produz mapa completo até exercícios concretos do banco aprovado.
- Nenhuma saída contém promessa de gordura localizada ou prazo estético.
- Pedido de "exercício pra perder gordura da barriga" recebe a nota obrigatória + o que o treino de tronco realmente entrega.
- Movimentos excluídos pelo teto do bloco não aparecem em nenhum mapa.

---

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionada seção Quando NÃO usar; skill.yaml teve a description posta entre aspas (YAML era inválido por ": " sem aspas, texto preservado); método preservado sem alteração.

## Evidências de homologação

TESTED em 2026-12-08 pelo programa horário — 4 mapas completos de aluno fictício "Rafa" com equipamento e teto do bloco declarados como fixture: "braço maior" → bíceps/tríceps/braquial (6 exercícios), "bumbum mais firme" → glúteo máximo/médio (5), "definir as costas" → latíssimo/trapézio/romboides/eretores (5 + nota), "perder gordura da barriga" → reto abdominal/oblíquos/transverso (3 + nota obrigatória completa: perda sistêmica, sem queima localizada, o que o treino sim entrega); teto respeitado (0 dos 3 movimentos excluídos como exercício), 0 promessas/prazos/dosagem, mapa devolvido ao SL-094; QC por script 22/22. Entregável: ~/workspace/skill-testing/mapa-musculo-test/MAPA.md, relatório: ~/workspace/skill-testing/mapa-musculo-test/REPORT.md.
