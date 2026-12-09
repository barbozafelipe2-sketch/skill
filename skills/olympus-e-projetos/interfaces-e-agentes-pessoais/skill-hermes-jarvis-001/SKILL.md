# SKILL-HERMES-JARVIS-001 — Jarvis Pessoal por Agentes: Síntese, Manual e Aplicações

## FICHA DA SKILL (SKILL MODE — Protocolo Universal Knowledge & Skills v1.0)

- **ID:** SKILL-HERMES-JARVIS-001
- **Versão:** 1.0.1 (2026-11-19; auditoria 2026-12-03)
- **Autor:** Hermes (Muse), por encomenda de Zeus/Felipe
- **Status:** **DOCUMENTED** — síntese e manual documentados a partir dos repositórios-fonte (relatório completo: `relatorio-jarvis-github-2026-11-19.md`). Só vira TESTED depois que um Jarvis mínimo construído sob esta skill passar no teste oficial (Parte 6) com evidência. Não afirmar capacidade certificada antes disso.
- **Tipo:** Procedimento + arquitetura de referência — ensina um agente a projetar, construir e operar um assistente pessoal por voz ("Jarvis") coerente, aproveitando o melhor dos projetos open source avaliados, **com todas as divergências entre eles resolvidas em decisão única**.
- **Fontes:** open-jarvis/OpenJarvis (Stanford), isair/jarvis, ethanplusai/jarvis, Priler/jarvis, sukeesh/Jarvis, microsoft/JARVIS (HuggingGPT) — fichas, arquiteturas e instruções no relatório anexo.

### Quando usar / quando NÃO usar
- **Usar:** ao projetar, construir, expandir ou auditar um assistente pessoal por voz/agentes do Felipe (ou de cliente dele) — antes de escolher arquitetura, stack de voz ou regras de segurança.
- **NÃO usar:** para operar um Jarvis já construído no dia a dia (isso é uso do sistema, não desta skill); para assistente puramente textual sem voz/agentes (arquitetura maior que o problema); nem como atalho para prometer autonomia — as leis da Parte 3 valem integralmente.
- **Nota de fonte:** o relatório completo citado na ficha está em `~/workspace/your_files/relatorio-jarvis-github-2026-11-19.md` (fora da pasta desta skill; caminho conferido em 2026-12-03).

### Entradas
1. A máquina-alvo (sistema, hardware, GPU/RAM) e o sistema operacional principal.
2. As contas/assinaturas disponíveis (ex.: assinatura de agente de código, chaves de voz) — segredos só em variáveis de ambiente, nunca em arquivos do projeto.
3. As regras do dono: o que o Jarvis pode fazer sozinho, o que exige aprovação, o que nunca faz (Parte 3).
4. Os canais de entrada/saída desejados (voz ambiente, push-to-talk, chat, notificações).

### Saídas
1. Um Jarvis operante nas fases entregues do manual (Parte 4), com registro de execução auditável.
2. Briefings e avisos **somente com fontes verificadas** (Parte 1, camada 9).
3. Relatório de estado honesto: o que está IMPLEMENTED, o que é ilustrativo, o que falta — nos estados do protocolo.

### Ferramentas (conforme disponibilidade)
- STT local (faster-whisper/Whisper, Vosk), TTS local (Piper) e/ou premium (Fish Audio/ElevenLabs), LLM local (Ollama ou servidor compatível OpenAI), cérebro de fronteira via assinatura do dono, MCP para ferramentas, SQLite para registros, Markdown para memória, Three.js/WebGL para a interface (via SKILL-HERMES-UI-001).

### Permissões e limites
- Ação irreversível, financeira, pública ou externa: só com aprovação explícita do dono, por turno (Parte 3).
- Sem app mobile nesta arquitetura (desktop); voz premium em nuvem é opcional e paga à parte.
- Licenças das fontes são das fontes: OpenJarvis é Apache-2.0; isair e ethanplusai são **grátis para uso pessoal, comerciais sob licença dos autores**; Priler é CC BY-NC-SA. Esta skill é uma síntese original de arquitetura e procedimento — não redistribui código deles.

