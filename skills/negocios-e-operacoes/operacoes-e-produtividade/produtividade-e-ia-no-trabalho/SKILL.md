# SKILL-RAD-08 — Produtividade e IA no trabalho: operar com agentes sem perder o controle

- **ID:** SKILL-RAD-08
- **Fonte:** Radar de Criadores — biblioteca temática, capítulo 8 — Produtividade e IA no trabalho
- **Versão:** 2.0.1 (2026-11-20 — reconstruída na execução da auditoria de skills; a v1.0 era uma categoria vazia com selo de skill)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Operar o trabalho diário assistido por agentes de IA (o padrão de trabalho do Olympus) com disciplina de produção: pedido bem formado, persistência com limite, handoff de contexto limpo, observabilidade do que os agentes fazem, controle de custo e evidência do que foi entregue. O conteúdo vem de ativos **admitidos** do Radar (capítulos 1, 2, 3 e 6 da biblioteca) e das rotinas reais do Felipe já em operação — não de teoria genérica de produtividade.

## Quando usar (gatilho)
- Ao estruturar uma sessão de trabalho com agentes/subagentes (builds, pesquisas, produção de conteúdo).
- Quando um agente declara bloqueio cedo demais, perde contexto entre sessões ou entrega sem evidência.
- Ao desenhar a operação de uma frente nova (ex.: a arbitragem de agentes pessoais em Miami) e decidir o que é rotina, o que é exceção e o que exige aprovação humana.

## Quando NÃO usar

- Como método de criador pro capítulo 8 do Radar — a lacuna está registrada na própria skill: nenhum vídeo do tema foi admitido; ela se sustenta em ativos admitidos de outros capítulos e nas rotinas reais do Felipe.
- Tentando resolver bloqueio de permissão, credencial ou fato externo com repetição — a Regra das 8 Tentativas é heurística de persistência, não garantia.
- Usando produtividade como ampliação de permissão — ação irreversível, financeira, pública ou de envio externo exige aprovação explícita do Felipe.

## Entradas
- A tarefa ou frente a operar, com o resultado esperado declarado.
- As restrições vigentes (orçamento de tokens/custo, prazos, o que é irreversível e exige aprovação do Felipe).
- O estado atual do trabalho (arquivos, logs, handoffs anteriores) — nunca presumido, sempre relido.

## Saídas
- Sessão de trabalho executada com handoff gravado e estados de evidência declarados.
- Bloqueios declarados com a trilha de tentativas (passo 2), nunca como impressão.
- Itens novos admitidos no capítulo 8 da biblioteca, quando um vídeo do tema passar no filtro do Radar (fonte, "O que ensina", "Aprendizado", "Ativo extraído").

## Procedimento
1. **Repetir o pedido em 3 linhas antes de executar** (método do próprio Felipe): o que foi pedido, o que será entregue, o que está fora. Divergência aparece aqui, não na entrega.
2. **Regra das 8 tentativas** (Sabrina Ramonova, cap. 1 da biblioteca): antes de declarar uma tarefa bloqueada, esgotar variações reais de abordagem — a maioria dos "não dá" é a tentativa 2 desistindo. Registrar em que tentativa resolveu; bloqueio real se declara com a evidência das tentativas.
3. **Handoff de contexto explícito** (Ben AI, "Claude Mods", cap. 1): ao trocar de sessão/agente, gravar um handoff com estado, decisões, arquivos e próximo passo — o próximo agente lê o handoff, não a conversa inteira. (Skill irmã: `claude-handoff`.)
4. **Observabilidade de subagentes** (Ben AI, cap. 1): trabalho delegado roda com log verificável; quem delega confere o artefato produzido, não o relato do agente.
5. **Controle de custo de cache/contexto** (Ben AI, cap. 1): contextos longos têm custo crescente; compactar, apontar para arquivos em vez de colar conteúdo, e delegar exploração pesada a subagentes descartáveis.
6. **Classificador de intenção antes do agente** (Sabrina/Jev, cap. 3): em automações que respondem a terceiros, classificar a intenção (rótulo + probabilidade) com regras fixas antes de o LLM redigir — o modelo escreve, quem decide é a regra.
7. **Modos de resposta sob comando** (cap. 2): os Intelligent Shortcuts do Felipe (73 modos) governam o formato da entrega; comando explícito com "/" vale naquela resposta, o resto é inferido em silêncio.
8. **Estados de evidência em toda entrega**: solicitado / preparado / executado / verificado / pendente. Nunca reportar como feito o que só foi tentado.
9. **Fechamento diário**: o relatório das 23h (só o dia do Hermes, salvo como Google Doc) fecha o loop — o que não entrou no relatório não vira compromisso fantasma no dia seguinte.

## Critérios
- Um handoff é bom quando um agente frio continua o trabalho sem reler a conversa de origem.
- Uma declaração de bloqueio é boa quando lista as abordagens tentadas e a evidência externa do impedimento.
- Uma entrega é boa quando cada afirmação carrega seu estado de evidência (passo 8).

## Ferramentas/permissões
- Subagentes e skills da biblioteca conforme a tarefa; nenhuma ferramenta específica é exigida por esta skill.
- Ações irreversíveis, financeiras, públicas ou de envio externo exigem aprovação explícita do Felipe — produtividade não amplia permissão.

## Limites e riscos
- **Lacuna registrada (honestidade):** o capítulo 8 da biblioteca do Radar continua **sem nenhum vídeo admitido** até 2026-11-20. Esta skill foi reconstruída a partir de ativos admitidos de outros capítulos + rotinas reais do Felipe; ela NÃO inventa um "método de produtividade" de criador para este capítulo. Quando o primeiro vídeo do tema for admitido, ele entra como fonte adicional e esta skill é revisada.
- A Regra das 8 Tentativas é heurística de persistência, não garantia: bloqueio por permissão, credencial ou fato externo não se resolve com repetição.
- Nada aqui certifica capacidade; é conhecimento DOCUMENTED até ser exercitado e evidenciado em frentes reais.

## Critérios de aceite
- Positivo: sessão real (ex.: build do Zeus Proxy) executada com pedido em 3 linhas, handoff gravado e relatório de estados — verificável nos arquivos.
- Negativo: agente declara "não é possível" na 1ª–2ª tentativa sem trilha → reprovar e reaplicar o passo 2.
- Regressão: nenhum método entra nesta skill sem fonte admitida (biblioteca) ou rotina real do Felipe que o sustente.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
