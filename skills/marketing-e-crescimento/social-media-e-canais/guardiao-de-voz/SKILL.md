# SKILL-HERMES-MKT-036 — Guardião de Voz

- **ID:** SKILL-HERMES-MKT-036
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver Changelog)
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável e QC aprovados; ver Evidências e testes)
- **Fonte:** proposta nº 2 da lista de Social Media Manager do Hades (Meta AI), 2026-12-09 — usada só como TEMA. Método: auditoria item a item contra ficha de voz explícita, com trecho exato como evidência.
- **Origem:** ordem do Felipe (2026-12-09, "Mesmo pipeline").

## Propósito

Todo post de um canal precisa soar a MESMA pessoa — não cinco estagiários diferentes. A skill mantém a ficha de voz de cada canal (quem fala, tom, vocabulário, promessas permitidas e proibidas) e audita qualquer rascunho contra ela ANTES de publicar: cada desvio é apontado com o trecho exato, a regra violada e a reescrita no tom certo. É um portão: rascunho fora da voz não avança, volta com correção.

## Quando usar

- Antes de publicar/agendar qualquer peça de canal (Olympus Adventures, Blue Blood, Hercules Hub, pessoal).
- Ao receber rascunho de terceiro, de outra IA ou de lote antigo (ex.: scripts prontos há semanas).
- Ao abrir canal ou personagem novo: a primeira tarefa é montar a ficha de voz.

## Quando NÃO usar

- Para ESCREVER a peça — isso é das skills de criação (write-hooks, social-publishing, roteiros). O Guardião audita e devolve; não é o autor.
- Para decidir FATO ou promessa comercial verificável (preço, resultado, claim de produto) — isso é o portão-de-claims-dos-canais (PUB-001). O Guardião trata de TOM e de promessa que a MARCA não cumpre por identidade, não de veracidade factual.
- Para julgar risco de reputação/processo de peça polêmica — isso é o freio-de-crise (MKT-043). Uma peça pode estar na voz e ainda assim ser crise.

## Entradas

- **O rascunho** completo (texto, roteiro, legenda, CTA) — nunca resumo dele.
- **A ficha de voz do canal** (se não existir, o passo 1 a constrói a partir de peças aprovadas pelo Felipe).
- **Contexto da peça:** plataforma, objetivo, público.

## A ficha de voz (por canal)

Campos obrigatórios: (1) quem fala (persona em 1 frase); (2) tom (3 adjetivos com exemplo real); (3) vocabulário — palavras/frases típicas e PROIBIDAS (gírias fora da marca, estrangeirismo, jargão); (4) promessas — o que a marca promete, o que NUNCA promete; (5) assinatura (bordões, formato de fecho, CTA típico); (6) anti-exemplos: 2–3 trechos reais reprovados, com o motivo.

Fichas vigentes nascem dos fatos já decididos pelo Felipe (ex.: Olympus Adventures = inglês, workbook infantil ~5 anos, Zeus nunca velho/barbudo, nada de CTA de compra antes do Gate 2; Blue Blood = português, adulto, estética Amazônia cyberpunk limpa/ecológica, narração na voz clonada dele, Shorts são teasers dos caps. 1–11 de 2193).

## Saídas

- **Veredito por item:** DENTRO / FORA da voz, trecho exato, regra da ficha violada.
- **Reescrita sugerida** de cada trecho FORA, no tom da ficha (a decisão final é do Felipe).
- **Veredito da peça:** APROVADA / APROVADA COM CORREÇÕES / REPROVADA, com a contagem de desvios por tipo (gíria, tom, promessa, assinatura).

## Procedimento

1. **Garanta a ficha.** Sem ficha de voz do canal, construa a v1 a partir de peças já aprovadas e das decisões registradas do Felipe; declare que é v1 e peça a validação dele na entrega. Auditar sem ficha é achismo. Sem ficha E sem nenhuma peça aprovada de referência, PARE e peça a base ao Felipe — não audite no escuro. Ficha v1 não validada não pode reprovar peça sozinha: seus FORA viram "suspeita de desvio" até a validação.
2. **Leia o rascunho inteiro antes de julgar qualquer trecho.** Tom se mede no conjunto; trecho isolado só é desvio se violar regra explícita da ficha.
3. **Audite item a item** (frase, bloco ou fala): compare com cada campo da ficha. Marque DENTRO/FORA com o trecho EXATO entre aspas — sem trecho, sem veredito.
4. **Classifique o desvio:** gíria fora da marca / tom fora do personagem / promessa que a marca não cumpre / assinatura quebrada / idioma ou registro trocado.
5. **Reescreva cada FORA** na voz da ficha, preservando a informação. Se a informação em si é o problema (promessa proibida), a reescrita REMOVE a promessa — não a disfarça.
6. **Feche com o veredito da peça** e a contagem. 0 desvios = APROVADA. Desvio de promessa proibida = REPROVADA mesmo se for o único.

