# SKILL-SL-006 — Voice Cloning & TTS Production

- **ID:** SKILL-SL-006
- **Fonte:** Skills Library (Hermes) — manual local `Voice Cloning & TTS Production`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a produzir narração por voz clonada/TTS como pipeline — roteiros escritos para síntese, números e nomes estáveis entre episódios, geração por beat, loudness normalizado e previews baratos com voz genérica — para que a voz (identidade do canal faceless Blue Blood) permaneça consistente como marca.

## Quando usar (gatilho)
- Ao produzir narração de episódio/Short do Blue Blood: Felipe gera os MP3s com sua voz clonada no ElevenLabs e Hermes monta.
- Ao preparar qualquer roteiro para síntese (números, datas, abreviações, nomes fictícios/regionais).
- Quando surge falha de pronúncia, pacing ou loudness entre beats/episódios.
- Ao montar preview/timing test antes de gastar créditos da voz clonada.

## Quando NÃO usar

- Clonando voz de terceiros ou sem consentimento explícito e específico do dono — nesta operação, só a voz do próprio Felipe, clonada por ele.
- Gastando crédito do clone em preview ou polindo rascunho — preview roda com voz genérica e é claramente rascunho; o clone entra no texto aprovado, com todas as checagens do final.
- Deixando respelling fonético vazar pra legenda ou texto publicado — legenda sai só da cópia de leitura; a cópia de geração é interna.
- Improvisando configurações de voz por episódio — configuração é decisão de produção registrada do episódio de referência aprovado; mudança é deliberada e testada num beat contra a referência.

## Entradas
- Consentimento explícito do dono da voz, específico (qual voz, para qual projeto, gerada por quem) — nesta operação, a própria voz de Felipe, clonada por Felipe.
- Roteiro de narração dividido em beats, cada um casado a um visual.
- Léxico de pronúncia do projeto (nomes com forma falada aprovada e respelling de geração).
- Configurações de produção de voz registradas do episódio de referência aprovado.

## Saídas
- Arquivos de narração por beat aprovados, montagem masterizada com loudness medido e kit de episódio arquivado.
- Léxico de pronúncia atualizado e beat map com durações medidas.

## Procedimento
1. Escreva o roteiro em beats: cada beat é uma ideia casada a um visual; marque os limites dos beats (viram unidades de geração e edição). Se um beat tem duas ideias ou dois visuais não relacionados, divida agora. Leia o roteiro inteiro em voz alta, em ritmo de narração, e marque tropeços/falhas de fôlego como pontos de edição.
2. Prepare o texto para síntese: escreva por extenso todos os números, anos, quantidades, porcentagens, horas e ordinais exatamente como devem soar no idioma-alvo; substitua símbolos por palavras; quebre frases longas nos pontos naturais de respiração. Mantenha duas cópias distintas: cópia de leitura (grafia correta, para humanos e legendas) e cópia de geração (respellings e pontuação do motor aplicados). Confira: qualquer dígito, símbolo ou abreviação sobrevivente na cópia de geração é defeito.
3. Aplique o léxico do projeto: confira cada nome próprio contra o léxico; nome ainda não presente para a linha — decida a forma falada, adicione a entrada (grafia canônica, forma falada aprovada, grafia de geração, onde aparece primeiro) antes de gerar. Para nomes instáveis, teste o respelling numa linha curta descartável antes do beat completo.
4. Gere por beat: um arquivo por beat, nomeado pelo número do beat, usando as configurações de produção registradas; mude o texto antes de mudar configurações para buscar energia. Para previews e testes de timing, Hermes gera os mesmos beats com voz TTS genérica — nenhum crédito do clone em rascunhos. Confira cada beat (pronúncia, primeira/última palavra cortada) e regenere beats defeituosos imediatamente.
5. Meça antes de montar: obtenha a duração exata de cada arquivo de beat e registre no beat map ao lado dos alvos. Os comprimentos de cena seguem a voz, nunca o inverso. Se a duração total quebra o formato, corte/adicionar texto e regenere os beats afetados — não estique a narração no tempo.
6. Monte contra o áudio: beats em ordem, visuais cortados/esticados à narração, cama ambiente baixa e contínua sob a voz (sem reiniciar nas junções, para não expor a segmentação), crossfades nas junções fora do meio do pensamento. Silêncios seguem a pontuação: vírgula respira, ponto descansa, troca de cena descansa mais.
7. Normalize e masterize: meça e aplique normalização de loudness ao mix montado (receita de produção: loudnorm no FFmpeg, alvo −16 LUFS integrated, true peak ≤ −1 dBTP), guardando os valores medidos nas notas do episódio. Spot-check dos trechos mais quietos e mais altos; beat muito fora de nível volta para regeneração/ajuste individual.
8. Ouça a renderização inteira uma vez, sem pausar para corrigir; anote pronúncias/pacing com timestamps, classifique cada nota (defeito de roteiro, de léxico, de geração ou de montagem), corrija na origem (roteiro/léxico), regenere só o beat afetado e remonte.
9. Arquive o kit do episódio junto: roteiro como gerado (ambas as cópias), arquivos por beat, configurações usadas, durações medidas, valores de loudness e atualizações do léxico — reproduzível a partir da pasta sozinha.

