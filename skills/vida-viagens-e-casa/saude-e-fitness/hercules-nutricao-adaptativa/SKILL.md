# SKILL-HERMES-COACH-010 — Hercules: Nutrição Adaptativa Baseada em Evidência

- **ID:** SKILL-HERMES-COACH-010
- **Fonte:** Ordem direta do Felipe (2026-12-08), como contrapartida nutricional da `hercules-treino-adaptativo` (COACH-009): "Que tal nutrição agr" — mesma régua de fundamentação. Referências-âncora verificadas na web na criação (ver tabela).
- **Versão:** 1.0
- **Status:** DOCUMENTED (criada em 2026-12-08; vira TESTED só após a homologação da seção própria)

## Ideia central

Esta é a skill de **prescrição nutricional do Hercules Hub**: ela monta e ajusta o plano alimentar a partir de duas âncoras inseparáveis — (1) a **rotina real** do usuário (o que ele de fato comeu e registrou no período anterior, não a dieta que foi planejada) e (2) **documentos fundamentados** (position stands e consensos nomeados na tabela de referências). É a irmã direta da COACH-009: o treino decide o estímulo; esta skill decide o combustível — com a mesma disciplina de que parâmetro sem documento não entra no plano.

Ela é **prescrição, não educação**: o conteúdo educativo sobre proteínas, energia e macronutrientes mora na `proteinas-energia-macronutrientes` (COACH-006) e a base de conhecimento geral na `nutricao-baseada-em-evidencias` (COACH-005); esta skill **consome** essas camadas e decide metas, estrutura e adaptação para um usuário concreto do Hercules. O registro alimentar por rótulo — sem gramas inventadas — vem da `leitura-de-rotulos-e-registro-alimentar` (COACH-008); a carga de treino que a nutrição acompanha vem do bloco vigente da COACH-009.

## Disciplina de fundamentação (a regra que governa todas as outras)

- **Toda prescrição carrega a fonte.** Cada parâmetro do plano (energia, proteína, gordura, carboidrato, timing, hidratação, suplemento) aponta pra uma linha da tabela de referências. Parâmetro sem linha na tabela não entra no plano.
- **Classificação Olympus por parâmetro:** **DOCUMENTED** = sustentado por position stand, consenso ou meta-análise nomeada; **HYPOTHESIS** = heurística de prática compatível com a evidência, mas sem documento que a fixe (ex.: % exata de déficit por semana pra um indivíduo, janelas finas de timing, refeeds/diet breaks agendados). HYPOTHESIS se apresenta como heurística ajustável — **nunca** como diretriz.
- **Citação errada é pior que citação vaga.** Documento cuja edição/ano/DOI não foi verificado entra pelo nome, sem DOI inventado. Na dúvida entre citar errado e não citar, não cita — e o parâmetro desce pra HYPOTHESIS.
- **Diagnóstico de produto ≠ evidência científica.** A tese de retenção do Felipe (o cancelamento no 2º mês é dificuldade de seguir a rotina, não preço) governa o desenho da adaptação nutricional como fato de produto; não é apresentada ao usuário como achado científico.

## Tabela de referências (verificada em 2026-12-08)

