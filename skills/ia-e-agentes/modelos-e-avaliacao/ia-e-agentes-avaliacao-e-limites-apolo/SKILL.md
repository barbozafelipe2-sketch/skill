# SKILL-CC-REF-07 — IA e agentes: avaliação e limites (Apolo)

- **ID:** SKILL-CC-REF-07
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_07_IA_E_AGENTES — Avaliação e limites (Apolo).md`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a projetar e avaliar agentes de IA com segurança: definir tarefa e limites, exigir confirmação humana para ações irreversíveis, avaliar com casos reais (evals) medindo acerto, custo e tempo, e tratar custo por tarefa e latência como métricas de produto.

## Quando usar (gatilho)
- Ao criar ou modificar um agente (modelo + ferramentas + loop de decisão).
- Ao trocar prompt ou modelo de um agente existente e precisar detectar regressão.
- Ao definir permissões de ferramentas e regras de memória persistente de um agente.

## Quando NÃO usar

- Para ação irreversível de agente sem confirmação humana definida antes.
- Para julgar regressão por demonstração bonita — a avaliação é por 20–50 casos reais, com acerto, custo e tempo medidos.
- Como padrão validado — é rascunho do Apolo (14/11/2026), hipótese ainda a validar no projeto.

## Entradas
- A tarefa do agente descrita em uma frase, e a lista do que ele NÃO deve fazer.
- Inventário das ferramentas do agente e das ações irreversíveis possíveis.
- Conjunto de 20 a 50 casos reais com resposta esperada.

## Saídas
- Agente com escopo e proibições escritos, permissões mínimas, confirmação humana nas ações irreversíveis e avaliação por casos reais com acerto, custo e tempo medidos.

## Procedimento
1. Definir a tarefa do agente em uma frase e o que ele NÃO deve fazer, lembrando que mais ferramenta significa mais risco e mais custo.
2. Listar as ações irreversíveis e exigir confirmação humana para cada uma.
3. Limitar as permissões de ferramentas ao mínimo necessário.
4. Montar de 20 a 50 casos reais com resposta esperada (evals valem mais que demonstração bonita).
5. Medir acerto, custo e tempo em cada mudança de prompt ou modelo.
6. Exigir verificação de toda saída que vai para decisão ou para fora (fonte, teste ou revisão humana), porque o modelo erra com confiança; registrar a fonte das afirmações factuais da saída.
7. Se houver memória persistente, definir regra de escrita, de leitura e de remoção.
8. Acompanhar custo por tarefa e latência como métricas de produto, não detalhe técnico.

## Ferramentas/permissões
- Documentação de agentes e de uso de ferramentas dos provedores (Anthropic, OpenAI, Google) e documentação de frameworks de evals — fontes citadas no item, com datas a verificar.

## Limites e riscos
- O item é um RASCUNHO baseado em conhecimento de treino do Apolo (Claude), 14/11/2026, não testado nesta versão.
- A hipótese "um conjunto de casos reais detecta regressão antes do usuário" é conceito padrão, ainda a validar no projeto.
- Pendências do item: criar o modelo de planilha de evals (colunas: caso, entrada, esperado, resultado, custo) e documentar as ferramentas de cada agente do Olympus e suas permissões.

## Critérios de aceite
- Checklist do item completo: tarefa e proibições em uma frase, ações irreversíveis listadas com confirmação humana, 20–50 casos reais montados, fonte registrada para afirmações factuais e permissões mínimas.
- A cada mudança de prompt ou modelo, acerto, custo e tempo são medidos e comparados à rodada anterior.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
