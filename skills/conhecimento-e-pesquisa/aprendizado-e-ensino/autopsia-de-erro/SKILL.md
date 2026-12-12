---
name: autopsia-de-erro
description: "Gera autópsia curta de falha relevante com evidência, causa-raiz e regra nova executável promovida a destino legível (AGENTS.md, SKILL.md ou checklist). Use quando entrega for rejeitada, processo falhar após conserto, erro repetir ou missão fechar com falhas. Não use para erro trivial ou durante emergência."
type: workflow
lifecycle: active
---

# SKILL-HERMES-APR-001 — Autópsia de Erro

- **ID:** SKILL-HERMES-APR-001
- **Versão:** 1.3 (2026-12-12)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: autópsia real da remada-baixa v1 (Fábrica de Vídeos) — cadeia completa, causa classificada (verificação insuficiente) e regra do frame de 0,2s confirmada na ocorrência seguinte (puxada v2); entregável e QC em ~/workspace/hades-10-skills/testes/autopsia-de-erro/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "sem isso o agente erra o mesmo erro em outro projeto com outro nome".

## Propósito
Toda falha relevante ganha uma **autópsia** curta e arquivada: o que foi tentado, onde exatamente quebrou (com a evidência da quebra), a causa-raiz distinguível do sintoma, e a **regra nova** — verificável e com endereço (arquivo, checklist, trava de skill) — que impede a repetição. Autópsia sem regra nova executável é só lamento; regra nova sem autópsia é superstição. A skill fecha o ciclo: a regra nasce da autópsia e é promovida pro lugar onde o próximo agente vai realmente lê-la (AGENTS.md, SKILL.md da frente, checklist de QC).

## Quando usar (gatilho)
- Uma entrega foi rejeitada pelo Felipe ou reprovada em QC/auditoria.
- Um processo falhou no meio (deploy, sync, geração, chamada) e o conserto imediato já foi feito — a autópsia é o passo seguinte, não o substituto do conserto.
- O mesmo erro aparece pela segunda vez em qualquer frente: autópsia obrigatória, sem exceção.
- Fechamento de missão com falhas relevantes no caminho.

## Quando NÃO usar
- Erro trivial corrigido na hora sem custo nem lição transferível (typo, comando errado único) — registrar em uma linha no log basta.
- Durante a emergência: primeiro conserta/estanca, depois autópsia. Autópsia não atrasa resposta a incidente vivo.
- Pra culpar pessoas ou outras IAs: a autópsia examina processo e premissa, nunca caráter.

## Relação com as primas (sem duplicar)
- **AGENTS.md:** é o **destino** das regras novas de método de trabalho (convenções e lições duráveis). Esta skill é o **processo** que produz a lição com evidência; a regra promovida mora lá (ou na skill da frente), não num cemitério de autópsias.
- **Auditoria Cruzada do Olympus:** audita a **obra** de outro agente sobre o log. A autópsia é do **próprio** erro, feita por quem errou (ou por quem detectou), e termina em regra — a auditoria cruzada pode disparar uma autópsia, mas não a substitui.
- **prova-de-execucao (VER-001):** fornece o padrão de evidência que a autópsia usa pra provar onde quebrou. A autópsia sem prova da quebra é narrativa, e esta skill a rejeita pelo mesmo portão.

- **adversario-interno (SEG-003):** Use autopsia-de-erro quando o erro já foi cometido e é preciso aprender com ele (causa-raiz + regra nova); use adversario-interno quando ainda dá para atacar preventivamente a entrega antes de ela sair.

## Ferramentas e permissões
- **Ferramentas:** o artefato que falhou e suas versões, logs e relatórios de QC, o histórico da frente (CONTINUAR.md, qa-reports), e os destinos de promoção da regra (AGENTS.md, SKILL.md, checklists).
- **Permissões:** ler, registrar a autópsia e — com a regra aprovada pelo dono da frente (ou pelo Felipe, quando a regra muda convenção geral) — escrever a regra no destino. Autópsia não reescreve histórico: o registro da falha original permanece.

## Entradas
- **A falha:** o que era esperado × o que aconteceu, com o artefato e a data.
- **A evidência da quebra:** frame, log, diff, retorno de ferramenta, veredito de QC ou do Felipe.
- **O contexto da tentativa:** estratégia usada, premissas assumidas, verificações feitas (e as não feitas).

## Saídas
- **A autópsia** (arquivo ou seção no relatório da frente), com: (1) o tentado; (2) onde quebrou, com evidência; (3) causa-raiz × sintoma; (4) a regra nova, formulada como verificação executável ("antes de X, conferir Y em Z"); (5) o endereço onde a regra foi promovida; (6) como conferir se a regra está funcionando (próxima ocorrência).
- **A regra promovida** no destino (AGENTS.md / SKILL.md / checklist), com data e referência à autópsia.

## Procedimento
### Etapa 1 — Congelar os fatos
1. Registrar esperado × real com o artefato exato (versão, hash ou caminho) antes que novas tentativas sobrescrevam a cena.
2. Anexar a evidência da quebra; sem evidência, aplicar VER-001: a quebra é `NÃO VERIFICADA` e a autópsia diz isso.