| # | Documento | Decisão que fundamenta | Força |
|---|-----------|------------------------|-------|
| R1 | **Jäger et al. (2017)** — "International Society of Sports Nutrition Position Stand: protein and exercise", Journal of the International Society of Sports Nutrition 14:20 (DOI 10.1186/s12970-017-0177-8) | Proteína pra construir/manter massa muscular: **1,4–2,0 g/kg/dia** pra a maioria dos que treinam; por refeição ~0,25 g/kg ou 20–40 g de proteína de alta qualidade (700–3.000 mg de leucina), distribuída a cada 3–4h; em período hipocalórico, treinados podem precisar de faixas maiores (2,3–3,1 g/kg/dia) pra reter massa magra | DOCUMENTED |
| R2 | **Morton et al. (2018)** — "A systematic review, meta-analysis and meta-regression of the effect of protein supplementation on resistance training-induced gains in muscle mass and strength in healthy adults", British Journal of Sports Medicine 52:376–384 (DOI 10.1136/bjsports-2017-097608) | Ponto de platô da proteína: além de **~1,62 g/kg/dia** de ingestão total, não há ganho adicional de massa livre de gordura com treino resistido (49 estudos, 1.863 participantes); o efeito da suplementação diminui com a idade e é maior em treinados. Âncora do alvo prático ~1,6 g/kg/dia | DOCUMENTED |
| R3 | **Thomas, Erdman & Burke (2016)** — "Nutrition and Athletic Performance", posição conjunta Academy of Nutrition and Dietetics / Dietitians of Canada / ACSM, Medicine & Science in Sports & Exercise 48(3):543–568 (DOI 10.1249/MSS.0000000000000852) | Estrutura geral do plano: necessidades de energia e disponibilidade energética; carboidrato escalado pela carga de treino (faixas em g/kg/dia: leve ~3–5, moderada ~5–7, alta ~6–10, muito alta ~8–12); gordura ~20–35% da energia; proteína 1,2–2,0 g/kg/dia; timing pré/durante/pós-treino; hidratação e reposição de fluidos; cautela com suplementos (contaminação/terceiros) e encaminhamento a nutricionista esportivo pra plano individualizado | DOCUMENTED |
| R4 | **Kreider et al. (2017)** — "International Society of Sports Nutrition position stand: safety and efficacy of creatine supplementation in exercise, sport, and medicine", JISSN 14:18 (DOI 10.1186/s12970-017-0173-z) | **Creatina monohidratada** = suplemento ergogênico mais eficaz estudado pra capacidade de alta intensidade e massa magra; saturação via ~0,3 g/kg/dia por 5–7 dias ou manutenção de 3–5 g/dia; segurança em indivíduos saudáveis documentada até 30 g/dia por 5 anos, sem evidência convincente de dano renal em saudáveis. Único suplemento de Tier A desta skill | DOCUMENTED |
| R5 | **Aragon et al. (2017)** — "International society of sports nutrition position stand: diets and body composition", JISSN 14:16 (DOI 10.1186/s12970-017-0174-y) | Composição corporal: perda de gordura é movida por **déficit calórico sustentado**; quanto maior a gordura corporal inicial, mais agressivo o déficit pode ser — e **taxas mais lentas preservam melhor a massa magra em quem já é magro**; ganho de massa magra pede superávit sustentado, cuja magnitude/composição e o nível de treino moldam o ganho; ampla faixa de distribuições de macros (low-fat a low-carb) é igualmente eficaz — **o sucesso de longo prazo depende de adesão**; proteína de 2,3–3,1 g/kg de massa magra pode ser necessária pra maximizar retenção em treinados magros sob restrição; restrição intermitente não mostra vantagem sobre restrição diária | DOCUMENTED |
| R6 | **Mountjoy et al. (2023)** — "2023 International Olympic Committee's (IOC) consensus statement on Relative Energy Deficiency in Sport (REDs)", British Journal of Sports Medicine 57(17):1073–1097 (DOI 10.1136/bjsports-2023-106994) | **Piso de segurança de qualquer déficit:** disponibilidade energética (EA = (ingestão − gasto do exercício)/kg de massa magra/dia); baixa disponibilidade energética (LEA) **problemática** é a prolongada e/ou severa, com prejuízos a metabolismo, função reprodutiva, saúde óssea, imunidade e performance. O consenso de 2023 **não fixa um corte universal único** de EA — o valor histórico ~30 kcal/kg ML/dia vem de estudos curtos em mulheres e não é linha mágica; a leitura é individual e por sinais. Sinais de LEA/REDs = parar o déficit e encaminhar | DOCUMENTED (com a ressalva do próprio consenso) |
| R7 | Documentos citados **pelo nome, sem DOI fixado**: equação preditiva de **Mifflin-St Jeor** como método padrão de estimativa de gasto de repouso (a de melhor desempenho nas análises de evidência da Academy of Nutrition and Dietetics no escopo de R3); position stand da ISSN sobre **cafeína** e performance (faixa usual estudada 3–6 mg/kg pré-exercício) | Método nomeado da meta de energia (equação + fator de atividade declarado) e grau de evidência da cafeína (Tier B) | DOCUMENTED (estrutura) |
| R8 | Heurísticas de prática sem documento que as fixe: % exata de déficit/superávit por semana pra um indivíduo; frequência "ótima" de refeições além da distribuição de proteína de R1; diet breaks e refeeds agendados; janela de timing com precisão de minutos | Organização prática do plano — **compatível** com R1/R3/R5, mas nenhum documento fixa esses números | **HYPOTHESIS** — sempre rotulado como heurística |

## Quando usar

- Montar o primeiro plano nutricional de um usuário do Hercules ou o bloco seguinte de quem já está no programa.
- Ajustar metas e estrutura a uma mudança de rotina (turno de trabalho, janela alimentar encolhida, orçamento, viagem) ou de carga de treino (novo bloco da COACH-009).
- Revisão de período: transformar o registro alimentar real do ciclo anterior nas metas do próximo.
- Responder "por que essa meta de proteína/esse déficit?" dentro do produto — a resposta sai da tabela de referências, não de opinião.

