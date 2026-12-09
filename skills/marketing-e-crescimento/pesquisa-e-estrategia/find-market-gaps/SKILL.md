# SKILL-HERMES-MKT-002 — Find Market Gaps

- **ID:** SKILL-HERMES-MKT-002
- **Versão:** 1.0.1 (2026-11-29)
- **Status:** TESTED (2026-12-08 — execução real no caso turnover STR Miami do Felipe, QC 34/34; ver Evidências e testes)
- **Fonte:** prompt nº 2 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Identificar 10 necessidades mal atendidas num setor e convertê-las em hipóteses de oportunidade testáveis — não numa lista de ideias soltas. Cada lacuna sai localizada no strategy canvas do setor, explicada pela lente dos não-clientes, traduzida numa grade ERRC e acompanhada de um teste de demanda barato com critério de aprovação/reprovação definido antes do teste. Lacuna sem evidência de demanda é hipótese, e é rotulada como tal.

## Quando usar

- Ao avaliar entrar num setor, lançar uma oferta nova ou reposicionar uma existente.
- Quando todos os concorrentes parecem iguais e a disputa virou preço/promoção.
- Quando existe um grupo grande que precisa do resultado do setor, mas não compra dele.
- Para priorizar entre ideias de negócio com um método comum, em vez de gosto pessoal.
- Como etapa seguinte a um levantamento de dores (SKILL-HERMES-MKT-001).

## Quando NÃO usar

- Para análise fina de mensagem/posicionamento de concorrentes nomeados — use a SKILL-HERMES-MKT-003.
- Como prova de que um mercado "vai dar certo": a skill gera e ordena hipóteses; quem valida é o teste de demanda.
- Em setores cuja oferta é fixada por regulação, concessão ou efeito de rede dominante, sem adaptar o método — o canvas perde poder nesses casos.
- Para dimensionar mercado (TAM/SAM/SOM) com números: isso exige fontes de dados de mercado próprias, fora do escopo desta skill.
- Se não há nenhum acesso a clientes/não-clientes nem a dados públicos do setor — nesse caso, entregue só o canvas preliminar e declare o bloqueio.

## Entradas

- **Obrigatórias:** setor/mercado delimitado (geografia incluída — ex.: "serviços para STR em Miami", não "limpeza"); oferta atual do Felipe, se houver; lista inicial de concorrentes ou alternativas (3–7).
- **Recomendadas:** fatores de competição do setor (preço, rapidez, garantia, cobertura, etc.); dores já levantadas; sinais públicos de demanda (buscas, comunidades, reviews, listas de espera de concorrentes).
- **Opcionais:** custos aproximados da oferta atual (para testar se Eliminar/Reduzir paga Elevar/Criar); restrições (licença, capital, prazo).
- Se geografia ou público não vierem definidos, defina um recorte explícito e registre a escolha na saída.

## Saídas

1. Strategy canvas "como está": 6–10 fatores de competição, com nível de oferta (baixo/médio/alto ou 1–5) da média do setor e dos principais concorrentes — curvas sobrepostas evidenciam o oceano vermelho.
2. Mapa de não-clientes em 3 camadas, com o motivo de não comprarem e a evidência de cada motivo.
3. Tabela com 10 lacunas, cada uma com: segmento mal atendido, necessidade, evidência, fator do canvas afetado, ação ERRC correspondente e escore de prioridade.
4. Para as 3 maiores lacunas: conceito de oferta em 1 parágrafo, nova curva de valor (canvas "como ficaria") e plano de validação de demanda com métrica e limiar de decisão.

## Procedimento

