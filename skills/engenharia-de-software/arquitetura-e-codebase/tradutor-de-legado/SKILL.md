# SKILL-HERMES-DEV-007 — Tradutor de Legado

- **ID:** SKILL-HERMES-DEV-007
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.2
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Ler código antigo, sem documentação ou com documentação mentirosa, e explicar em português claro: o que ele faz, por que provavelmente existe, o que depende dele e — o mais importante — o que NÃO pode ser tocado sem risco. É a skill de entrar em projeto morto sem destruir o que ninguém lembra por que funciona.

## Quando usar
- Herdar script/serviço sem dono, sem README ou com README defasado.
- Antes de qualquer mudança em código que "só funciona, não mexe".
- Onboarding técnico em base antiga (complemento factual, ver fronteira).

## Quando NÃO usar
- Para auditar se o código entrega o prometido: `auditoria-de-entregavel`.
- Para refatorar: `refatorador-seguro` — que deve, aliás, consumir a tradução como entrada antes de tocar em legado.

## Fronteira com as primas
- `understand-explain` explica um trecho/conceito pontual; `understand-onboard` monta o roteiro de entrada de uma pessoa no projeto. O Tradutor produz a CARTA DO LEGADO: explicação completa do artefato + mapa de intocáveis, feita para sobreviver à troca de agente.
- `herdeiro-silencioso` reconstrói o estado de um PROJETO; o Tradutor disseca um ARTEFATO de código. Um herdeiro de projeto usa traduções de legado como peças.

## Entradas
- O artefato (arquivo, pasta, serviço) e todo o contexto recuperável: commits, comentários, quem chama, onde roda, o que consome/produz.

## Procedimento
1. **Inventário frio**: arquivos, tamanho, linguagem, dependências, pontos de entrada — antes de interpretar qualquer coisa.
2. **Leitura completa do artefato** (ou corte declarado, se grande): entradas, saídas, efeitos colaterais (arquivos, rede, banco, filas), tratamento de erro — inclusive o que ele NÃO trata.
3. **Separar FATO de INFERÊNCIA**: o que o código demonstra (com arquivo:linha) × o que se infere sobre intenção ("provavelmente existe porque…"). Intenção sem evidência é marcada HYPOTHESIS, nunca afirmada.
4. **Mapa de intocáveis**: trechos cuja alteração é perigosa sem entender mais — acoplamento invisível, ordem de execução que importa, formato de dado que outro sistema espera, comportamento estranho que é provavelmente uma correção de bug antigo (o "código feio com motivo").
5. **Escrever a carta**: português claro, sem jargão desnecessário, na ordem: o que é → o que faz (fluxo) → entradas/saídas → por que existe (fato × inferência separados) → quem depende → intocáveis e por quê → o que falta saber (perguntas abertas nomeadas).

## Saídas
- A Carta do Legado (Markdown, 1 artefato por carta).
- Lista de perguntas abertas: o que o código sozinho não responde.

## Ferramentas/permissões
Leitura do código e do histórico (git log/blame quando houver). Execução do artefato só em ambiente seguro e quando autorizada — legado desconhecido não se roda "para ver o que acontece" em produção.

## Limites e riscos
- Intenção original pode ser irrecuperável: a carta declara o buraco em vez de preenchê-lo com ficção plausível.
- Código gerado/obfuscado pode limitar a tradução a comportamento observável: declarar o modo (leitura × observação).
- A carta envelhece com o código: datar e apontar o commit traduzido.

## Critérios de aceite
- Positivo: cada afirmação factual tem arquivo:linha; inferências marcadas; intocáveis nomeados com o risco concreto.
- Negativo: explicação fluente sem evidência, ou intenção afirmada sem marca de hipótese = tradução reprovada.

## Critérios de homologação (→ TESTED)
- Traduzir um artefato real sem documentação com QC afirmação × código arquivado.
- Pelo menos um intocável identificado com risco concreto demonstrado no código.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** Carta do Legado completa de redact-pass.py: fluxo, entradas/saídas e 4 intocáveis com risco concreto (regra do acerto exato, conferência pós-substituição, atomicidade por arquivo, textos literais), fato × inferência separados e afirmações conferidas linha a linha no QC. Relatório: `~/workspace/hades-10-skills-coder/testes/tradutor-de-legado/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- A Carta do Legado do `redact-pass.py` (137 linhas, sem README, só docstring de 5 linhas) separou FATO conferido com linha de INFERÊNCIA marcada HYPOTHESIS — ex.: a lista de trechos literais como escolha deliberada de segurança é inferência, não fato.
- Intocáveis com risco concreto nomeado: a regra do acerto exato (`!= 1`), a conferência pós-substituição e a atomicidade por arquivo — "corrigir" qualquer um muda o comportamento em falha parcial e é outra decisão.
- Limite descoberto: o código não responde se os 9 manuais ainda contêm os trechos antigos ou já foram redigidos — só rodando em cópia (como fez o teste do Refatorador Seguro em fixtures). Entregável: a Carta em `REPORT.md` deste teste.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/tradutor-de-legado.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** A carta passa a abrir com um resumo de 3 linhas (o que é / por que não tocar sem ler / maior risco) antes do corpo — quem herda com pressa lê o essencial sem pular a carta.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.
