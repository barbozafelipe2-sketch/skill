# SKILL-HERMES-AUTO-004 — Automação de Monitoramento (vigias que só alertam quando importa)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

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

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
