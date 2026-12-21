---
name: apresentador-de-decisao
description: "Monta apresentação one-pager de decisão de DESIGN que se sustenta sozinha: problema com evidência, opções reais (incluindo descartadas e custos), escolha e porquês amarrados a regras ou medidas. Use quando Felipe ou cliente precisa aprovar troca de cor, layout, identidade, assinatura ou fechamento de auditoria de design. NOT para decisões de negócio com prazo/dono/custo (use dossiê-de-decisão) nem para portfólio sem decisão."
---

# Apresentador de Decisão — One-pager de Design

Montar a apresentação de uma decisão de DESIGN em **uma página** (one-pager) que se sustenta sem o apresentador do lado: o problema, as opções que existiram (incluindo as descartadas e o custo de cada descarte), a escolhida e o porquê dela — com a evidência (medida, auditoria, regra de marca) citada por afirmação. Quem lê deve conseguir aprovar, reprovar ou pedir UMA coisa específica — nunca apenas "gostei/não gostei".

**Versão:** 1.5 (2026-12-21)  
**Status:** TESTED  
**Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09.

## Quando usar
- Decisão de design tomada ou em disputa que o Felipe (ou cliente dele) precisa aprovar: troca de cor, assinatura, layout, identidade.
- Fechamento de auditoria deste lote que exige decisão (violações do guardião, cortes da hierarquia, falhas da cor-que-inclui).
- Quando uma escolha visual já foi feita na prática e precisa virar registro defensável.

## Quando NÃO usar
- Para decidir NEGÓCIO com prazo e custo de espera — isso é **dossie-de-decisao (DEC-001)**, que decide com dono, prazo e consequência; o apresentador vende/explica decisão **de design** já tomada ou em aprovação.
- Para apresentar resultado bonito sem decisão dentro (portfólio, vitrine) — sem problema e sem opção descartada, não há o que esta skill monte.
- Para esconder fraqueza: opção descartada boa demais para o texto é sinal de que a escolha precisa ser reexaminada, não editada.

## Relação com as primas (sem duplicar)
- **dossie-de-decisao (DEC-001):** dossiê é o instrumento de decisão de negócio com prazo, dono e custo de não decidir; o apresentador é a **peça de comunicação** da decisão de design.
- **critico-honesto (DSN-007):** o crítico ataca a peça ANTES; o apresentador defende a decisão DEPOIS, com as críticas e auditorias como evidência.
- **tradutor-de-marca (DSN-005):** as regras da marca são a régua citada no "por que esta ficou".

## Entradas
1. A decisão (tomada ou em aprovação) em uma frase.
2. O problema real que a forçou (com a evidência: print, auditoria, reclamação, medida).
3. As opções que existiram de verdade — incluindo "não fazer nada" — e o destino de cada uma.
4. Quem aprova e o que a aprovação libera.

## Saídas — o one-pager, com as seções fixas
1. **A decisão** (1 frase, no topo).
2. **O problema** (o que estava errado/custando, com evidência citada).
3. **Opções consideradas:** tabela opção × o que resolve × o que custa × destino (escolhida/descartada e por quê).
4. **Por que esta ficou:** 2–4 razões, cada uma com a evidência ou a regra que a sustenta.
5. **O que muda / o que NÃO muda** (escopo honesto da decisão).
6. **Aprovação:** quem decide, o que a decisão libera, e o que reabriria a discussão.

## Procedimento
1. Escrever a decisão em uma frase — se não couber, a decisão ainda não está tomada; devolver como questão, não como one-pager.
2. Reconstruir o problema com evidência — sem evidência, o problema é opinião e o one-pager declara isso.
3. Listar as opções REAIS (as que foram consideradas de fato, mais "não fazer nada"), com custo honesto de cada descarte — opção de palha para enfeitar a tabela reprova a peça.
4. Amarrar cada razão da escolha a uma evidência ou regra citada.
5. Delimitar o escopo: o que muda, o que não muda, o que fica para depois.
6. Teste do leitor ausente: reler como quem aprova sem o autor do lado — toda pergunta óbvia ("e se…?", "quanto custa voltar atrás?") respondida no texto ou listada como risco declarado.

