# SKILL-HERMES-PUB-001 — Portão de Claims dos Canais

- **ID:** SKILL-HERMES-PUB-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** DOCUMENTED (criada a pedido do Felipe em 2026-12-04; nasce documentada — vira TESTED após o primeiro item real passar pelo portão completo com veredito registrado e aprovação do Felipe)
- **Fonte:** procedimento novo do Olympus, montado sobre duas skills irmãs criadas no mesmo ciclo — a Mesa de Pesquisa Científica (SKILL-HERMES-PESQ-001) e a Perícia de Segurança e Evidência (SKILL-HERMES-SEC-001) — e sobre os cânones vivos dos projetos do Felipe (CANONE da saga Blue Blood, cânone do Olympus Adventures, direções de produto do Hercules Hub). Um claim errado de saúde pode matar um canal; este portão é o seguro da monetização.

## Propósito
Antes de qualquer post, vídeo, roteiro ou legenda dos canais do Felipe ir ao ar, **cada afirmação** do item passa por verificação: claim de saúde/ciência pela ficha da Mesa de Pesquisa Científica, evidência/link/arquivo pela Perícia, conformidade com o cânone do projeto, e números/preços/datas conferidos na fonte no dia. O portão não publica nada — ele devolve um veredito: **APROVADO**, **APROVADO COM CORREÇÕES** (com a lista explícita) ou **BLOQUEADO** (com o motivo). Item bloqueado não é "suavizado" em silêncio: ou corrige explicitamente, ou não sai.

## Quando usar (gatilho)
- Qualquer item pronto pra publicar nos canais do Felipe: Hercules Hub (@hub.hercules), Blue Blood (canal adulto da saga), Olympus Adventures (canal infantil do workbook), canal de produto/repost — post, reel, vídeo, short, carrossel, legenda, roteiro, story com afirmação.
- Item produzido por outra IA do Olympus ou por automação, antes de entrar na fila de publicação.
- Republicação/atualização de item antigo com claims, números ou preços.

## Quando NÃO usar
- Pra publicar: esta skill **só veta ou libera** — publicar é ato separado, com a aprovação do Felipe sobre o item final, como sempre.
- Pra escrever o item: o portão recebe o item pronto (ou em rascunho final); criação é da frente de conteúdo.
- Pra conteúdo sem nenhuma afirmação verificável (ex.: foto puramente estética sem legenda factual): registrar a dispensa em uma linha, sem cerimônia — o portão não vira burocracia vazia.
- Pra aprovar por atacado: o veredito é por item; lote passa item a item.

## Ferramentas e permissões
- **SKILL-HERMES-PESQ-001 (Mesa de Pesquisa Científica):** todo claim de saúde, treino, nutrição, longevidade, performance ou ciência em geral gera (ou reutiliza) a ficha de claim — afirmação permitida × proibida, com a classificação do consenso.
- **SKILL-HERMES-SEC-001 (Perícia de Segurança e Evidência):** links, arquivos, fontes citadas, "provas" e páginas passam pela perícia; claim com consequência ganha snapshot datado.
- **Cânones dos projetos (leitura):** Blue Blood — CANONE GERAL v5.0 e BLUEPRINT DA SAGA (incl. regras de revelação do Livro I); Olympus Adventures — cânone do workbook e regras do canal infantil; Hercules Hub — direções de produto do Felipe (motor determinístico define o teto de adaptação, IA só torna o programa mais conservador; marketing vende o conselho multi-modelo abertamente).
- **Fontes primárias do dia:** preço, data, número ou estatística se confere na fonte oficial na data da checagem — nunca em print antigo nem em memória.
- **Permissões:** leitura e verificação apenas. Esta skill não publica, não edita a conta de nenhum canal, não agenda post.

## Entradas
- **O item completo:** texto/legenda/roteiro final + mídia associada (ou a descrição dela), no formato em que iria ao ar.
- **O canal/projeto** de destino (define qual cânone e quais regras extras se aplicam).
- **As fontes que o item alega** (links, estudos, prints) — quando o item cita alguma.

