# SKILL-SL-009 — AI Content Pipelines

- **ID:** SKILL-SL-009
- **Fonte:** Skills Library (Hermes) — manual local `AI Content Pipelines`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a operar produção de conteúdo como pipeline repetível — roteiro, lista de assets, geração, montagem, QC e aprovação em estágios com gates — desenhado em torno do fato econômico central: geração é o estágio caro e o orçamento; todo o resto é computação local comparativamente barata.

## Quando usar (gatilho)
- Ao produzir episódios/Shorts recorrentes (Blue Blood semanal + Shorts; conteúdo narrado de páginas de Olympus Adventures).
- Ao custear uma lista de assets e decidir entre arte aprovada existente, still novo ou clipe.
- Quando pressa de prazo ameaça pular gates (frame check, escuta completa, aprovação).
- Ao adaptar o mesmo pipeline a outro canal com parâmetros diferentes.

## Quando NÃO usar
- Publicando do meio da linha: nada sai sem passar pelos gates nomeados, com artefato e versão aprovados.
- Esticando a voz no tempo para caber em vídeo pré-cortado: a duração da narração define o comprimento das cenas.
- Fazendo QC de artefatos/legibilidade na view copy leve em vez do master.
- Gerando variante de aspecto (Short de episódio longo ou o inverso) sem render e QC próprios.

## Entradas
- Roteiro em beats e beat map (narração, visual concreto, duração alvo por beat).
- Orçamento de geração do episódio (contagem de clipes/stills) definido antes da aprovação do roteiro.
- Conjunto de âncoras e templates aprovados (folhas de personagem, arte de capa, receita de stitch, estilo de legenda) e arquivo de assets aprovados.
- Arquivos de voz por beat (clone do Felipe para finais; TTS genérico para previews) e receita fixa de montagem.

## Saídas
- Episódio/peça aprovada e publicada, com master e view copy.
- Kit de produção arquivado: beat map, intake log, registro de gates, notas de falha reutilizáveis pelo próximo episódio.

## Procedimento
1. Escreva o roteiro em beats e construa o beat map: texto da narração, visual necessário e duração alvo por beat. Todo beat nomeia seu visual em termos concretos (qual plate, qual personagem, qual cenário) — beat com visual abstrato não pode ser custeado nem gerado.
2. Custeie a lista de assets antes de gerar: por beat, escolha o asset suficiente mais barato (arte aprovada existente → still novo → clipe); some a contagem e, se exceder o orçamento do episódio, redesenhe beats para stills no papel. Conflito de formato se resolve aqui: no trabalho curto, movimento no hook vence movimento no meio por padrão — registre o raciocínio no beat map.
3. Gere em lotes, risco-barato primeiro: produza os assets dos quais um beat mais depende, revise contra o conjunto de âncoras e regenere falhas enquanto o contexto do lote está fresco. Visuais sem texto; palavras entram na montagem. Na intake, confira cada asset contra a âncora (design, paleta, detalhes de cânone) antes de entrar na pasta do episódio, e registre no intake log.
4. Grave/gere a voz por beat; meça cada duração e registre no beat map ao lado dos alvos. Beat muito fora do alvo sinaliza problema de texto (denso/ralo demais) a corrigir no roteiro do próximo episódio.
5. Monte com a receita fixa: crossfades curtos entre clipes, uma cama ambiente contínua sob tudo, um grade uniforme (contraste, saturação, grão, vinheta) para peças geradas separadamente lerem como um filme, slow zooms/pans (Ken Burns) para stills e normalização de loudness. Exceção de grade/transição para uma cena é questão de cânone: se certa, entra na receita de todos os episódios; se não, não entra neste.
6. Rode o QC por frames: extraia frames do arquivo final — por cena, frames de meio de transição, primeiro e último frames — e inspecione detalhes de cânone, texto garbled, transições quebradas e frames pretos. Notas de QC referenciam timestamps/arquivos de frame, não impressões.
7. Entregue view copy para aprovação: encode leve, aspecto correto, legendas queimadas, acompanhada do beat map. O gate é o veredito de Felipe sobre artefato e versão nomeados; notas voltam como correções por beat, não restart. Registre cada gate (roteiro, QC, publicação) e qualquer waiver, por quem e por quê.
8. Publique e arquive o kit: master de alta qualidade, view copy, roteiro, beat map, arquivos de assets e frames de QC na pasta do episódio, com notas de falhas e suas causas. O próximo episódio parte dos templates desta pasta; a pasta deve permitir a um operador novo reproduzir as decisões sem entrevistar quem fez.

## Ferramentas/permissões
FFmpeg (xfade, acrossfade, zoompan, loudnorm — receita de montagem); ElevenLabs (voz); padrões ITU-R BS.1770; orientação oficial do YouTube para Shorts/publicação. Aprovação humana de Felipe é estágio obrigatório: roteiro antes de gastar voz e peça montada antes de publicar.

## Limites e riscos
- Nada publica do meio da linha: cada gate é pergunta específica com respondente específico; gate vago ("looks fine") não é gate, e aprovação sem artefato/versão nomeados não aprova nada — mudança posterior reabre o gate dos beats alterados.
- A voz nunca é esticada no tempo para caber em vídeo pré-cortado: durações da narração definem os comprimentos de cena.
- QC de artefatos/legibilidade pertence ao master, não à view copy leve (encode leve cria e esconde defeitos).
- Mudanças de cânone no meio da temporada propagam deliberadamente: listar assets arquivados afetados e decidir por asset (regenerar, grandfather ou restringir reuso), registrando no kit do primeiro episódio sob o novo cânone.
- Variantes de aspecto (Short cortado de episódio longo ou o inverso) são renders separados com QC próprio.
- Hipóteses do manual: cadência semanal sustentável no desenho stills-first com clipes reservados a trailers/hooks, e audiência não distinguir significativamente stills+zoom de movimento completo neste gênero — a temporada-piloto é o teste.

## Critérios de aceite
- Beat map existe: narração, visual e duração alvo por beat
- Visual de cada beat nomeado concretamente o bastante para custear e gerar
- Lista de assets custeada em contagem de gerações antes de qualquer geração
- Asset suficiente mais barato escolhido por beat (arte existente → still → clipe)
- Âncoras anexadas para cada asset gerado; visuais sem texto
- Cada asset gerado checado contra o conjunto de âncoras na intake, antes da montagem
- Voz gerada por beat; todas as durações medidas e registradas no beat map
- Montagem usa a receita fixa (crossfades, grade uniforme, cama ambiente, loudnorm)
- Exceções à receita tratadas como decisões de cânone, não improvisação por cena
- Frames extraídos do output real e inspecionados, incluindo transições, primeiro e último frames
- Notas de QC referenciam timestamps/frames para correções serem verificáveis contra a mesma evidência
- View copy entregue com o beat map; aprovação recebida e registrada contra versão nomeada antes de publicar
- Master e kit completo de produção arquivados na pasta do episódio
- Notas de falha registradas para a lista de assets do próximo episódio evitá-las

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As hipóteses do manual (cadência e desenho do pipeline) seguem não provadas até evidência de produção registrada nos gates.
