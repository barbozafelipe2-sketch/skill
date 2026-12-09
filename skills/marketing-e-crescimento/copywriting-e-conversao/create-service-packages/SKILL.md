# SKILL-HERMES-MKT-009 — Create Service Packages

- **ID:** SKILL-HERMES-MKT-009
- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (2026-12-08 — execução real com evidência registrada; ver seção Evidências e testes)
- **Fonte:** prompt nº 9 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito
Transformar uma lista solta de serviços em 3 pacotes (good-better-best) que clientes diferentes conseguem comparar e escolher sozinhos: um pacote de entrada que recruta quem é sensível a preço, um pacote do meio desenhado para ser a escolha da maioria e um pacote premium que ancora valor e atende quem quer tudo. Usa arquitetura de cercas (fences) de Rafi Mohammed, efeito compromisso/extremeness aversion, efeito decoy e ancoragem — com regras explícitas de honestidade e de quando NÃO empacotar.

## Quando usar
- Serviços vendidos avulsos ou por orçamento caso a caso, com negociação repetida e ticket médio estagnado.
- Clientes claramente diferentes em necessidade e orçamento disputando um único preço.
- Assinatura, plano recorrente ou menu de serviços (limpeza, pool, manutenção, consultoria) que pode ser escalonado por nível de serviço.
- Página de preços/proposta que hoje mostra um preço só — ou uma lista longa sem hierarquia.

## Quando NÃO usar
- Serviço genuinamente sob medida, em que cada entrega é um projeto único (obra customizada, caso jurídico complexo, consultoria diagnóstica profunda): force-fit de pacotes gera escopo errado e retrabalho. Ver "Quando NÃO empacotar".
- Clientes que diferem por *tipo de problema/indústria*, não por profundidade de necessidade: aí a estrutura certa é modular/por linha de serviço, não uma escada única [3].
- Antes de conhecer custos e quem são os clientes: pacote montado no chute endurece e ninguém quer mexer depois [3].
- Para criar pacote-isca que ninguém deveria comprar só para manipular: decoy desonesto corrói confiança e pode violar regras de preço enganoso [2][3].

## Entradas
- Inventário completo de serviços/itens vendidos hoje, com custo real de entrega de cada um.
- Dados de clientes atuais: quem compra o quê, ticket, frequência, principais reclamações e pedidos de upgrade.
- Segmentos-alvo (mínimo 2–3 perfis com necessidade e orçamento distintos) e evidência deles (conversas, vendas, pesquisa).
- Capacidade operacional por nível (equipe, tempo, SLA que dá para cumprir em cada tier).
- Preço atual de referência (o "produto existente" que normalmente vira o Better) e margem mínima aceitável por pacote.

## Saídas
- Matriz de pacotes: 3 colunas × itens, com inclusões, exclusões explícitas e cercas entre tiers.
- Preço de cada pacote com justificativa do gap entre eles e conta de margem.
- Nome e enquadramento de cada pacote (para quem é, promessa em 1 frase, rótulo de recomendação quando verdadeiro).
- Papel declarado de cada tier (recrutar / carregar volume / capturar premium) e tier-alvo.
- Plano de teste do mix (o que medir: distribuição de escolhas, upgrade/downgrade, receita por cliente) e data de revisão.
- Quando aplicável: parecer "não empacotar" com alternativa (modular, por projeto, usage-based).