## Saídas
- **Veredito em uma linha:** `APROVADO` / `APROVADO COM CORREÇÕES` / `BLOQUEADO` — sempre com o canal e o item identificados.
- **Lista de claims conferidos:** cada afirmação do item com o resultado (ok / correção / bloqueio) e a evidência (ficha da PESQ-001, perícia da SEC-001, trecho do cânone, fonte do dia).
- **Lista de correções explícitas** (quando houver): o texto como está × o texto como deve ficar — correção nunca é aplicada em silêncio pelo portão; quem aplica é a frente de conteúdo, e o item corrigido volta ao portão se o claim mudou.
- **Registro do veredito** (data, item, canal, veredito) na memória do dia ou no arquivo de produção do projeto.

## Procedimento
### Etapa 1 — Inventariar os claims
1. Ler o item inteiro e listar **todas** as afirmações verificáveis: saúde/ciência, números, preços, datas, fatos históricos/de produto, citações, promessas ("primeiro mês grátis", "garante X").
2. Item sem afirmação verificável: registrar a dispensa e encerrar.

### Etapa 2 — Claims de saúde e ciência → PESQ-001
1. Cada claim de saúde/ciência passa pela Mesa de Pesquisa Científica: existe ficha? A frase do item está dentro da **afirmação permitida** da ficha?
2. Sem ficha: produzir a ficha antes de julgar o item (ou bloquear o claim até ela existir).
3. Frase acima do grau da evidência (promessa, garantia, número sem fonte) = correção obrigatória ou bloqueio do claim.

### Etapa 3 — Evidências, links e arquivos → SEC-001
1. Links e arquivos citados/anexados passam pela perícia (destino real, reputação, origem).
2. "Prova" pública que sustenta o item (post, página, anúncio) ganha snapshot datado quando a consequência importa.

### Etapa 4 — Cânone do projeto
1. Conferir o item contra o cânone do canal de destino: Blue Blood (cânone v5.0, regras de revelação por livro, estética aprovada), Olympus Adventures (cânone do workbook + regras da Etapa 6), Hercules Hub (direções de produto: teto determinístico, voz do coach, posicionamento multi-modelo).
2. Contradição com o cânone = correção obrigatória; contradição com regra travada do Felipe = bloqueio até ele decidir.

### Etapa 5 — Números, preços e datas do dia
1. Todo número, preço e data do item é conferido na fonte oficial **no dia da checagem**, com a fonte registrada.
2. Número sem fonte viva (print antigo, memória, post de terceiro) = correção (trocar pela fonte) ou remoção do número.

### Etapa 6 — Regras do canal infantil (quando o destino é Olympus Adventures)
1. Público infantil: linguagem, tema e formato próprios de conteúdo pra criança; nada de falar com o adulto como se fosse o público (orientação ouvida e **não adotada** pelo Felipe).
2. **Nenhum CTA de compra antes do Gate 2** (prova impressa + checkout testado) aprovado pelo Felipe — regra permanente dele; item com link/CTA de compra antes disso = BLOQUEADO.
3. Nada público fora da estratégia test-first vigente do projeto.

### Etapa 7 — Veredito e registro
1. Fechar o veredito: qualquer bloqueio em claim essencial = item BLOQUEADO; só correções pontuais e explícitas = APROVADO COM CORREÇÕES; tudo ok = APROVADO.
2. Registrar o veredito com data e entregar ao Felipe (ou à frente de conteúdo) com a lista completa.
3. Item corrigido que mudou claim volta ao portão (Etapa 1) antes de qualquer publicação.

