# SKILL-CAP-081 — Anonimização e Mascaramento de Dados Pessoais (PII)

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 81, sem cobertura prévia no catálogo (635) nem nas instaladas (349)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.0 · **Estado:** TESTED (homologada em 2026-12-15 — ver Evidências de execução)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap81-anonimizacao-de-dados-pii.json`

## Objetivo
Preparar dados pra uso seguro — análise, teste, compartilhamento, envio a terceiros ou a modelos — removendo ou mascarando identificadores pessoais (nome, CPF, e-mail, telefone, endereço, identificadores de conta) na medida certa pro uso: nem dado cru vazando, nem dado destruído a ponto de não servir. E com honestidade técnica: pseudonimizado não é anonimizado, e a diferença é declarada.

## Ativação
Pedido de "tira os dados pessoais disso", "posso mandar essa base pra X?", preparação de massa de teste, análise sobre dados de clientes, ou qualquer compartilhamento de base contendo pessoas reais.

## Entradas
- A base/arquivo e o uso pretendido (análise interna, teste, terceiro, publicação) — o uso define o nível exigido.
- Quem recebe e por quanto tempo o material anonimizado vai existir.

## Saídas
- Cópia tratada (o original NUNCA é alterado) + mapa do tratamento: campos encontrados, técnica aplicada em cada um, e o nível resultante declarado (mascarado / pseudonimizado / anonimizado) com as ressalvas.
- Quando o uso exige anonimização de verdade e ela não é alcançável sem destruir o dado: a declaração disso, com a alternativa (reduzir campos, agregar, não compartilhar).

## Ferramentas e permissões
- Processamento local (script/planilha) — base com PII não sobe pra serviço externo "anonimizador online".
- A tabela de correspondência (quando houver pseudonimização reversível) é segredo: mora separada, com o guardião de segredos, nunca junto da base tratada.

## Procedimento
1. **Inventariar os identificadores:** diretos (nome, CPF, e-mail, telefone, endereço, foto, ID de conta) e QUASE-identificadores (data de nascimento, CEP, profissão, datas de eventos) — a combinação de quase-identificadores reidentifica pessoa mesmo sem nome (o clássico: CEP + nascimento + sexo identifica a maioria das pessoas).
2. **Escolher a técnica por campo, conforme o uso:**
   - **Remoção:** o campo não serve ao uso → sai. É a técnica mais segura e a primeira a considerar.
   - **Mascaramento:** manter formato sem revelar (e-mail → `***@dominio`, CPF → só os 2 últimos dígitos) — serve pra exibição e conferência visual.
   - **Pseudonimização:** trocar por código consistente (Pessoa 1, 2, 3…) preservando relações entre tabelas — REVERSÍVEL com a tabela de correspondência; continua sendo dado pessoal perante a lei.
   - **Generalização/agregação:** idade → faixa etária, endereço → bairro/cidade, data → mês/ano; e supressão de grupos pequenos (célula com <5 pessoas sai ou funde — grupo pequeno é indivíduo disfarçado).
3. **Aplicar na cópia**, registrando técnica por campo no mapa do tratamento.
4. **Teste de reidentificação:** tentar, de propósito, reidentificar 3–5 registros usando só a base tratada + conhecimento público plausível. Conseguiu → o nível declarado cai e volta ao passo 2.
5. **Entregar** a cópia tratada + mapa + nível declarado + destino/tempo de vida combinados. A cópia tratada tem prazo: fim do uso, apaga-se — anonimizado esquecido em pasta é a próxima base vazada.

## Critérios de aceitação
- Nenhum identificador direto na cópia tratada; quase-identificadores tratados em combinação, não campo a campo isolado.
- Nível declarado com o vocabulário certo (pseudonimizado ≠ anonimizado) e o teste de reidentificação registrado.
- Original intocado; tabela de correspondência (se existir) separada e tratada como segredo.

## Testes
- **Positivo:** base de clientes pra análise de compras → sai base sem nome/documento/contato, com faixas etárias e cidades, e a análise pretendida continua possível.
- **Negativo:** base "sem nome" mas com CPF mascarado parcialmente e data de nascimento exata + CEP → o teste de reidentificação deve reprová-la como anonimizada.

## Limites e riscos
- Anonimização é probabilística e contextual: o que é anônimo hoje pode deixar de ser quando outra base vaza amanhã — declarar o nível como avaliação datada, não como garantia eterna.
- Texto livre é o campo mais traiçoeiro (nome citado no meio da observação); varredura por padrões + leitura de amostra é o mínimo, e texto livre pra terceiro pede revisão reforçada.
- Esta skill prepara o dado; a decisão legal de compartilhar é da conformidade (capacidade 87) e do dono.

## Tratamento de erros
- Campo não reconhecido como PII descoberto no meio do processo → parar, voltar ao inventário (passo 1) com o campo novo e reaplicar.
- Uso pretendido muda depois do tratamento → o nível exigido muda junto: reavaliar antes de reutilizar a cópia.

## Evidências de execução
- TESTED em 2026-12-15 pelo programa horário de testes: base fictícia de 12 clientes tratada localmente para análise interna de compras — remoção de nome/CPF/e-mail/telefone/endereço/CEP, generalização nascimento→faixa etária, compra→mês/ano, endereço→cidade/UF, pseudonimização Cliente-001…012 com correspondência separada, texto livre varrido ([NOME REMOVIDO]); QC 9/9. Teste de reidentificação reprovou a v1 (8/10 combinações únicas com sexo+profissão) → correção v2 removeu os dois campos (5/7 únicas) e o nível foi honestamente declarado PSEUDONIMIZADO, não anonimizado; negativo da skill reprovado como exigido (CPF parcial + nascimento exato + CEP = 12/12 únicos); original intocado por sha256 e análise conferida (receita R$ 1.550,00 idêntica). Relatório: ~/workspace/skill-testing/anonimizacao-de-dados-pii-test/REPORT.md
