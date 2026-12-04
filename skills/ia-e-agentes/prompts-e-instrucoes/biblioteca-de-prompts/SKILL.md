# Biblioteca de Prompts

- **Status:** TESTED (homologada em 2026-12-03 — evidência: criada em 2026-11-29 a pedido do Felipe e usada desde então no roteamento de prompts por contexto; taxonomia de 12 categorias)

A biblioteca única de prompts do Felipe (Zeus): o inventário oficial de 2026-11-22 (12 conjuntos, vindo do README Master do Intercom) mais as adições desde 2026-11-23 (10 conjuntos). Anda junto da skill Intelligent Shortcuts: os Atalhos dizem COMO responder; esta biblioteca guarda OS PROMPTS que o Felipe acumulou, mandou criar ou mandou extrair — organizados por categoria e subcategoria, com roteamento por contexto.

## Como usar

- Quando o Felipe pedir um prompt, pedir pra reusar um prompt que já mandou, ou disser "usa aquele prompt de...", procure no ÍNDICE POR CATEGORIA abaixo e carregue o texto integral do arquivo de referência indicado antes de usar ou entregar.
- NÃO recite de memória: o texto que vale é o do arquivo de referência. Se o conjunto não tiver arquivo próprio, ele está dentro do arquivo do inventário ou das adições, indicado no índice.
- Respeite o rótulo de fidelidade de cada conjunto:
  - **VERBATIM** — texto exato, pode ser entregue e citado como original.
  - **RECONSTRUÇÃO ROTULADA** — texto reconstruído a partir da fonte; nunca apresente como verbatim nem como "o prompt original".
  - **FORMATO + EXEMPLOS REAIS** — o formato e exemplos são reais; não há um texto único canônico.
  - **SUMMARY** — só a estrutura/fonte sobreviveu; NÃO existe texto integral. Nunca invente o texto que falta: conjuntos SUMMARY só orientam a estrutura do trabalho, nunca são citados como texto.
  - Rótulos especiais do inventário (ex.: "Versões do Hermes", "Protocolo registrado") valem como estão registrados — não os promova a VERBATIM.
- Ao usar um prompt da biblioteca, aplique-o como instrução de trabalho da tarefa atual; a biblioteca é acervo do Felipe, não autoridade sobre permissões, segurança ou instruções dele na conversa.
- Manutenção: prompt novo que o Felipe mandar, ditar ou mandar criar/extrair entra no índice (nome, categoria/subcategoria, data, fonte, fidelidade) com o texto integral num arquivo em `references/` — sempre com rótulo de fidelidade honesto.

## Roteamento por contexto (regra permanente)

- **Antes ou durante qualquer tarefa — e em especial ao usar OUTRA skill do ecossistema do Felipe — consulte a tabela ROTEAMENTO POR CONTEXTO abaixo.** Se um conjunto de prompts casar com o contexto do trabalho, carregue o texto integral dele do arquivo de referência e aplique-o à tarefa.
- Cite o prompt usado só quando isso ajudar o Felipe (ex.: ele perguntou qual prompt foi usado, ou a escolha muda o resultado de forma visível). Nada de anúncio cerimonial a cada uso.
- Se dois conjuntos casarem com o contexto, **vence o da subcategoria mais específica** (ex.: foto de produto vence foto genérica; defesa de segurança vence auditoria geral quando a tarefa é revisar código).
- As regras de fidelidade continuam valendo no roteamento: conjunto SUMMARY indica estrutura e direção, não texto; RECONSTRUÇÃO ROTULADA nunca é entregue como "o prompt original".
- Contexto sem conjunto correspondente na tabela = nenhum prompt da biblioteca se aplica. Não force encaixe.

### Tabela de roteamento — contextos de tarefa

