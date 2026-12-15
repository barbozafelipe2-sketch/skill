# SKILL-HERMES-AUTO-004 — Automação de Monitoramento (vigias que só alertam quando importa)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.1

## Ideia central

Monitorar é fácil; monitorar sem virar ruído é a skill. Um vigia bem desenhado tem: evento definido com precisão ("alertar SE e SOMENTE SE X"), fonte e frequência declaradas, teto de custo, tratamento de falso-positivo, e critério de morte. Alerta que dispara à toa treina o humano a ignorar alerta — e aí o monitoramento virou decoração cara.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** — vigia observa e alerta; agir sobre o alerta (comprar, publicar, responder) é decisão humana, salvo envelope de reação aprovado à parte.
2. **Idempotência** — o mesmo evento gera UM alerta: deduplicação por impressão digital do evento (o que mudou + quando), nunca uma enxurrada por ciclo.
3. **Log auditável** — cada ciclo registra o que foi checado e o que foi encontrado (inclusive "nada"), pra provar que o vigia estava vivo e calado — silêncio sem log é indistinguível de vigia morto.
4. **Kill switch** — desligar o vigia em 1 ação, e todo vigia nasce com data/critério de revisão: vigia eterno sem revisão é dívida.

## Quando usar

- Preço, disponibilidade, página ou dado que muda e cuja mudança pede ação (restock, queda de preço, site fora do ar, mudança de concorrente, prazo vencendo).
- Pra desenhar o watcher ANTES de ligar qualquer rotina — e pra auditar watcher existente que alerta demais ou de menos.
- Vigilância longa (dias/semanas) onde o padrão VIGIA se aplica.

## Entradas

- O evento exato a detectar, escrito como condição verificável (não "me avisa se mudar algo" — e sim "alertar se preço < X", "se voltar ao estoque", "se o texto da página Y mudar no trecho Z").
- Fonte oficial do dado e frequência de checagem justificável (frequência maior que a velocidade real de mudança é custo jogado fora).
- Quem recebe o alerta, onde, e o que se espera que ele faça com ele.

## Método

1. **Definir o evento com precisão cirúrgica.** Condição, limiar e janela escritos antes de qualquer ferramenta. Evento mal definido é a causa nº 1 de ruído — volta pro desenho, não pro filtro.
2. **Escolher fonte e frequência.** Fonte primária sempre que existir (página/API oficial do dado); frequência casada com a dinâmica do alvo e com o custo por checagem — declarar o custo estimado do vigia por mês no desenho.
3. **Padrão VIGIA pra vigia longo.** Watcher que vive dias+ roda como programa `vigia` (SKILL-HERMES-VIGIA-001): estado em CONTINUAR.md, fila de checagens, teto de custo declarado, retomada após falha sem recomeçar do zero. Watcher de sessão única não precisa — e não ganha a estrutura à força.
4. **Deduplicar e confirmar.** Mudança detectada gera alerta único por evento; quando a fonte é instável (cache, A/B, geo), exigir 2 leituras consistentes antes de alertar — falso-positivo tem custo de confiança, não só de tempo.
5. **Tratar falso-positivo como dado.** Cada alerta falso é classificado (fonte instável / condição mal definida / mudança irrelevante) e alimenta o ajuste: apertar condição, trocar fonte ou matar o vigia. Falso-positivo repetido sem ajuste = vigia pedindo pra morrer.
6. **Heartbeat do próprio vigia.** O log de ciclos prova vida; se o vigia parar de logar, ISSO é um evento alertável por outro caminho (rotina de conferência), porque vigia morto em silêncio é o pior estado possível.
7. **Critério de morte.** Vigia morre quando: o evento perdeu o sentido (decisão já tomada, produto abandonado), o custo superou o valor da informação, ou os falsos-positivos venceram os ajustes. Revisão periódica com a pergunta: "se este alerta chegasse hoje, alguém agiria?" — se não, mata.

## Saídas

- Desenho do vigia (evento, fonte, frequência, custo estimado, destinatário, critério de morte), log de ciclos e de alertas com desfecho de cada um.

## Encadeia (não duplica)

- `vigia` (SKILL-HERMES-VIGIA-001) é o motor de programa longo — esta skill define O QUÊ observar e QUANDO alertar; a VIGIA governa fila, estado e portão da execução longa.
- `ancora` (SKILL-HERMES-ANCORA-001) registra o vigia ativo no estado vivo da frente dona dele.
- `self-healing-automation` (SKILL-CC-060) quando a reação a um evento for reparo reversível pré-aprovado — monitorar é desta skill; reparar é daquela, dentro do envelope dela.

## Regras

- Alerta sem ação esperada declarada não nasce: "só pra saber" é ruído com outro nome.
- Nunca alertar com dado de snippet/índice quando a fonte primária é acessível — checagem vale na fonte, como manda a disciplina de pesquisa da casa.
- Vigia sobre dado pessoal de terceiros ou área logada sem autorização do dono da conta está fora de escopo, sempre.

## Limites honestos

