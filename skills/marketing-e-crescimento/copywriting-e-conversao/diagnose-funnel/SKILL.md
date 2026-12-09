# SKILL-HERMES-MKT-025 — Diagnose Funnel

- **ID:** SKILL-HERMES-MKT-025
- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (2026-12-08 — diagnóstico completo com QC 28/28; ver Evidências e testes)
- **Fonte:** prompt nº 25 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Diagnosticar um funil etapa por etapa e apontar, com matemática — não com
achismo — onde está o maior gargalo de conversão, separando dois problemas
que costumam ser confundidos: a etapa com a **menor taxa** de passagem e a
etapa com a **maior perda absoluta** de pessoas. Entregar uma fila de
correções priorizada por impacto × esforço, precedida de uma checagem de
instrumentação: sem medição confiável, não há diagnóstico, há palpite.

## Quando usar

- "Meu funil não converte" / "onde estou perdendo gente?" sem etapa suspeita.
- Antes de redesenhar páginas, trocar copy ou aumentar verba de tráfego.
- Revisão periódica (mensal/trimestral) de um funil que já tem dados.
- Comparar dois períodos ou duas fontes de tráfego no mesmo funil.

## Quando NÃO usar

- Funil sem nenhum dado de volume por etapa: primeiro instrumentar
  (esta skill indica o que medir; ela não inventa números).
- Problema já localizado numa página específica e a dúvida é usabilidade:
  usar `find-funnel-friction` (SKILL-HERMES-MKT-027).
- A dúvida é "essa mudança funcionou?": isso é teste A/B, outra skill.
- Funil com volume irrisório (ex.: <100 entradas no período): as taxas são
  ruído; registrar como "amostra insuficiente" em vez de diagnosticar.

## Entradas

- Descrição do funil: etapas em ordem, da primeira visita à receita.
- Volume por etapa no mesmo período (mesma janela, mesma fonte de dados).
- Definição operacional de cada etapa (que evento conta como "passou").
- Fonte de tráfego / segmento, se houver mais de um.
- Ticket / valor médio por conversão final, se houver (para estimar impacto).
- Período de comparação (opcional, mas recomendado).

## Saídas

- Tabela do funil: etapa, volume, taxa de passagem, perda absoluta.
- Gargalo nº 1 por perda absoluta e gargalo nº 1 por menor taxa — nomeados
  separadamente, com a explicação de por que podem ser etapas diferentes.
- Hipóteses de causa por gargalo (rotuladas como hipótese, não fato).
- Fila priorizada impacto × esforço (máx. 5 ações, uma dona por ação).
- Lista de furos de instrumentação a corrigir antes de qualquer otimização.
- O que NÃO mexer agora (etapas saudáveis) e por quê.

## Procedimento

1. **Congelar definições.** Escrever, para cada etapa, o evento exato que
   marca a entrada (ex.: "abriu a landing", não "se interessou").
   Critério: duas pessoas contando chegam ao mesmo número.
2. **Mapear no AARRR.** Classificar cada etapa do funil do cliente em
   Acquisition, Activation, Retention, Referral ou Revenue (ver Método).
   Critério: nenhuma etapa órfã; etapa que não cabe em nenhum A é sinal de
   funil mal desenhado — registrar, não forçar.
3. **Checar instrumentação antes de diagnosticar.** Conferir: mesma janela
   de tempo em todas as etapas? Mesmo segmento? Etapa contada duas vezes?
   Critério: se algum item falhar, a saída começa por "medir antes de
   consertar" e o diagnóstico vira provisório, rotulado como tal.
4. **Montar a tabela.** Para cada transição: taxa = entram na próxima ÷
   estavam nesta; perda absoluta = estavam nesta − entram na próxima.
   Critério: somar as perdas e conferir contra (primeira − última etapa).
5. **Identificar os dois gargalos.** (a) Maior perda absoluta = onde o
   negócio perde mais pessoas/receita potencial. (b) Menor taxa = onde a
   experiência está proporcionalmente mais quebrada. Critério: nunca
   apresentar um só número como "o gargalo" sem dizer qual dos dois é.
6. **Estimar impacto em dinheiro (se houver ticket).** Impacto potencial da
   etapa = perda absoluta × taxa das etapas seguintes × ticket médio.
   Critério: apresentar como estimativa com premissas escritas, nunca como
   promessa de resultado.