## Procedimento
1. **Teste de admissão: empacotar faz sentido?** Confirme 3 condições: (a) clientes variam em profundidade de necessidade/orçamento; (b) o mesmo núcleo de serviço pode ser reduzido/expandido a custo viável; (c) há uma dimensão clara que "sobe" de tier em tier. Critério: falhou em (a) ou (c) → pare, entregue parecer de não-empacotar com alternativa. Não force 3 pacotes.
2. **Inventariar e custear tudo.** Liste cada item de serviço com custo de entrega, tempo e valor percebido por segmento. Critério: item sem custo conhecido não entra na matriz até ser estimado com o operador — pacote sem custo vira prejuízo com nome bonito.
3. **Descrever o comprador de cada tier.** Good = novato sensível a preço; Better = cliente típico; Best = maior necessidade/disposição a pagar [3]. Estime o tamanho de cada grupo com dados reais. Critério: tier sem grupo de compradores identificável é candidato a corte, não a lançamento [3].
4. **Escolher o eixo que sobe.** Uma dimensão principal deve escalar: volume/frequência, profundidade de serviço, velocidade/SLA, nível de suporte ou abrangência. Critério: se você não resume o eixo em 1 frase, o cliente não vai entender a diferença entre pacotes.
5. **Construir o Better primeiro.** O pacote do meio é o produto atual/núcleo completo para o cliente típico — é ele que deve carregar o volume. Depois derive: Good = Better reduzido; Best = Better expandido [3]. Critério: Better precisa ser defensável sozinho, sem depender dos vizinhos para parecer bom.
6. **Alocar itens e desenhar as cercas (fences).** Cerca é o limite/item que impede quem pagaria mais de descer para o tier barato: teto de volume, frequência menor, suporte só em horário comercial, sem prioridade, sem relatório, sem SLA. Regra de Mohammed: sem cercas, o Good só canibaliza o preço atual [3]. Critério de cerca boa: importa muito para o cliente de tier alto e pouco para o de tier baixo (ex.: agendamento prioritário para anfitrião de STR; irrelevante para quem limpa 1×/mês).
7. **Precificar pelo meio.** Encontre a faixa aceitável para o Better (pesquisa de sensibilidade, ex. Van Westendorp, ou histórico de vendas/teste) e posicione Good e Best ao redor [3]. O Best cumpre papel de âncora: torna o Better razoável por comparação [2][3]. Critério: cada gap precisa de razão escrita (o que a mais o dinheiro compra); gap sem justificativa percebida gera downgrade ou paralisia. Nunca precifique só por cost-plus sem testar a percepção [3].
8. **Decidir o papel do decoy — com honestidade.** Um tier pode funcionar como atrator/decoy quando é dominado de forma assimétrica (quase o preço do alvo, com bem menos valor), empurrando a escolha para o alvo — efeito demonstrado por Huber, Payne & Puto (1982) e popularizado pelo experimento da Economist relatado por Ariely: com print-only a $125 ao lado de print+web a $125, a maioria migrou para o bundle [2][3]. Critério ético obrigatório: todo pacote exibido deve ser real, comprável e razoável para ALGUÉM; decoy que o cliente percebe como truque destrói confiança [3]. Se nenhum desenho honesto surge, trabalhe só com good-better-best limpo.
9. **Nomear e enquadrar.** Nome de pacote diz para quem/para que serve, não só um adjetivo de luxo: ex. Essencial / Completo / Premium só funcionam se a matriz deixar óbvio o que muda. Destaque visualmente o tier-alvo ("mais escolhido"/"recomendado") apenas se for verdade esperada pelo desenho, e mostre a comparação em poucos itens legíveis em <1 min [3]. Critério: cliente-teste explica a diferença entre os 3 em uma frase cada; se não explica, simplifique nomes ou matriz.
10. **Checar a conta por pacote.** Margem, custo de suporte e capacidade em cada tier, incluindo cenário "todo mundo escolhe o Good" e "sucesso do Best estoura a equipe". Critério: pacote que só lucra num mix otimista volta para redesenho.
11. **Testar o mix antes de escalar.** Piloto com grupo real ou teste de escolha: meça distribuição por tier, receita por cliente, upgrades/downgrades e dúvidas recorrentes — não só conversão [3]. Critério: tier com escolha perto de zero ou reclamação sistemática de "limite arbitrário" indica cerca errada ou tier sem público.
12. **Revisar periodicamente.** Reavalie mix, cercas e gaps a cada trimestre ou mudança forte de custo/concorrência [3]. Critério: deriva do mix (ex.: Better encolhendo) é sinal de cerca enfraquecida ou gap fora do lugar — ajuste uma variável por vez.

