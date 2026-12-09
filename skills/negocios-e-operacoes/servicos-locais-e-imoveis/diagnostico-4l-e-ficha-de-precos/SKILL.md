# SKILL-HERMES-LOCAL-001 — Diagnóstico 4L + Ficha de Preços para Negócios de Serviços Locais

- **ID:** SKILL-HERMES-LOCAL-001
- **Versão:** 1.0 (2026-12-09)
- **Status:** DOCUMENTED (formada pela Fábrica de Skills do Radar, SKILL-HERMES-RADAR-FACTORY-001, em 2026-12-09; não testada — vira TESTED após uso real com evidência)
- **Origem (fusão por tema, Etapa 6 da fábrica):** tema "operar negócio de serviços locais" da biblioteca do Radar, cap. 10, fundindo 2 itens admitidos:
  1. Mike Andes, YouTube — "$1M+ Landscape Business CAN'T PAY the BILLS" (Business Turnaround), 11/10/2023, 956,08 mil views (vidIQ, 17/11/2026) — https://www.youtube.com/watch?v=dOvpiSTWYmY
  2. Angela Brown Cleaning, YouTube — "How to Price Your Service for House Cleaning" (Ask a House Cleaner) — https://www.youtube.com/watch?v=OpLlCvpANoo

## Objetivo
Diagnosticar por que um negócio de serviços locais (limpeza, turnover de STR, home services) trava — e precificar o serviço com uma ficha defensável — antes de qualquer tentativa de crescimento: levantar os números reais, classificar o gargalo em Liquidez, Leads, Labor ou Liderança (4L), testar o preço contra os custos e sair com um plano de 6 semanas focado na restrição principal e uma ficha de preços por item/pacote.

## Quando usar (gatilho)
- Ao avaliar a própria operação de serviços locais do Felipe em Miami (pré-lançamento ou em operação) antes de investir em crescimento.
- Ao avaliar um prestador/parceiro local: o negócio dele é saudável ou é um caso de turnaround?
- Ao montar ou revisar a tabela de preços de um serviço de limpeza/turnover.

## Quando NÃO usar
- Sem números reais do negócio (receita, custos, preços atuais): sem números não há diagnóstico — pedir os dados primeiro, nunca chutar.
- Para definir pacotes good-better-best completos → `create-service-packages` (esta skill entrega a ficha de preços que alimenta os pacotes).
- Para prospecção de clientes → `prospeccao-local-b2b`.

## Entradas
- Números do negócio: receita por período, P&L ou lista de custos, dívidas, preço médio atual, nº de clientes/jobs, equipe.
- Tabela de preços atual (se existir) e preços de referência da região.
- Frente-alvo declarada (ex.: turnover STR Miami).

## Procedimento
### Passo 1 — Levantar os números reais
Listar receita, custos fixos e variáveis, dívida, preço médio e volume. Registrar cada número com a fonte (documento do negócio, extrato, declaração do dono rotulada como tal). Número sem fonte entra marcado como NÃO VERIFICADO e não sustenta conclusão.

### Passo 2 — Classificar o gargalo (4L)
Testar, nesta ordem, qual restrição trava o negócio:
- **Liquidez:** caixa e obrigações — cheques/contas em atraso, dívida de equipamento, reserva inexistente.
- **Leads:** demanda insuficiente ou sazonal — baixa estação sem geração de leads planejada.
- **Labor:** mão de obra — vagas abertas, rotatividade, dono preso na operação diária.
- **Liderança:** o dono não conhece os próprios KPIs nem decide por números.
Declarar UMA restrição principal (a que, resolvida, destrava as outras) e a evidência dela.

### Passo 3 — Testar a precificação contra os custos
- Calcular a margem por job com o preço atual e os custos do Passo 1.
- Verificar a suspeita clássica de subpreço: simular +20% de preço e medir o efeito no lucro (no material de origem, +20% ≈ 2× o lucro num episódio — é ilustração do método, não promessa).
- Conferir o gasto de marketing como % da receita (referência do método: ~4% numa operação em crescimento).

### Passo 4 — Montar a ficha de preços
1. Âncora: taxa praticada na região pro serviço-base.
2. Menu por item: cada serviço e cada extra com preço individual (ex.: dentro da geladeira, janelas, lavanderia).
3. Pacotes separados (rotina, deep clean, extras) — nunca embutir tudo num valor só.
4. Walkthrough manda no preço final: a condição real vista ajusta a ficha.
5. Defesa por valor: "você cobra caro" se responde mostrando o escopo da ficha, nunca com desconto improvisado; preço nunca se baseia na renda do cliente.

### Passo 5 — Plano de 6 semanas na restrição principal
Uma frente por vez (a do Passo 2), com ação semanal, dono e métrica de verificação. Crescimento (mais leads, mais área) só entra no plano depois que a restrição principal tiver ação em curso.

## Saídas
- Diagnóstico 4L de uma página: números com fonte, restrição principal com evidência, teste de preço com margem antes/depois.
- Ficha de preços: âncora regional, menu por item, pacotes separados, regra do walkthrough.
- Plano de 6 semanas com métrica de verificação por semana.

## Ferramentas/permissões
- Leitura: documentos e números fornecidos pelo Felipe ou pelo dono do negócio avaliado; páginas públicas de referência de preço da região.
- Nenhuma compra, contato com o negócio avaliado ou publicação é autorizado por esta skill.

## Limites
- Os números dos episódios de origem (ex.: +20% de preço, ~4% de marketing) são ilustrações do método registradas na biblioteca do Radar, não garantias nem benchmarks universais.
- O framework 4L classifica gargalos; não substitui contabilidade nem análise de crédito.
- Alegações sobre os autores verificadas em fonte primária em 2026-12-09: Mike Andes é fundador da Augusta Lawn Care (fundador/proprietário desde mar/2014, conforme o FDD oficial da Augusta Franchise LLC, emissão 2026-04-05; site oficial dele declara 200+ localidades); Angela Brown é profissional de limpeza por 25 anos e CEO da Savvy Cleaner (página oficial About da Savvy Cleaner, savvycleaner.com). Os detalhes internos de cada episódio seguem como registrados na biblioteca (análise item a item do Radar), não reverificados episódio a episódio nesta formação.

## Critério de pronto/teste
- Um agente que nunca viu os vídeos consegue, só com esta SKILL.md, produzir o diagnóstico 4L + a ficha a partir de um conjunto de números reais, citando a restrição principal com evidência numérica.
- Teste mínimo: aplicar a um negócio com números fictícios completos e conferir se (a) a restrição declarada é a que os números sustentam, (b) a ficha tem âncora, itens, pacotes e regra de walkthrough, (c) nenhum número da saída falta na entrada.

## Fontes
- Biblioteca do Radar de Criadores, cap. 10 (~/workspace/radar-de-criadores/biblioteca.md) — registros item a item dos 2 itens fundidos.
- Augusta Franchise LLC — Franchise Disclosure Document (emissão 2026-04-05): Mike Andes, fundador e proprietário da Augusta Lawn Care Corporation desde março de 2014.
- mikeandes.com (site oficial): fundador da Augusta Lawn Care, franquia com 200+ localidades.
- Savvy Cleaner — página oficial About (savvycleaner.com): Angela Brown, profissional de limpeza por 25 anos, CEO.
