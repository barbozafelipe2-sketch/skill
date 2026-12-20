---
name: preparacao-resina
description: "Prepara modelos para impressão em resina (MSLA/DLP): orientação anti-sucção, esvaziamento com drenos, suportes por classe, exposição de partida e pós-impressão (lavagem/cura). Segurança (EPI) é o primeiro passo. Use para miniatura, joia, protótipo visual ou peça oca em resina. Gatilhos: preparação resina, MSLA, esvaziamento, drenos, ilhas, exposição resina, lavagem e cura."
---

# SKILL-HERMES-3D-006 — Preparação para Impressão em Resina

- **ID:** SKILL-HERMES-3D-006
- **Fonte:** Proposta Athena nº 26 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Preparar modelos para impressão em resina (MSLA/LCD/DLP): orientação anti-sucção, esvaziamento com drenos, suportes por classe, parâmetros de exposição de partida e o fluxo pós-impressão (lavagem e cura) — com a segurança do manuseio tratada como parte do procedimento, não como nota de rodapé.

## Quando usar (gatilho)
- Peça de alto detalhe (miniatura, joia, protótipo visual) vai para a impressora de resina.
- Peça oca ou grande precisa de esvaziamento e drenos bem posicionados.
- Falha anterior por sucção, ilha ou delaminação pede re-preparação (diagnóstico na SKILL-HERMES-3D-010).

## Quando NÃO usar
- Impressão FDM → SKILL-HERMES-3D-005.
- Malha com defeitos (furos, não-manifold, normais) ainda não reparada → SKILL-HERMES-3D-003 antes desta.
- Diagnosticar uma peça que já falhou na impressão → SKILL-HERMES-3D-010; esta skill é a re-preparação indicada por aquele diagnóstico.
- Ajuste/tolerância de encaixe como problema isolado → SKILL-HERMES-3D-008.

## Entradas
- Modelo + veredito da auditoria 004 (ilhas e áreas de sucção identificadas).
- Impressora: tamanho/resolução da tela, altura útil; tipo de resina (padrão, tough, flexível, lavável em água, castable).
- Finalidade da peça (visual, funcional, molde) e se será oca ou maciça.

## Procedimento
1. **Segurança primeiro:** resina não curada é tóxica ao contato — luvas de nitrila, óculos, ventilação; papel e resíduos contaminados vão para cura UV antes do descarte. Sem EPI, não há preparação.
2. **Orientação:** incline a peça (tipicamente 10–30°) para reduzir área por camada e força de sucção; nenhuma face plana grande paralela à tela; a face mais detalhada voltada para longe da plataforma.
3. **Esvaziamento (peça grande/oca):** parede de 1,5–3,0 mm uniforme; **dois furos no mínimo** (um dreno, um respiro), ≥ 3 mm, posicionados para escoar na orientação de impressão e disfarçáveis na peça final. Peça oca sem furo = bomba de sucção e resina presa: proibido.
4. **Ilhas:** toda região que começa no ar precisa de suporte — rode a detecção de ilhas do fatiador e trate cada uma; ilha sem suporte é falha garantida e sujeira no tanque.
5. **Suportes por classe:** leves (ponta 0,2–0,3 mm) para detalhe fino, médios (0,4–0,5) gerais, pesados (0,6+) para sustentar início de peça grande; densidade maior na primeira porção da peça, onde a força de descolamento é maior.
6. **Parâmetros de partida (declarar como ponto de partida):** camadas base 4–8 com exposição longa (20–40 s), camadas normais 1,5–3,5 s conforme resina/tela (mono = faixa baixa); altura de elevação 5–8 mm, velocidade de elevação conservadora em peça grande. **Calibração obrigatória** com matriz de validação antes de confiar nos números.
7. **Pós-impressão:** remover suportes após lavar (ou antes, com água morna, conforme a resina), lavar em IPA (ou água, se lavável) em dois banhos, secar completamente, cura UV final conforme a resina (tipicamente 2–10 min por lado), e só então lixar/montar.

## Saídas
- Folha de preparação: orientação, esvaziamento/drenos (posição e Ø), mapa de suportes por classe, parâmetros de partida, sequência de lavagem/cura.
- Quando houver fatiador conectado: arquivo fatiado conferido (ilhas = 0 sem suporte, drenos presentes).

## Ferramentas/permissões
**Fatiar e validar ilhas/suportes exige fatiador de resina conectado (Lychee/Chitubox/equivalente) — sem ele, esta skill entrega a folha executável e declara a detecção de ilhas como não executada.** Não comanda impressora nem estação de cura sem instrução explícita.

## Limites
- Tempo de exposição **não é transferível** entre resina/impressora: os valores aqui são faixa de partida; sem matriz de calibração impressa e lida, qualquer número é hipótese.
- Resina tem encolhimento e fragilidade próprios: encaixe funcional em resina padrão pede folga maior e teste (SKILL-HERMES-3D-008).
- Peça oca mal drenada pode rachar dias depois (resina líquida presa) — dreno não é opcional nem cosmético.
- Nada aqui substitui a ficha de segurança (SDS) da resina específica.

## Edge cases comuns
- Peça muito fina ou detalhada: reduzir densidade de suportes e usar pontas menores para minimizar marcas.
- Resina lavável em água: seguir protocolo específico de lavagem para evitar resíduos.
- Peça oca grande: verificar que os drenos não ficam bloqueados pela orientação de impressão.

## Critério de pronto/teste
- EPI e ventilação declarados no início da folha, não no fim.
- Peça oca tem ≥ 2 furos (Ø ≥ 3 mm) com posição justificada.
- Ilhas: zero sem suporte (verificado em ferramenta ou declarado como não verificado).
- Exposição marcada como "partida — calibrar" e plano de calibração indicado.

## Checklist de verificação
- [ ] Frontmatter YAML válido.
- [ ] Segurança (EPI/ventilação) no início do procedimento.
- [ ] Orientação 10–30° sem face plana grande paralela à tela.
- [ ] Peça oca com ≥2 furos ≥3 mm justificados.
- [ ] Ilhas tratadas ou declaradas não verificadas.
- [ ] Exposição marcada como ponto de partida com plano de calibração.
- [ ] Sequência de lavagem/cura completa.
- [ ] Edge cases relevantes considerados.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 9: adicionada a seção Quando NÃO usar (FDM → 3D-005; malha defeituosa → 3D-003; diagnóstico de falha já impressa → 3D-010, referência conferida e existente). Versão **Versão:** 1.0 → **Versão:** 1.0.1. Nenhuma promoção a TESTED (auditar o texto não é usar a skill).

**Changelog — auditoria Poseidon 2026-12-18 (v1.1):** adicionado frontmatter YAML padrão com description forte e triggers. Adicionado Checklist de verificação. Versão 1.0.1 → 1.1. Conteúdo, procedimento e limites preservados.

**Changelog — auditoria Poseidon 2026-12-20 (v1.2):** adicionada seção Edge cases comuns. Reforçado checklist. Versão 1.1 → 1.2.
