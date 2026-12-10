# SKILL-HERMES-DSN-005 — Tradutor de Marca

- **ID:** SKILL-HERMES-DSN-005
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/tradutor-de-marca/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 5 do Hades, lote designer; nasce documentada — vira TESTED após a primeira tradução real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "transforma marca em decisão visual: se a marca é ousada, o layout não pode ser tímido; se é premium, não pode parecer promoção".

## Propósito
Traduzir a identidade de uma marca em **decisões visuais verificáveis**: um conjunto curto (5–7) de regras do tipo "esta marca FAZ X / NUNCA faz Y" cobrindo cor, luz, tipografia, densidade, forma e movimento — cada regra rastreável a um artefato real da marca (logo, assinatura, peça aprovada) e testável contra qualquer tela ou peça nova com veredito passa/falha por regra. Marca que não vira regra vira gosto; gosto não se audita.

## Quando usar (gatilho)
- Produto ou canal novo do Felipe precisando de direção visual (OlyHub/Zeus, Hercules Hub, Olympus Adventures, Blue Blood, Olympus Residence).
- Tela/peça nova suspeita de "não parecer a marca".
- Antes de um redesign: fixar o que NÃO pode mudar.

## Quando NÃO usar
- Para escrever textos da marca — voz textual é do **guardiao-de-voz** (lote social); esta skill é o equivalente VISUAL.
- Para criar logo do zero (logo-systems e a frente de identidade fazem isso; o tradutor extrai regras do que já existe ou do que o Felipe aprovou).
- Para impor gosto do agente: regra sem artefato-fonte ou sem aprovação do Felipe não entra na lista.

## Relação com as primas (sem duplicar)
- **guardiao-de-voz (lote social, MKT):** garante que todo TEXTO soa a mesma pessoa; o tradutor garante que toda TELA parece a mesma marca. Um audita palavra, o outro audita pixel.
- **guardiao-de-sistema (DSN-001):** o guardião confere tokens entre telas; o tradutor define se os tokens **expressam a marca certa** — sistema coeso na marca errada passa no guardião e reprova aqui.
- **brand-identity / logo-systems (library):** referências de método de identidade; o tradutor é o procedimento operacional sobre as marcas do Felipe, com veredito por regra.
- **clarify-brand-positioning:** posicionamento estratégico (para quem, contra quem); o tradutor começa onde o posicionamento termina: na decisão visual.

- **Delimitação (v1.2):** Use tradutor-de-marca quando a identidade da marca precisa virar design visual (pixel, cor, forma, assinatura visual); use guardiao-de-voz quando o objeto é a voz verbal dos canais (texto, tom, wording).

## Entradas
1. Artefatos reais da marca: logo, assinatura/tagline, peças aprovadas pelo Felipe, cores em uso.
2. O que a marca declara ser (posicionamento, palavras do próprio Felipe sobre ela).
3. A peça/tela a conferir, quando o uso é auditoria.

## Saídas
1. Lista de 5–7 decisões visuais (FAZ/NUNCA) com a fonte de cada uma (artefato ou fala do Felipe, citados).
2. Na auditoria: tabela regra × peça com PASSA/FALHA e a evidência (trecho da tela, cor medida, elemento).
3. Veredito: É A MARCA / É A MARCA COM DESVIOS / PARECE OUTRA MARCA.

## Ferramentas e permissões
- **Ferramentas:** leitura dos artefatos e das telas, amostragem de cor quando a regra é cromática, memória/decisões registradas do Felipe sobre a marca.
- **Permissões:** traduzir, auditar e recomendar. Não cria identidade nova nem altera artefatos — mudança de marca é decisão expressa do Felipe.

## Procedimento
1. **Coletar os artefatos** e separar fato (o que existe) de declaração (o que se diz da marca). Divergência entre os dois já é o primeiro achado.
2. **Extrair as regras:** para cada dimensão (cor dominante, luz/brilho, tipografia, densidade/espaço, forma/raio, movimento), formular FAZ/NUNCA com a fonte citada. Regra sem fonte volta pra coleta.
3. **Testar a lista contra uma peça conhecida boa** (aprovada pelo Felipe): se a peça boa reprova numa regra, a regra está errada — corrigir a regra, não a peça.
4. **Auditar a peça nova** regra a regra, com evidência por linha.
5. **Veredito** e, havendo falha, a correção mínima que devolve a peça à marca.

## Critérios de aceite (QC)
- [ ] 5–7 regras, cada uma com fonte citada (artefato ou fala do Felipe) — regra inventada pelo agente não conta.
- [ ] Lista validada contra uma peça aprovada antes de auditar peça nova.
- [ ] Auditoria tem evidência por regra, não impressão geral de "combina/não combina".
- [ ] Nenhum artefato foi alterado pela tradução/auditoria.

## Limites
- Marca com artefato único (só um logo) gera regras provisórias — declarar quais regras têm lastro fraco.
- O Felipe pode mudar a marca (ex.: vinheta "mais verde"); decisão nova dele ATUALIZA a regra com a data, nunca é tratada como violação.

## Teste de homologação
- **Teste oficial:** tradução da marca OlyHub em decisões visuais a partir do logo verde real + conferência dos prints — relatório em ~/workspace/hades-10-skills-design/testes/tradutor-de-marca/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- As 6 regras FAZ/NUNCA foram validadas contra a peça conhecida boa (logo verde aprovado) antes de auditar os prints — lista calibrada passa na peça boa (entregável: REPORT.md do teste, marca OlyHub/Zeus).
- Os desvios coincidiram com os medidos pelo guardiao-de-sistema (segundo tom mint #7affe8, fundo órfão #2b2525 do botão X): o que faltava à marca era o sistema de exceções — a cor de estado #da938f não estava registrada como exceção em nenhum lugar.
- A decisão nova do Felipe (azul → verde, 2026-12-09) atualizou a regra 2 com data e não contou como violação — regra superada não é desvio.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/tradutor-de-marca.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/tradutor-de-marca/REPORT.md.