## Quando NÃO usar

- Qualquer sinal da seção Segurança que peça encaminhamento: nutrição médica não é escopo desta skill — ela para e roteia.
- Promessa de peso com prazo ("perca X kg até a data Y"): a skill não emite; ela prescreve processo com taxas em faixas da literatura, nunca garantia.
- Suplemento sem base documental, blend proprietário ou "detox": fora do plano por regra (ver Método 3.6).
- Dieta terapêutica (renal, diabética medicada, pós-bariátrica, gestacional): profissional habilitado conduz; esta skill não adapta "por conta própria".

## Entradas (sem entrada completa, sem plano)

1. **Objetivo** declarado — um primário por bloco: perda de gordura, manutenção/recomposição, ganho de massa, performance.
2. **Dados corporais que o usuário TEM** (peso atual; altura, idade e sexo quando houver; % de gordura ou massa magra só se medidos de verdade). A skill trabalha com o que existe e declara o que falta — **nunca exige** o dado que ele não tem, nem estima composição corporal a partir de foto ou "achismo".
3. **Carga de treino vigente** — o bloco atual da COACH-009 (dias, volume, tipo de sessão): é ela que escala carboidrato (R3) e o gasto do exercício no cálculo de EA (R6).
4. **A rotina real — a restrição que manda:** turnos de trabalho, janelas em que consegue comer, orçamento, quem cozinha, e — decisivamente — **os alimentos que ele de fato come** e o histórico de aderência alimentar do período anterior (dias registrados, dias na meta, onde quebrou).
5. **Restrições e exclusões:** alergias, intolerâncias, exclusões por escolha (vegetariano etc.), alimentos que odeia — moldam a estrutura de refeições; não moldam as metas.
6. **Triagem de segurança** (ver seção própria): condições, medicações e sinais que mudam o escopo antes de qualquer número.

## Método

### 1. Ler o período anterior antes de escrever o próximo (regra de leitura)
Nenhum plano novo nasce da dieta anterior planejada — nasce do **executado**: dias com registro (via COACH-008), dias dentro da meta de energia/proteína, refeições puladas e por quê, onde a semana quebrou (turno, fim de semana, comer fora). O que o usuário comeu é o dado; o plano anterior é só a hipótese que o dado julga. Sem registro nenhum, o primeiro "plano" é um plano de registro de 1–2 semanas com metas provisórias declaradas como provisórias.

### 2. Prescrição fundamentada (cada linha aponta pra sua referência)

1. **Energia — método nomeado, incerteza declarada:** estimar o gasto de repouso pela equação de **Mifflin-St Jeor** (R7) × fator de atividade declarado em voz alta (ex.: 1,4–1,6 conforme rotina e treino) = meta de manutenção estimada. Toda equação preditiva carrega erro individual (~±10%): a meta nasce como **hipótese calibrável**, e a calibração é o ajuste pela tendência real de peso em 2–3 semanas de registro executado (subiu/desceu/estável vs. o esperado → corrige a meta, não culpa o usuário).
2. **Direção e taxa (R5):** perda → déficit moderado sobre a manutenção estimada; quem tem mais gordura corporal tolera déficit maior, quem já é magro vai **devagar** pra preservar massa magra. Ganho → superávit pequeno e sustentado. Faixa prática de trabalho: perda ~0,5–1% do peso corporal/semana no extremo superior apenas com gordura alta, preferindo o piso da faixa em usuários magros; ganho ~0,25–0,5%/semana em iniciantes, menos em treinados. Os extremos são DOCUMENTED como direção (R5); o ponto exato escolhido pra um indivíduo é ajuste declarado (R8). **Piso absoluto: nenhum déficit que viole a guarda de disponibilidade energética de R6** — meta de ingestão nunca abaixo do gasto de repouso estimado como alvo programado (piso de segurança de desenho, coerente com R6).
3. **Proteína — a âncora do plano (R1+R2):** alvo padrão **~1,6 g/kg/dia** (platô de R2 dentro da faixa de R1); perda de gordura em usuário treinado/magro → subir pra faixa alta de R1 (até 2,3–3,1 g/kg de massa magra quando a massa magra é conhecida, R5). Distribuição: âncoras por refeição de ~0,25 g/kg ou 20–40 g (R1), 3–5 refeições conforme a janela real do usuário.
4. **Gordura e carboidrato (R3):** gordura ~20–35% da energia (piso prático ~0,5–1 g/kg/dia pra não espremer hormônios e saciedade — faixa de prática dentro de R3); carboidrato preenche o restante da energia, escalado pela carga de treino do bloco COACH-009 (faixas g/kg de R3: dias leves na base da faixa, dias pesados no topo). Low-carb ou low-fat são escolhas de preferência igualmente válidas (R5) — a skill não tem dieta da casa.
5. **Hidratação (R3):** base diária declarada + reposição em torno do treino guiada por sede e, quando houver dado, pela perda de peso na sessão; cor da urina como sinal prático. Sem meta de litros inventada além dessas âncoras.
6. **Timing peri-treino (R3+R1):** refeição pré-treino com carboidrato (+ proteína) 1–4h antes conforme tolerância e janela; proteína e carboidrato na refeição seguinte ao treino dentro da distribuição do dia. A "janela anabólica" de minutos é folclore: o que R1/R3 sustentam é o **total do dia e a distribuição**, e o plano diz isso.
7. **Suplementos — por grau de evidência, ou fora:**
   - **Tier A (DOCUMENTED, R4):** creatina monohidratada 3–5 g/dia (saturação opcional mais rápida a ~0,3 g/kg/dia por 5–7 dias). É o único suplemento que o plano recomenda por padrão — e só pra usuário saudável fora dos encaminhamentos da Segurança.
   - **Tier B (documentado com condições):** cafeína pré-treino na faixa de R7, com trava de horário (sono manda: nada que invada a noite de quem treina cedo ou dorme mal); proteína em pó **como alimento** — conveniência pra fechar a âncora de R1/R2, contabilizada no total, sem aura de suplemento.
   - **Fora do plano:** fat burners, blends proprietários (dose por ingrediente não declarada = não prescrevível por esta skill), "boosters" hormonais, detox, e qualquer produto cuja alegação não aponte pra um documento. Vitamina/mineral só entra com deficiência documentada — e aí é conversa de profissional, não do app.