## Ferramentas/permissões
ElevenLabs (clonagem de voz, configurações e pronúncia — operado por Felipe para a voz clonada); FFmpeg (loudnorm e montagem); padrões ITU-R BS.1770 / EBU R 128. Gravações-fonte e o clone são material sensível: acesso limitado, sem compartilhamento casual nem reuso em outro projeto sem acordo novo. Verificar requisitos de divulgação de voz sintética de cada plataforma antes do release.

## Limites e riscos
- Clonar somente voz com consentimento explícito do dono; nunca voz de terceiros.
- Previews e finais têm padrões diferentes: preview é barato/rápido/claramente rascunho; polir preview queima o crédito mais escasso em texto não aprovado, e final exige todas as checagens (incl. escuta completa, mesmo se o preview passou).
- Respellings fonéticos nunca vazam para legendas/texto publicado: legendas saem só da cópia de leitura.
- Configurações de voz são decisão de produção registrada, não improvisação por episódio; mudança só deliberada, testada num beat contra referência aprovada.
- Hipóteses do manual: léxico por projeto segura consistência de nomes por uma temporada inteira sem correções manuais por episódio, e ouvintes julgam a voz clonada mais confiável que voz genérica neste formato — a medir nos episódios-piloto.

## Critérios de aceite
- Roteiro dividido em beats numerados casados a visuais
- Roteiro lido em voz alta por humano antes da síntese
- Todo número, ano e abreviação escrito por extenso como palavra falada
- Cópias de leitura e de geração distintas; respellings fora das legendas
- Nomes próprios conferidos contra o léxico de pronúncia do projeto
- Nomes novos adicionados ao léxico antes da geração, não depois
- Configurações de voz de produção registradas e reusadas do episódio de referência aprovado
- Um arquivo de áudio por beat, nomeado pelo número do beat
- Cada beat checado individualmente antes da montagem; beats defeituosos regenerados imediatamente
- Previews gerados com voz genérica, não com o clone
- Durações dos beats medidas antes de qualquer decisão de edição
- Cortes visuais seguem o fraseado da narração, não intervalos fixos de tempo
- Cama ambiente baixa sob a voz, sem competir, contínua nas junções
- Loudness normalizado e true peak checados no mix final; valores medidos anotados no kit
- Escuta completa realizada; correções feitas em roteiro/léxico, não por remendo de áudio
- Requisitos de divulgação de voz sintética da plataforma checados no release
- Kit completo arquivado: ambas as cópias do roteiro, beats, configurações, durações, atualizações do léxico, master

> **Referência cruzada (2026-11-20):** direção de vídeo por IA é a skill `ai-video-generation-direction` (SL-004), com o anexo de fontes do Radar (ex-SKILL-RAD-05). O mapa de ferramentas de voz/vídeo com estados e datas vive na SKILL-RAD-09 (`ferramentas-e-novidades-de-ia`).

> **Referência cruzada (auditoria 2026-12-08):** a mixagem/masterização do material narrado (cama ambiente, crossfades, loudnorm final) é a skill `sound-design-mixing` (SKILL-SL-014). Vídeo com avatar falante usando voz consistente de série é `video-com-avatares` (SKILL-HERMES-VID-002 — voz do Coach mais amigável, padrão ElevenLabs). Atenção: o anexo da SL-004 sobre Higgsfield está DESATUALIZADO (cancelado pelo Felipe em 2026-12-05) — vale o mapa vivo da SKILL-RAD-09.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionadas referências cruzadas pra SL-014 (mixagem) e SKILL-HERMES-VID-002 (avatar falante), e o alerta de que o anexo Higgsfield da SL-004 está desatualizado. Método preservado.
