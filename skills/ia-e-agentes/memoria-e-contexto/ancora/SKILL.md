# SKILL-HERMES-ANCORA-001 — ÂNCORA (estado vivo por frente de trabalho)

- **ID:** SKILL-HERMES-ANCORA-001
- **Versão:** 1.1 (2026-12-04)
- **Status:** DOCUMENTED (proposta pelo Hermes como irmã da VIGIA e aprovada pelo Felipe em 2026-12-04; nasce documentada — vira TESTED após a primeira frente real conduzida sob esta skill através de uma compactação ou de uma virada de dia, retomada corretamente só pelo ESTADO.md, com veredito do Felipe)
- **Fonte:** método irmão do **VIGIA** (SKILL-HERMES-VIGIA-001, de Nei Maldaner/@inema.tds, adotado pelo Felipe em 2026-12-03): a ÂNCORA generaliza a peça central da VIGIA — o CONTINUAR.md — dos jobs agendados pra **todo o trabalho feito em conversa** com o Felipe.

## Propósito
Conversa longa perde o fio: o contexto compacta, o assunto muda no meio, a retomada no dia seguinte chuta o que já foi decidido. A ÂNCORA troca a memória da sessão por **estado vivo em arquivo, um por frente de trabalho** — pra qualquer sessão (inclusive uma instância nova, pós-compactação) saber exatamente onde a frente está, o que já foi decidido e qual é o próximo passo, sem reconstruir nada de lembrança vaga.

As três peças do método:
1. **ESTADO.md por frente** — um arquivo por frente de trabalho (Zeus Proxy, Hercules Hub, Blue Blood, Olympus Adventures, finanças, estudos…): onde estamos, o que foi decidido (com datas), o que está aberto e o próximo passo exato. Atualizado **a cada marco**, não no fim do trabalho.
2. **Leitura obrigatória na retomada** — qualquer sessão que pegar a frente lê o ESTADO.md dela antes de agir (e o MEMORY.md quando a frente tocar fatos duráveis do Felipe). Nada de agir por reconstrução de memória.
3. **Regra anti-deriva** — se a âncora e a conversa/memória divergirem, **vale a âncora pro estado** e a divergência é reportada ao Felipe. E o inverso também é lei: afirmação de estado (cron vivo, arquivo salvo, post publicado, conta paga) só se faz com **verificação ao vivo** — a âncora registra quando cada fato foi verificado pela última vez, mas não substitui a verificação.

**Diferença pra VIGIA:** a VIGIA vigia **jobs** (fila de unidades, vigia em loop, portão de gasto/publicação, rotina que se encerra). A ÂNCORA vigia **o trabalho em conversa**: não tem fila nem loop — tem frentes contínuas, marcos e retomadas. As duas se compõem: um programa VIGIA dentro de uma frente aparece na âncora da frente como um item de estado com o caminho do seu CONTINUAR.md.

## Quando usar (gatilho)
- Frente de trabalho contínua com o Felipe que atravessa sessões, dias ou compactações (projetos, canais, frentes financeiras, estudos, buscas longas).
- Retomada de qualquer frente depois de pausa, troca de assunto ou compactação de contexto.
- Frente com decisões acumuladas que não podem ser re-litigadas nem esquecidas (cânones, travas, escolhas do Felipe).

## Quando NÃO usar
- Pedido avulso de uma linha, resolvido na mesma resposta (o custo de ancorar não se paga).
- Frente que já tem workspace de goal com `GOAL.md`/`CONTINUAR.md` cumprindo este papel: a ÂNCORA **aponta** pra esse arquivo como a âncora da frente em vez de duplicar o estado em dois lugares — estado em dois arquivos divergentes é pior que estado nenhum.
- Como substituto do MEMORY.md (fatos duráveis sobre o Felipe) nem do GOAL.md (escopo de um goal): a ÂNCORA guarda **estado operacional da frente** — onde estamos e o que falta —, não quem o Felipe é nem o escopo formal de um goal.

## Ferramentas e permissões
- **Ferramentas:** arquivos simples em markdown. A âncora de uma frente mora junto da frente: `~/workspace/goals/<goal>/ESTADO.md` quando há goal, ou `~/workspace/<frente>/ESTADO.md` no workspace da frente; o índice de âncoras ativas vive em `~/workspace/ancoras/INDICE.md` (frente → caminho do ESTADO.md).
- **Permissões:** a sessão escreve **somente o ESTADO.md da frente em que está trabalhando** (e o índice, ao criar/arquivar uma âncora). Não edita a âncora de outra frente, não reescreve decisões registradas — correção de decisão é um marco novo que registra a mudança e a data, preservando o histórico.
- **Relação com a memória:** a ÂNCORA não edita MEMORY.md nem os arquivos de memória (regras próprias deles valem); fato durável novo sobre o Felipe segue o fluxo de memória, e a âncora só registra o fato operacional da frente.

