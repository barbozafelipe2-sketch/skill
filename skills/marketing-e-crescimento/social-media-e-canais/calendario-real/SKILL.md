# SKILL-HERMES-MKT-037 — Calendário Real

- **ID:** SKILL-HERMES-MKT-037
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver Changelog)
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável e QC aprovados; ver Evidências e testes)
- **Fonte:** proposta nº 3 da lista de Social Media Manager do Hades (Meta AI), 2026-12-09 — usada só como TEMA. Método: encaixe do plano de conteúdo na capacidade real da semana, com regra explícita de redução.
- **Origem:** ordem do Felipe (2026-12-09, "Mesmo pipeline").

## Propósito

Calendário de conteúdo que cabe na VIDA REAL de quem produz — não no ideal. A skill parte do plano do canal (ex.: Mês 1 do Olympus Adventures: 10 Reels + 2 carrosséis), mede a capacidade real da semana (trabalho, estudos, produção, aprovação) e distribui as peças nos dias possíveis. Semana cheia não vira semana vazia: a skill REDUZ pela regra (menos peças, nunca sumir) e antecipa o que tem data (evento, lançamento, marco da série). Consistência que dura meses nasce de redução honesta, não de 3 dias de empolgação seguidos de abandono.

## Quando usar

- Ao montar a semana/mês de qualquer canal do Felipe.
- Quando o plano ideal e a agenda real colidirem (semana de trabalho pesado, viagem, imprevisto).
- No checkpoint de meio de ciclo (ex.: após o post 6 do OA) para recalibrar o restante.

## Quando NÃO usar

- Para montar a ROTINA DA VIDA do Felipe (trabalho, estudos, família) — isso é a rotina-real (lote pessoal). O Calendário Real é do CANAL; ele LÊ a rotina como restrição, não a desenha.
- Para executar produção/publicação em si — isso é a automacao-de-conteudo (pipeline com portão de aprovação) e a social-publishing. O Calendário entrega o PLANO encaixado; a execução é delas.
- Para inventar disponibilidade: se a agenda real não for conhecida, a skill pergunta/declara a suposição — nunca preenche com otimismo.

## Entradas

- **Plano do canal no período:** nº e tipo de peças, ordem obrigatória (série numerada, marcos), o que é inegociável (ex.: trailer até P45 sem P46 no OA).
- **Capacidade real:** dias/horas disponíveis para produzir e aprovar (da agenda real do Felipe: ex. trabalho qui–dom no Acqualina, estudos seg–sex 19h, folga seg–qua).
- **Datas fixas:** eventos, lançamentos, marcos que pedem antecipação.
- **Custo de produção por tipo de peça** (estimado e declarado): Reel editado ≠ post de texto.

## Saídas

- **Grade da semana/período:** dia → peça → formato → estado (produzir/aprovar/agendar).
- **Reduções explícitas:** o que o plano ideal pedia, o que a semana comporta, o que foi cortado/adiado e para onde foi — nada some sem destino.
- **Antecipações:** peças puxadas para antes por causa de data fixa, com o motivo.
- **Piso de presença:** a versão mínima da semana (a que sai mesmo se tudo der errado).

## Procedimento

1. **Levante o plano ideal do período** com ordem e inegociáveis. Série numerada não se embaralha; marco com data não flutua.
2. **Meça a capacidade real** em blocos: produção, aprovação do Felipe, agendamento. O gargalo costuma ser aprovação — conte com ele, não contra ele. Dependência externa nomeada (render que falta, arquivo a puxar, aprovação de terceiro, master bloqueado) entra como RESTRIÇÃO da grade com dono e prazo — nunca como surpresa no meio da semana.
3. **Encaixe do inegociável para o flexível.** Primeiro datas fixas e ordem da série; depois as peças livres nos blocos que sobram.
4. **Se não couber, reduza PELA REGRA, nesta ordem:** (a) adiar peça livre sem data para a semana seguinte; (b) trocar formato pesado por leve do mesmo tema (Reel → carrossel → post); (c) reduzir a contagem mantendo o piso de presença. NUNCA: cortar a série no meio sem marcar o ponto de retomada, nem zerar a semana.
5. **Defina o piso de presença** (ex.: 2 peças na pior semana) e o que o compõe.
6. **Marque os checkpoints** que o plano já prevê (ex.: OA, checkpoint após o post 6) e o que será recalibrado neles.
7. **Entregue a grade + reduções + antecipações.** Toda diferença entre ideal e real aparece escrita — calendário que esconde o corte mente igual ao ideal.

