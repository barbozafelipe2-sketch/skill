---
name: preparacao-fdm
description: "Transforma modelo aprovado na auditoria em especificação completa de fatiamento FDM: orientação, altura de camada, paredes, preenchimento, suportes, adesão, costura e temperaturas de partida por material. Use para preparar impressão FDM, configurar fatiador (PrusaSlicer/Orca/Bambu/Cura) ou trocar material. Gatilhos: preparação FDM, fatiamento, orientação de impressão, suportes, temperaturas PLA/PETG/ABS, folha de configuração FDM."
---

# SKILL-HERMES-3D-005 — Preparação para Impressão FDM

- **ID:** SKILL-HERMES-3D-005
- **Fonte:** Proposta Athena nº 25 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.2
- **Status:** TESTED (2026-12-09, programa horário de testes: folha de configuração completa pra peça real aprovada — suporte de parede da rodada cad-parametrico, PETG/funcional leve — com orientação decidida por medição de overhang em trimesh (11,92% de área pra baixo × 18,27%/20,33% das alternativas), os 9 blocos preenchidos sem campo vazio, única face funcional com suporte como exceção justificada com mitigação, estimativas marcadas como estimativa e nenhum G-code alegado (sem fatiador na VM — a folha executável é a saída prevista); QC 18/18; evidência em ~/workspace/skill-testing/preparacao-fdm-test/REPORT.md + SHEET.md)

## Objetivo
Transformar um modelo aprovado na auditoria (SKILL-HERMES-3D-004) numa especificação de fatiamento FDM completa e justificável — orientação, suportes, adesão, paredes, preenchimento e parâmetros por material — pronta para executar no fatiador (PrusaSlicer/OrcaSlicer/Bambu Studio/Cura) ou entregar como folha de configuração.

## Quando usar (gatilho)
- Modelo aprovado vai ser fatiado para uma impressora FDM específica.
- Uma peça funcional precisa de resistência em direção conhecida (paredes/preenchimento orientados).
- Troca de material (PLA → PETG/ABS/TPU) exige re-preparar, não só trocar a temperatura.

## Quando NÃO usar
- Impressão em resina (MSLA/DLP) → SKILL-HERMES-3D-006.
- Malha com defeitos (furos, não-manifold, normais) ainda não reparada → SKILL-HERMES-3D-003 antes desta.
- Decidir se a peça é imprimível (parede fina, overhang, escala) → SKILL-HERMES-3D-004; esta skill prepara o que a auditoria aprovou.
- Ajuste/tolerância de encaixe como problema isolado → SKILL-HERMES-3D-008.

## Entradas
- Modelo + veredito da auditoria 004 (orientação candidata e achados).
- Impressora: volume útil, diâmetro do bico, mesa e gabinete (aberta/fechada).
- Material e finalidade da peça (decorativa, funcional leve, funcional sob carga).

## Procedimento
1. **Orientação:** fixe a orientação priorizando (nesta ordem) faces funcionais sem suporte, resistência na direção da carga (camadas nunca devem "descolar" sob tração — a força deve correr ao longo das linhas, não entre camadas) e estabilidade na mesa.
2. **Altura de camada:** 0,2 mm padrão (bico 0,4); 0,12–0,16 para detalhe vertical; 0,28 para protótipo rápido. Camada inicial 0,2–0,24 para adesão.
3. **Paredes antes de preenchimento:** resistência vem de perímetros — 3–4 paredes em peça funcional, 2 em decorativa. Preenchimento: 10–15% decorativo, 20–40% funcional (giroide ou grade), 100% só em peça pequena sob carga real.
4. **Suportes:** só onde o overhang passa de ~45–50°; prefira suporte em árvore para orgânico e normal para face plana; defina folga Z do suporte (0,2 mm típico) e proteja faces funcionais com bloqueadores de suporte.
5. **Adesão:** skirt para purgar; brim de 5–8 mm em peça alta/estreita ou material que empena (ABS/ASA); raft só como último recurso. Primeira camada: velocidade 30–50% da nominal.
6. **Temperaturas de partida (declarar como ponto de partida, não verdade):** PLA 190–220 °C / mesa 55–65; PETG 230–250 / 75–85; ABS/ASA 240–260 / 95–110 **com gabinete**; TPU 220–240 / 40–60, velocidade baixa e extrusão direta preferencial.
7. **Costura (seam):** posicione atrás ou alinhada; em peça cilíndrica funcional, declare que a costura é o ponto fraco e posicione longe da carga.
8. **Estimativa e checklist pré-impressão:** tempo e gramas estimados pelo fatiador; mesa limpa/nivelada, filamento seco (PETG/TPU/náilon estalam e fazem stringing quando úmidos), primeira camada supervisionada.