## Método e frameworks
### Good-Better-Best (Mohammed)
Estrutura sistematizada por Rafi Mohammed (Harvard Business Review, set–out 2018): **Good** é versão reduzida que atrai compradores sensíveis a preço em vez de perdê-los ou dar desconto geral; **Better** é o produto existente, para o cliente típico; **Best** é versão rica em itens para quem quer mais e paga mais [3]. A peça central são as **fence attributes**: atributos que diferenciam os tiers de modo a impedir trade-down de quem tem maior disposição a pagar; sem cercas, a empresa só corta o próprio preço [3]. A fundamentação econômica mais antiga é a linha de produtos com autosseleção de Mussa & Rosen (1978): como o vendedor não sabe quem pagaria quanto, oferece a escada e o cliente se aloca [3].

### Efeito compromisso e aversão a extremos
Com 3 opções, compradores tendem desproporcionalmente ao meio: Simonson (1989) descreveu o efeito compromisso; Simonson & Tversky (1992) formalizaram a extremeness aversion — uma opção ganha apelo ao estar no meio do conjunto e perde ao estar no extremo [2][3]. No experimento com câmeras Minolta relatado em [3], dois modelos dividiam as escolhas meio a meio; ao entrar um terceiro modelo topo de linha, o modelo do meio subiu para 57%. Implicação prática: desenhe deliberadamente o pacote que a maioria deve escolher como o do MEIO, e use o Best também como referência que o faz parecer sensato. Trate os percentuais como direção, não previsão: meta-análises mostram efeito real, mas variável por contexto [3].

### Ancoragem
Tversky & Kahneman (Science, 1974) mostraram que estimativas partem de um valor inicial (âncora) e ajustam de forma insuficiente [2][3]. Em preços: o primeiro/maior número enquadra os demais — mostrar o pacote completo/premium faz os outros parecerem modestos. A âncora precisa ser um pacote real e comprável; âncora fictícia ("de $999 por $99" que nunca custou $999) é enganosa e, em várias jurisdições, ilícita [2][3].

### Decoy / atrator
Decoy é a opção assimetricamente dominada: claramente pior que uma das outras no par preço/valor, o que aumenta a escolha da opção que a domina (Huber, Payne & Puto, Journal of Consumer Research, 1982) [2]. Limites honestos: o efeito enfraquece some quando o cliente experimenta o produto ou vê atributos visualmente, e decoy percebido como manipulação cobra em confiança [2][3]. Nesta skill, decoy é ferramenta opcional e subordinada à regra "todo pacote deve servir a alguém".

### Nomenclatura e enquadramento
Nomes devem sinalizar comprador e uso (quem é / para que serve), e a apresentação deve ser comparável num relance: poucas linhas de diferença real, tier recomendado sinalizado com verdade, preço total e período sempre visíveis junto a qualquer enquadramento (ex.: valor por mês não pode esconder o total) [2][3]. Enquadramento muda percepção, não o fato: o que está incluído/excluído precisa estar escrito sem ambiguidade.

### Quando NÃO empacotar
Não empacote quando: (1) cada entrega é um projeto único e o escopo não se repete — venda por diagnóstico/proposta; (2) os segmentos diferem por tipo de problema, não por profundidade — use estrutura modular ou linhas separadas; (3) você ainda não conhece custos nem clientes — pacotes viram chute cristalizado; (4) o tier barato exigiria degradar o serviço a ponto de gerar avaliação negativa que contamina a marca [3]. Alternativas: preço por projeto com escopo fechado, menu modular (base + add-ons), ou preço por uso/volume.

## Fontes
1. Convertica — "Psychological Pricing: 9 Strategies and the Research" (ancoragem Tversky & Kahneman 1974; decoy Huber, Payne & Puto 1982; opção do meio Simonson & Tversky 1992; limites de honestidade e regras contra preço fictício) — https://convertica.org/the-power-of-psychology-in-pricing/
2. Leaders Loop — "Pricing mechanisms: tiers, bundling, anchoring, decoy and versioning" (good-better-best de Mohammed/HBR 2018, experimento da Economist de Ariely, center-stage, limites do decoy) — https://leadersloop.com/toolkit/pricing-mechanisms/
3. WePushers — "Good better best pricing: how to design three tiers" (método de Mohammed: cercas, construir o Better primeiro, precificar pelo meio, quando 3 é o número errado, erros comuns) — https://wepushers.com/frameworks/good-better-best-tiering/

