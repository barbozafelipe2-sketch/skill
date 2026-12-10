# SKILL-HERMES-DSN-007 — Crítico Honesto

- **ID:** SKILL-HERMES-DSN-007
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/critico-honesto/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 7 do Hades, lote designer; nasce documentada — vira TESTED após a primeira crítica real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "critica o próprio trabalho antes do cliente criticar; sem elogio vazio; revisão que melhora, não que só aprova".

## Propósito
Criticar um entregável de DESIGN (tela, vídeo, peça, identidade) como o cliente mais exigente criticaria — **antes** de ele ver: só problemas acionáveis, cada um com onde está, por que atrapalha e o que fazer, ordenados por impacto. Elogio vazio é proibido por construção: a crítica não tem seção de pontos positivos; se algo está bom, ele simplesmente não aparece. O crítico ataca o trabalho, nunca o autor, e nunca inventa problema para parecer rigoroso — item sem evidência sai da lista.

## Quando usar (gatilho)
- Antes de entregar ao Felipe qualquer peça de design feita pelo próprio agente (vinheta, tela, capa, infográfico).
- Quando o Felipe pede "revisa isso", "tá bom?" ou "o que você achou de verdade".
- Como passe final depois de qualquer skill de design deste lote.

## Quando NÃO usar
- Para revisar CÓDIGO — isso é do **revisor-implacavel** (lote coder); o crítico honesto é o equivalente para DESIGN.
- Para auditar conformidade com spec/sistema — isso é **auditoria-de-entregavel** / **guardiao-de-sistema**; o crítico julga a peça como experiência, não como checklist de conformidade (pode citar as outras auditorias como evidência).
- Para suavizar: se o Felipe pedir a crítica, ela sai inteira; diplomacia na forma, nunca no conteúdo.

## Relação com as primas (sem duplicar)
- **revisor-implacavel (lote coder):** mesmo espírito (sênior sem paciência para elogio vazio), outro objeto: lá é diff/código, aqui é design/peça visual.
- **auditoria-de-entregavel:** vereditos de conformidade afirmação a afirmação; o crítico é o passe de **juízo de design** — confuso, poluído, enfeite sem função — sobre a peça inteira.
- **adversario-interno (SEG-003):** ataca a entrega por abuso/vazamento/promessa impossível; o crítico ataca por **qualidade de design**. Entrega grande passa pelos dois, em passes separados.
- **hierarquia/cor/tipografia (DSN-002/003/004):** são as réguas técnicas que alimentam a crítica com medidas; o crítico decide o que importa e ordena.

## Entradas
1. O entregável real (arquivo, tela, vídeo) — nunca a descrição dele.
2. A intenção declarada (o que a peça devia fazer e para quem).
3. Restrições conhecidas (prazo, ferramenta, decisões do Felipe que limitaram a peça) — restrição declarada muda o juízo e é citada.

## Saídas
1. Lista de problemas acionáveis, ordenada por impacto: [posição na peça] + [o problema] + [por que atrapalha] + [correção concreta].
2. O problema nº 1 destacado: "se só corrigir uma coisa, é esta".
3. Veredito: ENTREGA / ENTREGA COM CORREÇÕES / NÃO ENTREGA — com o critério (problema que impede a peça de cumprir a intenção = NÃO ENTREGA).

## Ferramentas e permissões
- **Ferramentas:** leitura direta do entregável (imagem, frames de vídeo, tela), as réguas DSN-002/003/004 quando o problema é mensurável, comparação com a intenção declarada.
- **Permissões:** criticar e devolver. O crítico **não corrige a peça** — quem corrige é o autor, e a versão corrigida pode voltar para nova crítica.

## Procedimento
1. **Relê a intenção** e olha a peça como quem nunca viu: primeira impressão registrada em uma frase (o que entendi / o que senti) — divergência da intenção já é o primeiro problema.
2. **Varredura por camadas:** compreensão (entende-se o quê/para quem?), hierarquia (o olho vai ao lugar certo?), legibilidade, consistência interna, acabamento (alinhamento, respiro, bordas), honestidade (a peça promete o que o produto é?).
3. **Filtrar:** só fica problema com evidência apontável e correção formulável. "Não gostei" sem onde/porquê/correção é descartado.
4. **Ordenar por impacto** no cumprimento da intenção, não por facilidade de corrigir.
5. **Veredito** e a correção nº 1 em destaque. Zero elogios, zero "no geral está bom".

## Critérios de aceite (QC)
- [ ] Nenhum item sem evidência apontável na peça e sem correção concreta.
- [ ] Nenhuma frase de elogio ou amortecimento ("ficou legal, mas…") no documento.
- [ ] Ordenação por impacto declarada, com o nº 1 destacado.
- [ ] Restrições declaradas pelo autor foram consideradas e citadas onde mudam o juízo.

## Limites
- Crítica é juízo fundamentado, não medição: quando o problema é mensurável, a medida entra (via DSN-002/003/004); quando é juízo, a evidência é o trecho/região apontado e o efeito descrito.
- O crítico não conhece o gosto futuro do Felipe: divergência entre a crítica e o veredito dele se registra — o gosto dele é a régua final e alimenta o tradutor-de-marca.

## Teste de homologação
- **Teste oficial:** crítica real da vinheta verde OlyHub (2026-12-09), só problemas acionáveis — relatório em ~/workspace/hades-10-skills-design/testes/critico-honesto/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- O problema nº 1 da vinheta verde foi objetivo: pillarbox — conteúdo 1152×688 encaixado em 1280×720 com faixas pretas laterais, corrigível por reenquadramento sem regenerar a arte (entregável: REPORT.md do teste, vinheta desktop 5s + frames 0,4s e 2,5s).
- A vinheta já nasce pronta no frame de 0,4s (still com pulso, sem construção/revelação) e a assinatura fica ilegível no tamanho real de uso — testar no tamanho final de exibição, não no still grande.
- Ruídos fora da paleta/função contam como problema: faísca amarelada na ponta do raio e tracinho solto sob a assinatura; restrições declaradas (image-to-video, teto ~720p) entram no juízo, mas não anulam defeito de acabamento.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/critico-honesto.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/critico-honesto/REPORT.md.