## Saídas
- Folha de configuração completa por peça: orientação, camada, paredes, preenchimento, suporte, adesão, temperaturas, costura, estimativas.
- Quando houver fatiador conectado: o projeto fatiado/G-code gerado e conferido (tempo, peso, prévia das primeiras camadas).

## Ferramentas/permissões
**Gerar G-code exige fatiador instalado/conectado — sem ele, esta skill entrega a folha de configuração executável, não G-code verificado.** Não envia nada para a impressora sem instrução explícita.

## Limites
- Temperaturas e velocidades são **pontos de partida por classe de material**; cada máquina/filamento pede calibração (torre de temperatura, cubo) — afirmar valor exato sem calibração é chute.
- Resistência entre camadas (Z) é sempre menor que no plano; peça sob carga crítica exige teste físico, não confiança na folha.
- Estimativas de tempo/peso do fatiador variam ±10% na prática.
- Gabinete e ventilação para ABS/ASA não são opcionais em peça grande: sem gabinete, o veredito honesto é trocar de material ou dividir a peça.

## Edge cases comuns
- Peça muito alta e fina: brim obrigatório + velocidade de impressão reduzida nas camadas superiores.
- Material híbrido ou multicor: planejar purga e ordem de troca de filamento.
- Peça com furos funcionais: orientar para que o eixo do furo fique no plano XY quando possível para melhor circularidade.

## Critério de pronto/teste
- Folha cobre todos os itens (orientação → checklist) sem campo vazio.
- Toda face funcional está livre de suporte ou com a exceção justificada.
- Material × temperatura × gabinete coerentes entre si.
- Estimativa de tempo/material presente e marcada como estimativa.

## Checklist de verificação
- [ ] Frontmatter YAML válido.
- [ ] Orientação prioriza faces funcionais e resistência na direção da carga.
- [ ] Paredes definidas antes do preenchimento.
- [ ] Suportes só acima de 45–50° com folga Z e bloqueadores em faces funcionais.
- [ ] Temperaturas marcadas como ponto de partida.
- [ ] Folha sem campos vazios.
- [ ] Estimativas marcadas como estimativa.
- [ ] Material × gabinete coerente (ABS/ASA com gabinete).
- [ ] Edge cases relevantes considerados.

## Evidências de homologação
- **2026-12-09 — TESTED:** folha completa executada sobre peça real do programa (suporte de parede, STL watertight 55,0 × 36,7 × 50,0 mm, 19,74 cm³), impressora declarada classe Ender-3 (bico 0,4, gabinete aberto), PETG funcional leve. Orientação escolhida por medição, não por palpite: área voltada pra baixo 11,92% (como modelada) × 18,27% (rot. X ±90°) × 20,33% (rot. Y 90°), carga ao longo das linhas das paredes. Critério de pronto conferido item a item por script (18/18): folha sem campo vazio, face funcional com suporte só como exceção justificada (teto do slot, folga Z 0,20 + bloqueadores nas demais faces), material × temperatura × gabinete coerentes (PETG 240/80 como ponto de partida declarado), estimativas presentes e marcadas (≈23 g, ≈50–70 min, sem fatiador). Relatório: ~/workspace/skill-testing/preparacao-fdm-test/REPORT.md. Sem espelho em ~/workspace/skill-repo/ — verificado nesta rodada.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 9: adicionada a seção Quando NÃO usar (resina → 3D-006; malha defeituosa → 3D-003; imprimibilidade → 3D-004; tolerância isolada → 3D-008). Versão **Versão:** 1.0 → **Versão:** 1.0.1. Nenhuma promoção a TESTED (auditar o texto não é usar a skill).

**Changelog — auditoria Poseidon 2026-12-18 (v1.1):** adicionado frontmatter YAML padrão com description forte e triggers. Adicionado Checklist de verificação. Versão 1.0.1 → 1.1. Conteúdo, evidências TESTED e procedimento preservados.

**Changelog — auditoria Poseidon 2026-12-20 (v1.2):** adicionada seção Edge cases comuns. Reforçado checklist. Versão 1.1 → 1.2.