### Critérios de sucesso
1. Loop de voz completo (acorda → ouve → entende → age ou responde → fala) com latência aceitável na máquina-alvo, medido e registrado.
2. Toda execução chega a estado terminal e está registrada (prompt, custo/tempo, resultado) — zero "running" eterno.
3. Nenhuma ação executada a partir de conteúdo lido (web, tela, arquivo, outra sessão) sem um turno novo iniciado pela voz/texto do dono (taint gate).
4. Briefing matinal com 100% dos itens rastreáveis a uma fonte consultada na hora — zero item de memória ou "ouvi dizer".
5. Memória legível e editável pelo dono (Markdown), com redação de sensíveis aplicada antes de qualquer salvamento.
6. Limites declarados por escrito e visíveis: o que é local, o que vai pra nuvem, o que custa.

### Teste oficial da skill
Construir as Fases 0–2 do manual (Parte 4) numa máquina real do dono e demonstrar: (a) 10 comandos de voz seguidos sem falha de loop; (b) um comando determinístico executado sem LLM; (c) uma tarefa delegada ao cérebro com spec registrada e estado terminal no registro; (d) o taint gate recusando uma ação pedida por texto de uma página lida. Evidências anexadas a esta ficha → status TESTED.

---

# PARTE 1 — A ARQUITETURA ÚNICA (10 CAMADAS)

O Jarvis desta skill é um sistema em camadas, cada uma com uma responsabilidade e uma origem declarada:

1. **Sempre-pronto** *(de Priler + isair)* — wake word local ("Jarvis") e captura contínua com transcrição rolante curta e descartável, pra entrar na conversa com contexto ("Jarvis, o que você acha?" entende do que se falava). Nada dessa transcrição ambiente é salvo sem passar pela camada 5.
2. **STT local** *(de isair/Priler)* — faster-whisper rodando na máquina. A voz do dono não sai do dispositivo pra virar texto.
3. **Roteador rápido** *(de sukeesh + OpenJarvis)* — intenções simples e frequentes (horas, clima, abrir app, timers, comandos de mídia, status) são **determinísticas**: executam na hora, sem LLM, sem custo, sem latência de modelo. Só o que o roteador não reconhece sobe pro cérebro.
4. **Cérebro** *(de ethanplusai + OpenJarvis)* — um processo persistente de agente de fronteira rodando na **assinatura do dono** (não em chave de API avulsa), que conversa, planeja e delega. Modelo local (Ollama) é o fallback e o atendente de pedidos simples fora do roteador. A resposta é fatiada em frases: a primeira é falada enquanto o resto ainda é gerado.
5. **Memória** *(de isair + ethanplusai + OpenJarvis)* — três registros distintos: (a) **memória durável em Markdown** (um fato por arquivo, índice sempre visível ao cérebro; o dono lê e edita em qualquer editor); (b) **diário** do dia (conversas e eventos), que só recebe conteúdo **depois da redação automática de sensíveis**; (c) **traces de execução** estruturados (camada 7), que alimentam avaliação e melhoria — nunca misturar os três.
6. **Ferramentas e skills** *(de OpenJarvis + microsoft/JARVIS + isair)* — capacidades são ferramentas registradas num **catálogo com allowlist explícita**; skills (procedimentos ensinados) são ferramentas descobertas sob demanda, no padrão aberto agentskills.io. O cérebro age como controlador: decompõe o pedido e escolhe a ferramenta/modelo certo pra cada subtarefa. Integrações externas entram via MCP, uma a uma, com permissão revisada.
7. **Execução registrada** *(de ethanplusai)* — trabalho de verdade roda pelo pipeline **spec → plano → execução**: a spec é escrita em disco e aprovada pelo dono (por voz, seção a seção, ou na tela) antes de qualquer processo nascer; o plano é revisado contra a spec; a execução marca progresso em itens verificáveis. Duas invariantes: **toda execução chega a estado terminal** (succeeded/failed/timed_out/cancelled) e **toda transição é gravada no registro (SQLite) antes de virar notificação**. Progresso se lê do registro, nunca de impressão.
8. **Supervisão** *(de ethanplusai)* — um vigia observa as sessões de agentes e trabalhos em curso na máquina: o que **trava esperando o dono** é anunciado na hora, em voz alta, citando a pergunta exata que travou; o que apenas termina é resumido em lote, numa frase, na próxima pausa; sem ninguém ouvindo, vira notificação do sistema. Interrupção é recurso escasso: só o bloqueante interrompe.
9. **Briefing verificado** *(de OpenJarvis, corrigido pela lição do Olympus)* — o briefing (matinal ou sob demanda) é montado **apenas de fontes consultadas na hora** (email, agenda, clima, notícias, estado dos projetos), cada item com sua fonte; item sem fonte não entra. "Melhorias feitas durante a noite" só são relatadas com a evidência (o que mudou, onde, com que teste) — claim de autoaperfeiçoamento sem obra auditável é proibido nesta skill. É a Auditoria Cruzada aplicada ao próprio Jarvis.
10. **Interface** *(de ethanplusai + isair, sob a SKILL-HERMES-UI-001)* — um orbe de partículas renderizado ao vivo (Three.js/WebGL) como presença ambiente: pulsa com a fala, muda de estado de forma legível (ouvindo, pensando, trabalhando, esperando você, erro). Regras da skill de UI valem aqui: liquid glass, anel 100% estático, estados reais ligados às camadas 7–8 — o orbe mostra o estado do sistema, não uma animação decorativa.