7. **Levantar hipóteses de causa por gargalo** — no máximo 3 por gargalo,
   cada uma testável ("preço só aparece no checkout" é testável; "copy
   fraca" não é, até ser especificada). Critério: hipótese sem teste
   possível é descartada da fila.
8. **Priorizar impacto × esforço.** Pontuar cada ação: impacto (1–3, da
   estimativa do passo 6) e esforço (1–3: horas/dias/semanas). Ordenar por
   impacto ÷ esforço. Critério: a fila final tem no máximo 5 ações; o resto
   vai para "depois", explicitamente.
9. **Comparar com benchmark só com cautela.** Se usar benchmark externo,
   citar a fonte e o recorte (país, setor, período) e lembrar que ele varia
   por modelo de negócio. Critério: benchmark nunca substitui a comparação
   com o próprio histórico do funil, que é a referência principal.
10. **Fechar com a próxima medição.** Para cada ação da fila, definir qual
    número, em qual etapa, em quanto tempo, dirá se funcionou. Critério:
    ação sem métrica de verificação não entra na fila.

## Método e frameworks

### AARRR / Pirate Metrics (Dave McClure, 2007)

Framework criado por Dave McClure (fundador da 500 Startups) na palestra
"Startup Metrics for Pirates" (2007): cinco categorias de comportamento
do cliente que toda startup deveria medir, em vez de métricas de vaidade
[1][2]. As cinco etapas:

- **Acquisition (Aquisição)** — como as pessoas encontram você: tráfego por
  canal, custo por aquisição, taxa de clique. McClure recomenda ignorar
  quem "bate e sai" (bounce): provavelmente chegou por engano [2].
- **Activation (Ativação)** — a primeira experiência de valor real, o
  "aha moment": cadastro completo, primeira ação-chave, tempo até o valor
  (time-to-value). A métrica de ativação depende do produto: no exemplo
  clássico do Dropbox, enviar o primeiro arquivo [2].
- **Retention (Retenção)** — voltar e continuar usando: taxa de retorno,
  churn, usuários ativos (DAU/MAU). Não é um momento, é um processo [2].
- **Referral (Indicação)** — usuários satisfeitos trazem outros: convites
  enviados, taxa de indicação, fator K. Referral realimenta Acquisition [1].
- **Revenue (Receita)** — pagar e quanto: conversão para pago, receita por
  usuário, LTV [1][2].

Uso nesta skill: o AARRR é o **mapa**, não o diagnóstico. Ele garante que
nenhuma fase da vida do cliente fique invisível (o erro comum é medir só
Acquisition e Revenue e chamar o meio de "funil").

### A matemática do funil: dois gargalos diferentes

- **Menor taxa de passagem** localiza a etapa proporcionalmente pior.
  Exemplo: de 40 avaliações, 10 viram proposta = 25%.
- **Maior perda absoluta** localiza onde mais gente some. Exemplo: de
  10.000 visitas, 9.400 não ativam = 9.400 pessoas perdidas a 6% de taxa —
  taxa "menos pior" que os 25% acima, mas perda 300× maior.
- Corrigir a menor taxa sem olhar o volume desperdiça esforço em etapa
  pequena; corrigir só o volume ignora etapa quebrada que vai importar
  quando o tráfego crescer. Por isso a saída nomeia os dois.

### Medir antes de consertar

Diagnóstico sobre dado ruim produz correção no lugar errado. Antes dos
números: definição única por etapa, janela única, segmento único e
conferência de soma (passo 4). Se a instrumentação falha, a entrega
correta desta skill é o plano de instrumentação — não um ranking de
gargalos inventado.

### Cautela com benchmarks

O Baymard Institute, ao compilar 50 estudos de abandono de carrinho,
encontrou taxas de 55% a 84% (média 70,22%) e afirma explicitamente que
não existe taxa "boa" universal: depende de setor, dispositivo, fonte de
tráfego e de como cada analytics define a etapa — o benchmark mais útil é
o próprio histórico caindo ao longo do tempo [3]. Generalização válida
para qualquer etapa de qualquer funil: benchmark externo serve para
levantar suspeita, nunca para condenar uma etapa.

### Priorização impacto × esforço

Impacto estimado em pessoas/receita recuperável (passo 6) dividido por
esforço em tempo/complexidade. Empate: vence a ação que também melhora a
medição (ex.: corrigir um evento de analytics), porque ela destrava os
próximos diagnósticos.

## Fontes

1. Ahrefs — "AARRR Pirate Metrics Framework: What It Is & How It Works"
   (framework de Dave McClure, definições e métricas por etapa).
   https://ahrefs.com/blog/aarrr-metrics-framework/?ref=madewithlove.com
2. Built In — "What Is AARRR? Pirate Metrics Defined" (origem em 2007,
   exemplos de ativação e métricas por etapa).
   https://www.builtinboston.com/articles/aarrr
3. Baymard Institute — "Cart Abandonment Rate: 50 Statistics" (faixa
   55–84% entre 50 estudos; inexistência de benchmark universal).
   https://baymard.com/blog/cart-abandonment-rate?gad=1&tab=tab-workflows

Nota de pesquisa: a lógica de priorização e a distinção taxa × perda
absoluta são construção desta skill a partir da aritmética do funil, não
citação de uma fonte única — estão rotuladas como método, não como fato
externo.

## Exemplo trabalhado

**Hercules Hub (app de fitness), funil de 30 dias (números ilustrativos):**

| Etapa (AARRR) | Volume | Taxa | Perda abs. |
|---|---|---|---|
| Visita à página do app (Acquisition) | 10.000 | — | — |
| Instalou e abriu (Activation I) | 2.000 | 20% | 8.000 |
| Completou o 1º treino (Activation II) | 900 | 45% | 1.100 |
| Voltou na semana 2 (Retention) | 360 | 40% | 540 |
| Assinou o plano (Revenue) | 54 | 15% | 306 |

- Maior perda absoluta: visita → instalação (8.000). Suspeita: página da
  loja promete o que o app não mostra nos prints, ou tráfego desqualificado.
- Menor taxa: retenção → assinatura (15%). Suspeita testável: o paywall
  aparece antes de o usuário completar um ciclo de treinos.
- Fila: (1) auditar origem/qualidade do tráfego e a página da loja;
  (2) testar paywall após o 3º treino; (3) NÃO mexer em Activation II
  (45% é a melhor taxa do funil).

## Ferramentas e permissões

Nenhuma ferramenta externa é obrigatória: a skill trabalha sobre os dados do funil fornecidos (exportações, relatórios ou números colados). Acessar uma plataforma de analytics ou a conta do cliente para extrair os dados é ação separada e só com autorização do dono dos dados. Esta skill não altera instrumentação, páginas ou campanhas — entrega o diagnóstico e a fila priorizada; executar as correções é trabalho posterior, com dono nomeado por ação.

## Limites e riscos

- Correlação não é causa: a tabela localiza **onde**, não **por quê**.
  O porquê exige fricção (MKT-027), entrevista ou teste.
- Funis não-lineares (app com uso recorrente) distorcem a leitura em
  cascata; nesses casos, diagnosticar por coorte, não por funil único.
- Otimizar uma etapa pode piorar a seguinte (ex.: ativar gente
  desqualificada derruba retenção). Re-medir o funil inteiro após corrigir.
- Números ilustrativos ou de terceiros nunca entram como dado do cliente.

## Critérios de aceite

- [ ] Toda etapa tem definição operacional escrita e cabe num A do AARRR.
- [ ] Tabela com taxa E perda absoluta em todas as transições, soma conferida.
- [ ] Os dois gargalos nomeados separadamente.
- [ ] Hipóteses testáveis, no máximo 3 por gargalo.
- [ ] Fila com no máximo 5 ações, priorizada por impacto × esforço.
- [ ] Benchmark externo, se citado, com fonte, recorte e ressalva.
- [ ] Cada ação tem métrica e prazo de verificação.

## Evidências e testes

**TESTED em 2026-12-08** pelo programa horário de testes: diagnóstico completo sobre dataset fictício rotulado (Hercules Hub, nov/2026, 5 etapas AARRR, ticket US$ 15 como premissa declarada) seguindo os 10 passos — definições congeladas, instrumentação checada antes (2 furos nomeados, leitura por canal provisória), tabela taxa × perda absoluta com soma conferida por script (14.928 = 15.000 − 72), dois gargalos nomeados separadamente (maior perda visita→cadastro 12.000; menor taxa retorno→assinatura 10%), impactos recalculados (US$ 4.320 e US$ 972/mês), 3 hipóteses testáveis por gargalo, fila de 5 ações impacto × esforço com dono e verificação, NÃO mexer explícito, benchmark Baymard com ressalva. QC por script 28/28. Entregável: ~/workspace/skill-testing/diagnose-funnel-test/DIAGNOSIS.md; relatório: ~/workspace/skill-testing/diagnose-funnel-test/REPORT.md.

**Changelog:** 2026-12-03 — auditoria estrutural (lote 5): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
