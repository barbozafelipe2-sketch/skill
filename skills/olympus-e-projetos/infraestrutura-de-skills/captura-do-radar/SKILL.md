# SKILL-HERMES-CAP-001 — Captura do Radar (material bruto arquivado antes da análise)

- **ID:** SKILL-HERMES-CAP-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** DOCUMENTED (criada a pedido do Felipe em 2026-12-04, a partir da lista "50 sites úteis" do post de @linojpx/@dicascomluciano no Threads; nasce documentada — vira TESTED após a primeira captura real completa entregue à Fábrica, com evidência registrada e veredito do Felipe)
- **Fonte:** etapa de captura que hoje é improvisada no fluxo do Radar de Criadores, formalizada com duas ferramentas da lista citada (Cobalt e summarize.tech) + os conectores de plataforma já instalados.

## Propósito
A Fábrica de Skills (`radar-skill-factory`) analisa, pesquisa e forma — mas quem garante o **material bruto** é esta skill: dado um link de criador, ela captura o conteúdo completo (vídeo, post, carrossel, texto), arquiva com metadados e entrega uma **ficha de captura** pronta pra etapa ANÁLISE da Fábrica. Sem captura, a análise depende de memória de sessão e morre com ela; com captura, o item é reanalisável pra sempre.

## Quando usar (gatilho)
- Felipe manda um link (reel, post, vídeo, thread, carrossel) pra avaliação/vetting.
- Rodada de backfill do Radar (vídeo mais assistido de cada canal, na ordem por views).
- Item do Radar que vai virar skill, post ou decisão — o bruto precisa existir antes da análise.
- Conteúdo com risco de sumir (story, post de conta instável, oferta com prazo): capturar primeiro, analisar depois.

## Quando NÃO usar
- Conteúdo privado, pago ou atrás de login de terceiro (área de membros, curso fechado sem acesso do Felipe): captura só do que é público ou do que o Felipe acessa legitimamente e fornece.
- Pra republicar: a captura é **arquivo de análise interna** — nunca vira post, produto ou distribuição (direito autoral do criador).
- Como substituto da análise: esta skill entrega o bruto + a ficha; o juízo é da Fábrica (filtro de 3 perguntas, padrões de funil, score de potencial).

## Ferramentas e permissões
- **Conectores de plataforma** (Instagram, Threads, Facebook e demais instalados): primeira via de captura de posts/carrosséis/comentários — leitura dentro dos limites e rate limits de cada conector.
- **cobalt.tools** — download de vídeo público de redes sociais quando o conector não entrega o arquivo. Só conteúdo público; respeitar os termos da plataforma de origem.
- **summarize.tech** — resumo automático de vídeo do YouTube como **rascunho de triagem** (decidir se vale capturar inteiro). Resumo nunca é fonte de citação: claim se confere no bruto.
- **Transcrição local** (skill `transcribe_recordings`) — a transcrição do áudio capturado, que é a forma analisável do vídeo.
- **SEC-001 (perícia)** — snapshot (archive.ph) quando o item contém claim que pode virar decisão/dinheiro.
- **Permissões:** leitura e download de conteúdo público, escrita apenas na pasta do Radar. Nada de login em conta de terceiro, nada de furar paywall, nada de republicação.

## Entradas
- **Link ou lote de links** (com o criador identificado, quando houver).
- **Motivo da captura:** vetting avulso, backfill por views, ou suporte a skill/post/decisão específica.
- **Urgência de arquivo:** item com risco de sumir sobe na fila.

## Saídas
- **Pasta do item** em `~/workspace/radar-de-criadores/capturas/<criador>/<item>/` contendo: arquivo bruto (vídeo/texto/imagens), transcrição (quando houver áudio), e `ficha.md`.
- **Ficha de captura:** criador, plataforma, link original, data da publicação, data da captura, métricas visíveis (views/likes, com a data da leitura), formato, o que foi capturado, **o que faltou** (ex.: comentários não lidos, parte 2 não capturada, vídeo removido) e o destino (Fábrica — etapa ANÁLISE).
- **Aviso de lacuna** quando a captura for parcial — parcial se declara, nunca se disfarça de completa.