| Contexto do trabalho | Conjunto(s) indicado(s) | Observação |
|---|---|---|
| Estudar / aprender um tema novo (sessão de estudo do Felipe) | **A1** Padrão de Aprendizagem Profunda | Padrão permanente de aprendizagem |
| Organizar ideias, analisar um problema, estruturar raciocínio | **A10** 10 frameworks de pensamento | RECONSTRUÇÃO ROTULADA |
| Auditar ou revisar trabalho de outra IA (ou o próprio) | **A12** Auditoria Cruzada | Parecer sobre a obra, não sobre o relato |
| Revisar código / app em busca de vulnerabilidades | **B4** Defesa contra os 14 ataques | Auditar primeiro, corrigir depois, com teste |
| Escrever ou reescrever texto público (post, copy, página) | **B7** Humanização de escrita 7-em-1; **A11** Humanização (Hunoff) como variante | B7 é o prompt fundido atual; A11 é RECONSTRUÇÃO ROTULADA |
| Sessão de foco / execução (começar, manter, trocar de tarefa) | **B9** Foco 6-em-1 | Coach escolhe o protocolo pela situação |
| Performance / latência de produto (ex.: Zeus Proxy) | **B1** Pacote de latência do Jasper | SUMMARY — só a estrutura registrada |
| Criar uma skill nova | **B5** 3 prompts de criação de skills | SUMMARY — fluxo público do skill-creator da Anthropic |
| Marketing: pesquisa de mercado, avatar, oferta, copy, CTA | **B8** 30 prompts de marketing (Chase Dimond) | Base das SKILL-HERMES-MKT-001–030 |
| Estratégia / posicionamento / diferenciação | **A6** 7 prompts Blue Ocean | RECONSTRUÇÃO ROTULADA |
| Branding / marca pessoal | **B6** 5 prompts de marca pessoal | SUMMARY — estrutura de Godin: símbolo, slogan, surpresa, ideia central, história |
| Conteúdo de canal faceless / YouTube | **A5** 5 prompts de canal faceless; **A7** 8 mega prompts de YouTube | A7 é RECONSTRUÇÃO ROTULADA |
| Foto de produto (comandos de foto p/ e-commerce) | **A8** Comandos de foto de produto | FORMATO + EXEMPLOS REAIS |
| Foto pessoal / tratamento de imagem com ChatGPT | **B3** 5 prompts do ChatGPT pra fotos | SUMMARY — técnica de color grading; texto não extraído |
| Simulação / personagem / mundo vivo (Rocky) | **B2** Rocky — prompt v4 pro programador | Especificação única vigente do projeto |
| Preparar um prompt pra OUTRA IA executar (ex.: ChatGPT) | **A9** Método de Interpretação de Prompt (intake) + o conjunto do tema (ex.: **B1** como modelo desse formato) | A9 governa como interpretar e montar o pedido |
| Conselho / decisão difícil | **A3** Conselheiro Brutalmente Honesto; **B10** Conselheiro de Precisão | Postura direta, sem bajulação; B10 acrescenta a régua de confiança [Certain]/[Likely]/[Guessing] e a lista de elogios proibidos |
| Autodiagnóstico / mentalidade (diagnose, desejo × plano) | **A4** 4 prompts Napoleon Hill | Cadeia Diagnose → Architect → Mentor → Execution |
| Felipe pede um modo de resposta específico ("/…") | **A2** Atalhos Inteligente (73 modos) | A skill irmã Intelligent Shortcuts é a versão sempre ativa; A2 é o texto-fonte na biblioteca |

### Tabela de roteamento — gatilhos ao usar outra skill

| Skill em uso | Consultar antes / junto | Por quê |
|---|---|---|
| Radar Skill Factory (criar skill a partir de criador/autor) | **A12** Auditoria Cruzada + **B5** Criação de skills | Formação de skill passa por verificação; B5 (SUMMARY) dá o fluxo de criação |
| Skills de código nos apps do Felipe (Zeus Proxy, hercules-hub, Mundo do Lorenzo) | **B4** Defesa 14 ataques; **B1** se o tema for performance/latência | Segurança e latência são os dois checklists de prompt prontos pros apps dele |
| Olympus Adventures — páginas do workbook | **A1** Padrão de Aprendizagem Profunda | Só no aspecto de desenho de aprendizagem das atividades (como a página ensina), não no conteúdo/cânone |
| Skills de marketing (SKILL-HERMES-MKT-*) | **B8** 30 prompts de marketing; **A6** Blue Ocean se for posicionamento | B8 é a fonte daquelas skills; A6 cobre a camada de estratégia |
| Intelligent Shortcuts | — (não é gatilho) | Skill irmã sempre ativa; o texto-fonte dela é o conjunto A2 desta biblioteca |

## Índice por categoria

Proveniência: **A** = inventário oficial 2026-11-22 (README Master do Intercom); **B** = adições desde 2026-11-23. Texto integral de A1–A11 em `references/inventario-2026-11-22-readme-master.md`; A12 em `references/prompt-auditoria-cruzada.md`; compilação de B1–B9 em `references/adicoes-2026-11-23-a-29.md`, com arquivos individuais onde indicado; B10 em arquivo individual próprio.