1. **Desenhar o canvas atual.** Liste os fatores em que o setor realmente compete (valide contra sites/anúncios/reviews dos concorrentes, não contra a sua imaginação). Pontue setor e concorrentes. Critério: se todas as curvas são quase idênticas, registre convergência — é o sintoma que justifica procurar lacuna fora dos fatores atuais.
2. **Mapear os três níveis de não-clientes.** Nível 1 "prestes a sair": compram o mínimo, por necessidade, esperando algo melhor. Nível 2 "que recusam": avaliaram o setor e rejeitaram (preço, complexidade, desconfiança ou alternativa melhor). Nível 3 "inexplorados": nunca consideraram o setor, resolvem o problema em outro setor ou não resolvem. Para cada nível: quem são, por que não compram, onde encontrá-los. Critério: lacuna que só fala com cliente atual satisfeito não é lacuna de mercado, é melhoria incremental — separe.
3. **Coletar motivos com evidência.** Para cada nível, reúna pelo menos 2 evidências independentes: reviews de concorrentes, threads de comunidade, entrevistas de passado específico, perguntas repetidas em grupos, buscas recorrentes. Aplique o filtro de fatos (comportamento passado > opinião futura). Sem evidência, a lacuna entra rotulada HIPÓTESE.
4. **Procurar fatores fora do canvas.** Pergunte: que compromissos o comprador é forçado a aceitar hoje? Que fatores o setor entrega por hábito e ninguém valoriza? Que resultados o não-cliente valoriza em setores alternativos? Liste fatores candidatos a criar e a eliminar antes de pontuar lacunas.
5. **Formular as 10 lacunas.** Cada lacuna = segmento mal atendido + necessidade não atendida + evidência + por que o setor atual não atende (fator superentregue, fator ausente ou público ignorado). Rejeite lacunas que são só "fazer o mesmo, mais barato" sem mudança de curva.
6. **Aplicar a grade ERRC a cada lacuna prioritária.** Eliminar: fator consagrado sem valor percebido. Reduzir: fator superentregue abaixo do padrão. Elevar: fator valorizado bem acima do padrão. Criar: fator que o setor nunca ofereceu. Critério de inovação de valor: Eliminar+Reduzir precisam financiar Elevar+Criar; grade só com Elevar/Criar é produto premium, não oceano azul — sinalize.
7. **Desenhar a nova curva.** Plote a oferta proposta no mesmo canvas. Teste da curva forte: foco (poucos fatores altos), divergência (formato visivelmente diferente do setor) e uma frase que o cliente entende. Se a curva proposta copia a do setor, volte ao passo 6.
8. **Pontuar prioridade.** Escore cada lacuna por: tamanho/acessibilidade do segmento mal atendido, intensidade da necessidade (evidência da etapa 3), distância da concorrência atual e facilidade de testar. Registre os escores — ranking sem critério declarado não é aceito.
9. **Definir a validação de demanda ANTES de chamar de oportunidade.** Para cada uma das 3 maiores: um teste barato e datado — página com lista de espera, conversa com compromisso (tempo/reputação/dinheiro), pré-venda/depósito, teste de anúncio para a página, ou piloto pago com 1 segmento/local. Defina métrica e limiar (ex.: "≥20 cadastros qualificados em 14 dias" ou "3 pilotos pagos") e o que acontece se ficar abaixo: matar ou reformular a lacuna.
10. **Entregar com estados honestos.** Separe a saída em: lacunas com evidência, lacunas-hipótese e lacunas validadas por teste (só se o teste já rodou). Nunca promova hipótese a "oportunidade" no texto sem o teste correspondente.

## Método e frameworks

### Blue Ocean Strategy e inovação de valor (Kim & Mauborgne)

A estratégia do oceano azul, de W. Chan Kim e Renée Mauborgne (INSEAD, artigo na HBR em 2004 e livro em 2005), propõe criar espaço de mercado novo em vez de disputar demanda existente; seu núcleo é a inovação de valor — a busca simultânea de diferenciação e baixo custo [1][2]. Isso muda a pergunta desta skill: lacuna não é "o que falta no concorrente", e sim "que curva de valor diferente, e mais barata de entregar, destrava demanda que hoje não compra".

### Strategy canvas e curva de valor

O canvas é um gráfico com os fatores de competição do setor no eixo horizontal e o nível de oferta recebido pelo comprador no vertical; ligar os pontos de cada empresa forma sua curva de valor [2]. Ele é ao mesmo tempo diagnóstico (mostra convergência: todos investindo nos mesmos fatores) e moldura de ação (a nova curva precisa divergir). Uma curva forte tem foco, divergência e uma tagline/frase compreensível [2]. Nesta skill, nenhum conceito de oferta é aprovado sem ser desenhado contra o canvas atual.