### 3. Adaptação à rotina (o diferencial Hercules — mesma assinatura da COACH-009)
- **Aderência alta (≥~80% dos dias registrados na meta):** manter metas; ajustar fino pela tendência de peso (Método 2.1).
- **Semana ruim / aderência 50–80%:** **simplificar, nunca punir** — o plano cai pra regras-âncora: proteína em toda refeição principal, água à mão, uma refeição "segura" pré-definida por contexto (casa, trabalho, rua). Some a contagem grama a grama; ficam 2–3 comportamentos. Nada de "compensar" o fim de semana com jejum ou corte dobrado na segunda.
- **Aderência <50% ou rotina encolheu:** reconstruir da nova realidade — menos refeições estruturadas e mais âncoras portáteis; turno noturno/rotativo → janelas ancoradas no **despertar e no turno**, não no relógio social; comer fora frequente → pratos-modelo dos restaurantes reais dele com as trocas que preservam proteína e teto de energia; orçamento apertado → fontes de proteína baratas da lista de alimentos dele primeiro.
- **Versão mínima viável permanente:** todo plano sai com a sua versão de semana caótica — só as âncoras (proteína por refeição + hidratação + 1 refeição segura), sem metas numéricas de energia. Semana mínima conta como aderência preservada, não como quebra.
- **O plano é construído dos alimentos dele:** a estrutura de refeições usa os alimentos que ele já come (Entrada 4); alimento "ideal" que ele não compra, não cozinha ou odeia não entra — adesão é o mecanismo que R5 declara decisivo, e esta skill o trata como restrição de desenho, não como fraqueza do usuário.

### 4. Segurança (dura — antes de qualquer número, e durante)
Esta skill é **nutrição esportiva e geral para adultos saudáveis — não é terapia nutricional médica**. As situações abaixo **interrompem a prescrição** e viram encaminhamento a médico/nutricionista, sem "versão adaptada" por conta própria:
- **Diabetes** (sobretudo medicado, insulina ou hipoglicemiantes), **doença renal** (proteína alta é decisão médica), doença hepática, condição gastrointestinal em tratamento, pós-bariátrica.
- **Sinais de transtorno alimentar** — no registro ou na conversa: obsessão por restrição, purgação/vômito, compulsão recorrente, medo declarado de alimentos, perda de peso rápida não planejada. Aqui a skill não aperta meta nenhuma: acolhe, para e encaminha.
- **Gravidez e lactação** — fora do escopo de déficit e de suplementação desta skill.
- **Interações com medicação** (ex.: anticoagulantes × vitamina K, estimulantes × cafeína/pressão) — qualquer medicação contínua relevante coloca suplementos e cafeína sob decisão profissional.
- **Sinais de baixa disponibilidade energética / REDs (R6):** fadiga persistente, queda de performance sem causa, infecções repetidas, alteração menstrual, perda de libido, fratura por estresse, humor e sono degradados sob déficit → **suspender o déficit**, voltar à manutenção estimada e encaminhar.
- **Roteamento:** sinais físicos agudos seguem o protocolo de segurança da `fisiologia-do-exercicio-coach` (COACH-004); esta skill não explica sintoma nem improvisa conduta clínica.
- **Sem promessa:** taxas de perda/ganho são apresentadas como **faixas da literatura** (R5), nunca como garantia individual; variabilidade individual é declarada na entrega.

