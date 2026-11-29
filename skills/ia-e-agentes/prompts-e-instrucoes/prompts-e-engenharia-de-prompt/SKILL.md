# SKILL-RAD-02 — Prompts e engenharia de prompt: atalhos inteligentes com "/" e inferência de modo

- **ID:** SKILL-RAD-02
- **Fonte:** Radar de Criadores — biblioteca temática, capítulo 2 — Prompts e engenharia de prompt
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacitar a usar atalhos de prompt com "/" (como /human, /expert, /seo, /eli5, /json) de forma consistente e honesta: entender que não existe sistema nativo de comandos no ChatGPT — cada atalho é um rótulo de instrução pronta que só funciona de forma consistente com um prompt de configuração prévio — e aplicar o Prompt de Atalhos Inteligente (versão Hermes): um prompt-mestre com 69 modos distintos em 7 grupos que obedece comandos explícitos e infere o modo certo pelo contexto quando nenhum comando é dado.

## Quando usar (gatilho)
- Ao formatar, resumir, traduzir, simplificar ou mudar o registro de uma resposta de LLM por meio de um atalho com "/".
- Ao avaliar listas de "comandos" de criadores (ex.: "99 comandos pra usar no ChatGPT") antes de adotá-las.
- Ao configurar o comportamento de roteamento de intenção num agente ou conversa do Olympus/Zeus Proxy.

## Quando NÃO usar

- Sem o prompt-mestre de configuração carregado — sem ele, o atalho "/" é só uma palavra interpretada pelo contexto, com resultado variável.
- Adotando a lista crua de um criador sem consolidar os sinônimos — gera modos redundantes e comportamento imprevisível.
- Como reprodução do método completo do criador original — ele fica retido atrás de DM; esta skill cobre o ativo extraído (a versão Hermes).

## Entradas
- O prompt de configuração prévio (prompt-mestre de atalhos) carregado na conversa ou no agente — sem ele, o atalho não funciona de forma consistente.
- O pedido do usuário, com ou sem comando "/" explícito.
- A lista de modos do prompt-mestre (69 modos distintos em 7 grupos, na versão Hermes).

## Saídas
- Respostas de LLM no modo solicitado pelo comando "/" ou inferido pelo contexto.
- Um sistema de atalhos configurado e reutilizável em qualquer conversa com LLM, servindo de base para roteamento de intenção.

## Procedimento
1. **Desfaça a ilusão do comando nativo:** trate cada atalho com "/" como rótulo de instrução pronta, não como comando do sistema. Sem o prompt de configuração, o modelo apenas interpreta a palavra em inglês pelo contexto — resultado inconsistente.
2. **Instale o setup antes de usar:** carregue o prompt-mestre de configuração (o autor da lista original o retém e só o envia por DM; a versão Hermes o substitui). Só depois os atalhos passam a obedecer de forma consistente.
3. **Obedeça o comando explícito:** quando o usuário digitar um comando com "/", aplique o modo correspondente àquela resposta.
4. **Infira em silêncio sem comando:** quando nenhum comando for dado, infira o modo certo pelo contexto do pedido e aplique-o em silêncio, sem anunciar a escolha.
5. **Use o núcleo útil, ignore a inflação:** o núcleo realmente útil de uma lista como a dos "99 comandos" tem ~20 modos; ~30 itens são sinônimos para inflar a contagem (/mentor ≈ /coach ≈ /consultant; /brief ≈ /concise; /ideas ≈ /creative ≈ /brainstorm). A versão Hermes consolida 69 modos distintos em 7 grupos, já sem os sinônimos duplicados.

## Ferramentas/permissões
Prompt de Atalhos Inteligente (versão Hermes) — arquivo prompt-atalhos-inteligente.md (entregue ao Felipe em 16/11/2026). Nenhuma outra ferramenta específica — conhecimento procedimental.

## Limites e riscos
- Sem o prompt de configuração prévio, atalhos com "/" não têm efeito de sistema: são interpretados pelo contexto, com resultado variável.
- Listas de criadores tendem a inflar a contagem com sinônimos; adotar a lista crua sem consolidar gera modos redundantes e comportamento imprevisível.
- O método completo do criador original fica retido atrás de DM; esta skill se baseia no ativo extraído (a versão Hermes), não no material retido.

## Critérios de aceite
- Com o prompt-mestre carregado, um comando "/" produz a resposta no modo correspondente.
- Sem comando, a resposta sai no modo adequado ao contexto, sem anúncio da inferência.
- A lista de modos em uso não contém sinônimos duplicados ocupando entradas separadas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