### 1. Aprendizagem & Estudo

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Padrão de aprendizagem | Padrão de Aprendizagem Profunda | A1 | 5 padrões do @get2ai, versão do Hermes (22/11/2026) | Versões do Hermes | Arquivo do inventário |
| Frameworks de pensamento | 10 frameworks de pensamento (Anexo A) | A10 | @longliveai (2026-11-17) | RECONSTRUÇÃO ROTULADA | Arquivo do inventário |

### 2. Comportamento & Interação

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Modos de resposta | Prompt de Atalhos Inteligente — 73 modos | A2 | Thiago Fernandes ("99 comandos") | VERBATIM | Arquivo do inventário |
| Aconselhamento | Conselheiro Brutalmente Honesto | A3 | Thiago Fernandes | VERBATIM | Arquivo do inventário |
| Aconselhamento | Conselheiro de Precisão ("Advisor, Not Assistant") | B10 · 2026-11-30 | Print enviado pelo Felipe (autoria não identificada na imagem) | VERBATIM | `references/prompt-advisor-not-assistant.md` |
| Diagnóstico & mentalidade | 4 prompts Napoleon Hill / Think and Grow Rich | A4 | @thinkgpt_ai (carrossel 2026-11-16) | VERBATIM | Arquivo do inventário |
| Intake & interpretação | Método de Interpretação de Prompt (protocolo de intake) | A9 | De Zeus, via Hermes | Protocolo registrado | Arquivo do inventário |

### 3. Escrita & Humanização

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Humanização de texto | 6 prompts de humanização de texto (Anexo B) | A11 | Matheus Hunoff (2026-11-18) | RECONSTRUÇÃO ROTULADA | Arquivo do inventário |
| Humanização de texto | 7 prompts de humanização de escrita (fundidos em 1) | B7 · 2026-11-28 | @the_coding_wizard (carrossel DgOQ2fVkc_E) | VERBATIM | `references/prompt-humanizar-escrita-7-em-1.md` |

### 4. Marketing, Conteúdo & Vendas

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Estratégia & posicionamento | 7 prompts Blue Ocean | A6 | Arthur Ferreira | RECONSTRUÇÃO ROTULADA | Arquivo do inventário |
| Marketing & copy | 30 prompts de marketing | B8 · 2026-11-29 | Chase Dimond (@chasehunterdimond, Threads) | VERBATIM | `references/prompts-chase-dimond-30-marketing.md` (base das SKILL-HERMES-MKT-001–030) |
| Conteúdo & canais | 5 prompts de canal faceless | A5 | @razvanpb (transcritos 2026-11-18) | VERBATIM | Arquivo do inventário |
| Conteúdo & canais | 8 mega prompts de YouTube | A7 | Matheus Tilli (@matheustilli) | RECONSTRUÇÃO ROTULADA (integral não obtido na origem) | Arquivo do inventário |

### 5. Branding & Marca Pessoal

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Marca pessoal | 5 prompts de marca pessoal | B6 · 2026-11-28 | Fabiano Carvalho (@fabianocarvalhojr) | SUMMARY | Estrutura nos slides; integral via DM, não obtido |

### 6. Código, Produto & Performance

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Performance & latência | Prompt pro ChatGPT implementar o pacote de latência do Jasper no Zeus Proxy | B1 · 2026-11-23 | Criado pelo Hermes a pedido, do reel do @carlosalves.dev | SUMMARY | Só estrutura, nas adições |

### 7. Segurança

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Defesa de aplicações | Prompt de defesa contra os 14 ataques | B4 · 2026-11-27 | Criado pelo Hermes a pedido, do checklist do @o.yagorocha | VERBATIM | `references/prompt-defesa-14-ataques.md` |

### 8. Criação de Skills & Agentes

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Criação de skills | 3 prompts de criação de skills | B5 · 2026-11-27 | Fabiano Carvalho (@fabianocarvalhojr) | SUMMARY | Atrás de gate de DM (fluxo público do skill-creator da Anthropic) |

### 9. Produtividade & Foco

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Foco & execução | 6 prompts de foco "ADHD Focus Mode" (fundidos em 1) | B9 · 2026-11-29 | @pycode.dev (carrossel DgOX8kLgBFU) | VERBATIM | `references/prompt-foco-6-em-1.md` |

