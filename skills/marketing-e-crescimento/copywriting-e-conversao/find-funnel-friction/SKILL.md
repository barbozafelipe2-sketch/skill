# SKILL-HERMES-MKT-027 — Find Funnel Friction

- **ID:** SKILL-HERMES-MKT-027
- **Versão:** 1.0.1 (2026-11-29)
- **Status:** TESTED (2026-12-08 — auditoria preventiva completa de funil fictício rotulado de 4 páginas do turnover STR Miami: 15 fricções Fogg/Nielsen, Baymard 8/10 presentes, top 5 com verificação; QC 29/29 — evidência em ~/workspace/skill-testing/find-funnel-friction-test/REPORT.md)
- **Fonte:** prompt nº 27 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Percorrer um funil página por página e listar **cada ponto** onde o
visitante pode hesitar, se confundir ou sair — classificando cada fricção
por tipo de página, pelo fator de habilidade que ela ataca (modelo de
Fogg) e pela evidência de pesquisa que a sustenta (Baymard, Nielsen).
A saída não é uma lista de opiniões: é um inventário de fricções com
severidade, correção sugerida e forma de verificar se a correção funcionou.

## Quando usar

- O diagnóstico quantitativo (MKT-025) já apontou a etapa; falta o porquê.
- Antes de lançar um funil novo: auditoria preventiva, página por página.
- Queda de conversão sem mudança de tráfego (algo na página quebrou ou
  passou a confundir).
- Revisão de checkout/formulário com abandono alto.

## Quando NÃO usar

- Sem saber onde o funil perde gente: diagnosticar antes (MKT-025);
  fricção sem etapa priorizada vira lista infinita sem ordem.
- Para decidir entre duas versões de uma correção: isso é teste A/B.
- Problemas de oferta/preço/produto (não de página): fricção de página
  não conserta proposta que o público não quer.
- Como substituto de teste com usuários reais: esta auditoria é heurística
  — encontra suspeitos fortes, não prova comportamento.

## Entradas

- URL ou descrição/print de cada página do funil, em ordem.
- A ação-alvo de cada página (o único próximo passo esperado).
- Etapa priorizada pelo diagnóstico, se houver.
- Dispositivo dominante do tráfego (mobile/desktop), se conhecido.
- Preço total real (com taxas/frete), prazos e condições da oferta.

## Saídas

- Inventário de fricções: página, localização, descrição, classificação
  Fogg (qual fator de habilidade), heurística de Nielsen violada (quando
  houver), evidência Baymard relacionada (quando for checkout/formulário).
- Severidade por fricção: alta / média / baixa, com o critério escrito.
- Correção sugerida por fricção — a menor mudança que remove a fricção.
- Ordem de ataque: top 5 para corrigir primeiro.
- Lista separada de "não é fricção" (suspeitas descartadas e por quê).

## Procedimento

1. **Definir a ação-alvo de cada página.** Uma frase por página: "nesta
   página, sucesso = clicar em X / enviar Y". Critério: página com duas
   ações-alvo concorrentes já entra no inventário como fricção de foco.
2. **Percorrer como visitante frio, no dispositivo dominante.** Refazer o
   caminho inteiro sem conhecimento prévio, anotando cada momento de
   dúvida ("quanto custa no total?", "o que acontece se eu clicar?").
   Critério: toda anotação vira item ou é descartada com motivo no passo 8.
3. **Auditar a landing page** com o checklist da seção Método: promessa =
   anúncio que trouxe, prova visível, custo total antecipado, um só CTA,
   próximo passo óbvio. Critério: cada item do checklist recebe
   passa/falha; "mais ou menos" conta como falha.
4. **Auditar formulários campo a campo.** Contar campos e elementos;
   marcar cada campo como necessário agora / depois / nunca. Critério:
   campo sem uso imediato nomeado é fricção (ver referência Baymard de
   12–14 elementos ideais × 23,48 médios no checkout dos EUA [1]).
5. **Auditar o checkout/pagamento** contra os motivos documentados de
   abandono do Baymard (ver Método): custo extra surpresa, conta forçada,
   processo longo, desconfiança com o cartão, total invisível até o fim,
   poucas formas de pagamento, política de devolução fraca, erros.
   Critério: cada motivo presente = 1 item de severidade alta por padrão.
6. **Auditar a página de obrigado/confirmação.** Ela confirma o que
   aconteceu, diz o próximo passo e o prazo, e não deixa o usuário em
   beco sem saída? Critério: obrigado sem próximo passo claro é fricção
   de retenção, não detalhe cosmético.
7. **Classificar cada fricção no Fogg.** Para cada item, nomear o fator de
   habilidade atacado: tempo, dinheiro, esforço físico, esforço mental,
   desvio social ou não-rotina (ver Método). Critério: item que não se
   encaixa em nenhum fator é reescrito — provavelmente é opinião, não
   fricção.