- Fonte pode bloquear automação, mudar layout ou exigir login — o desenho declara a fragilidade da fonte e o plano B (inclusive "não monitorável de forma confiável", que é resposta válida).
- Frequência alta não compra certeza: entre duas checagens, o evento pode nascer e morrer sem ser visto — declarar a janela cega quando ela importar.
- Esta skill desenha e faz dry-run; ligar vigia real recorrente é rotina agendada que segue a aprovação do Felipe.

## Critérios de homologação (→ TESTED)

- Um vigia real desenhado e executado em dry-run completo: condição testada nos dois sentidos (evento presente alerta uma vez; evento ausente não alerta), log de ciclos íntegro e critério de morte registrado — com revisão do Felipe.

## Vigia de notícias e feeds (RSS)

Monitorar notícia é diferente de vigiar um sistema: o volume é alto, a repetição é a regra e quase nada merece alerta. O desenho abaixo impede os dois fracassos clássicos — perder o importante e afogar o dono em ruído.

**Montagem da vigia:**
1. **Fontes nomeadas:** lista fechada de feeds/fontes por tema, cada uma com o motivo de estar ali. Fonte sem motivo sai na primeira revisão. Nada de "a internet" como fonte.
2. **Frequência por tema:** tema quente (decisão aberta dependendo dele) = diário; tema de fundo = semanal; tema frio = só sob demanda. Frequência maior que a capacidade de leitura do dono é ruído garantido.
3. **Palavras de corte e de alerta:** por tema, 3–5 termos que DESCARTAM (ex.: publieditorial, rumor sem fonte) e 3–5 que PROMOVEM (nome da empresa/projeto, número oficial, mudança de regra).

**Processamento de cada rodada:**
1. Coletar itens novos desde a última rodada (marca d'água registrada — nunca reprocessar o mesmo item).
2. **Deduplicar:** a mesma notícia em 5 fontes é UM item, com a fonte primária citada e as demais como eco. Contar ecos como notícias separadas é o erro nº 1 de monitoramento.
3. Classificar: **alerta** (muda uma decisão aberta), **digest** (contexto útil, vai pro resumo periódico), **descarta** (ruído, duplicado, rumor sem fonte).
4. Alerta sai na hora, em 3 linhas: o fato, a fonte primária, por que importa pra decisão aberta X. Digest acumula pro resumo do período — nunca item a item.

**Saúde da vigia:** a cada mês, revisar: fonte que só gerou descarte sai; tema sem decisão aberta há 60 dias desce de frequência. Vigia que nunca é podada vira assinatura de spam.

**Critério de aceitação:** nenhum item processado duas vezes; nenhum alerta sem fonte primária e sem decisão aberta vinculada; taxa de descarte registrada (se >95% é descarte por 3 rodadas, a fonte ou o tema está errado).

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 15:** seção incorporada de `capacidades-100/melhorias/EMENDA-automacao-de-monitoramento--cap15-rss-noticias.md`, mescla aprovada pelo Felipe.

## Vigia de saúde de servidor (recursos + serviços, com limiar e dono)

Servidor não avisa que vai quebrar: ele degrada em silêncio até virar incidente. Esta vigia mede os sinais vitais e alerta ANTES da quebra, com número e limiar — nunca com "parece lento".

**Sinais vitais (a cada rodada da vigia):**
- **CPU e memória:** uso sustentado, não pico instantâneo — alerta é média acima do limiar por N minutos (pico de 10 segundos é ruído).
- **Disco:** uso % E taxa de crescimento — disco a 80% crescendo 2%/dia quebra em 10 dias; a vigia projeta a data e alerta com ela ("disco enche ~dia X"), não só com o número atual.
- **Serviços essenciais:** processo vivo E respondendo (porta/healthcheck) — processo vivo que não responde é o pior estado: parece de pé e está morto.
- **Certificado e domínio (quando houver):** dias pra expirar, com alerta em 30/14/7 dias.
- **Erros recentes:** taxa de erro 5xx/exceções nos logs desde a última rodada, comparada com a linha de base — conectando com a detecção de anomalias (capacidade 37).

**Desenho do alerta:**
1. Cada sinal tem limiar e janela escritos na configuração da vigia — limiar na cabeça de alguém não existe.
2. Alerta sai com: sinal, valor atual, limiar, desde quando, e o efeito esperado se nada for feito ("disco enche em ~10 dias"). Alerta sem consequência é ignorado até virar cultura.
3. Recuperação também avisa (uma vez): sinal que voltou ao normal fecha o episódio no registro — alerta aberto sem fechamento vira ruído permanente.
4. Anti-flapping: sinal oscilando no limiar gera UM alerta com a contagem de oscilações, não um alerta por cruzamento.

**Critério de aceitação:** nenhum alerta sem valor, limiar e consequência; nenhum serviço "monitorado" cuja checagem seja só processo-vivo; projeção de disco presente em todo relatório de rodada.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 73:** seção incorporada de `capacidades-100/melhorias/EMENDA-automacao-de-monitoramento--cap73-saude-de-servidor.md`, mescla aprovada pelo Felipe.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