### Grade ERRC / Four Actions Framework

O site oficial dos autores define as quatro perguntas: Eliminar — quais fatores que o setor toma como garantidos devem ser eliminados? Reduzir — quais devem ser reduzidos bem abaixo do padrão? Elevar — quais devem ser elevados bem acima do padrão? Criar — quais fatores que o setor nunca ofereceu devem ser criados? [1]. Eliminar e Reduzir derrubam o custo; Elevar e Criar levantam o valor ao comprador e convertem não-clientes [1]. A grade ERRC existe justamente para obrigar agir nas quatro frentes, não só perguntar [1]. Exemplo oficial: a vinícola Casella criou o [yellow tail] eliminando terminologia enológica e envelhecimento, reduzindo complexidade e variedade, e criando "fácil de beber, fácil de escolher e diversão" para bebedores de cerveja e coquetéis — não-clientes do vinho [1].

### Os três níveis de não-clientes

O mantra dos autores é "não-clientes primeiro": focar só no cliente atual gera segmentação cada vez mais fina dentro da demanda existente, enquanto os não-clientes costumam ser uma população maior que a de clientes do setor [3]. Nível 1: os "prestes a sair" (*soon-to-be*) — compram o mínimo por necessidade, mentalmente já fora [4][3]. Nível 2: os "que recusam" (*refusing*) — consideraram a oferta e decidiram contra, por outra indústria atender melhor ou por estar além de suas possibilidades [4][3]. Nível 3: os "inexplorados" (*unexplored*) — nunca consideraram a oferta, porque suas necessidades sempre foram presumidas como de outro setor [4][3]. O movimento é buscar pontos em comum entre os níveis (e com clientes atuais) para destravar a maior massa possível [4]. No caso Salesforce relatado pelos autores, foram justamente complexidade, custo e implantação longa que mantinham médias e pequenas empresas fora do CRM — a oferta em nuvem, simples e por assinatura, criou o novo espaço [3].

### Validação de demanda antes do veredito

Blue Ocean mostra onde procurar; não prova que a demanda paga. Por isso esta skill acopla um portão de validação inspirado na lógica de compromisso: interesse real aparece quando a pessoa cede algo de valor — tempo, reputação ou dinheiro — e não em elogios ou promessas futuras (princípio de The Mom Test, ver SKILL-HERMES-MKT-001). Sinais públicos (volume de busca, comunidades ativas, listas de espera, reviews pedindo o que não existe) são evidência de apoio, não substituto do teste. A palavra "oportunidade" na entrega final fica reservada a lacunas que passaram no limiar definido no passo 9.

### Crítica e limite do framework

A leitura crítica consultada observa que as ferramentas são boas para mostrar onde todos se parecem, mas mais fracas como prova de que a nova curva vencerá, e que os casos famosos são narrados pelos próprios autores, com falhas subnotificadas [2]. Tradução operacional: canvas + ERRC geram hipóteses fortes e baratas de desenhar — e é exatamente por isso que o passo 9 (validação) não é opcional nesta skill.

## Template do canvas (preencher com verificação externa)

Para cada fator, registre também a fonte da pontuação (página do concorrente, review, anúncio, conversa). Pontuação sem fonte é palpite e deve ser marcada com "?".

| Fator de competição | Setor (média) | Concorrente A | Concorrente B | Nossa oferta | Fonte da leitura |
|---|---|---|---|---|---|
| Preço percebido |  |  |  |  |  |
| Rapidez de entrega/início |  |  |  |  |  |
| Garantia/risco assumido pelo fornecedor |  |  |  |  |  |
| Facilidade de contratar |  |  |  |  |  |
| Cobertura/alcance |  |  |  |  |  |
| Personalização |  |  |  |  |  |
| Prova/relatório do serviço feito |  |  |  |  |  |
| Atendimento pós-venda |  |  |  |  |  |

Escala: 1 = oferta mínima, 5 = oferta máxima do setor. Adapte os fatores ao setor real; a tabela acima é ponto de partida, não gabarito.

## Template da lacuna e do teste de demanda

