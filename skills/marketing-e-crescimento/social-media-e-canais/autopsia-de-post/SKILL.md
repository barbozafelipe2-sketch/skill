# SKILL-HERMES-MKT-040 — Autópsia de Post

- **ID:** SKILL-HERMES-MKT-040
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver Changelog)
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável e QC aprovados; ver Evidências e testes)
- **Fonte:** proposta nº 6 da lista de Social Media Manager do Hades (Meta AI), 2026-12-09 — usada só como TEMA. Método: atribuição causal por fator, com a regra de que fator sem dado vira "indeterminado" — nunca palpite.
- **Origem:** ordem do Felipe (2026-12-09, "Mesmo pipeline").

## Propósito

Depois que o post saiu, explicar por que performou ou flopou SEM ACHISMO. A skill reúne as métricas reais do post (conector/insights), a hipótese registrada antes (hook escolhido pelo caçador-de-hook, horário do calendário-real) e os sinais de comunidade (radar-de-comentario), e atribui o resultado fator a fator — hook, horário, formato, tema, entrega — marcando como INDETERMINADO tudo o que o dado não sustenta. O próximo post nasce do que a autópsia provou, não do "achei que ia bombar".

## Quando usar

- Após a janela de leitura de um post publicado (ex.: 48h–7d, conforme a plataforma).
- Em checkpoint de ciclo (ex.: após o post 6 do OA) para autópsia comparada do lote.
- Quando um post destoa muito da média do canal, pra cima ou pra baixo.

## Quando NÃO usar

- Para análise agregada de marketing (funil, ads, receita) — isso é o analyze-marketing-data (MKT-028). A Autópsia é de UM post (ou lote pequeno comparado), no nível da peça.
- Sem métricas reais: autópsia sem dado da fonte é opinião com formato de relatório. Se o conector não der o dado, a autópsia declara o buraco e trabalha só com o que existe.
- Para prever o próximo post: a autópsia explica o passado com evidência; recomendação é hipótese rotulada, não promessa.

## Entradas

- **O post real:** link/ID, peça (hook usado, formato, tema), data/hora de publicação.
- **Métricas reais da fonte:** alcance, impressões, likes, comentários, salvamentos, compartilhamentos, retenção/conclusão quando a plataforma der.
- **Hipóteses prévias registradas:** hook vencedor + nota (caçador-de-hook), slot do calendário (calendario-real), expectativa se houver.
- **Sinais de comunidade:** resumo do radar-de-comentario do post.
- **Base de comparação:** média dos posts recentes do MESMO canal e formato (sem base, não há "foi bem/mal" — há só número solto).

## Saídas

- **Veredito do post:** acima / na média / abaixo, contra a base declarada.
- **Atribuição por fator** (hook, horário, formato, tema, entrega): SUSTENTADO (dado aponta) / CONTRAINDICADO (dado nega) / INDETERMINADO (sem dado) — com o número exato que sustenta cada um.
- **1–3 lições acionáveis** pro próximo post, cada uma amarrada a um fator SUSTENTADO (lição de fator indeterminado é proibida).
- **Registro pra série:** o que entra no histórico do canal (alimenta calendário e caçador).

## Procedimento

1. **Colete as métricas na fonte** (conector/insights do post). Registre a janela (quantas horas desde a publicação) — métrica sem janela não se compara. Use SEMPRE o nome oficial da métrica como o conector a devolve (display name) — renomear métrica é falsificar o dado. Métrica que a fonte não retornou (ex.: retenção não entregue) NÃO é estimada: o fator que depende dela recebe INDETERMINADO com o buraco nomeado.
2. **Monte a base:** média do canal no mesmo formato (últimos N posts comparáveis; declarar N e o período). Sem base possível, o veredito é "sem base" e a autópsia vira descritiva.
3. **Confronta a hipótese do hook:** o hook vencedor performou como a nota sugeria? Retenção/conclusão e comentários dizem o quê sobre a abertura?
4. **Fator a fator:** para cada um dos 5, escreva o dado, a leitura e o selo (SUSTENTADO/CONTRAINDICADO/INDETERMINADO). Fator sem métrica correspondente = INDETERMINADO automático.
5. **Cheque confundidores:** dia atípico, evento externo, impulso de outro post, problema de entrega da plataforma. Confundidor plausível rebaixa a atribuição para INDETERMINADO.
6. **Extraia as lições** só dos fatores SUSTENTADOS e feche com o registro pra série.