## Relação com as primas (fronteiras)

- **rotina-real (lote pessoal):** desenha o dia possível da VIDA. O Calendário Real desenha a semana possível do CANAL, usando a rotina como restrição de entrada. Fronteira: vida manda, canal encaixa.
- **automacao-de-conteudo:** é o pipeline que PRODUZ as peças com portão de aprovação. O Calendário decide QUANDO e QUANTO; o pipeline decide COMO produzir.
- **social-publishing:** publica/agenda a peça aprovada. O Calendário não agenda em conta nenhuma — entrega a grade.
- **content-calendars / social-content-calendar (library):** modelos genéricos de calendário. Esta skill é a regra de encaixe na realidade do Felipe, não um template.

## Limites e riscos

- Capacidade estimada sem agenda real vira ficção: sem acesso à agenda, declarar as suposições na entrega.
- Redução repetida toda semana = plano ideal errado, não semana errada: 3 reduções seguidas disparam a recomendação de rever o plano do canal com o Felipe.
- Antecipar demais queima a série: antecipação só por data fixa ou marco, nunca por ansiedade.

## Ferramentas e permissões

Trabalha sobre o plano do canal e a agenda conhecida (memória/contexto do Felipe). NADA é publicado, agendado ou enviado por esta skill. Mudar o plano do canal (metas do mês, ordem da série) é decisão do Felipe.

## Critérios de aceite

- [ ] Grade completa do período com dia, peça, formato e estado.
- [ ] Capacidade real declarada (fonte ou suposição explícita).
- [ ] Toda redução listada com destino (adiada para quando / formato trocado / cortada com retomada marcada).
- [ ] Antecipações justificadas por data fixa.
- [ ] Piso de presença definido e presente na grade.

## Evidências e testes

- **Teste de homologação (2026-12-09):** grade real da semana 1 do Mês 1 do Olympus Adventures (14–20/12/2026) encaixada na escala do Acqualina e nos estudos das 19h, com a redução explícita do Post 3 para 21/12 e piso de presença em dois cenários Entregável: `/home/hatch/workspace/hades-10-skills-social/testes/calendario-real/CALENDARIO.md`; QC completo em `/home/hatch/workspace/hades-10-skills-social/testes/calendario-real/REPORT.md`. Scan SkillSpector SAFE (score 0). **Veredito: PASSOU → TESTED.**


### Lições do teste real (v1.2, 2026-12-10)

- A regra v1.1 de dependência externa nomeada foi decisiva: o master do Post 1 (T2) está bloqueado sem o render da P38 — sem a regra, a grade o trataria como “produzir segunda” e a falha do pull viraria surpresa de quarta-feira. Entregável do teste: `CALENDARIO.md` (semana 1 do Mês 1 do OA, 14–20/12/2026).
- Ordem fixa da série + gargalo de aprovação qui–dom produzem redução real mesmo numa semana “boa”: Post 3 adiado pra 21/12 com a condição de compensação da semana 2 escrita — reduzir pela regra, não pela esperança.
- Limite descoberto: com a ordem da série intocável, o piso de presença pode ser zero posts + retomada marcada e avisada, em vez de publicar fora de ordem pra “não sumir”.

## Changelog

- 2026-12-10 — v1.2: poda de descrição (≤500 caracteres), lições do teste real incorporadas, fronteiras delimitadas.

- 2026-12-09 — v1.1: auditoria de conteúdo contra o Protocolo Universal (SKILL MODE completo conferido: ID/versão, entradas, saídas, procedimento com critérios, fronteiras com as primas, limites, ferramentas/permissões, critérios de aceite) + scan SkillSpector SAFE (score 0, 0 issues, cobertura 100% — relatório em ~/workspace/tools/skillspector-reports/hades-social/calendario-real.json). Ajuste aplicado nesta versão: ver o passo/regra nova no Procedimento (melhoria registrada no CONTINUAR do lote).
- 2026-12-09 — Homologação: status promovido a TESTED após o teste real acima (entregável + QC em REPORT.md). Conteúdo inalterado nesta promoção.
- 2026-12-09 — v1.0: criação a partir da proposta nº 3 do Hades (lista Social Media Manager).
