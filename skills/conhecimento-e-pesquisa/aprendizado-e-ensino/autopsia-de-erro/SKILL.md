---
name: autopsia-de-erro
description: "Gera autópsia curta de falha relevante com evidência, causa-raiz classificada e regra nova executável promovida a destino legível (AGENTS.md, SKILL.md ou checklist). Use quando entrega for rejeitada, processo falhar após conserto, erro repetir ou missão fechar com falhas. Não use para erro trivial ou durante emergência."
type: workflow
lifecycle: active
---

# SKILL-HERMES-APR-001 — Autópsia de Erro

- **ID:** SKILL-HERMES-APR-001
- **Versão:** 1.5 (2026-12-28)
- **Status:** TESTED (2026-12-09 — pipeline completo; teste real da remada-baixa v1 com regra do frame de 0,2s confirmada na puxada v2)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "sem isso o agente erra o mesmo erro em outro projeto com outro nome".

## Propósito
Toda falha relevante ganha uma **autópsia** curta e arquivada: o que foi tentado, onde exatamente quebrou (com evidência), causa-raiz distinguível do sintoma e **regra nova** verificável com endereço que impede a repetição. Autópsia sem regra nova executável é só lamento; regra sem autópsia é superstição.

## Quando usar (gatilho)
- Entrega rejeitada pelo Felipe ou reprovada em QC/auditoria.
- Processo falhou no meio e o conserto imediato já foi feito — autópsia é o passo seguinte.
- Mesmo erro aparece pela segunda vez em qualquer frente.
- Fechamento de missão com falhas relevantes no caminho.

## Quando NÃO usar
- Erro trivial corrigido na hora sem lição transferível (typo único) — uma linha no log basta.
- Durante emergência: primeiro estanca, depois autópsia.
- Para culpar pessoas ou outras IAs: examina processo e premissa, nunca caráter.

## Relação com as primas (sem duplicar)
- **AGENTS.md:** destino das regras novas de método. Esta skill é o processo que produz a lição com evidência.
- **Auditoria Cruzada:** audita obra de outro; autópsia é do próprio erro e termina em regra.
- **prova-de-execucao (VER-001):** fornece padrão de evidência. Autópsia sem prova da quebra é narrativa e é rejeitada.
- **adversario-interno:** use esta quando o erro já foi cometido; adversario quando ainda dá para atacar preventivamente.

## Ferramentas e permissões
Ler artefato falho, logs, QC, histórico da frente. Escrever regra no destino somente com aprovação do dono da frente ou do Felipe. Nunca reescreve histórico original.

## Entradas
- Falha: esperado × real, artefato e data.
- Evidência da quebra: frame, log, diff, retorno de ferramenta, veredito.
- Contexto: estratégia, premissas, verificações feitas e não feitas.

## Saídas
Autópsia com: (1) tentado; (2) onde quebrou + evidência; (3) causa-raiz × sintoma; (4) regra nova como verificação executável; (5) endereço da promoção; (6) como conferir na próxima ocorrência.

## Procedimento
### Etapa 1 — Congelar os fatos
1. Registrar esperado × real com artefato exato (versão, hash ou caminho) antes de novas tentativas.
2. Anexar evidência da quebra. Sem evidência → aplicar VER-001: quebra = NÃO VERIFICADA.

### Etapa 2 — Dissecar
1. Reconstruir cadeia: premissa → estratégia → verificação (ou ausência) → quebra.
2. Separar sintoma de causa-raiz: "que verificação ou premissa, se diferente, teria impedido?" Descer pelo menos um nível.
3. Classificar: premissa falsa, verificação ausente, verificação insuficiente, ferramenta inadequada, instrução ambígua ou limite real da ferramenta.

### Etapa 3 — Formular e promover a regra
1. Escrever regra como verificação executável com ponto de aplicação nomeado.
2. Promover para o destino onde será lida no momento certo: checklist de QC da frente > SKILL.md da frente > AGENTS.md (somente o geral).
3. Registrar o endereço na autópsia. Regra sem endereço não é promovida.

### Etapa 4 — Verificar a regra na próxima ocorrência
1. Na próxima execução do mesmo tipo, conferir se a regra foi aplicada e se a falha se repetiu.
2. Repetiu com regra aplicada → regra errada: nova autópsia referenciando a anterior. Não repetiu → confirmar na autópsia original.

## Travas (invioláveis)
- Sem regra nova executável promovida, autópsia não fecha.
- Falha original não se edita: autópsia acrescenta.
- Causa-raiz exige cadeia demonstrada. "Erro do modelo" sem cadeia é desistência.
- Regra vaga ("prestar mais atenção") não promove.

## Checklist da autópsia
- [ ] Esperado × real com artefato identificado
- [ ] Evidência da quebra anexada (ou ausência via VER-001)
- [ ] Cadeia premissa → estratégia → verificação → quebra reconstruída
- [ ] Causa-raiz separada do sintoma e classificada
- [ ] Regra nova executável formulada e promovida com endereço
- [ ] Verificação da regra prevista para próxima ocorrência

## Critérios de aceite
- Toda falha relevante tem autópsia completa arquivada na frente.
- Toda autópsia fechada tem regra promovida em endereço legível.
- Nenhuma falha se repete terceira vez sem referência às autópsias anteriores.

## Limites
- Se evidência se perdeu, registrar a perda como parte da causa.
- Promover regra para cada micro-erro incha checklists; classificação da Etapa 2 decide o que merece regra.
- Regra promovida que atrapalha sem impedir falha sai pela mesma porta.

## Common pitfalls
- Confundir sintoma com causa-raiz (ex: "o modelo errou" sem cadeia).
- Promover regra vaga que não é verificável na próxima execução.
- Editar o registro original da falha em vez de acrescentar a autópsia.

## Teste de homologação
Passa quando autópsia real completa roda sobre falha real documentada (cadeia + causa classificada + regra promovida) com veredito do Felipe.

## Fontes
1. Proposta do Hades (2026-12-09).
2. Precedente interno: rejeição da remada-baixa v1 → regra do frame de 0,2s no QC da Fábrica de Vídeos.
3. AGENTS.md como destino das lições duráveis.

## Changelog
- v1.0 (2026-12-09): criação.
- v1.1–v1.3: auditorias e frontmatter.
- v1.4 (2026-12-25): densificação, remoção de fluff residual, reforço de travas e checklist. Poseidon daily audit.
- v1.5 (2026-12-28): adição de Common pitfalls para reduzir erros de aplicação. Poseidon daily audit.

## Evidências de homologação
- 2026-12-09: TESTED — autópsia real da remada-baixa v1. Cadeia completa, causa classificada (verificação insuficiente), regra do frame de 0,2s confirmada na puxada v2. Entregável: ~/workspace/hades-10-skills/testes/autopsia-de-erro/REPORT.md.