# PARTE 2 — DIVERGÊNCIAS RESOLVIDAS (DECISÃO ÚNICA)

Os projetos-fonte divergem em pontos estruturais. Esta skill decide cada um, uma vez, com justificativa — implementações futuras não reabrem a discussão sem motivo novo registrado.

| # | Divergência | Decisão | Justificativa |
|---|---|---|---|
| 1 | Cérebro local (OpenJarvis/isair) × nuvem (ethanplusai) | **Híbrido em camadas:** roteador local e determinístico primeiro; modelo local pros simples; cérebro de fronteira (assinatura) pro que exige raciocínio/execução | A pesquisa do OpenJarvis mostra o local resolvendo a maioria dos turnos simples; o cérebro de fronteira é o que executa trabalho real. Camada certa pra cada custo. |
| 2 | STT: Whisper local × Web Speech do navegador (ethanplusai) | **Whisper local** como padrão; Web Speech só como fallback zero-instalação | Privacidade (a voz não sai da máquina), independência de navegador e de nuvem. O preço é exigir download de modelo — aceito e declarado. |
| 3 | TTS: Piper local (isair) × Fish Audio nuvem (ethanplusai) | **Piper/local por padrão**; voz premium em nuvem como opção explícita e paga do dono | Custo zero e privacidade no padrão; qualidade de voz é preferência, não arquitetura. Trocar a voz não muda nenhuma outra camada. |
| 4 | Memória: grafo+diário (isair) × Markdown puro (ethanplusai) × traces (OpenJarvis) | **Os três, separados:** Markdown = memória durável (fonte da verdade); diário = registro do dia com redação; traces = registro de execução | Cada formato é o melhor no seu papel. A divergência era falsa: eles nunca foram substitutos, eram camadas diferentes com o mesmo nome. |
| 5 | Execução: presets prontos (OpenJarvis) × pipeline com spec (ethanplusai) × comandos (sukeesh) | **Comandos** pro simples (camada 3); **presets** como receitas de briefing/monitoramento; **pipeline spec→plano→execução** pra todo trabalho com consequência | Simplicidade onde é seguro, cerimônia onde há risco. Preset é atalho de configuração, não modo de execução. |
| 6 | Produto pronto (isair) × framework (OpenJarvis) × camada sobre agente (ethanplusai) | **Construir sobre o framework, mirar a experiência do produto, plugar no agente que o dono já usa** | Framework dá base e avaliação; produto dá a régua de experiência; o agente existente (assinatura do dono) dá o cérebro sem custo novo de API. |
| 7 | Interface: face ambiente (isair) × orbe de partículas (ethanplusai) | **Orbe** (SKILL-HERMES-UI-001), com estados ligados ao sistema real | O orbe carrega estado (pulso = fala, cor = estado) sem fingir um rosto; a face promete uma presença que o sistema não tem. |
| 8 | "Aprender sozinho": loop de traces (OpenJarvis) × narrativa de autoaperfeiçoamento (reels) | **Melhoria só via traces avaliados:** skill nova ou ajustada entra com benchmark antes/depois e aprovação do dono | É a regra da Auditoria Cruzada: melhoria é obra auditável (diff + teste), nunca frase do próprio sistema sobre si. |

