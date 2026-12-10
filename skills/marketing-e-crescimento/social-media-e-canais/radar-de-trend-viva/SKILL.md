# SKILL-HERMES-MKT-042 — Radar de Trend Viva

- **ID:** SKILL-HERMES-MKT-042
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver Changelog)
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável e QC aprovados; ver Evidências e testes)
- **Fonte:** proposta nº 8 da lista de Social Media Manager do Hades (Meta AI), 2026-12-09 — usada só como TEMA. Método: avaliação de tendência em 4 eixos (sinal, fit, duração, risco) com veredito fundamentado e data de revisão.
- **Origem:** ordem do Felipe (2026-12-09, "Mesmo pipeline").

## Propósito

Separar trend de verdade de barulho passageiro ANTES de gastar produção nela. A skill avalia uma tendência concreta (formato, áudio, meme, pauta, ferramenta) em quatro eixos — força do sinal, fit com a marca/canal, duração estimada e risco — e entrega um veredito: ENTRAR (como, exatamente), OBSERVAR (com data de revisão) ou IGNORAR (com motivo). Surfar trend sem parecer forçado começa por recusar a maioria delas.

## Quando usar

- Quando uma trend aparece no radar (feed, criador monitorado, comentário do público) e alguém sugere "vamos fazer".
- Ao planejar a semana: há alguma trend viva que encaixe no calendário-real sem quebrar a série?
- Quando a trend envolve ferramenta/produto (ex.: pacote de skills, app do momento) e a tentação é virar post de divulgação disfarçado.

## Quando NÃO usar

- Para monitorar CRIADORES — isso é o Radar de Criadores (grupo/cron do Felipe), que acompanha pessoas e seus vídeos. O Radar de Trend Viva avalia a TENDÊNCIA (o formato/pauta), venha ela de onde vier; criadores são apenas uma das fontes de sinal.
- Para decidir compra/adoção de ferramenta: trend de ferramenta avaliada aqui é como CONTEÚDO; adotar a ferramenta é decisão técnica/financeira de outra instância (e skill externa passa pelo portão de scan).
- Para prever viralização: a skill estima duração e fit; nunca promete alcance.

## Entradas

- **A trend identificada:** o que é, onde foi vista (links/posts reais, com data), quem está fazendo.
- **O canal alvo:** ficha de voz, público, restrições (ex.: OA infantil — trend adulta não entra, ponto).
- **Capacidade atual:** calendário-real da semana (trend que exige produção impossível no prazo já nasce morta).

## Os 4 eixos (pontuação 0–2 cada)

1. **Sinal:** volume e velocidade reais (nº de peças vistas, crescimento, presença fora da bolha de origem). 0 = um post isolado; 2 = múltiplas fontes independentes em ascensão.
2. **Fit:** a trend serve ao tema e à voz do canal sem contorção? 0 = só entra forçando ou quebrando restrição; 2 = parece feita pro canal.
3. **Duração estimada:** pico provável — dias ou semanas? Trend no fim da curva vale 0 para quem produz em dias, não em horas.
4. **Risco:** reputação (freio-de-crise), promessa embutida, associação indesejada, custo de parecer oportunista. Risco alto NÃO pontua — veta (ver procedimento).

## Saídas

- **Veredito:** ENTRAR / OBSERVAR / IGNORAR, com a pontuação por eixo e a evidência (links e datas do sinal).
- **Se ENTRAR:** o ângulo exato de entrada no canal (peça, formato, prazo máximo — trend tem deadline).
- **Se OBSERVAR:** a data de revisão e o sinal que promoveria a ENTRAR ou IGNORAR.
- **Se IGNORAR:** o motivo em 1 linha (sem fit, tarde demais, risco, barulho) — registrado para não reavaliar a mesma trend amanhã.

## Procedimento

1. **Documente o sinal com fontes reais e datas.** Trend sem link/data é boato; sem sinal documentado, o veredito é OBSERVAR até haver.
   - **Trend que é produto/ferramenta:** o veredito desta skill é sobre a trend como CONTEÚDO. Adotar, instalar ou assinar a ferramenta é outra decisão, com seu próprio portão (scan de skills, custo, conta) — a entrega declara essa separação para o ENTRAR não virar endosso do produto.
2. **Pontue os 4 eixos** com a evidência ao lado de cada nota. Nota sem evidência vale 0.
3. **Aplique os vetos antes da soma:** quebra de restrição do canal (público, Gate, spoiler, voz) ou risco de crise alto = IGNORAR, qualquer que seja a soma.
4. **Some e decida:** 7–8 ENTRAR; 4–6 OBSERVAR com data; 0–3 IGNORAR. Empate de fronteira resolve pela duração: curva acabando = desce um nível.
5. **Se ENTRAR, desenhe a entrada:** ângulo na voz do canal, formato, e o prazo (depois de X, não faz mais sentido) — e entregue ao calendário-real.
6. **Registre o veredito** (trend, data, decisão) para a próxima avaliação partir do histórico, não do zero.