## Entradas
- **Frente:** nome, onde mora o trabalho (pasta/goal), e o ESTADO.md existente — ou a decisão de criá-lo.
- **Marco:** o evento que muda o estado (decisão do Felipe, entrega concluída, bloqueio novo, mudança de plano, verificação feita).
- **Retomada:** o pedido do Felipe (ou a rotina) que reabre a frente.

## Saídas
- O ESTADO.md da frente atualizado **antes** de qualquer relatório sobre a frente (o relatório nunca está à frente do estado).
- Na retomada: a sessão age a partir da âncora — e diz ao Felipe, em uma linha, de onde está retomando ("retomando de: <próximo passo da âncora>").
- Divergência detectada entre âncora e conversa/memória: reportada ao Felipe com os dois lados, valendo a âncora pro estado até ele decidir.

## Procedimento
### Criar a âncora de uma frente (uma vez)
1. Confirmar que a frente não tem GOAL.md/CONTINUAR.md cumprindo o papel — se tem, registrar no índice esse arquivo como a âncora e parar aqui.
2. Criar o ESTADO.md pelo modelo abaixo, preenchido com o estado **verificado** do momento (decisões com as datas em que foram tomadas; fatos de estado com a data da última verificação).
3. Registrar a frente no `~/workspace/ancoras/INDICE.md` (nome, caminho, data de criação).

### Atualizar a cada marco
**Marco** = qualquer evento que muda o estado da frente: decisão do Felipe, entrega concluída ou reprovada, bloqueio novo ou resolvido, mudança de plano, fato verificado ao vivo.
1. Atualizar o ESTADO.md **no mesmo turno do marco**, antes de reportar: seção afetada + campo "Atualizado em".
2. Decisão nova que substitui uma antiga: a antiga sai de "Decidido" pra um registro de substituição dentro do próprio item (o que valia, até quando, o que passou a valer) — nunca apagar sem rastro.
3. Fato de estado verificado ao vivo (cron, arquivo, publicação, pagamento): atualizar a linha em "Últimas verificações" com a data de hoje.

### Retomar uma frente
1. Ler o ESTADO.md da frente **antes** de qualquer ação ou afirmação sobre ela (e o MEMORY.md/arquivos da frente quando relevante).
2. Conferir a data do "Atualizado em": âncora velha (dias sem marco numa frente ativa) = estado **suspeito** — re-verificar ao vivo os fatos que a retomada vai usar, e declarar a idade da âncora ao Felipe.
3. Agir a partir do "Próximo passo exato" da âncora — não de um plano reconstruído. Se o pedido novo do Felipe mudar o plano, o marco da mudança entra na âncora primeiro.

### Encerrar / arquivar uma frente
1. Frente concluída ou abandonada por decisão do Felipe: marcar o ESTADO.md como `ARQUIVADA` no topo, com a data e o motivo (concluída / abandonada / absorvida por outra frente — com o caminho da sucessora).
2. Tirar a frente das ativas no índice, mantendo a linha com o caminho do arquivo arquivado.

## Modelo do ESTADO.md
```
# ESTADO.md — <nome da frente>
- **Atualizado em:** AAAA-MM-DD (último marco)
- **Onde mora:** <pasta/goal da frente>

## Onde estamos
<2–5 linhas: o estado atual da frente, sem histórico — o que é verdade agora.>

## Decidido (com datas)
- <decisão> — Felipe, AAAA-MM-DD. <substituições registradas no próprio item, com datas>

## Aberto / pendente
- <item> — <de quem depende: Felipe / Hermes / terceiro> — <desde quando>

## Próximo passo exato
<a ação concreta que a próxima sessão executa primeiro, sem precisar decidir nada antes.>

## Últimas verificações
- <fato de estado> — verificado ao vivo em AAAA-MM-DD (<como: releitura, consulta, teste>)
```

## Regras anti-deriva
- **A âncora manda no estado:** conversa, resumo de compactação e memória vaga não sobrescrevem o ESTADO.md. Divergiu, reporta — e vale a âncora até o Felipe decidir.
- **A âncora não manda no fato:** fato de estado só é afirmado com verificação ao vivo; a âncora diz quando ele foi verificado pela última vez, e fato com verificação velha se trata como **não confirmado**.
- **Marco sem registro é deriva futura:** executar e não ancorar é pior que não ter âncora, porque a próxima sessão acredita no arquivo incompleto.
- **Uma frente, uma âncora:** dois arquivos de estado pra mesma frente são proibidos; a segunda fonte vira referência apontada pela âncora única.