8. **Separar fricção de gosto.** Mover para a lista "não é fricção" tudo
   que for preferência estética sem custo de habilidade associado.
   Critério: a lista de descartes fica na entrega, com motivos.
9. **Atribuir severidade.** Alta = bloqueia ou assusta na ação-alvo
   (custo surpresa, erro sem saída, campo obrigatório confuso). Média =
   atrasa ou exige esforço mental evitável. Baixa = polimento. Critério:
   severidade considera posição (na ação-alvo pesa mais) × fator Fogg.
10. **Ordenar o top 5 e amarrar verificação.** Para cada um dos 5:
    correção mínima + número que deve mudar (taxa da etapa, abandono do
    formulário) e em quanto tempo olhar. Critério: correção sem métrica
    de verificação não entra no top 5.

## Método e frameworks

### Fogg Behavior Model — B = MAP (BJ Fogg, Stanford)

Um comportamento acontece quando **Motivação, Habilidade e Prompt**
convergem no mesmo momento: B = MAP. Se falta um dos três, o
comportamento não ocorre. Os três motivadores centrais são sensação
(prazer/dor), antecipação (esperança/medo) e pertencimento
(aceitação/rejeição social). **Habilidade é simplicidade**: Fogg a decompõe
em seis fatores — tempo, dinheiro, esforço físico, esforço mental
("brain cycles"), desvio social e não-rotina. A lição central para esta
skill: motivação é o fator menos confiável de manipular; **aumentar a
habilidade (reduzir fricção) é a alavanca mais eficaz e sustentável**.
Tipos de prompt: *spark* (motiva quem já tem habilidade), *facilitator*
(facilita para quem já tem motivação) e *signal* (só lembra quem já tem
os dois). Nesta auditoria, "fricção" = qualquer elemento que empurra a
habilidade para baixo num dos seis fatores, ou um prompt ausente/confuso
na hora da ação.

*Nota de fonte: o modelo é de BJ Fogg (Behavior Design Lab, Stanford;
paper de 2009 e livro Tiny Habits, 2019). A formulação acima foi conferida
em sínteses públicas do modelo durante a pesquisa (2026-11-29); nenhuma
URL não aberta é citada como fonte nesta skill.*

### Baymard Institute — por que as pessoas abandonam (checkout)

Pesquisa quantitativa do Baymard com compradores online dos EUA: 42%
abandonam porque "estavam só olhando / não prontos para comprar" — segmento
em grande parte inevitável. Excluindo esse grupo, os motivos corrigíveis
são [1]:

- 40% — custos extras altos demais (frete, taxas, impostos) revelados tarde;
- 20% — entrega lenta demais;
- 19% — não confiaram o cartão ao site;
- 18% — o site exigiu criar conta;
- 17% — checkout longo/complicado demais;
- 17% — site com erros/travamentos;
- 13% — política de devolução insatisfatória;
- 12% — não conseguiam ver/calcular o custo total desde o início;
- 10% — cartão recusado; 9% — poucas formas de pagamento.

E o dado de formulário: o checkout ideal tem 12–14 elementos (7–8 campos),
mas a média dos EUA exibe 23,48 elementos (14,88 campos) — redução possível
de 20–60% na maioria dos fluxos [1]. O Baymard estima ainda que só as
questões de usabilidade de checkout corrigíveis por design equivalem a um
potencial médio de +35,26% de conversão em grandes e-commerces [1] —
número de contexto, não promessa para nenhum funil específico.

### Heurísticas de Nielsen aplicadas ao funil (NN/g)

As 10 heurísticas de Jakob Nielsen (1994, mantidas desde então) [2],
traduzidas para perguntas de auditoria de página de funil:

1. **Visibilidade do status** — o usuário sabe em que etapa está e o que
   falta? (barra de progresso, confirmações)
2. **Linguagem do mundo real** — texto na língua do visitante, sem jargão
   interno da empresa?
3. **Controle e liberdade** — dá para voltar, editar e sair sem perder
   tudo? ("saída de emergência")
4. **Consistência** — o mesmo botão/termo significa a mesma coisa em
   todas as páginas?
5. **Prevenção de erros** — o desenho impede o erro antes da mensagem
   de erro? (formatos guiados, confirmação antes do irreversível)
6. **Reconhecimento > memória** — o usuário precisa lembrar de algo de
   outra página (preço, código, condição) para concluir esta?
7. **Flexibilidade/eficiência** — atalhos para quem repete (autofill,
   endereço salvo, pagamento em 1 clique)?
8. **Minimalismo** — cada elemento extra compete com o CTA; o que não
   serve à ação-alvo é ruído.
9. **Erros claros** — mensagem em linguagem simples, diz o problema e a
   solução, sem código?
10. **Ajuda no contexto** — dúvida comum respondida onde ela surge (FAQ
    ao lado do campo), não num manual distante?

### Checklists rápidos por tipo de página