## Exemplo trabalhado
**Pool service em Miami (antes: "limpeza de piscina — preço único mensal").**
Eixo que sobe: frequência + profundidade do cuidado + prioridade.
- **Essencial (Good):** visita semanal de limpeza e cloro, relatório simples por mensagem. Para dono que usa pouco a piscina. Cerca: sem checagem de equipamentos, sem prioridade de agenda.
- **Completo (Better — tier-alvo):** semanal + balanceamento químico completo, limpeza de filtro programada, foto a cada visita e prioridade de remarcação em até 48h. É o serviço atual, agora nomeado e cercado: a prioridade e o relatório com foto importam muito para quem aluga a casa (STR) e pouco para o Good.
- **Premium (Best — âncora):** 2 visitas/semana na alta temporada, inspeção mensal de equipamentos, atendimento emergencial prioritário e desconto definido em reparos. Poucos compram; sua presença faz o Completo parecer a escolha sensata (efeito compromisso/ancoragem).
Preços: definidos a partir do preço atual no Better e da margem por rota — não inventados nesta skill; gaps justificados por visita extra e SLA. Teste: piloto com clientes atuais medindo migração; se o Essencial canibalizar o Completo, a cerca (prioridade/foto) está fraca e se ajusta a cerca, não o desconto.

## Ferramentas e permissões

Nenhuma ferramenta externa é necessária: a skill trabalha com os dados de custo, clientes e capacidade fornecidos nas entradas e entrega a matriz em texto. Publicar a página de preços, alterar preços vigentes em qualquer sistema ou comunicar os pacotes a clientes são ações separadas, fora desta skill, e exigem autorização do dono do negócio.

## Limites e riscos
- Efeitos psicológicos atuam na margem: pacote bem desenhado não salva serviço que ninguém quer, nem entrega ruim [3].
- Decoy/âncora desonestos (preço "de/por" fictício, pacote feito para ninguém comprar, prazo falso) violam a confiança e regras de proteção ao consumidor citadas em [1] — proibidos nesta skill.
- Cercas percebidas como punição arbitrária ("degradar por maldade") geram reclamação em vez de upgrade [3].
- Pacotes demais ou diferenças ilegíveis geram sobrecarga de escolha e adiamento; 3 é padrão de trabalho, não lei — 2 ou 4 podem ser certos com públicos distintos reais [3].
- Mix muda com custo, concorrência e uso: pacote sem revisão vira preço errado com aparência de estratégia.

## Critérios de aceite
- [ ] Teste de admissão registrado (empacotar ou parecer de não-empacotar com alternativa).
- [ ] Matriz 3×itens com inclusões, exclusões e ≥1 cerca explícita entre cada par de tiers.
- [ ] Better construído primeiro e defensável sozinho; papel de cada tier declarado.
- [ ] Preço do meio ancorado em evidência (histórico/pesquisa) e gaps com razão escrita; margem conferida por pacote.
- [ ] Todo pacote é real, comprável e razoável para algum cliente nomeado — sem decoy fictício.
- [ ] Nomes testáveis: diferença entre pacotes explicável em 1 frase cada.
- [ ] Plano de teste do mix e data de revisão definidos antes do lançamento.

## Template de entrega (copiar e preencher)
```
MATRIZ DE PACOTES — [serviço] | Eixo que sobe: [dimensão]
| Item | Good: [nome] | Better: [nome] ★ alvo | Best: [nome] |
| [item 1] | inclui / — | inclui | inclui+ |
| Frequência/SLA | ... | ... | ... |
| Suporte | ... | ... | ... |
Preço: [ ] / [ ] / [ ] — razão de cada gap: [...]
Cerca Good→Better: [...] | Cerca Better→Best: [...]
Papel: Good recruta [quem] · Better carrega [quem] · Best captura/ancora [quem]
Margem por pacote: [...] | Capacidade no Best: [...]
Teste do mix: [grupo/período] · Métricas: distribuição, receita/cliente, up/downgrade
Revisão marcada para: [data]
★ = recomendado (só marcar se o desenho espera a maioria aqui de verdade)
```