## Checklist de verificação (por retomada e por marco)
- [ ] ESTADO.md lido antes de agir na retomada.
- [ ] "Atualizado em" e idade da âncora conferidos; fatos usados na retomada re-verificados se a verificação estava velha.
- [ ] Marco registrado no ESTADO.md ANTES do relatório ao Felipe.
- [ ] Decisão substituída registrada com rastro (não apagada).
- [ ] Nenhuma afirmação de estado feita só com base na âncora ou na memória.

## Critérios de aceite
- Uma sessão nova, pós-compactação ou no dia seguinte lê **só o ESTADO.md** da frente e continua o trabalho sem perguntar ao Felipe o que já foi decidido.
- Zero decisão re-litigada ou esquecida numa frente ancorada.
- O Felipe consegue saber, a qualquer momento e lendo um arquivo só, onde cada frente está, o que está aberto e qual é o próximo passo.

## Limites honestos
- **Âncora é só tão boa quanto suas atualizações.** O método não se auto-aplica: marco não registrado é furo do método, e o checklist existe por isso.
- **Âncora velha mente com confiança.** Por isso a idade e a data da última verificação são parte do formato — e âncora parada há dias numa frente ativa deve ser re-verificada antes de qualquer uso, com a idade declarada.
- **Não resolve divergência de mérito:** se o Felipe mudar de ideia, a âncora registra a mudança; quem decide continua sendo ele.
- **Frente demais ancorada vira burocracia:** pedido avulso e frente morta não ganham âncora — o índice deve refletir só frentes vivas.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma frente real do Felipe for conduzida sob esta skill através de uma compactação de contexto **ou** de uma virada de dia, e a retomada acontecer corretamente **só pelo ESTADO.md** (sem o Felipe precisar repetir decisão nem contexto), com o veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED** — sem inflar o selo.

## Fontes
1. **SKILL-HERMES-VIGIA-001 (2026-12-03)** — a skill irmã: o CONTINUAR.md como memória do job, retomada do estado e nunca do zero. A ÂNCORA é a generalização desse princípio dos jobs agendados pro trabalho em conversa.
2. **Proposta do Hermes e aprovação do Felipe (2026-12-04)** — apresentada como "o irmão da VIGIA que resolve a conversa longa perder o fio" e aprovada por ele ("Perfeito", "Pode seguir") nesta data.

## Gestão da janela de contexto (sessão longa)

Contexto é memória de trabalho: finito e disputado. O ÂNCORA decide o que fica na mesa, o que vai pra gaveta (arquivo) e o que sai da sala.

**Três camadas, sempre:**
1. **Mesa (contexto ativo):** o objetivo atual, as decisões vigentes, os fatos verificados desta frente e o próximo passo. Só isso fica "na cabeça".
2. **Gaveta (estado salvo):** CONTINUAR.md/âncora da frente — tudo que pode ser necessário de novo, escrito de forma que uma sessão nova retome sem a conversa.
3. **Fora (descartado):** tentativas mortas, rascunhos substituídos, conversa social — não carregar; se virar necessário, busca-se na fonte.

**Regras de movimento:**
- Decisão tomada → sai da discussão e entra na âncora como fato, em 1 linha. Discussão encerrada não ocupa a mesa.
- Fato verificado por ferramenta → registra-se a conclusão + onde está a evidência, não a saída bruta inteira.
- A cada troca de frente ou a cada ~10 trocas de turno na mesma frente: varredura de 1 minuto — o que está na mesa e não serve mais desce pra gaveta ou sai.
- Antes de qualquer compactação/resumo de sessão: garantir que mesa + gaveta estão completas no arquivo; sessão nova lê o arquivo, nunca "lembra" da anterior.

**Sinal de alerta:** quando a conversa começa a repetir perguntas já respondidas ou a contradizer decisão anterior, a causa provável é contexto poluído — parar, reler a âncora e corrigir a mesa antes de continuar.

**Critério de aceitação:** em qualquer ponto da sessão, a âncora da frente responde sozinha: objetivo, estado verificado, decisões vigentes e próximo passo — sem precisar reler a conversa.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 5:** seção incorporada de `capacidades-100/melhorias/EMENDA-ancora--cap05-memoria-curto-prazo.md`, mescla aprovada pelo Felipe.

## Changelog
- **v1.0 (2026-12-04):** criação da skill — ESTADO.md por frente, leitura obrigatória na retomada e regra anti-deriva, como generalização do CONTINUAR.md da VIGIA. Nasce DOCUMENTED.