**Lacuna nº __ — [nome curto]**
- Segmento mal atendido: (quem, onde, como identificar na prática)
- Necessidade: (resultado que ele quer e não consegue)
- Evidência: (2+ fontes independentes, com data; ou HIPÓTESE)
- Causa estrutural: (fator superentregue / fator ausente / público ignorado / custo que o modelo atual não absorve)
- ERRC: Eliminar __ · Reduzir __ · Elevar __ · Criar __
- Custo da nova curva: o que Eliminar/Reduzir economiza cobre Elevar/Criar? (sim / não / não estimado — declarar)
- Escore: tamanho-acesso __ + intensidade __ + distância da concorrência __ + facilidade de testar __ = __

**Teste de demanda da lacuna nº __**
- Hipótese testável em 1 frase: "Se oferecermos X para Y, pelo menos Z farão W até [data]."
- Canal do teste: (página/lista de espera, conversas, piloto pago, anúncio para a página)
- Compromisso exigido do interessado: (cadastro qualificado / reunião / depósito / piloto pago — elogio não conta)
- Limiar de aprovação: __ · Limiar de descarte: __ · Prazo: __
- Resultado: (preencher só depois de rodar; até lá, a lacuna permanece HIPÓTESE ou COM EVIDÊNCIA, nunca VALIDADA)

## Onde procurar sinais antes do teste (checklist)

- Reviews de concorrentes: pedidos repetidos de algo que "não fazem" e reclamações sobre o mesmo fator.
- Comunidades do público (grupos, Reddit, fóruns do setor): perguntas recorrentes sem boa resposta aceita.
- Busca: termos do tipo "[problema] + alternativa", "[setor] para [segmento ignorado]" com volume recorrente — sinal de apoio, não prova.
- Listas de espera, produtos esgotados, agendas lotadas de concorrentes: demanda represada observável.
- Setores alternativos: o que o não-cliente contrata hoje para o mesmo job, e o que ele elogia lá que o nosso setor não entrega.
- Mudanças externas (regulação, tecnologia, demografia) que tornem atendível um público antes inviável — registrar a fonte e a data da mudança.

## Erros comuns e correção

- **Chamar de lacuna o que é só ausência:** ausência sem motivo de demanda é vazio, não oportunidade. Exija a causa estrutural e a evidência.
- **ERRC só com Elevar/Criar:** vira premium mais caro. Volte e encontre o que eliminar/reduzir, ou reclassifique a ideia como diferenciação comum.
- **Ouvir só cliente atual:** cliente atual pede mais do mesmo canvas. A demanda nova está nos três níveis de não-clientes [3][4].
- **Curva nova igual à do setor com outro nome:** desenhe no mesmo canvas; se o formato não diverge visualmente, não diverge no mercado.
- **Validar com elogio:** "adorei a ideia" não é demanda. Só compromisso (tempo, reputação, dinheiro) move a lacuna de estado.

## Fontes

1. Blue Ocean Strategy (site oficial de Kim & Mauborgne) — Four Actions Framework and ERRC Grid (Examples + Template) — https://www.blueoceanstrategy.com/blog/errc-grid-template-examples/
2. WePushers — Blue Ocean Strategy: ERRC Grid, Strategy Canvas, Examples (síntese crítica com definições dos autores) — https://wepushers.com/frameworks/blue-ocean-strategy/
3. Blue Ocean Strategy (site oficial) — How to Create Your Blue Ocean Through Noncustomer Analysis — https://www.blueoceanstrategy.com/blog/blue-ocean-noncustomer-analysis/
4. Blue Ocean Strategy (site oficial) — Three Tiers of Noncustomers (ferramenta) — https://www.blueoceanstrategy.com/tools/three-tiers-of-noncustomers/

## Exemplo trabalhado

**Pedido:** lacunas no mercado de limpeza de turnover para STR em Miami.

