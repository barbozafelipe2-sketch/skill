# SKILL-SL-001 — Prompt Engineering

- **ID:** SKILL-SL-001
- **Fonte:** Skills Library (Hermes) — manual local `Prompt Engineering`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a escrever instruções/prompts que sobrevivem ao contato com um sistema capaz mas literal, tornando a saída previsível, auditável e reutilizável entre sessões e modelos — para direção de imagem/vídeo, skills/instruções de sistema, roteiros de narração e templates recorrentes.

## Quando usar (gatilho)
- Ao criar ou corrigir um prompt para geração de imagem, vídeo, texto ou roteiro (ex.: cena que saiu com era errada, como porto de 1599 em vez de Santarém futurista em 2193).
- Ao transformar uma tarefa recorrente delegada mais de duas vezes em template testado.
- Quando uma saída falhou por especificação ambígua, restrição ausente ou exemplo contraditório.
- Ao estruturar skills, instruções de sistema ou roteiros que uma voz clonada lerá.

## Quando NÃO usar

- Como substituto de pesquisa ou verificação de fatos — prompting não é pesquisa; sem regra de fallback, o modelo preenche lacunas com invenções plausíveis.
- Para dispensar a auditoria humana em trabalho publicável — a auto-checagem do modelo é filtro, não garantia.
- Confiando em flourish de persona ("you are a world-class expert") ou "frases mágicas" no lugar de especificação — o efeito é inconsistente e não substitui especificação.
- Reusando sem re-auditar um prompt ajustado a outro modelo/versão — prompts podem não transferir; re-auditar após troca de modelo.

## Entradas
- Deliverable definido em uma frase: formato, tamanho/duração, audiência, idioma e o que é "pronto".
- Pack de contexto relevante: fatos que o modelo não pode saber (cânone, audiência, restrições, dados do produto/capítulo).
- Restrições duras (cânone, conteúdo proibido, grafias exatas, números que não mudam) separadas de preferências suaves.
- Um exemplo real aprovado de saída anterior, quando existir.
- Modos de falha conhecidos de execuções anteriores.

## Saídas
- Prompt estruturado em blocos (CONTEXT/CONSTRAINTS/TASK/OUTPUT FORMAT/EXAMPLE/DO NOT) pronto para execução.
- Saída gerada auditada pass/fail por restrição.
- Prompt vencedor arquivado e versionado, com changelog, reutilizável como template.

## Procedimento
1. Defina o deliverable em uma frase (formato, tamanho, audiência, idioma, "done"). Decida se é one-off (prompt enxuto, mas com tamanho/formato) ou template reutilizável (estrutura completa agora). Verifique: outra pessoa saberia, só por essa frase, se a saída passou?
2. Liste as restrições duras em bloco próprio rotulado como não-negociável, separadas das preferências suaves. Para cada restrição numérica, declare se é exata, máximo ou faixa.
3. Monte o pack de contexto — só fatos necessários a esta tarefa, ordenados do mais autoritativo ao menos (fonte aprovada, depois resumos, depois background), com data/versão de fatos sensíveis ao tempo. Remova qualquer fato cuja remoção não muda decisão.
4. Escreva o bloco de instrução com verbos imperativos, passos ordenados e formato de saída explícito com nomes de campos. Numere passos quando a ordem importa; declare dependências. Decida se o raciocínio deve ser mostrado, oculto ou em seção separada (em auditorias, peça justificativa breve por julgamento).
5. Adicione um exemplo trabalhado — de preferência saída real aprovada — anotado com o porquê de passar (qual restrição cada parte satisfaz). Se não houver exemplo aprovado, marque a primeira saída bem-sucedida como candidata e promova só após aprovação humana.
6. Nomeie os modos de falha conhecidos como proibições, cada uma com sua contraparte positiva quando possível (ex.: "não adicione texto dentro da imagem; deixe espaço limpo embaixo para texto de layout").
7. Inclua no prompt a etapa de verificação: o modelo confere a si mesmo contra a lista de restrições antes de finalizar e lista qualquer restrição que não conseguiu satisfazer. Especifique também o comportamento fallback para informação ausente, contraditória ou fora de escopo (perguntar, sinalizar a lacuna, placeholder ou parar).
8. Rode uma vez e audite contra checklist, mecanicamente: pass/fail por restrição, não impressão geral. Falhas repetidas na mesma linha indicam defeito do prompt; falhas dispersas indicam dificuldade da tarefa ou lacunas de contexto.
9. Corrija o prompt, não só a saída: se o modelo errou algo que o prompt permitia, corrija o prompt e rode de novo, mudando uma cláusula por vez e anotando a mudança.
10. Arquive o prompt vencedor com nome da tarefa, data, notas sobre para que serve cada restrição e uma linha de changelog por revisão (data, o que mudou, qual falha motivou).