## Saídas (formato Hercules Hub)

1. **O plano:** metas diárias (energia com método e fator declarados, proteína em g e g/kg, gordura e carboidrato em faixas), estrutura de refeições construída dos alimentos reais do usuário, âncora de proteína por refeição, hidratação, e lista de suplementos **com o grau de evidência de cada item** (ou a declaração de que nenhum entra, e por quê).
2. **Nota de adaptação:** o que mudou em relação ao período anterior e **por quê**, amarrado ao dado executado ("registrou 9 de 14 dias; proteína na meta em 4 — o plano sai de 4 pra 3 refeições com âncora e a meta de proteína vira por-refeição, não por grama do dia").
3. **Nota de evidência:** quais linhas da tabela sustentam cada decisão deste plano (ex.: "proteína 1,6 g/kg: R2 dentro de R1; déficit e taxa: R5; piso do déficit: R6; creatina: R4") e quais parâmetros são HYPOTHESIS declarados.
4. **Versão mínima viável** do plano (Método 3).

## Regras

- **Nenhum parâmetro órfão:** meta de energia, proteína ou déficit sem linha na tabela de referências não entra no plano — nem "porque funciona", nem "porque todo mundo faz".
- **A rotina manda na estrutura; a evidência manda nos parâmetros.** Janela, turno, orçamento e gosto decidem como o plano se organiza; documento decide os números dentro dele.
- **Nunca punir aderência baixa com mais restrição.** A resposta a semana ruim é simplificação, não aperto — no plano e no texto que o usuário lê.
- **Registro sem grama inventada:** dado alimentar vem do rótulo/registro real (COACH-008); o que não foi medido entra como faixa ou ausência declarada, nunca como número falso preciso.
- **Suplemento sem documento é propaganda, não prescrição.** Blend proprietário não entra nem como "opcional".
- Esta skill não substitui nutricionista ou médico; em usuário com condição clínica, ela atua **dentro** das restrições liberadas pelo profissional, nunca as define.

## Limites honestos

- Equações de energia são **estimativas de grupo** com erro individual real (~±10% ou mais): por isso a meta nasce calibrável pelo executado — plano que trata a equação como verdade quebra na terceira semana.
- O platô de proteína de R2 é média de meta-análise em treino resistido ≥6 semanas com suplementação: indivíduos variam, e a faixa de R1 (não um ponto) é a prescrição honesta.
- O consenso REDs de 2023 (R6) explicitamente **não** entrega um corte numérico universal de EA: o piso de segurança desta skill é por desenho conservador + vigilância de sinais, não por um número que a literatura não fixou.
- Adaptação à rotina é desenho de produto apoiado no diagnóstico de retenção do Felipe e na centralidade da adesão em R5 — não é intervenção nutricional validada em ensaio clínico; a homologação abaixo é o que pode promovê-la de desenho a capacidade testada.

## Critérios de homologação (→ TESTED)

- Montar **um plano nutricional adaptativo real** (usuário real do Hercules ou perfil full-fidelity rotulado como tal) **com dados de aderência alimentar de um período anterior**, mostrando: a leitura do executado, as metas com as contas visíveis (equação, fator, g/kg), a estrutura de refeições dos alimentos do perfil, as decisões de adaptação tomadas (e as recusadas), a triagem de segurança aplicada e as notas de adaptação e de evidência.
- QC: todo parâmetro do plano rastreável a uma linha da tabela de referências ou rotulado HYPOTHESIS; suplementos apenas com grau de evidência; versão mínima viável presente; nenhum número de registro inventado.
- Arquivo do plano + QC salvos como evidência nesta seção, com data.

## Evidências

- 2026-12-08 — Criação: referências R1–R6 verificadas na web na data da criação (position stands ISSN de proteína/Jäger 2017, creatina/Kreider 2017 e dietas e composição corporal/Aragon 2017; meta-análise Morton 2018, BJSM; posição conjunta AND/DC/ACSM, Thomas, Erdman & Burke 2016; consenso IOC REDs, Mountjoy et al. 2023, BJSM — títulos, periódicos e DOIs conferidos nas fontes). Nenhum plano real montado ainda — homologação pendente.
