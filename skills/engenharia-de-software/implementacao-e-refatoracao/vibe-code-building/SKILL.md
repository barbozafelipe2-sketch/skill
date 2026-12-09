# SKILL-HERMES-DEV-001 — Vibe Code Building (agentes e software só por prompt)

**Status:** DOCUMENTED (criada em 2026-12-08 por ordem do Felipe; homologação = construir uma coisa real usando SÓ este método, com a evidência da execução arquivada)
**Versão:** 1.0

## Ideia central

O humano dirige; a IA escreve TODO o código. O humano nunca edita código à mão — toda correção é feita re-promptando com evidência (saída de erro, screenshot, teste falhando). Se um conserto "pedir" edição manual, o método é outro: **descrever → regenerar → verificar**. O humano é diretor de produto, testador e aprovador — nunca digitador de código. Isso não é manifesto: é um procedimento com fases, loops de verificação e portões de qualidade. Sem evidência de execução, nada está pronto.

## Quando usar

- Protótipos, MVPs, ferramentas internas, automações e agentes pessoais — onde velocidade de iteração vale mais que perfeição arquitetural.
- Quando quem pede não escreve código (ou não quer escrever) mas sabe dizer o que quer e reconhecer quando funciona.
- Para explorar uma ideia antes de investir em construção "séria".

## Quando NÃO usar (limites honestos)

- **Código crítico de segurança** (auth de produção, pagamentos, criptografia): vibe code constrói, **não certifica** — exige revisão de humano competente antes de usuários ou dinheiro reais.
- **Kernels críticos de performance** e sistemas de tempo real: o gargalo não se resolve por prompt.
- **Domínios regulados** (saúde, financeiro, jurídico): a construção pode ser vibe; a conformidade, não.
- Projeto que outra pessoa vai manter lendo o código linha a linha sem contexto: a dívida de legibilidade aparece rápido.

## Entradas

- A ideia em linguagem natural (o que é, pra quem).
- Critérios de "pronto" declarados por quem pede (o que ele vai testar com as próprias mãos).
- Ambiente de execução acessível (onde a IA roda/testa o que gera) e repositório git — sem os dois, o loop de verificação não existe e a skill não começa.

## Método (8 fases)

1. **Spec por conversa (prompt-spec).** Antes de gerar qualquer código, fechar por escrito: o quê, pra quem, telas/fluxos, dados (o que entra, o que sai, o que persiste), e os critérios de pronto. Spec vaga gera código vago — a conversa de spec É a engenharia.
2. **Stack escolhida pela IA, com justificativa.** Preferir stacks chatas, populares e muito documentadas — são as que os modelos conhecem a fundo. Stack exótica escolhida "porque é legal" é causa nº 1 de alucinação de API. A justificativa fica registrada na spec.
3. **Fatias verticais pequenas.** Uma feature funcionando de ponta a ponta por vez. Nada de gerar o sistema inteiro de uma vez: fatia → roda → verifica → próxima fatia.
4. **Loop de verificação por fatia.** Rodar de verdade após cada fatia: executar, testar, fotografar a tela. Erro volta pro prompt **verbatim** (a mensagem real, o log real, o screenshot real). Um conserto por vez — nunca empilhar 3 mudanças cegas e torcer.
5. **Construção de agentes (específico).** No agente, o "código" é a persona/instruções: escrever como spec (papel, limites, tom, o que nunca fazer), declarar ferramentas e permissões explicitamente (o que pode ler, o que pode escrever, o que exige aprovação), e testar com uma **bateria de conversas** — casos normais, casos-limite e casos adversariais, com o comportamento esperado escrito antes.
6. **Disciplina de versão.** Commit a cada fatia que funciona, com a mudança descrita em palavras. Estado funcionando sem commit é estado perdido: se a próxima fatia quebrar tudo, o retorno é pro último commit, não pra memória.
7. **Debug por evidência.** Nunca "não funciona". Sempre: o erro exato, o log exato, o screenshot exato, o passo exato que reproduz. Evidência ruim gera conserto imaginário.
8. **Regra da espiral de remendo.** Se a mesma unidade (arquivo/componente/função) falhar **3 consertos seguidos**, parar de remendar: regenerar a unidade do zero a partir da spec, incorporando o que se aprendeu dos erros. Remendo sobre remendo é como vibe code vira espaguete.

## Regras de prompting

- **Disciplina de contexto:** cada prompt carrega a spec (ou o trecho dela), o erro atual e o arquivo relevante — não o projeto inteiro "pra garantir".
- **Uma mudança por prompt.** Prompt com 4 pedidos gera 4 meias-mudanças inverificáveis.
- **Plano antes de geração grande:** pedir o plano (passos, arquivos, riscos) e aprovar antes de mandar gerar.
- **Teste faz parte da geração:** toda fatia é pedida já com seu teste/check ("gere X e o teste que prova X"). Código sem teste pedido é teste que não existe.
- Segredo nunca entra em prompt nem em código: chave, senha e token vivem em variável de ambiente/segredo da plataforma — se a IA sugerir colar a chave no código, o prompt correto é "mova pra env var".

## Portões de qualidade

- **Nada é "pronto" sem execução vista:** rodou, testou ou fotografou — e quem pede VIU a evidência. "A IA disse que funciona" não é evidência.
- **Checklist de segurança do software vibe-built** (antes de qualquer usuário real): segredos fora do código e fora dos prompts; autenticação/autorização revisadas por humano competente; toda entrada do usuário validada; dependências conhecidas (nada de pacote inventado pela IA — nome de pacote se confere no registro oficial); logs sem dados sensíveis.
- O portão final é honesto: **vibe code entrega software funcionando; quem certifica pra produção é revisão humana competente.** Pular esse portão é decisão de quem pede, registrada como risco assumido — nunca como "a skill garantiu".

## Saídas

- O software ou agente funcionando, com commits por fatia.
- A spec final (o prompt-spec atualizado com o que mudou no caminho).
- Registro de verificação: testes/screenshots/logs de cada fatia aceita e a bateria de conversas, no caso de agente.

## Limites honestos

- A qualidade do resultado é teto da spec e da verificação: quem não sabe dizer o que quer, nem reconhece o erro na tela, constrói rápido na direção errada.
- O método depende do modelo conhecer a stack; em stack obscura, a taxa de alucinação sobe e os loops alongam — a Fase 2 existe por isso.
- Vibe code não elimina manutenção: alguém (humano ou IA futura com a spec na mão) precisa conseguir retomar — daí spec e commits serem artefatos obrigatórios, não burocracia.

## Critérios de homologação (→ TESTED)

- Construir UMA coisa real e pequena (agente ou software) usando SÓ este método — zero edição manual de código; toda correção por re-prompt com evidência.
- Arquivar: a spec, os commits por fatia e a evidência de execução (teste/screenshot/log) do resultado final funcionando.
- Declarar no relatório qualquer momento em que a tentação de editar à mão apareceu e como o método resolveu sem editar.

## Evidências

- (vazia até a primeira construção real pelo método)