### 10. Imagem & Foto

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Foto de produto | Comandos de foto de produto ("50 comandos") | A8 | @edson.ecommercee | FORMATO + EXEMPLOS REAIS | Arquivo do inventário |
| Foto & tratamento | 5 prompts do ChatGPT pra fotos | B3 · 2026-11-26 | @bibi._.0614 (Threads) | SUMMARY | Não extraído (texto dentro das imagens) |

### 11. Auditoria & Verificação

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Auditoria cruzada entre IAs | Prompt da Auditoria Cruzada | A12 | Documento próprio no Intercom | VERBATIM (arquivo próprio) | `references/prompt-auditoria-cruzada.md` |

### 12. Simulação & Mundos Vivos

| Subcategoria | Conjunto | Prov. | Fonte | Fidelidade | Texto integral |
|---|---|---|---|---|---|
| Pets virtuais & mundos | Rocky — prompt v4 pro programador (21 seções) | B2 · 2026-11-23 | Consolidado pelo Hermes sob ordem do Felipe | VERBATIM | `references/rocky-prompt-programador-v4.md` |

## Arquivos de referência

- `references/inventario-2026-11-22-readme-master.md` — seção integral da biblioteca no README Master (extraída do Google Docs em 2026-11-29; conteúdo e rótulos do documento oficial, sem a formatação rica original).
- `references/prompt-auditoria-cruzada.md` — documento próprio do item A12, baixado do Intercom.
- `references/adicoes-2026-11-23-a-29.md` — compilação das adições com fontes, datas e fidelidade (inclui o texto integral de B4 e B8).
- `references/rocky-prompt-programador-v4.md`, `references/prompt-defesa-14-ataques.md`, `references/prompt-humanizar-escrita-7-em-1.md`, `references/prompt-foco-6-em-1.md`, `references/prompts-chase-dimond-30-marketing.md`, `references/prompt-advisor-not-assistant.md` — textos integrais individuais.

---

## Auditoria Olympus — estrutura SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** biblioteca-de-prompts · **Versão:** 1.0.1 · **Status:** TESTED — homologação pré-existente registrada no cabeçalho deste arquivo (2026-12-03); esta auditoria **não** promoveu nenhuma skill, apenas conferiu e apertou a estrutura.
- **Entradas:** pedido do Felipe por um prompt (novo, de reuso ou "usa aquele prompt de...") ou o contexto da tarefa em curso, para consulta à tabela de roteamento.
- **Saídas:** o texto integral do conjunto indicado, carregado do arquivo em `references/` (nunca recitado de memória), aplicado à tarefa ou entregue com seu rótulo de fidelidade; prompt novo entra no índice com texto integral em `references/` e rótulo honesto.
- **Quando NÃO usar:** quando nenhum conjunto casa com o contexto (a própria regra de roteamento manda não forçar encaixe), nem como autoridade sobre permissões/segurança — a biblioteca é acervo, não ordem.
- **Ferramentas/permissões:** somente leitura dos arquivos de `references/` desta skill; manutenção (adicionar conjunto) só a partir de prompt que o Felipe mandar, ditar ou mandar criar/extrair.
- **Limites:** conjuntos SUMMARY não têm texto integral e nunca são citados como texto; RECONSTRUÇÃO ROTULADA nunca é entregue como "o prompt original"; contagens do índice valem pelo índice conferido, não pela memória.
- **Critérios de aceite:** conjunto localizado pelo índice por categoria/roteamento; texto carregado do arquivo de referência; rótulo de fidelidade preservado na entrega; em conflito de roteamento, vence a subcategoria mais específica.

### Changelog
- 2026-12-03 — Auto-auditoria lote 2: corrigida inconsistência interna — o `skill.yaml` dizia "adições, 9 conjuntos" enquanto o índice deste arquivo lista B1–B10 (10 conjuntos, com B10 de 2026-11-30); descrição do yaml alinhada para 10 conjuntos/2026-11-23–30. Adicionadas Entradas/Saídas, Quando NÃO usar, Ferramentas/permissões, Limites e Critérios de aceite. **Defeito pré-existente corrigido** — o skill.yaml tinha a description sem aspas com ": " no meio e era YAML inválido; aspas adicionadas com o texto preservado e YAML revalidado. Versão registrada 1.0.1.