## Travas (invioláveis)
- **O portão não publica:** liberar não é postar; a publicação continua exigindo a aprovação do Felipe sobre o item final.
- **Correção nunca é silenciosa:** o portão lista a correção; não reescreve o item por conta própria nem "suaviza" claim bloqueado até ele passar — claim bloqueado sai do item ou o item não sai.
- **Claim de saúde sem ficha da PESQ-001 não passa:** nem com pressa, nem por ser "senso comum".
- **Número sem fonte do dia não passa:** estatística de print, de memória ou de post alheio não é fonte.
- **Regra travada do Felipe vence o portão:** cânone e regras permanentes dele (ex.: sem CTA de compra no canal infantil antes do Gate 2) bloqueiam qualquer item, e só ele destrava.

## Checklist do portão
- [ ] Todos os claims do item inventariados (nenhum escondido em legenda, hashtag ou fala)
- [ ] Claims de saúde/ciência conferidos contra ficha da PESQ-001 (afirmação permitida × proibida)
- [ ] Links/arquivos/provas passaram pela SEC-001 (snapshot quando importa)
- [ ] Cânone do projeto de destino conferido, trecho citado em caso de conflito
- [ ] Números, preços e datas conferidos na fonte oficial no dia, com fonte registrada
- [ ] Canal infantil: regras da Etapa 6 conferidas (público, CTA/Gate 2, test-first)
- [ ] Veredito emitido com a lista completa e registrado com data

## Critérios de aceite
- Nenhum item chega ao Felipe pra aprovação de publicação sem veredito do portão (ou dispensa registrada de uma linha, quando não há claim).
- Todo veredito é rastreável: claim a claim, com a evidência de cada um.
- Zero correções silenciosas; zero claims de saúde aprovados sem ficha; zero números aprovados sem fonte do dia.

## Limites
- **O portão verifica afirmações, não gosto:** qualidade criativa, timing e estratégia do item continuam sendo julgamento do Felipe e das frentes de conteúdo.
- **Ficha da PESQ-001 envelhece:** claim aprovado com a literatura de hoje pode precisar de ficha nova se a evidência mudar — item republicado passa pelo portão de novo.
- **Cânone depende de documento acessível:** se o cânone do projeto não estiver legível/acessível na checagem, o item fica BLOQUEADO por falta de conferência, não aprovado por presunção.
- **O portão não vê o que não está no item:** claim escondido em áudio gerado depois, comentário fixado ou descrição editada pós-aprovação escapa — mudanças no item após o veredito exigem nova passagem.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro item real de um dos canais passar pelo portão completo (inventário de claims, PESQ-001/SEC-001 quando aplicáveis, cânone, fontes do dia) e receber veredito registrado — APROVADO, COM CORREÇÕES ou BLOQUEADO — com o veredito do Felipe sobre o processo.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **SKILL-HERMES-PESQ-001 — Mesa de Pesquisa Científica** (`~/workspace/custom-skills/mesa-de-pesquisa-cientifica/`): funil de literatura e ficha de claim (afirmação permitida × proibida, classificação do consenso) — a autoridade dos claims de saúde/ciência neste portão.
2. **SKILL-HERMES-SEC-001 — Perícia de Segurança e Evidência** (`~/workspace/custom-skills/pericia-de-seguranca-e-evidencia/`): reputação de links/arquivos e congelamento de provas — a autoridade das evidências neste portão.
3. **Cânones e regras dos projetos (memória do Olympus):** Blue Blood — CANONE GERAL v5.0 (02/11/2026) + BLUEPRINT DA SAGA, com as regras de revelação do Livro I; Olympus Adventures — cânone do workbook e a regra permanente do Felipe de nenhum CTA de compra antes do Gate 2 (prova impressa + checkout testado) na estratégia test-first; Hercules Hub — direções de produto do Felipe de 2026-11-29 (motor determinístico define o teto de adaptação e a IA só torna o programa mais conservador; marketing vende o conselho multi-modelo abertamente; voz do coach amigável).

## Changelog
- **v1.0 (2026-12-04):** criação da skill — uma das cinco aprovadas pelo Felipe em 2026-12-04 ("As 5"). Nasce DOCUMENTED.