## Procedimento
### Etapa 1 — Identificar
Registrar criador, plataforma, formato e data. Link sem autor identificável entra como "autoria não confirmada" na ficha.

### Etapa 2 — Capturar o bruto
1. Post/carrossel/texto: conector da plataforma primeiro (texto integral + imagens na ordem).
2. Vídeo: conector quando entrega o arquivo; senão, Cobalt pro vídeo público. YouTube: arquivo ou transcrição direta da plataforma quando disponível.
3. Áudio/vídeo capturado → transcrição local. A transcrição é o texto de trabalho da análise.

### Etapa 3 — Triagem rápida (opcional, pra lotes)
Em lote grande (backfill), summarize.tech ou os primeiros minutos da transcrição decidem a ordem de análise — triagem decide prioridade, nunca o veredito.

### Etapa 4 — Arquivar com metadados
Salvar bruto + transcrição na pasta do item e escrever a `ficha.md` completa, incluindo métricas com data de leitura (views mudam; a ficha congela a leitura).

### Etapa 5 — Proteger o que importa
Claim com consequência (dinheiro, saúde, promessa pública): snapshot via SEC-001 e registro do trecho exato na ficha.

### Etapa 6 — Entregar pra Fábrica
Marcar o item como `capturado` na fila do Radar, com o caminho da pasta. A Fábrica puxa daí pra ANÁLISE — nunca de link solto em chat.

## Travas (invioláveis)
- **Bruto antes de resumo:** nenhuma análise cita resumo automático sem conferência no bruto/transcrição.
- **Parcial se declara parcial:** captura incompleta entra na ficha como lacuna, com o motivo.
- **Nada de paywall/login de terceiro**, nada de republicar o material capturado.
- **Rate limit é lei:** respeitar os limites dos conectores e das plataformas; lote grande se agenda, não se força.
- **Métrica tem data:** views/likes sem data de leitura não entram na ficha.

## Checklist da captura
- [ ] Criador, plataforma, formato e datas registrados
- [ ] Bruto salvo na pasta do item (não só o link)
- [ ] Transcrição feita quando há áudio
- [ ] Métricas registradas com data da leitura
- [ ] Lacunas declaradas na ficha (ou "captura completa")
- [ ] Snapshot feito quando há claim com consequência
- [ ] Item marcado `capturado` e entregue à Fábrica

## Critérios de aceite
- A pasta do item permite reanalisar o conteúdo **sem voltar à plataforma** (bruto + transcrição + ficha).
- Nenhuma trava violada; nenhuma captura parcial disfarçada de completa.

## Limites
- Plataformas mudam e bloqueiam: vídeo removido ou conta privada no meio do processo = captura parcial declarada, não falha escondida.
- Cobalt depende de a plataforma de origem permitir o download público naquele momento; sem arquivo, a transcrição via outra via legítima ou a lacuna registrada são as saídas.
- Stories e conteúdo efêmero só se capturam se a captura acontecer dentro da janela de vida deles.

## Teste de homologação
Primeira captura real completa (um link do Felipe ou um item do backfill) entregue com pasta, transcrição e ficha, e consumida pela etapa ANÁLISE da Fábrica. Passando, a skill sobe pra TESTED com a evidência registrada; falhando, o ajuste entra no changelog antes de qualquer promoção.

## Fontes (2026-12-04)
- Lista de origem: "50 sites úteis" — post de @linojpx (Lino Yt) no Threads, 2026-12-03, carrossel creditado a @dicascomluciano; itens usados: #1 cobalt.tools, #39 summarize.tech.
- Fluxo do Radar e da Fábrica: `~/workspace/custom-skills/radar-skill-factory/SKILL.md` e registros do Radar de Criadores.

## Changelog
- **v1.0 (2026-12-04):** criação da skill (ideia nº 2 da seleção feita a partir da lista dos 50 sites, aprovada pelo Felipe). Nasce DOCUMENTED.