## Ferramentas/permissões
nenhuma ferramenta específica — conhecimento procedimental

## Limites e riscos
- Auto-checagem do modelo é filtro, não garantia; auditoria humana continua obrigatória para trabalho publicável.
- Prompting não é pesquisa: fatos devem ser verificados contra fontes separadamente; sem regra de fallback, o modelo preenche lacunas com invenções plausíveis.
- Flourishes de persona ("you are a world-class expert") e "frases mágicas" têm efeito inconsistente e não substituem especificação.
- Prompts ajustados a um modelo/versão podem não transferir; re-auditar após troca de modelo. Contextos longos podem empurrar instruções iniciais para fora da atenção — repetir as 2–3 restrições críticas no fim.

## Critérios de aceite
- Deliverable definido em uma frase (formato + tamanho + audiência)
- Bloco de cânone/dados exatos separado das instruções
- Restrições duras separadas de preferências suaves
- Um exemplo real aprovado anexado, com notas de por que passa
- Modos de falha da última execução nomeados explicitamente
- Comportamento fallback especificado para informação ausente/contraditória
- Formato de saída auditável (campos, contagens, headings)
- Etapa de auto-checagem incluída para saída de alto risco/publicável
- Auditoria humana feita pass/fail por restrição, não por impressão geral
- Prompt salvo com data, nota de versão e changelog após execução bem-sucedida

## Raciocínio em cadeia com verificação por etapa

Raciocínio em cadeia não é "pensar em voz alta": é decompor o problema em etapas onde **cada etapa produz um resultado intermediário verificável** antes da próxima começar.

**Procedimento:**
1. **Decompor:** escrever as etapas em ordem, cada uma com entrada e saída definidas ("dado X, produzir Y"). Etapa sem saída definida é opinião, não etapa.
2. **Executar uma etapa por vez**, registrando o resultado intermediário. Não pular pra conclusão com etapas "óbvias" não executadas — é nelas que mora o erro.
3. **Verificar cada etapa** antes de seguir: o resultado é consistente com a entrada? Há um teste rápido (número confere, fonte diz isso mesmo, caso-limite não quebra)? Etapa reprovada = corrigir ali, não compensar depois.
4. **Parar na incerteza:** se uma etapa depende de fato que não dá pra verificar, o raciocínio para nela e declara a dependência — não a atravessa com uma suposição silenciosa.
5. **Sintetizar:** a conclusão cita apenas resultados de etapas verificadas; etapa não verificada aparece como ressalva, nunca como fundamento.

**Quando usar:** problemas com 3+ dependências, cálculos, diagnósticos, decisões com premissas encadeadas. **Quando NÃO usar:** tarefa de uma etapa, busca direta, execução de procedimento já homologado — cadeia onde não há cadeia é cerimônia.

**Em prompts pra outros modelos:** pedir as etapas numeradas com o resultado de cada uma, e a verificação explícita ("confira a etapa anterior antes de continuar") — o formato força o comportamento; pedir "pense passo a passo" sem formato não força nada.

**Critério de aceitação:** qualquer conclusão produzida por este procedimento pode ser auditada etapa a etapa, e cada etapa tem seu resultado intermediário registrado ou sua não-verificação declarada.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 4:** seção incorporada de `capacidades-100/melhorias/EMENDA-prompt-engineering--cap04-raciocinio-em-cadeia.md`, mescla aprovada pelo Felipe.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
