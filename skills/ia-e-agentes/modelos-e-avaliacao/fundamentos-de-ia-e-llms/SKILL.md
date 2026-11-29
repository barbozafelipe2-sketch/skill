# SKILL-RAD-07 — Fundamentos de IA e LLMs: modelo mental de rede neural e mapa do pipeline de um LLM

- **ID:** SKILL-RAD-07
- **Fonte:** Radar de Criadores — biblioteca temática, capítulo 7 — Fundamentos de IA e LLMs
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacitar a raciocinar sobre qualquer LLM ou agente a partir de dois modelos mentais fundamentais: (1) a rede neural como função matemática de ativações, pesos e vieses ajustados por treinamento; e (2) o mapa do pipeline de construção de um LLM — pré-treino → tokenização → SFT → RLHF — e o que cada etapa implica na prática para desenho de prompts, contexto e verificação em agentes.

## Quando usar (gatilho)
- Ao desenhar prompts, agentes ou sistemas de contexto/verificação e precisar prever como o modelo se comporta.
- Ao diagnosticar alucinação, limite de conhecimento ou falha de raciocínio de um agente.
- Ao explicar ou decidir fundamentos técnicos do Olympus/Zeus Proxy com base conceitual sólida.

## Quando NÃO usar

- Como prescrição de código, ferramenta ou procedimento de build — é skill de fundamentos conceituais.
- Para detalhes de arquiteturas posteriores às fontes do capítulo (Karpathy, fev/2025) — fora da cobertura registrada.
- Tomando o exemplo didático (~13 mil parâmetros, grade 28×28) como escala de um LLM real.

## Entradas
nenhuma ferramenta específica — conhecimento procedimental

## Saídas
- Um modelo mental aplicável (ativações → pesos/vieses → função) para explicar o comportamento de redes neurais e LLMs.
- Um mapa do LLM (pré-treino → SFT → RLHF) com as implicações práticas de cada etapa para prompts, contexto e verificação.

## Procedimento
1. **Monte o modelo mental da rede neural:** neurônio é um número (ativação, 0 a 1); a rede é uma pilha de camadas — no exemplo de reconhecer dígitos, 784 neurônios de entrada (pixels 28×28), camadas ocultas e 10 de saída; cada conexão tem um peso e cada neurônio um viés; a rede inteira é uma única função matemática; "aprender" é ajustar ~13 mil parâmetros até a função acertar.
2. **Extraia a consequência:** não há "entendimento" — há uma função gigante de parâmetros ajustados por treinamento. Esse é o modelo mental mínimo por baixo de todo LLM e agente.
3. **Mapeie o pipeline do LLM:** pré-treino em texto da internet (o modelo vira um simulador do próximo token, com conhecimento comprimido e datado) → tokenização (a unidade que define custo e contexto) → SFT (exemplos ideais escritos por humanos criam o "assistente") → RLHF (ajuste por preferência humana).
4. **Aplique as implicações práticas ao desenho de agentes:** a janela de contexto é a memória de trabalho do modelo — fora dela, nada existe; alucinação é o simulador completando o plausível, não "mentira"; contexto externo, ferramentas e verificação são as correções de engenharia para esses limites.
5. **Use o mapa como base de decisão:** ao desenhar prompts e agentes no Zeus Proxy, trate contexto, ferramentas e verificação como componentes obrigatórios, não opcionais — são a resposta de engenharia às etapas do pipeline.

## Ferramentas/permissões
nenhuma ferramenta específica — conhecimento procedimental

## Limites e riscos
- É uma skill de fundamentos conceituais: não prescreve código, ferramenta ou procedimento de build.
- As fontes são vídeos de divulgação rigorosa (3Blue1Brown, 2017; Andrej Karpathy, fev/2025) — o capítulo os registra como base conceitual, e detalhes de arquiteturas posteriores ao vídeo de Karpathy não estão cobertos.
- O exemplo numérico (~13 mil parâmetros, grade 28×28) é o do exemplo didático de dígitos, não a escala de um LLM real.

## Critérios de aceite
- Quem aplica a skill explica, sem consultar o capítulo: o que é ativação, peso e viés; por que "aprender" é ajuste de parâmetros; e o que pré-treino, SFT e RLHF produzem.
- Um problema de agente (alucinação, esquecimento, custo) é corretamente atribuído à etapa/mecanismo correspondente do mapa — e a correção proposta é contexto externo, ferramenta ou verificação.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
