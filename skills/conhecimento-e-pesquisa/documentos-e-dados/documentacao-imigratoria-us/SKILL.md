---
name: documentacao-imigratoria-us
description: "Organiza documentos, checklists administrativos e acompanhamento de status/prazos de processos imigratórios USCIS (recibos I-797C, Case Status Online, processing times). Use para pastas de processo, checklists de formulários oficiais e rotina de consulta de status. NÃO use para aconselhamento jurídico, elegibilidade, estratégia, preenchimento de formulários ou decisões com consequência imigratória — encaminhe a advogado."
---

# SKILL-HERMES-PESQ-005 — Documentação Imigratória EUA — Organização e Acompanhamento Documental

- **ID:** SKILL-HERMES-PESQ-005
- **Versão:** 1.1 (2026-12-23)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente E, 2026-12-12; ainda não testada em tarefa real — não é TESTED)
- **Fonte primária:** U.S. Citizenship and Immigration Services (USCIS), uscis.gov — Case Status Online, Check Case Processing Times e avisos de recebimento (Form I-797/I-797C); USA.gov, página oficial de consulta de status de caso imigratório. Categoria escolhida: conhecimento-e-pesquisa/documentos-e-dados — justificativa na seção Categoria.

## ⚠️ O que esta skill NÃO é
**Isto NÃO é aconselhamento jurídico.** Esta skill só organiza documentos, monta checklists administrativos a partir das instruções oficiais públicas de cada formulário e acompanha prazos e status. Ela não avalia elegibilidade, não escolhe estratégia, não preenche formulário pelo usuário, não prevê resultado e não substitui advogado de imigração. **Caso real, dúvida de elegibilidade, prazo legal em risco, negativa, RFE complexo ou qualquer decisão com consequência imigratória exigem advogado de imigração licenciado nos EUA.** A skill deve dizer isso ao usuário sempre que a conversa encostar numa dessas fronteiras — sem rodeio e sem continuar como se fosse orientação jurídica.

## Categoria (justificativa)
Arquivada em **conhecimento-e-pesquisa/documentos-e-dados**: o trabalho é gestão documental e acompanhamento de prazos/status em fontes oficiais — o mesmo ofício das outras skills dessa subcategoria (organizar, registrar, verificar). Não é skill de viagem (vida-viagens-e-casa/viagens-e-hospedagem trata de deslocamento e hospedagem, não de processo administrativo perante uma agência) nem de finanças/negócios.

## Objetivo
Nenhum prazo, recibo ou documento de um processo imigratório do próprio usuário se perde: pasta organizada por processo, checklist administrativo derivado das instruções oficiais do formulário, registro de cada recibo USCIS e rotina de acompanhamento de status e tempos de processamento — sempre nas ferramentas oficiais, sempre com a fronteira jurídica explícita.

## Quando usar
- Organizar a pasta de um processo já decidido/iniciado (pelo usuário com ou sem advogado): documentos, cópias, recibos, avisos.
- Montar o checklist administrativo de um formulário a partir das instruções oficiais públicas dele (o que o formulário pede, taxas públicas, onde protocolar) — sem avaliar se a pessoa deve ou pode protocolar.
- Acompanhar status (Case Status Online) e tempos de processamento publicados, e manter o calendário de prazos administrativos (biometria, entrevista marcada, validade de documento).

## Quando NÃO usar
- Pra dizer se alguém é elegível, qual categoria pedir, o que responder numa entrevista ou como reagir a uma negativa/RFE: isso é advocacia — encaminhar a advogado de imigração.
- Pra preencher ou protocolar formulário em nome do usuário.
- Pra interpretar o significado jurídico de um status ou aviso além do texto literal que a USCIS publica.
- Com dados de terceiros além do que o usuário autorizar expressamente a organizar.

## Entradas
- O tipo de processo e o formulário (ex.: o código do formulário USCIS envolvido), declarados pelo usuário.
- Documentos e avisos já recebidos (recibo I-797C, cartas de biometria/entrevista, aprovações).
- Se há advogado no caso: nome/escritório registrado na pasta (a skill organiza em torno dele, nunca no lugar dele).

## Procedimento
### Etapa 1 — Abrir a pasta do processo
1. Uma pasta por processo/beneficiário, com subpastas fixas: `01-formularios-enviados` (cópias do que foi protocolado), `02-recibos-e-avisos` (I-797C e demais notices), `03-documentos-base` (passaporte, certidões e traduções juramentadas quando houver), `04-correspondencia`, `05-comprovantes` (taxas, rastreios de envio).
2. Índice da pasta (arquivo único): processo, formulário(s), data de protocolo, nº(s) de recibo, escritório/serviço responsável quando constar do aviso, advogado do caso (ou `sem advogado registrado`), status atual e data da última verificação.

### Etapa 2 — Registrar cada recibo USCIS
1. Do aviso de recebimento (I-797C), extrair e registrar: número de recibo (13 caracteres — 3 letras + 10 números), data de recebimento (received date — é dela que contam os tempos publicados), tipo de formulário e escritório indicado.
2. Guardar o PDF/foto do aviso em `02-recibos-e-avisos` com nome datado. Número de recibo é dado pessoal sensível: fica na pasta do usuário, nunca em relatório compartilhado ou mensagem a terceiros.