### Etapa 2 — Dissecar
1. Reconstruir a cadeia: premissa → estratégia → verificação (ou ausência dela) → quebra.
2. Separar sintoma de causa-raiz: a pergunta é "que verificação ou premissa, se diferente, teria impedido?" — a primeira resposta raramente é a raiz; descer pelo menos um nível.
3. Classificar a causa: premissa falsa, verificação ausente, verificação insuficiente, ferramenta inadequada, instrução ambígua, ou limite real da ferramenta.

### Etapa 3 — Formular e promover a regra
1. Escrever a regra como verificação executável com ponto de aplicação nomeado ("em todo clipe de polia, conferir no frame de 0,2s a origem do cabo").
2. Promover pro destino onde ela será lida no momento certo: checklist de QC da frente > SKILL.md da frente > AGENTS.md (só o que é geral).
3. Registrar na autópsia o endereço da promoção; regra sem endereço é regra não promovida.

### Etapa 4 — Verificar a regra na próxima ocorrência
1. Na próxima execução do mesmo tipo, conferir explicitamente se a regra foi aplicada e se a falha se repetiu.
2. Repetiu com a regra aplicada → a regra está errada: nova autópsia, referenciando a anterior. Não repetiu → registrar a confirmação na autópsia original.

## Travas (invioláveis)
- **Sem regra nova, sem autópsia fechada:** relatório de falha sem regra executável promovida fica aberto, marcado como tal.
- **A falha original não se edita:** autópsia acrescenta; nunca reescreve o registro do que aconteceu.
- **Causa-raiz com evidência:** "foi um erro do modelo" sem a cadeia premissa→quebra demonstrada não é causa — é desistência.
- **Regra vaga não promove:** "prestar mais atenção" não é regra; regra tem verificação, ponto de aplicação e endereço.

## Checklist da autópsia
- [ ] Esperado × real registrados com artefato identificado
- [ ] Evidência da quebra anexada (ou ausência declarada via VER-001)
- [ ] Cadeia premissa → estratégia → verificação → quebra reconstruída
- [ ] Causa-raiz separada do sintoma e classificada
- [ ] Regra nova executável formulada e promovida com endereço
- [ ] Verificação da regra prevista pra próxima ocorrência

## Critérios de aceite
- Toda falha relevante (rejeição do Felipe, reprovação de QC, repetição) tem autópsia completa arquivada na frente.
- Toda autópsia fechada tem regra promovida em endereço relível.
- Nenhuma falha se repete terceira vez sem que as autópsias anteriores estejam referenciadas.

## Limites
- **Autópsia não ressuscita contexto perdido:** se a evidência da quebra se perdeu, a autópsia registra a perda como parte da causa (e a regra pode ser justamente sobre preservar evidência).
- **Regra demais também é falha:** promover regra pra cada micro-erro incha os checklists até ninguém lê-los; a classificação da Etapa 2 decide o que merece regra e o que merece só uma linha de log.
- **A regra vale até ser refutada:** regra promovida que atrapalha sem impedir falha sai pela mesma porta — nova autópsia, referenciando a regra removida.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma autópsia real completa rodar sobre uma falha real documentada — cadeia reconstruída com evidência, causa classificada e regra executável promovida pro endereço certo — com o veredito do Felipe sobre a autópsia.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 4 da lista das 10.
2. **Precedente interno (2026-12-09):** a rejeição da remada-baixa v1 pelo Felipe gerou a regra do frame de 0,2s + checagem de geometria de polia no QC da Fábrica de Vídeos — autópsia informal que esta skill formaliza.
3. **AGENTS.md (convenções do workspace):** destino das lições duráveis de método; a autópsia é o processo que as produz com evidência.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/autopsia-de-erro.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- **v1.3 (2026-12-12):** frontmatter YAML adicionado com description forte e triggers; densificação mínima; checklist reforçado. Poseidon daily audit.

## Evidências de homologação
- 2026-12-09: TESTED — autópsia real da remada-baixa v1 (Fábrica de Vídeos) — cadeia completa, causa classificada (verificação insuficiente) e regra do frame de 0,2s confirmada na ocorrência seguinte (puxada v2). Entregável e QC: ~/workspace/hades-10-skills/testes/autopsia-de-erro/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `~/workspace/hades-10-skills/testes/autopsia-de-erro/REPORT.md`, fonte primária `lote-1-QA.md`): na remada-baixa v1 a quebra foi na verificação, não na geração — causa-raiz classificada como verificação insuficiente.
- O que travou o QC antigo: amostragem em 1s/3,5s/6s/8,5s não via o defeito de abertura (0–1s) e a lista não tinha item de geometria de polia — a amostragem cobria o defeito esperado, não os defeitos reais já conhecidos do gerador.
- Regra nascida e verificada: amostrar desde 0,2s + conferir origem/trajetória do cabo em exercício de polia, promovida ao QC da Fábrica — na ocorrência seguinte (puxada-alta-peito v2) o mesmo defeito de abertura foi detectado pelo QC, não pelo Felipe.
