# SKILL-HERMES-DSN-002 — Tipografia Viva

- **ID:** SKILL-HERMES-DSN-002
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/tipografia-viva/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 2 do Hades, lote designer; nasce documentada — vira TESTED após a primeira medição real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "escolhe fonte pelo que ela faz o usuário sentir e ler, não pelo que está na moda; texto que é lido, não só admirado".

## Propósito
Julgar e especificar tipografia pelo efeito mensurável no leitor: **leitura rápida no celular, contraste real, escala coerente e sensação alinhada à marca**. A skill mede a tipografia das telas reais (tamanhos relativos entre níveis, pesos, contraste texto/fundo por amostragem) e devolve um veredito de leitura com correções concretas (novo tamanho, novo peso, novo contraste) — nunca "a fonte é bonita".

## Quando usar (gatilho)
- Tela nova ou existente onde o Felipe (ou um teste) aponta "difícil de ler", "texto some", "parece amador".
- Escolha de fonte/escala para produto novo do Felipe.
- QC tipográfico antes de homologar UI (junto do guardiao-de-sistema, que cuida da consistência entre telas).

## Quando NÃO usar
- Texto dentro de imagem/infográfico renderizado — lá valem as regras próprias da **infograficos** (texto em HTML renderizado, checklist dela).
- Escolha puramente editorial de livro/documento longo — outra frente (book editing), embora contraste e escala se apliquem como referência.
- Trocar fonte por moda: sem problema de leitura medido ou desalinhamento de marca demonstrado, a skill recomenda NÃO mexer.

## Relação com as primas (sem duplicar)
- **infograficos (INFO-001):** tem regras próprias de texto em página visual (blocos, nº de linhas, render). A tipografia-viva é para **interfaces e telas de produto**; quando a peça é infográfico, manda a INFO-001.
- **guardiao-de-sistema (DSN-001):** o guardião verifica se a escala é a MESMA entre telas; a tipografia-viva verifica se a escala **funciona para ler**. Uma escala consistente e ilegível passa no guardião e reprova aqui.
- **tradutor-de-marca (DSN-005):** a marca define a sensação-alvo ("premium contido", "energia jovem"); a tipografia-viva traduz isso em fonte/peso/tamanho testáveis e mede o resultado.

## Entradas
1. Telas reais (prints ou build) com texto de verdade — nada de lorem ipsum.
2. Dispositivo principal (celular do Felipe = referência default) e contexto de leitura (interno/externo, pressa/consulta).
3. Sensação-alvo da marca, quando houver (do tradutor-de-marca ou decisão do Felipe).

## Saídas
1. Tabela tipográfica medida: nível (título/corpo/legenda/ação), tamanho relativo ao corpo, peso aparente, cor × fundo com contraste estimado.
2. Veredito de leitura rápida: o que se lê em 2s, o que exige esforço, o que some — por nível.
3. Correções concretas e mínimas (valor novo sugerido por item), ordenadas por impacto na leitura.

## Ferramentas e permissões
- **Ferramentas:** leitura visual das telas, amostragem de pixels para contraste (ffmpeg/Python), visual grounding para medir alturas relativas de texto.
- **Permissões:** medir, julgar e recomendar. Não altera tela nem fonte — aplicação é de quem constrói (UI-001), com aprovação do Felipe.

## Procedimento
1. **Inventariar os níveis reais** de texto em cada tela (título, subtítulo, corpo, secundário, ação, legenda) — nível sem função clara já é achado.
2. **Medir:** altura relativa de cada nível (corpo = 1,0), peso aparente, cor do texto × cor do fundo adjacente (amostragem) → razão de contraste estimada (WCAG como régua: corpo ≥ 4,5:1; texto grande ≥ 3:1).
3. **Teste dos 2 segundos:** à distância de celular, o que se lê sem esforço? Título e ação principal têm de sobreviver; o resto pode esperar.
4. **Checar a sensação:** a combinação fonte/peso/escala entrega a sensação-alvo declarada? Divergência vira achado com a palavra da marca citada.
5. **Corrigir o mínimo:** para cada reprovação, UMA correção concreta (ex.: "secundário de #8a8a8a para #b5b5b5 sobre este fundo" ou "corpo de 0,92× para 1,0×").

## Critérios de aceite (QC)
- [ ] Todo julgamento tem medida (tamanho relativo, contraste estimado) — "acho pequeno" não entra.
- [ ] Contraste calculado sobre as cores amostradas da tela real, com o método declarado.
- [ ] Correções são mínimas e específicas, não um redesign tipográfico inteiro.
- [ ] Nenhuma tela foi alterada pela análise.

## Limites
- Print redimensionado distorce tamanho absoluto: trabalha-se em **razões relativas** e contraste, e declara-se a resolução de origem.
- Contraste por amostragem de JPG é estimativa (compressão mistura pixels de borda) — amostrar o miolo dos glifos e o fundo limpo, e declarar a margem.

## Teste de homologação
- **Teste oficial:** medição tipográfica real dos prints do Zeus/OlyHub de 2026-12-09 (escala relativa + contrastes amostrados) — relatório em ~/workspace/hades-10-skills-design/testes/tipografia-viva/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- Todos os contrastes medidos passaram (mínimo 6,86:1 > 4,5:1) e a skill recomendou NÃO mexer em tamanho nem cor — sem reprovação medida, mexer é moda, não leitura (entregável: REPORT.md do teste, prints Agenda/Chat).
- O atrito real era competição, não leitura: link e botão com o mesmo glifo (≈26px) e o link somando negrito + acento empatava com a ação principal; a correção mínima foi tirar o negrito do link, mantendo tamanho e contraste.
- Limite: tamanhos são razões relativas (corpo = 1,0) — print redimensionado não preserva px de CSS, então a tabela se declara relativa.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/tipografia-viva.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/tipografia-viva/REPORT.md.