- Canvas atual (fatores típicos a confirmar em campo): preço por limpeza, rapidez, disponibilidade de fim de semana, tamanho da equipe, reputação na plataforma. Concorrentes convergem: todos prometem "limpeza profissional rápida" e disputam preço.
- Não-clientes: Nível 1 — anfitriões que usam faxineira avulsa e estão insatisfeitos com faltas; Nível 2 — anfitriões que avaliaram empresas e recusaram por preço fechado sem garantia; Nível 3 — anfitriões que limpam eles mesmos ou pedem à família e nunca cotaram empresa.
- Lacuna (formato): anfitrião remoto (não mora perto do imóvel) + necessidade de certeza de prontidão antes do check-in + evidência a coletar em reviews/grupos de anfitriões + setor não atende porque vende "limpeza", não "prova de prontidão".
- ERRC da oferta-teste: Eliminar — visita de orçamento presencial; Reduzir — pacote de serviços acessórios; Elevar — garantia de check-in (re-limpeza/inspeção se algo falhar) e relatório com fotos por cômodo; Criar — cobrança vinculada à reserva confirmada e checklist visível ao anfitrião em tempo real.
- Validação definida antes do lançamento: página da oferta + conversa com 10 anfitriões; limiar: 3 pilotos pagos ou depósitos. Abaixo disso, a lacuna volta a HIPÓTESE.

Nota: exemplo de formato; evidências e limiares reais devem ser coletados/definidos no caso concreto.

## Ferramentas e permissões

Nenhuma ferramenta externa obrigatória: o canvas e a grade ERRC partem de pesquisa em fontes públicas (sites, preços e reviews de concorrentes, via navegador) e de dados que o Felipe fornecer. Dados pagos de mercado (relatórios, painéis, bases de keywords) só com a conta/exportação autorizada por ele. Testes de demanda que envolvam gasto, anúncio ou contato com não-clientes são ações separadas e exigem autorização explícita; esta skill desenha o teste, não o executa.

## Limites e riscos

- Canvas feito de cabeça, sem conferir concorrentes e não-clientes, produz divergência imaginária. A etapa 1 exige verificação externa.
- "Ninguém oferece X" pode significar "ninguém quer X" ou "X é inviável/ilegal". Toda lacuna precisa de uma explicação testada para a ausência, não só da constatação dela.
- Não-clientes de nível 3 são os mais difíceis de alcançar e os mais fáceis de projetar fantasias; priorize evidência de nível 1 e 2 para decisões próximas.
- Custos: sem estimativa mínima, não dá para afirmar inovação de valor (diferenciação + baixo custo). Declare quando a análise for só de valor percebido.
- Oceanos azuis são copiados: registre na entrega o que é mais fácil de imitar e qual seria a próxima curva.
- Números de tamanho de mercado não fazem parte desta skill; não invente TAM nem taxa de crescimento.

## Critérios de aceite

- [ ] Canvas atual com 6–10 fatores e níveis baseados em verificação externa, não em memória.
- [ ] Três níveis de não-clientes mapeados, com motivo e evidência (ou rótulo HIPÓTESE).
- [ ] Exatamente 10 lacunas no formato segmento + necessidade + evidência + causa estrutural.
- [ ] ERRC completo (as 4 ações) para as lacunas prioritárias, com checagem custo × valor.
- [ ] Nova curva desenhada e testada em foco, divergência e frase compreensível.
- [ ] Plano de validação com métrica, limiar e prazo definido antes de qualquer uso da palavra "oportunidade".
- [ ] Ranking com critérios de escore declarados.

## Evidências e testes

**TESTED em 2026-12-08** pelo programa horário de testes — aplicação completa ao negócio real do Felipe (turnover STR Miami, pré-lançamento): canvas de 8 fatores pontuados do corpus primário de concorrentes + verificação ao vivo (Airhosts Forum, Fluffy), 3 níveis de não-clientes com evidência, exatamente 10 lacunas com escore declarado, ERRC completo das 3 maiores com custo×valor declarado estimado onde não medido, nova curva com foco/divergência/frase, planos de validação com limiar definidos sem promover nenhuma lacuna a "oportunidade" (testes desenhados, não executados — contato exige autorização dele). QC por script 34/34 contra os critérios de aceite. Entregável: ~/workspace/skill-testing/find-market-gaps-test/GAPS.md; relatório: ~/workspace/skill-testing/find-market-gaps-test/REPORT.md. Sem espelho em skill-repo (verificado).

**Changelog:** 2026-12-03 — auditoria estrutural (lote 6): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