## Relação com as primas (fronteiras)

- **Radar de Criadores:** monitora PESSOAS e o que publicam (backfill + diário). O Radar de Trend Viva consome esse monitoramento como uma fonte de sinal, mas julga a TENDÊNCIA — inclusive trends que nenhum criador monitorado tocou.
- **social-trend-intelligence (library):** prima genérica de inteligência de tendências. Esta skill é o funil de decisão com eixos, vetos e veredito registrado, pros canais do Felipe.
- **freio-de-crise (MKT-043):** o eixo Risco usa os critérios dele; trend aprovada aqui ainda passa pelo Freio se a peça for polêmica.
- **captura-do-radar (CAP-001):** arquiva o material bruto de criadores; o sinal bruto da trend pode vir de lá.

## Limites e riscos

- Duração de trend é a estimativa mais frágil: declarar a incerteza e preferir OBSERVAR quando o sinal é jovem.
- Viés de bolha: o feed do Felipe não é o público do canal. Sinal forte na bolha errada = fit 0 na prática.
- Trend de ferramenta/produto carrega risco de virar propaganda não declarada: se houver relação comercial, o veredito exige transparência ou IGNORAR.

## Ferramentas e permissões

Leitura de posts/feeds via conectores e web pública — somente leitura, somente o necessário para documentar o sinal. NADA é publicado ou comentado por esta skill. O veredito é recomendação fundamentada; a decisão de entrar é do Felipe.

## Critérios de aceite

- [ ] Sinal documentado com links e datas reais (ou OBSERVAR por falta de sinal).
- [ ] 4 eixos pontuados com evidência por nota.
- [ ] Vetos aplicados antes da soma e registrados.
- [ ] Veredito coerente com a faixa de soma (ou desvio justificado pela duração).
- [ ] ENTRAR inclui ângulo, formato e prazo; OBSERVAR inclui data de revisão; IGNORAR inclui motivo de 1 linha.

## Evidências e testes

- **Teste de homologação (2026-12-09):** avaliação da trend real do post do @robonuggets (2026-12-08; pacote instagram-agent-skill, 28,2k views): Sinal 1, Fit 1, Duração 1, Risco 1 = OBSERVAR, revisão 2026-12-16; adoção do pacote separada do veredito de conteúdo (segue no portão de scan) Entregável: `/home/hatch/workspace/hades-10-skills-social/testes/radar-de-trend-viva/AVALIACAO.md`; QC completo em `/home/hatch/workspace/hades-10-skills-social/testes/radar-de-trend-viva/REPORT.md`. Scan SkillSpector SAFE (score 0). **Veredito: PASSOU → TESTED.**


### Lições do teste real (v1.2, 2026-12-10)

- A regra v1.1 de trend-produto foi essencial: veredito de conteúdo ≠ adoção — um ENTRAR não pode virar endosso de pacote de terceiro não auditado com funil (Skool); o pacote instagram-agent-skill segue no portão de scan, pendente do Felipe. Entregável do teste: `AVALIACAO.md` (trend do post do @robonuggets, 2026-12-08).
- A skill resistiu à inflação de sinal: 28,2k views é número bonito, mas com uma única fonte documentada o Sinal ficou em 1 (nota sem evidência vale 0; uma fonte não vale 2) — soma 4 → OBSERVAR, revisão em 2026-12-16.
- Limite do caso: a trend não cabia em nenhum dos dois canais dark do Felipe (fit 0 neles = IGNORAR se o alvo fosse um deles) — o veredito OBSERVAR vale pro contexto avaliado, não pros canais dark.

## Changelog

- 2026-12-10 — v1.2: poda de descrição (≤500 caracteres), lições do teste real incorporadas, fronteiras delimitadas.

- 2026-12-09 — v1.1: auditoria de conteúdo contra o Protocolo Universal (SKILL MODE completo conferido: ID/versão, entradas, saídas, procedimento com critérios, fronteiras com as primas, limites, ferramentas/permissões, critérios de aceite) + scan SkillSpector SAFE (score 0, 0 issues, cobertura 100% — relatório em ~/workspace/tools/skillspector-reports/hades-social/radar-de-trend-viva.json). Ajuste aplicado nesta versão: ver o passo/regra nova no Procedimento (melhoria registrada no CONTINUAR do lote).
- 2026-12-09 — Homologação: status promovido a TESTED após o teste real acima (entregável + QC em REPORT.md). Conteúdo inalterado nesta promoção.
- 2026-12-09 — v1.0: criação a partir da proposta nº 8 do Hades (lista Social Media Manager).