## Rubrica de cercas (fences)
Para cada cerca candidata, pontue 0–2:
- Importa para o cliente de tier alto? (0 nada, 2 decisivo)
- Atrapalha pouco o cliente de tier baixo? (0 atrapalha muito, 2 quase nada)
- É barata de operar e fiscalizar? (0 cara/confusa, 2 simples)
- É explicável sem soar punição? (0 arbitrária, 2 óbvia)
Cerca com total ≤4 não entra: ela gera reclamação, não upgrade [3].
Exemplos fortes: prioridade de agenda, teto de volume, profundidade de relatório, SLA de resposta, itens emergenciais.
Exemplos fracos: remover item básico de segurança/qualidade, cobrar por suporte mínimo, limite escondido em letra miúda.

## Erros comuns e correção
- **Good canibalizando o Better:** cerca fraca; fortaleça a cerca antes de mexer no preço [3].
- **Best decorativo que ninguém compra nem ancora:** ou ele atende um grupo real, ou seu preço/conteúdo não é crível — redesenhe ou assuma 2 pacotes.
- **Diferença ilegível:** corte linhas da matriz até restarem só diferenças que mudam decisão; detalhe vai para anexo.
- **Preço por cost-plus puro:** volte ao passo 7 e teste percepção/faixa aceitável do Better [3].
- **Descontar o Best em toda negociação:** destrói a âncora; negocie itens/termos, não o preço de referência.
- **Congelar a página:** mix deriva; revisão trimestral com uma variável por vez [3].

## Roteiro de teste do mix (piloto mínimo)
1. Defina hipótese: "esperamos maioria no Better, minoria real no Good e no Best".
2. Rode com um grupo/coorte real por um ciclo completo de compra (não só cliques).
3. Meça: % por tier, receita por cliente, perguntas de dúvida, pedidos de exceção, downgrade em 30–60 dias.
4. Sinais de alerta: tier <~3% (sem público), Good >70% (cerca/preço do meio errados), reclamação repetida sobre o mesmo limite (cerca punitiva).
5. Ajuste UMA variável (cerca, gap ou nome), registre antes/depois e só então escale.

## Variações por tipo de negócio
- **Serviço recorrente local (pool, limpeza, jardinagem):** eixo = frequência + profundidade + prioridade; cercas naturais são agenda, SLA e itens emergenciais. Better deve espelhar a rota mais comum e lucrativa.
- **Limpeza de turnover (STR):** eixo = garantia de janela + profundidade da checagem + velocidade de resposta a imprevisto. Anfitrião profissional é o Best natural (múltiplas unidades, SLA duro); anfitrião ocasional fica no Good/Better.
- **Assinatura digital/app:** eixo = volume, recursos e suporte; versão derivada do produto completo (versioning) reduzindo o Good, nunca um produto diferente e pior [2].
- **Serviços criativos/profissionais:** eixo = rodadas de revisão, prazo e nível de acompanhamento; se cada projeto é único, prefira base + módulos a pacotes fechados (ver Quando NÃO empacotar).
- **Manutenção com emergência:** o Best se ancora no tempo de resposta garantido — item de altíssimo valor percebido e custo controlável com plantão bem desenhado; cerca clássica e defensável.

## Evidências e testes
TESTED em 2026-12-08 pelo programa horário — pacotes good-better-best completos pro negócio real do Felipe (turnover STR Miami, pré-lançamento) reusando evidência documentada (avatar Remote Rachel, posicionamento garantia de check-in, faixa US$125–175/ponto médio US$150 do painel de KPIs): admissão 3 condições PASS + caso negativo com parecer NÃO EMPACOTAR, Better construído primeiro, matriz 3×11 com inclusões/exclusões, 4 cercas pontuadas na rubrica 8/7/7/7 + 1 rejeitada, preços US$110/150★/190 com razão dos 2 gaps decomposta em custo, margens recalculadas por script (US$40/36,4% · US$42/28,0% · US$40/21,1%), cenários extremos, decoy honesto (nenhum — GBB limpo), plano de mix pré-registrado e revisão 2027-03-08; custos marcados ESTIMATIVA a validar com o operador; QC script 19/19 — ~/workspace/skill-testing/create-service-packages-test/REPORT.md + PACKAGES.md

**Changelog:** 2026-12-03 — auditoria estrutural (lote 4): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
