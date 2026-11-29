# SKILL-RAD-09 — Ferramentas e novidades de IA: triagem, verificação e mapa vivo de ferramentas

- **ID:** SKILL-RAD-09
- **Fonte:** Radar de Criadores — biblioteca temática, capítulo 9 — Ferramentas e novidades de IA
- **Versão:** 2.0.1 (2026-11-20 — reconstruída na execução da auditoria de skills; a v1.0 era uma categoria vazia com selo de skill)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Transformar o fluxo contínuo de "ferramenta nova de IA" (reels, carrosséis, lançamentos) em decisão verificada: o que é ferramenta real, o que é funil, o que entra no mapa de ferramentas do Felipe e o que é descartado — com a mesma disciplina das análises #1–#98 que o Hermes já faz. Inclui o **mapa de ferramentas verificado** dele (com datas), que é o ativo vivo desta skill.

## Quando usar (gatilho)
- Felipe manda um link/post sobre uma ferramenta ou "novidade" de IA.
- Uma frente precisa escolher ferramenta (vídeo, voz, automação, agentes) e há uma candidata nova no ar.
- Revisão periódica do mapa: ferramenta morta, preço mudado ou substituta melhor.

## Quando NÃO usar

- Para recomendar ferramenta só pela alegação do post — sem fonte primária aberta e citada, é HYPOTHESIS, nunca fato.
- Para manter ferramenta morta no mapa (precedente: Sora) ou linha sem data de verificação — linha sem data é tratada como não verificada.
- Para comprar, cadastrar ou instalar ferramenta sem aprovação do Felipe.
- Quando o item cai em padrão de funil do Capítulo 0 — vai pra `rejeitados.md` com o motivo, sem gastar build.

## Entradas
- O post/vídeo/release a avaliar (link ou arquivo).
- A frente e o uso pretendido (sem uso pretendido, novidade é ruído por definição).
- O mapa atual de ferramentas (abaixo) para checar duplicidade/substituição.

## Saídas
- Veredito classificado (passo 4) com evidência citada, entregue na conversa.
- Mapa de ferramentas atualizado com data, ou item novo na biblioteca/`rejeitados.md`.

## Procedimento
1. **Separar alegação de demonstração**: o que o post MOSTRA funcionando × o que ele só AFIRMA. Métrica de vaidade (seguidores sem engajamento) é sinal de alerta, não de autoridade.
2. **Checar a fonte primária**: repo oficial no GitHub (estrelas, licença, atividade, README), doc oficial ou site do fornecedor. Alegação sem fonte primária = HYPOTHESIS, nunca fato.
3. **Aplicar os padrões de funil do Capítulo 0** da biblioteca (os 9 padrões: renda sem prova, DM-gating, template reciclado, "notícia vendida como método" etc.). Caiu em padrão de funil → `rejeitados.md` com o motivo, sem gastar build.
4. **Veredito em 4 classes**: (a) método/ferramenta real e aplicável; (b) real, mas uso errado ou commodity; (c) mock-up/staged (demonstração montada); (d) funil/venda de sistema. Registrar o veredito com a evidência (o que foi aberto e lido).
5. **Teste antes de adotar**: ferramenta aprovada na triagem só entra no mapa após um teste hands-on mínimo na frente real (ex.: 1 vídeo curto, 1 automação) — triagem não é adoção.
6. **Atualizar o mapa** (abaixo) com data de verificação e status; ferramenta morta sai do mapa na hora (precedente: Sora).
7. **Destino do aprendizado**: item admitido entra na biblioteca (capítulo 9 ou o capítulo do tema) no formato padrão; se virar capacidade reutilizável, segue para a fábrica de skills do Radar.

## Mapa de ferramentas verificado do Felipe (estado em 2026-11-20)
| Ferramenta | Papel | Estado verificado |
|---|---|---|
| HeyGen | Apresentador/avatar dos canais | Decisão dele (2026-11-17): Avatar V p/ Shorts e aberturas, Avatar III p/ narração longa, mesmo Digital Twin; Creator US$29/mês (~12,5 min de V, ~150 min de III) |
| Kling 3.0 | Cinema — cenas realistas em clipes de 3–15s | Decisão dele (2026-11-17) |
| ElevenLabs | Voz clonada dele (Blue Blood), voz/música/dublagem | Ele gera os MP3 e envia; não conectado ao Hermes |
| Retell AI | Agente de voz p/ a oferta de Miami | Candidato de fase 2 (pré-flight do Zeus: pilotar ElevenLabs antes de comprar Retell) |
| Higgsfield | Geração de vídeo via MCP dentro do Claude | Ativo admitido do Radar (SKILL-RAD-05); presets de plataforma envelhecem — re-verificar antes de usar |
| YouTube Agent Skill (GitHub, MIT) | Automação de canal | Repo real verificado (análise #77); recomendado p/ Blue Blood, sem passar pelo DM-gate do autor |
| Camofox Browser | Browser anti-detecção p/ agentes | Repo real verificado (análise #98, ~12,4K★, MIT); alegações de detecção sem benchmark público; risco de ToS é do usuário |
| HyperFrames | Editor de vídeo open-source | Potencial p/ os canais (análise #98); **sem teste hands-on ainda** — ver skill `hyperframes` |
| Handy | Ditado por voz open-source | Real e funcional (análise do Radar) |
| Sora | — | **MORTO**: app encerrado em 2026-04-26, API fechada em 2026-09-24. Não recomendar. |

## Ferramentas/permissões
- Busca web, leitura de repos/docs oficiais e os CLIs de Instagram/Threads para ler o post de origem.
- Nenhuma compra, cadastro ou instalação de ferramenta sem aprovação do Felipe.

## Limites e riscos
- **Lacuna registrada (honestidade):** o capítulo 9 da biblioteca continua **sem vídeos admitidos** até 2026-11-20; esta skill se sustenta na prática verificada das análises do Radar e nas decisões de ferramenta do próprio Felipe — não num método de criador para este capítulo.
- Preço e disponibilidade de ferramenta de IA mudam rápido: qualquer linha do mapa vale com a data ao lado; antes de uma decisão de gasto, re-verificar na fonte oficial.
- Estrelas de GitHub medem popularidade, não qualidade nem segurança; código de repo indicado por criador só se instala após leitura (precedente: "Máquina de VSL", análise #87 — não instalar no escuro).

## Critérios de aceite
- Positivo: ferramenta nova triada ponta a ponta (post → fonte primária → veredito → mapa/biblioteca) com evidência reproduzível.
- Negativo: recomendar ferramenta só pela alegação do post, ou manter ferramenta morta no mapa → reprovar.
- Regressão: o mapa nunca perde as datas de verificação; linha sem data é tratada como não verificada.

## Critérios
- Veredito bom = classe + evidência primária aberta e citada (repo, doc, teste).
- Adoção boa = teste hands-on na frente real registrado, não opinião de post.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