## Relação com as primas (fronteiras)

- **analyze-marketing-data (MKT-028):** analisa dados de marketing em nível de campanha/funil. A Autópsia é cirúrgica: um post, cinco fatores, selo por evidência.
- **social-content-performance / social-performance-analysis (library):** medem e reportam desempenho. A Autópsia usa a medição deles como entrada e faz a ATRIBUIÇÃO causal disciplinada.
- **caçador-de-hook (MKT-035):** a autópsia é o cobrador da hipótese dele; o resultado real volta como calibragem dos critérios.
- **radar-de-comentario (MKT-039):** fornece o sinal qualitativo (classes de comentário) que a métrica sozinha não explica.

## Limites e riscos

- N=1 não prova regra: lição de um post é hipótese forte, não lei do canal. 3+ posts no mesmo padrão promovem a lição a regra provisória.
- Métricas de plataforma são caixas-pretas parciais (alcance ≠ pessoas; entrega muda sem aviso). Declarar a limitação quando a atribuição depender dela.
- Correlação com horário/tema é o confundidor clássico: sem variação controlada, selo máximo é SUSTENTADO fraco — registrar o grau.

## Ferramentas e permissões

Leitura via conectores sociais/insights — somente leitura. NADA é publicado, editado ou apagado por esta skill. Sem acesso às métricas, a skill declara e reduz o escopo — nunca preenche com estimativa disfarçada.

## Critérios de aceite

- [ ] Métricas reais citadas com fonte, janela e base de comparação declarada.
- [ ] Os 5 fatores com selo individual e o número que sustenta cada selo.
- [ ] Nenhuma lição derivada de fator INDETERMINADO.
- [ ] Confundidores checados e registrados.
- [ ] Veredito do post contra a base (ou "sem base" declarado).

## Evidências e testes

- **Teste de homologação (2026-12-09):** autópsia do Reel real de 2026-08-24 do @hub.hercules com métricas da fonte (Views 134, Viewers 94, Likes 28 — máximo da conta —, Shares 14 = 10,4%, Saves 2): Tema e Entrega SUSTENTADOS, Hook e Horário INDETERMINADOS com o buraco nomeado (retenção não retornada) Entregável: `/home/hatch/workspace/hades-10-skills-social/testes/autopsia-de-post/AUTOPSIA.md`; QC completo em `/home/hatch/workspace/hades-10-skills-social/testes/autopsia-de-post/REPORT.md`. Scan SkillSpector SAFE (score 0). **Veredito: PASSOU → TESTED.**


### Lições do teste real (v1.2, 2026-12-10)

- Hook ficou INDETERMINADO por falta de retenção na fonte: o conector não retornou retenção, o buraco foi nomeado (regra v1.1) e Hook/Horário geraram zero lições — lição só nasce de fator sustentado. Entregável do teste: `AUTOPSIA.md` (Reel de 2026-08-24 do @hub.hercules, o de maior Likes da conta).
- O ajuste que a disciplina de selos produziu: a legenda pedia salvar e enviar, mas o público só enviou (Shares 14 × Saves 2) — o crédito foi pra Tema e pro desenho do CTA, não pro hook, como uma leitura casual diria.
- Limite da base declarado: N=31 vídeos com média/mediana/máximo de Likes, janela de vida toda ≈107 dias, sem Views/Shares por post na base comparativa.

## Changelog

- 2026-12-10 — v1.2: poda de descrição (≤500 caracteres), lições do teste real incorporadas, fronteiras delimitadas.

- 2026-12-09 — v1.1: auditoria de conteúdo contra o Protocolo Universal (SKILL MODE completo conferido: ID/versão, entradas, saídas, procedimento com critérios, fronteiras com as primas, limites, ferramentas/permissões, critérios de aceite) + scan SkillSpector SAFE (score 0, 0 issues, cobertura 100% — relatório em ~/workspace/tools/skillspector-reports/hades-social/autopsia-de-post.json). Ajuste aplicado nesta versão: ver o passo/regra nova no Procedimento (melhoria registrada no CONTINUAR do lote).
- 2026-12-09 — Homologação: status promovido a TESTED após o teste real acima (entregável + QC em REPORT.md). Conteúdo inalterado nesta promoção.
- 2026-12-09 — v1.0: criação a partir da proposta nº 6 do Hades (lista Social Media Manager).