## Critérios de aceite (QC)
- [ ] Cabe em uma página e a decisão está na primeira frase.
- [ ] Toda opção descartada é real e tem custo declarado — zero opção de palha.
- [ ] Toda razão da escolha cita evidência ou regra — zero "ficou melhor" solto.
- [ ] Escopo (muda/não muda) e quem aprova estão explícitos.

## Limites
- One-pager defende decisão, não a ressuscita: se a reconstrução mostrar que a escolha não se sustenta, a skill manda reabrir a decisão em vez de maquiar a apresentação — e diz isso ao Felipe.
- Decisão ainda em aberto vira peça de APROVAÇÃO (com o pedido explícito), nunca texto que finge que já foi decidido.

## Edge cases comuns
- Opção descartada "boa demais": não edite; sinalize que a decisão precisa ser reexaminada.
- Evidência fraca ou ausente: declare explicitamente que o problema é opinião e não force um one-pager.
- Aprovação com múltiplos stakeholders: nomeie quem decide e o que reabre a discussão.
- Decisão em aberto: produza peça de APROVAÇÃO com pedido claro, não texto que finge decisão já tomada.

## Checklist de verificação
- [ ] One-pager cabe em uma página com decisão na primeira frase.
- [ ] Opções reais listadas com custos (incluindo "não fazer nada").
- [ ] Razões amarradas a evidência ou regra de marca.
- [ ] Escopo e aprovador explícitos.
- [ ] Teste do leitor ausente realizado.

## Lições do teste real (v1.2/v1.3)
O entregável do teste foi a própria decisão real (vinheta/assinatura azul → verde + "Empowered by Olympus Systems"): one-pager com a decisão na primeira frase e 4 opções reais, incluindo "não fazer nada" com custo. As razões se sustentaram em evidência medida (UI já em verde-água #70e7d1; logo azul era corpo estranho). Escopo explícito protegeu a decisão.

## Construir uma apresentação (narrativa primeiro, slide depois)

Apresentação não é documento fatiado: é uma história contada em telas, na ordem em que a audiência consegue absorver. Quem começa pelo template termina com slides bonitos que não levam a lugar nenhum.

**Procedimento:**
1. **Uma frase de destino:** o que a audiência deve pensar, sentir ou DECIDIR ao fim — em uma frase.
2. **Roteiro em títulos-ação:** escrever só os títulos dos slides, em sequência, cada um uma afirmação completa. Se a sequência de títulos, lida sozinha, conta a história e chega ao destino, o roteiro está pronto.
3. **Um slide = uma ideia:** cada slide sustenta seu título com UMA evidência principal. Segunda ideia importante = slide novo.
4. **Abertura e fecho dedicados:** o primeiro slide cria a tensão/pergunta; o último entrega o destino.
5. **Design a serviço da hierarquia:** título maior que evidência, evidência maior que rodapé; contraste e respiro antes de enfeite. Usar o sistema visual já definido.
6. **Revisão em voz alta:** ler a apresentação como quem apresenta, cronometrando. Cortar 20% é o padrão.

**Critério de aceitação:** os títulos sozinhos contam a história até o destino; cada slide tem uma ideia e uma evidência; o fecho pede algo concreto.

> Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 47.

## Registro de auditoria e homologação
- Scan SkillSpector: SAFE.
- Teste oficial 2026-12-09 e revalidação 2026-12-15: one-pagers reais com QC aprovado. Status TESTED mantido.
- Evidências em ~/workspace/hades-10-skills-design/testes/apresentador-de-decisao/ e ~/workspace/skill-testing/apresentador-de-decisao-test/.
