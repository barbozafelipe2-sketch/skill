# SKILL-HERMES-NEG-011 — Jurídico Operacional (triagem e organização, sem fingir ser advogado)

- **ID:** SKILL-HERMES-NEG-011
- **Versão:** 1.1 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "legal (operações)"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Organizar a vida jurídica da operação pra nada vencer ou se perder: registro único de contratos e prazos, triagem de qualquer papel legal que chega (o que é, urgência, quem resolve) e preparação do dossiê limpo pro advogado/contador quando o assunto passa da triagem.

## Quando usar
- Ao assinar, receber ou renovar qualquer contrato da operação.
- Quando chega notificação, cobrança formal, intimação ou papel oficial desconhecido.
- Antes de consultar advogado: chegar com o dossiê organizado economiza hora cara.

## Quando NÃO usar
- Pra aconselhar juridicamente: esta skill **nunca** interpreta lei como parecer nem recomenda tese — tria, organiza e encaminha.
- Pra escrever contrato do zero → `contrato-anti-vagueza` (COM-001) cobre clareza de escopo entre as partes; contrato com risco vai a advogado.
- Pra imigração → `documentacao-imigratoria-us` (PESQ-005) tem o fluxo documental próprio.

## Entradas
- O documento/papel concreto (contrato, notificação, e-mail formal) — triagem é sobre o papel real, não sobre relato.
- Registro de contratos vigente (ou a ausência dele, declarada).
- Prazos mencionados no próprio documento, copiados dele.

## Procedimento
### Etapa 1 — Registro único
1. Todo contrato entra no registro: partes, objeto, valor, início, fim/renovação, cláusula de saída, onde está o arquivo.
2. Prazo de renovação/cancelamento ganha alerta com antecedência (cruza com FIN-001 quando é assinatura).
### Etapa 2 — Triagem de papel novo
1. Classificar em 1 passada: (a) informativo, (b) exige resposta até data X, (c) exige dinheiro, (d) exige profissional (advogado/contador), (e) suspeito/fraude.
2. Suspeito: verificar pelo canal oficial independente (nunca pelo link/telefone do próprio papel) antes de qualquer ação — regra da casa pras cobranças.
3. Prazo copiado do documento, com a página/trecho; prazo não localizado = 'prazo não localizado no documento', nunca estimado.
### Etapa 3 — Dossiê pro profissional
1. Montar: cronologia de 1 página, documentos na ordem, perguntas numeradas pro profissional.
2. Registrar a orientação recebida e a decisão do Felipe; orientação verbal vira registro escrito no mesmo dia.
### Etapa 4 — Revisão trimestral
1. Varredura do registro: contratos vencendo, obrigações recorrentes, papéis sem dono. Item sem dono ganha dono ou é encerrado.

## QC / Critérios de aceite
- [ ] Todo contrato da operação no registro com cláusula de saída e arquivo localizado
- [ ] Todo papel novo triado em até 1 dia útil com classe e próximo passo nomeados
- [ ] Prazos sempre copiados do documento-fonte (zero prazo de memória)
- [ ] Nenhuma recomendação jurídica emitida pela skill — só triagem e encaminhamento

## Limites
- **Não é advocacia:** parecer, tese e estratégia legal são do advogado licenciado na jurisdição do caso.
- Papel com prazo judicial/processual é sempre classe (d) no mesmo dia — triagem não segura prazo de tribunal.
- Documentos pessoais e da operação ficam separados no registro (esferas diferentes, acessos diferentes).

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Checklist de conformidade de dados pessoais (LGPD/GDPR — triagem operacional)

Isto é triagem e organização, não parecer jurídico: a seção levanta o estado e os riscos; decisão legal com consequência é de advogado. Dito isso, operação que trata dado pessoal sem este checklist está improvisando com a lei.

**Pra cada base/processo que toca dado pessoal, responder por escrito:**
1. **Quais dados e de quem:** inventário (nome, contato, documento, dado sensível — saúde, biometria, menor de idade elevam o nível de cuidado e de risco).
2. **Finalidade declarada:** pra que cada dado é usado. Dado coletado "pra cadastro" usado depois pra marketing é desvio de finalidade — problema clássico e evitável.
3. **Base legal:** consentimento, contrato, obrigação legal ou legítimo interesse (LGPD art. 7º; GDPR art. 6º) — uma por finalidade, registrada. "A gente sempre fez assim" não é base legal.
4. **Retenção com prazo:** quanto tempo fica e o que acontece depois (apagar ou anonimizar — capacidade 81). Dado sem prazo de retenção é passivo acumulando.
5. **Compartilhamento:** quem mais recebe (ferramentas, parceiros, outros países) e com que instrumento. Cada ferramenta nova que recebe dado pessoal entra neste item ANTES de conectar.
6. **Direitos do titular funcionam:** como a pessoa acessa, corrige e pede exclusão dos dados dela — e quem responde, em que prazo (LGPD: confirmação/acesso imediatos em formato simplificado; GDPR: 1 mês). Canal que não funciona é não-conformidade prática.
7. **Segurança proporcional:** acesso mínimo, segredo em cofre (capacidade 89), e plano de incidente: vazou → conter, avaliar, e conhecer os prazos de comunicação (ANPD e titulares na LGPD; 72h à autoridade no GDPR quando aplicável).
8. **Menores e sensíveis:** tratamento de dado de criança/adolescente e dado sensível exige base específica e cuidado redobrado — qualquer processo novo nesses territórios para aqui e escala pra decisão do dono com assessoria.

**Saída da triagem:** uma página por processo com os 8 itens respondidos ou marcados como lacuna — lacuna declarada é o começo da conformidade; lacuna escondida é o risco.

**Critério de aceitação:** nenhum processo novo tratando dado pessoal entra em operação sem os itens 1–5 respondidos; itens 6–8 com responsável nomeado, ainda que a resposta seja "em implantação até [data]".

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 87:** seção incorporada de `capacidades-100/melhorias/EMENDA-juridico-operacional--cap87-lgpd-gdpr.md`, mescla aprovada pelo Felipe.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