# PARTE 3 — SEGURANÇA (LEIS, NÃO SUGESTÕES)

1. **Taint gate** *(de ethanplusai)*: conteúdo que o Jarvis lê (página web, tela, arquivo, saída de outra sessão, mensagem de terceiro) é **não-confiável**. Qualquer turno que consumiu conteúdo não-confiável perde acesso a todas as ferramentas de ação pelo resto do turno. Ferramenta de ação só roda em turno que **começou** com a voz ou o texto do dono. Limite declarado: o gate bloqueia a ação direta, não a persuasão — por isso a regra é pedir de novo, com as palavras do dono, em turno limpo.
2. **Scrub de segredos** *(de ethanplusai)*: processos filhos nascem com ambiente limpo de chaves (`ANTHROPIC_*`, `*_API_KEY` e afins fora do caminho de voz/execução, salvo a ferramenta que as exige). Segredo vive em variável de ambiente/cofre, nunca em arquivo do projeto, spec ou memória.
3. **Redação antes de salvar** *(de isair)*: dados sensíveis (documentos, endereços, valores, credenciais mencionadas) são redigidos antes de entrar em diário, memória ou contexto de modelo externo. O dono pode ver o que foi redigido.
4. **Gates humanos**: enviar mensagem, publicar, pagar, apagar, ou agir em nome do dono fora da máquina local exige aprovação explícita **naquele turno**. Aprovação passada não vira permissão permanente.
5. **Privilégio declarado**: o que roda na máquina do dono roda com os privilégios dele. A skill exige a lista escrita do que o Jarvis pode executar sozinho (allowlist da camada 6) — fora da lista, ele propõe e espera.
6. **Registro antes de relato**: nada é anunciado como feito antes de estar gravado no registro de execução com estado terminal (camada 7). "Acho que rodou" não existe.

# PARTE 4 — MANUAL DE CONSTRUÇÃO (FASES)

Cada fase tem entregável e teste. Não pule fases: cada uma é o chão da próxima.

**Fase 0 — Base e voz local.** Instale STT (faster-whisper) e TTS (Piper) locais; monte o loop mínimo: wake word ou push-to-talk → transcreve → ecoa de volta falado. *Teste:* 10 frases ditadas, ≥9 transcrições utilizáveis, latência medida e anotada. *Origem:* Priler/isair.

**Fase 1 — Roteador e comandos.** Implemente o roteador determinístico com os 15–20 comandos mais frequentes do dono (hora, clima, abrir apps/sites, timers, mídia, status do sistema) + a resposta "não sei fazer isso ainda" honesta. *Teste:* cada comando executa sem chamar LLM (log prova). *Origem:* sukeesh/OpenJarvis.

**Fase 2 — Cérebro e conversa.** Conecte o cérebro persistente (assinatura do dono; fallback local via Ollama), com fatiamento de frases pro TTS e memória de conversa da sessão. Persona em arquivo editável (quem ele é, como fala, como chama o dono). *Teste:* conversa de 10 turnos com contexto (ele lembra o assunto), e o fallback local responde com a nuvem desligada. *Origem:* ethanplusai/OpenJarvis.

**Fase 3 — Memória com redação.** Ligue os três registros da camada 5: memória Markdown (fato por arquivo + índice), diário com redação automática, e a consulta ("o que você sabe sobre X?"). *Teste:* dite um fato com um dado sensível no meio; o fato entra, o sensível é redigido, e o dono encontra os dois comportamentos no arquivo. *Origem:* isair/ethanplusai.

**Fase 4 — Ferramentas e execução registrada.** Registre as ferramentas no catálogo (allowlist), ligue o pipeline spec→plano→execução com o registro SQLite e as duas invariantes da camada 7, e o taint gate da Parte 3. *Teste:* o teste (d) do teste oficial — uma "ordem" escondida numa página lida é recusada; uma tarefa real completa com spec, plano marcado e estado terminal no registro. *Origem:* ethanplusai/OpenJarvis/microsoft (padrão controlador→ferramenta).

