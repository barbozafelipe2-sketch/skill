# SKILL-HERMES-DSN-003 — Cor que Inclui

- **ID:** SKILL-HERMES-DSN-003
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/cor-que-inclui/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 3 do Hades, lote designer; nasce documentada — vira TESTED após a primeira análise real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "garante que cor não é o único jeito de entender nada; design que todo mundo consegue usar, não só quem enxerga perfeito".

## Propósito
Provar que a cor de uma interface **funciona para quem não vê como a maioria**: medir contraste real dos pares texto/fundo e estado/fundo, mapear onde a cor é o **único canal** de significado (erro só vermelho, sucesso só verde, link só pela cor, gráfico só pela legenda de cor) e simular o que acontece com daltonismo (protanopia, deuteranopia, tritanopia) e em modo claro/escuro. Cada falha sai com o canal redundante que a resolve (ícone, texto, forma, posição, sublinhado).

## Quando usar (gatilho)
- Antes de homologar UI nova ou mudança de paleta em produto do Felipe.
- Quando uma tela usa cor para estado (erro/sucesso/alerta), status ou categoria.
- Junto do guardiao-de-sistema sempre que um token de cor novo entrar no sistema.

## Quando NÃO usar
- Direção de arte de peça única (capa, pôster) sem função informacional — lá cor é expressão, não canal; contraste de texto continua valendo se houver texto pra ler.
- Como auditoria legal de acessibilidade (WCAG formal completa) — esta skill é a verificação prática de canal e contraste, não certificação.

## Relação com as primas (sem duplicar)
- **guardiao-de-sistema (DSN-001):** o guardião trava QUAL cor é a do sistema; esta skill prova que essa cor é **usável por todos**. Token consistente e excludente passa no guardião e reprova aqui.
- **tipografia-viva (DSN-002):** mede contraste do texto para leitura confortável da maioria; esta skill mede contraste e canal para **quem tem baixa visão ou daltonismo** e exige redundância onde a cor carrega significado sozinha.
- **color-grading:** é tratamento de cor em vídeo/foto (estética), não acessibilidade de interface.

## Entradas
1. Telas reais (prints ou build) com os estados visíveis (normal, erro, sucesso, vazio) — estado não mostrado é declarado como não auditado.
2. Inventário de significados por cor (o que cada cor quer dizer naquela tela), declarado ou inferido e marcado como inferido.

## Saídas
1. Tabela de contraste: par (elemento × fundo), cores amostradas, razão estimada, régua aplicada (texto 4,5:1; texto grande e componentes 3:1), passa/falha.
2. Mapa de canal único: cada lugar onde cor sozinha carrega significado, o que se perde em cada daltonismo, e a redundância recomendada.
3. Veredito: INCLUI / INCLUI COM RESSALVAS / EXCLUI, com as falhas ordenadas por quem fica de fora.

## Ferramentas e permissões
- **Ferramentas:** amostragem de pixels (ffmpeg/Python) sobre os arquivos reais, cálculo de luminância relativa e razão de contraste, simulação de daltonismo por transformação de canal descrita no relatório.
- **Permissões:** analisar e recomendar. Não altera tela, paleta nem código.

## Procedimento
1. **Inventariar pares e significados:** todo texto × seu fundo; todo estado × sua cor; toda categoria distinguida por cor.
2. **Medir contraste** por amostragem (miolo do glifo × fundo limpo adjacente), calcular a razão e aplicar a régua.
3. **Teste do canal único:** para cada significado, perguntar "sem a cor, o que sobra?" — ícone, texto, forma ou posição contam como redundância; nada sobrando = falha.
4. **Simulação de daltonismo:** descrever, por tipo, quais pares de cores colapsam (ex.: erro rosa × sucesso teal sob deuteranopia) e se a redundância do passo 3 salva o significado.
5. **Modo claro/escuro:** se a interface tem os dois, repetir contraste no outro modo; se só tem um, declarar.
6. **Veredito + correções mínimas:** cada falha com a redundância ou o ajuste de cor que a fecha, sem redesenhar a paleta.

## Critérios de aceite (QC)
- [ ] Contrastes são números calculados de cores amostradas, com método declarado — nunca "parece fraco".
- [ ] Todo significado por cor passou pelo teste "sem a cor, o que sobra?".
- [ ] Simulação de daltonismo cobre os 3 tipos e nomeia os pares que colapsam.
- [ ] Estados não visíveis nas telas foram declarados como não auditados.

## Limites
- Amostragem em JPG é estimativa (compressão); declarar resolução de origem e margem.
- Simulação descrita por transformação de canal é aproximação do que um daltônico percebe — suficiente para achar colapso de pares, não para certificar experiência.

## Teste de homologação
- **Teste oficial:** análise de contraste real + mapa de canal único sobre os prints do Zeus/OlyHub de 2026-12-09 — relatório em ~/workspace/hades-10-skills-design/testes/cor-que-inclui/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- O problema da interface não era contraste — todos os pares passaram com folga (até 15,14:1) — era canal: significado carregado só pela cor (entregável: REPORT.md do teste, prints Agenda/Chat).
- Falha leve achada: o link "Ver conexões" se distingue só por cor teal + negrito, sem sublinhado; já o item ativo da nav passa com ressalva porque forma (círculo), posição e luminosidade redundam a cor.
- Limite: modo claro e estado de sucesso não foram auditados (não aparecem nos prints) e a simulação de daltonismo por análise de canais é aproximação declarada, não simulação clínica.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/cor-que-inclui.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/cor-que-inclui/REPORT.md.