## Relação com as primas (fronteiras)

- **social-publishing:** executa a publicação (com aprovação exata do Felipe). O Guardião é o portão de voz ANTES dela: peça reprovada aqui não chega à publicação.
- **portão-de-claims-dos-canais (PUB-001):** verifica FATO e promessa verificável antes de publicar. O Guardião verifica IDENTIDADE (tom, gíria, persona). Os dois portões são independentes; passar num não dispensa o outro.
- **freio-de-crise (MKT-043):** simula a leitura pública hostil. O Guardião não avalia crise; peça na voz pode ir ao freio em seguida.
- **caçador-de-hook (MKT-035):** usa o critério "voz" desta ficha na pontuação; a ficha mora aqui.

- **Delimitação (v1.2):** Use o guardião-de-voz quando a dúvida é consistência de voz de marca no dia a dia (tom, vocabulário, assinatura de um rascunho comum); use o freio-de-crise quando a peça é polêmica/sensível e a dúvida é risco de leitura pública hostil antes de publicar.
- **Delimitação (v1.2):** Use o guardião-de-voz quando o objeto é a voz verbal dos canais (texto falado/escrito); use o tradutor-de-marca quando o objeto é a identidade de marca traduzida em design (visual, logo, decisões gráficas).

## Limites e riscos

- Ficha de voz envelhece: canal muda de fase (ex.: pós-Gate 2 o CTA muda). Revisar a ficha a cada mudança de fase decidida pelo Felipe, e versionar.
- Auditoria é sobre o texto fornecido; não detecta desvio de voz em imagem/vídeo não descritos.
- Reescrita sugerida não é imposição: quem decide a palavra final é o Felipe.

## Ferramentas e permissões

Trabalha sobre rascunhos e fichas em arquivo local/memória. NADA é publicado, enviado ou alterado em conta por esta skill. Alterar a ficha de voz de um canal é decisão do Felipe — a skill propõe, ele aprova.

## Critérios de aceite

- [ ] Ficha de voz do canal existe (ou v1 construída e marcada para validação).
- [ ] 100% dos itens do rascunho com veredito DENTRO/FORA e trecho exato nos FORA.
- [ ] Cada desvio classificado por tipo e com a regra da ficha citada.
- [ ] Reescrita na voz para cada trecho FORA (ou remoção, se promessa proibida).
- [ ] Veredito da peça com contagem de desvios; promessa proibida = REPROVADA automático.

## Evidências e testes

- **Teste de homologação (2026-12-09):** ficha de voz v1 da Blue Blood construída das decisões do Felipe + auditoria item a item dos 10 ganchos dos Shorts existentes: 10 DENTRO, 0 FORA, 2 observações registradas (sem reativar a produção, parada por ordem dele) Entregável: `/home/hatch/workspace/hades-10-skills-social/testes/guardiao-de-voz/AUDITORIA.md`; QC completo em `/home/hatch/workspace/hades-10-skills-social/testes/guardiao-de-voz/REPORT.md`. Scan SkillSpector SAFE (score 0). **Veredito: PASSOU → TESTED.**


### Lições do teste real (v1.2, 2026-12-10)

- A ficha de voz v1 da Blue Blood nasceu corretamente rotulada “aguarda validação do Felipe”; a regra “ficha v1 não validada não reprova sozinha” não precisou ser acionada (0 itens FORA). Entregável do teste: `AUDITORIA.md` (ficha v1 + auditoria dos 10 ganchos dos Shorts).
- Limite de escopo descoberto: o material público completo (narração + CTA) está no Google Doc, não no arquivo local — a auditoria declarou o escopo em vez de auditar o que não tinha.
- Zero desvios foi plausível, não forçado: os ganchos já vinham da auditoria de 2026-12-03, e a skill não inventou desvio pra “ter o que corrigir” (2 observações fora das classes registradas, incl. prompts visuais em inglês = fora do escopo da voz).

## Changelog

- 2026-12-10 — v1.2: poda de descrição (≤500 caracteres), lições do teste real incorporadas, fronteiras delimitadas.

- 2026-12-09 — v1.1: auditoria de conteúdo contra o Protocolo Universal (SKILL MODE completo conferido: ID/versão, entradas, saídas, procedimento com critérios, fronteiras com as primas, limites, ferramentas/permissões, critérios de aceite) + scan SkillSpector SAFE (score 0, 0 issues, cobertura 100% — relatório em ~/workspace/tools/skillspector-reports/hades-social/guardiao-de-voz.json). Ajuste aplicado nesta versão: ver o passo/regra nova no Procedimento (melhoria registrada no CONTINUAR do lote).
- 2026-12-09 — Homologação: status promovido a TESTED após o teste real acima (entregável + QC em REPORT.md). Conteúdo inalterado nesta promoção.
- 2026-12-09 — v1.0: criação a partir da proposta nº 2 do Hades (lista Social Media Manager).