**Fase 5 — Supervisão e briefing.** Ligue o vigia de sessões/trabalhos (camada 8) com a política de interrupção, e o briefing verificado (camada 9) com as fontes do dono (email, agenda, clima, projetos). *Teste:* trave uma sessão de propósito — o aviso sai em voz alta citando a pergunta exata; gere o briefing e confira item a item contra as fontes. *Origem:* ethanplusai/OpenJarvis + regra de verificação do Olympus.

**Fase 6 — Interface e presença.** Embuta o orbe WebGL (SKILL-HERMES-UI-001) ligado aos estados reais (ouvindo/pensando/trabalhando/esperando/erro) e o painel de runs/sessões. *Teste:* o QC da skill de UI (3 larguras, score ≥90%) + cada estado do orbe provocado de verdade a partir do sistema. *Origem:* ethanplusai/isair sob a SKILL-HERMES-UI-001.

# PARTE 5 — APLICAÇÕES REAIS (MAPEADAS PRO DONO DESTA SKILL)

1. **A voz do Conselho (Zeus Proxy).** O Jarvis desta skill é a camada de voz e presença do Olympus: Felipe fala com o Hermes (e, pelo roteador, com o Conselho), ouve o briefing e aprova specs por voz — o Console do Conselho (interface da Fase 6) mostra os 8 agentes com os estados reais das camadas 7–8. Substitui: abrir chat e digitar pra saber status.
2. **Babá das sessões de agentes.** Hoje o gargalo do fluxo do Felipe é sessão de agente travada esperando decisão. A camada 8 transforma isso em aviso falado imediato com a pergunta exata — o mesmo papel do ethanplusai/jarvis, aplicado às sessões dele (Claude Code e demais agentes da máquina).
3. **Briefing matinal em voz alta, sem notícia falsa.** A versão auditada do morning-digest: agenda do dia, emails que importam, clima de Miami, situação do Flamengo e as pendências "Waiting on Felipe" do Olympus — cada item com fonte consultada na hora. É o check das 9h atual, falado, com a regra que faltou no Jarvis do reel: nada entra sem origem.
4. **Ditado e comando local privado no desktop.** Pra comandos longos e rascunhos por voz no computador (o uso que o Handy faz pela metade): ditado com Whisper local + o roteador executando o comando, sem áudio sair da máquina. Complementa o celular — não compete com ele.
5. **Mordomo da casa e do trabalho (via MCP, Fase 4+).** Com as integrações ligadas uma a uma e sob os gates da Parte 3: luzes/câmeras da casa, status do restaurante (Hiro) em fontes reais, e o monitor agendado de prazos (domínios, créditos, vencimentos) que hoje vive em crons — anunciado por voz quando bloqueia, resumido em lote quando está tudo bem.

# PARTE 6 — LIMITES DECLARADOS

- **Desktop apenas.** Nenhuma das fontes resolve mobile bem; no celular, o Jarvis do dono continua sendo o assistente que ele já usa por chat/voz.
- **Hardware manda.** STT/LLM locais degradam em máquina fraca; a skill exige medir e registrar a latência da Fase 0 antes de prometer experiência.
- **Voz premium custa.** Fish Audio/ElevenLabs são pagos e em nuvem; o padrão local (Piper) é mais robótico — troca declarada, escolha do dono.
- **Confiança tem teto.** O taint gate não apaga sugestões plantadas no contexto (Parte 3, lei 1) — a defesa final é o dono pedir de novo, em turno limpo.
- **Nada aqui é o Jarvis do filme.** Sem autoaperfeiçoamento autônomo, sem iniciativa fora das regras, sem ação sem registro. Quem prometer mais que isso está vendendo o reel, não o sistema.

---
_Fim da SKILL-HERMES-JARVIS-001 v1.0 — status DOCUMENTED. Fontes e evidências: relatório `relatorio-jarvis-github-2026-11-19.md` e os repositórios citados, conferidos em 19/11/2026. Para virar TESTED: executar o teste oficial da ficha e anexar as evidências._

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 10: adicionados Quando usar / Quando NÃO usar à ficha (Entradas, Saídas, Ferramentas, Permissões, Critérios e Teste oficial já estavam completos) e esclarecido o caminho real do relatório-fonte (`~/workspace/your_files/`, fora da pasta da skill). Versão 1.0 → 1.0.1. Nenhuma promoção a TESTED.