- **Landing:** promessa idêntica à do anúncio/e-mail que trouxe · prova
  (número, depoimento, garantia) acima da dobra · custo total ou faixa
  visível · um CTA dominante · leitura em 5 segundos diz o próximo passo.
- **Formulário:** contar elementos (meta Baymard: ~12–14 no total do
  checkout) · guest/sem conta quando possível · um campo por linha de
  decisão · erro inline, específico e recuperável · autofill ligado.
- **Checkout:** total desde o carrinho · frete e prazo antes do pagamento ·
  selos/meios de pagamento reconhecíveis · política de troca/devolução a
  um clique · sem links que expulsem do fluxo.
- **Obrigado:** confirmação inequívoca · o que acontece agora e quando ·
  próximo passo único e claro · canal de ajuda visível.

## Fontes

1. Baymard Institute — "Cart Abandonment Rate: 50 Statistics" (motivos de
   abandono excluindo "só olhando", 12–14 elementos ideais × 23,48 médios,
   potencial de +35,26% por design de checkout).
   https://baymard.com/blog/cart-abandonment-rate?gad=1&tab=tab-workflows
2. Nielsen Norman Group — Jakob Nielsen, "10 Usability Heuristics for
   User Interface Design" (as 10 heurísticas, texto oficial atualizado).
   https://www.nngroup.com/articles/ten-usability-heuristics/
## Exemplo trabalhado

**Olympus Adventures — página de compra do workbook infantil em inglês
(auditoria preventiva, achados ilustrativos):**

| # | Página | Fricção | Fogg | Nielsen | Sev. |
|---|---|---|---|---|---|
| 1 | Checkout | Frete internacional só aparece no último passo | Dinheiro | #6 reconhecimento | Alta |
| 2 | Formulário | 19 campos; pede telefone antes do e-mail | Tempo/esforço mental | #5 prevenção | Alta |
| 3 | Landing | Promessa do anúncio ("56 páginas") sem prova visual das páginas | — (motivação) | #2 linguagem real | Média |
| 4 | Obrigado | Não diz prazo de envio nem próximo passo (bônus) | Não-rotina | #1 status | Média |

Correção mínima do item 1: mostrar faixa de frete por país já na página
do produto. Verificação: taxa carrinho → pagamento em 14 dias.
Item 3 ensina o limite do método: prova fraca ataca motivação, não
habilidade — entra no inventário, mas rotulada como tal, porque a
correção é de copy/prova, não de fricção de uso.

## Ferramentas e permissões

A auditoria lê as páginas do funil (navegador, nas URLs que o Felipe indicar ou que forem públicas) e usa analytics, mapas de calor ou gravações de sessão apenas se ele fornecer o acesso ou os exportes — nenhuma conta é acessada sem autorização. A skill só diagnostica: não edita página, não publica correção e não roda teste A/B; implementar a correção mínima recomendada é ação separada e autorizada.

## Limites e riscos

- Auditoria heurística encontra suspeitos, não culpados: severidade alta
  é prioridade de teste, não garantia de ganho.
- Os percentuais do Baymard são de e-commerce (EUA) e de compradores que
  abandonaram carrinho; extrapolar para serviços/lead gen exige cautela
  explícita na entrega.
- Remover fricção errada pode atrair lead pior (ex.: formulário curto
  demais desqualifica). Fricção que qualifica é decisão de negócio —
  marcar como "fricção intencional" em vez de simplesmente cortar.
- Acessibilidade (contraste, teclado, leitor de tela) é fricção real para
  parte do público e esta checklist a cobre só parcialmente.

## Critérios de aceite

- [ ] Ação-alvo escrita para cada página auditada.
- [ ] Todas as páginas percorridas: landing, formulário, checkout, obrigado.
- [ ] Cada fricção com fator Fogg nomeado; sem fator = item reescrito.
- [ ] Motivos Baymard checados um a um no checkout (presente/ausente).
- [ ] Severidade com critério, e top 5 com correção mínima + verificação.
- [ ] Lista "não é fricção" entregue junto, com motivos dos descartes.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário de testes: auditoria preventiva completa (passos 1–10) de funil fictício rotulado de 4 páginas (landing/formulário/checkout/obrigado) do negócio real do Felipe (turnover STR Miami, pré-lançamento) — ação-alvo por página, checklists passa/falha, formulário contado mecanicamente (18 campos: 7 agora / 7 depois / 3 nunca / 1 opcional), 10 motivos Baymard checados um a um (8 presentes), 15 fricções com Fogg/Nielsen e severidade por critério, top 5 com correção mínima + verificação, 5 descartes "não é fricção" e fricção intencional marcada; QC por script 29/29, aceite 6/6. Entregável: ~/workspace/skill-testing/find-funnel-friction-test/INVENTORY.md; relatório: ~/workspace/skill-testing/find-funnel-friction-test/REPORT.md. Sem espelho em skill-repo (verificado na rodada).

**Changelog:** 2026-12-03 — auditoria estrutural (lote 6): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