### Etapa 3 — Checklist administrativo do formulário
1. Baixar as instruções oficiais do formulário em uscis.gov (página do formulário) e montar o checklist SÓ do que as instruções listam: documentos de apoio citados, fotos, taxa pública vigente na página oficial, endereço/modo de protocolo publicado.
2. Marcar cada item como `juntado`, `pendente` ou `não se aplica segundo as instruções` — nunca `provavelmente não precisa`: o que as instruções não resolverem vira pergunta pro advogado.
3. Registrar a edição do formulário (edition date) conferida na página oficial: formulário em edição vencida é causa comum de rejeição administrativa.

### Etapa 4 — Acompanhamento de status e prazos
1. Status: Case Status Online (uscis.gov/casestatus) com o número de recibo de 13 caracteres, sem hífens. Registrar o texto literal do status e a data da consulta no índice — sem interpretar juridicamente o que ele significa.
2. Tempos: Check Case Processing Times (egov.uscis.gov/processing-times) com formulário + categoria + escritório do aviso; registrar a faixa publicada e a data de consulta. O tempo publicado é estatística (a USCIS o calcula sobre casos concluídos), não promessa pro caso individual.
3. Calendário: transformar em lembretes datados tudo que tiver data no papel — biometria, entrevista, vencimento de documento, data a partir da qual a USCIS aceita inquiry por atraso (case inquiry date da ferramenta de processing times). Prazo que só existe na memória não existe.
4. Conta online USCIS (myUSCIS), quando o usuário a tiver: a skill pode lembrar de consultá-la; credenciais são do usuário e nunca passam pela skill.

### Etapa 5 — Fronteira jurídica (obrigatória)
1. Se surgir qualquer um destes — dúvida de elegibilidade, RFE, NOID, negativa, prazo legal (não administrativo) em risco, mudança de circunstância (emprego, estado civil, endereço com dever de comunicação, viagem durante processo) — a skill para, registra a questão na pasta como `pergunta pro advogado` e recomenda consultar o advogado do caso (ou buscar um) antes de qualquer passo.
2. Mudança de endereço e outros deveres formais: apontar a página oficial da USCIS sobre o tema e recomendar confirmação com o advogado — a skill não executa a comunicação.

## Saídas
- Pasta do processo organizada com o índice preenchido e datado.
- Registro de recibos (nº, received date, formulário, escritório) guardado na pasta do usuário.
- Checklist administrativo do formulário, derivado das instruções oficiais, com pendências declaradas.
- Linha do tempo de acompanhamento: status literal + data da consulta, faixa de processamento publicada + data, próximos marcos datados.

## Critérios de aceite / QC
- [ ] Todo item do checklist rastreável às instruções oficiais do formulário (página e edition date registrados)
- [ ] Todo recibo registrado com os 4 campos da Etapa 2 e o arquivo do aviso guardado
- [ ] Nenhuma afirmação de elegibilidade, estratégia ou previsão de resultado em nenhuma saída
- [ ] Toda questão da Etapa 5 registrada como `pergunta pro advogado`, nunca respondida pela skill
- [ ] Número de recibo e dados pessoais fora de qualquer relatório ou mensagem a terceiros

## Checklist de verificação
- [ ] Pasta por processo com subpastas fixas e índice datado
- [ ] Recibos registrados com 13 caracteres, received date, formulário e escritório
- [ ] Checklist derivado exclusivamente das instruções oficiais (edition date registrada)
- [ ] Status e processing times registrados literalmente com data da consulta
- [ ] Fronteira jurídica respeitada: nenhuma decisão de elegibilidade ou estratégia

## Limites
- Informação administrativa pública muda (taxas, edições de formulário, tempos): reconferir em uscis.gov a cada uso; nada aqui é valor ou prazo permanente.
- Status online pode atrasar em relação ao andamento interno do caso — a skill registra o que a ferramenta oficial mostra, com a data.
- A skill organiza o processo do próprio usuário; não é serviço pra terceiros nem gestão de casos em escala.
- **Repetindo a trava central: organização documental não é advocacia. Sem advogado, o risco de um processo real é do processo — a skill existe pra papel e prazo não se perderem, não pra decidir o caso.**

## Fontes
1. USCIS — Case Status Online e Check Case Processing Times (uscis.gov / egov.uscis.gov), ferramentas oficiais de status e de tempos por formulário e escritório.
2. USA.gov — How to check your immigration case status and find processing times: https://www.usa.gov/immigration-case-status (recibo de 13 caracteres; Contact Center 1-800-375-5283 nos EUA; tempos por formulário + escritório).
3. Páginas oficiais de cada formulário em uscis.gov (instruções, edition date e taxa vigente) — fonte única admitida pros checklists da Etapa 3.

## Changelog
- **v1.0 (2026-12-12):** criação — Missão Faz Tudo, Frente E. Nasce DOCUMENTED.
- **v1.1 (2026-12-23):** frontmatter YAML com description forte e triggers; checklist de verificação reforçado. Conteúdo original e travas jurídicas preservados.
