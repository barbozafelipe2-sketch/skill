# SKILL-HERMES-FIN-001 — Radar de Trials e Renovações

- **ID:** SKILL-HERMES-FIN-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** DOCUMENTED (criada a pedido do Felipe em 2026-12-04; nasce documentada — vira TESTED após o primeiro ciclo real de varredura + registro + alerta executado com evidência e veredito do Felipe)
- **Fonte:** procedimento novo do Olympus, nascido das cobranças-surpresa reais do Felipe (trial do Higgsfield virando cobrança, produtos GoDaddy expirados sem decisão) e dos e-mails de cobrança/renovação que chegam no Gmail conectado dele. Entradas iniciais conhecidas registradas na memória: Higgsfield e ElevenLabs (ver Entradas).

## Propósito
Nenhuma cobrança surpresa nunca mais: esta skill varre periodicamente o e-mail conectado do Felipe atrás de **inícios de trial, avisos de fim de trial, renovações e mudanças de preço**, mantém um **registro vivo** de tudo que vai virar cobrança (serviço, início, data de conversão/renovação, valor, cartão quando o e-mail diz, status) e **alerta antes** da virada — por padrão 3 dias antes e no dia — pra decisão de manter ou cancelar ser do Felipe, com tempo, e nunca descoberta no extrato.

## Quando usar (gatilho)
- Varredura periódica programada (rotina de checagem do registro, ex.: junto à checagem diária).
- Felipe assina ou testa um serviço novo com trial ou plano pago.
- Chega e-mail de cobrança, renovação, fim de trial ou mudança de preço em qualquer caixa conectada.
- Felipe pergunta "o que vai me cobrar e quando?" ou "quando renova X?".

## Quando NÃO usar
- Pra cancelar qualquer coisa: esta skill **nunca cancela** — cancelar é ato do Felipe ou exige aprovação expressa dele, caso a caso.
- Pra negociar, contestar ou pagar cobrança: fora do escopo; a skill detecta, registra e alerta.
- Com valores ou datas de memória solta: número que não veio de um e-mail (ou documento) relido não entra no registro como fato — entra, no máximo, como "a verificar".
- Pra vigiar e-mail de terceiros: só as caixas conectadas do próprio Felipe.

## Ferramentas e permissões
- **Ferramentas:** o conector de e-mail conectado (Gmail) em modo de leitura/busca; o arquivo de registro desta skill (ver Saídas); o chat como canal de alerta.
- **Permissões:** leitura de e-mails de cobrança/assinatura nas caixas conectadas do Felipe e escrita no arquivo de registro. Sem permissão de enviar e-mail, cancelar, pagar ou alterar qualquer assinatura — qualquer ação dessas é do Felipe ou passa por aprovação expressa dele.
- **Buscas típicas (por assunto/remetente):** trial, free trial, renovação, renewal, subscription, assinatura, cobrança, payment, price change, "seu trial termina", "your trial ends", nomes dos serviços já registrados.

## Entradas
- **As caixas conectadas** do Felipe (Gmail) e o período da varredura (desde a última checagem registrada).
- **Entradas iniciais conhecidas (da memória, a confirmar contra os e-mails na primeira varredura):**
  - **Higgsfield** — trial converte em **2026-12-06**: US$79 no 1º mês do plano Ultra, depois US$129/mês. Decisão manter/cancelar pendente do Felipe.
  - **ElevenLabs Starter** (voz clonada do Blue Blood) — pago e ativo até **2026-12-23**.
- **Decisões do Felipe** sobre itens alertados (manter / cancelar / adiar decisão) — registradas no status do item.

## Saídas
- **Registro vivo** em `~/workspace/custom-skills/radar-de-trials-e-renovacoes/registro.md`: um item por serviço com serviço, data de início, data de conversão/renovação, valor (e moeda), cartão quando o e-mail declara, fonte (e-mail: remetente + data + assunto) e status (`ativo` / `alerta enviado` / `decisão do Felipe: manter` / `decisão do Felipe: cancelar` / `encerrado` / `expirado sem decisão`).
- **Alertas no chat**, curtos: serviço, o que acontece, quando, quanto — e o que o Felipe precisa decidir. Padrão: **3 dias antes** da virada e **no dia** (se ainda não houver decisão registrada).
- **Resumo da varredura** quando nada novo aparece: uma linha ("varredura feita, nada novo, próximo vencimento: X em DD/MM").

## Procedimento
### Etapa 1 — Varredura
1. Buscar nas caixas conectadas, desde a última checagem registrada, por: inícios de trial, avisos de fim de trial, confirmações de assinatura, renovações, cobranças e mudanças de preço.
2. Abrir e **ler o corpo** de cada e-mail candidato — assunto sozinho não registra valor nem data.

### Etapa 2 — Extração fiel
1. De cada e-mail válido, extrair: serviço, evento (início de trial / fim de trial / renovação / cobrança / mudança de preço), data do evento, valor e moeda, cartão (só se o e-mail declarar) e o remetente/data/assunto como fonte.
2. E-mail ambíguo ou sem valor/data claros: registrar como `a verificar` com a fonte, nunca completar por suposição.

### Etapa 3 — Atualizar o registro
1. Criar ou atualizar o item no `registro.md` com os dados extraídos e a fonte.
2. Item cuja data já passou: marcar `encerrado` (se houve cobrança/renovação confirmada por e-mail posterior) ou `expirado sem decisão` — nunca apagar o item.
3. Registrar a data/hora desta varredura no topo do registro (é o marco da próxima).

### Etapa 4 — Alertar antes da virada
1. Conferir o registro: todo item com conversão/renovação a **3 dias ou menos** e sem decisão registrada do Felipe gera alerta no chat no mesmo dia.
2. No **dia** da virada, sem decisão registrada: segundo alerta, marcando que é o último antes da cobrança.
3. Alerta é informação, não ação: o texto diz o que acontece, quando e quanto — e para aí. Nenhum link de cancelamento é acionado por esta skill.

### Etapa 5 — Registrar a decisão
1. Quando o Felipe decidir (manter, cancelar, deixar virar), gravar a decisão e a data no status do item.
2. Item com decisão registrada sai do ciclo de alertas; item sem decisão continua alertando até a virada.

## Travas (invioláveis)
- **Esta skill nunca cancela nada:** cancelar assinatura é ato do Felipe ou exige aprovação expressa dele, caso a caso — alerta não é autorização.
- **Valor e data só de e-mail lido:** nada de número de memória, de resumo de terceiro ou de "deve ser por volta de". Sem fonte, `a verificar`.
- **Assunto não é corpo:** registro só depois de ler o e-mail inteiro; resumo automático de caixa não conta como leitura.
- **Alerta não pressiona:** o alerta informa prazo e valor; a decisão (inclusive a de deixar virar) é sempre do Felipe.
- **Nada sai do registro:** item vencido muda de status, nunca é deletado — o histórico é a prova do radar.

## Checklist da varredura
- [ ] Busca cobriu todas as caixas conectadas desde a última checagem registrada
- [ ] Cada e-mail candidato foi lido no corpo, não só no assunto
- [ ] Todo valor/data no registro tem fonte (remetente + data + assunto)
- [ ] Itens vencidos marcados com o status correto, nenhum deletado
- [ ] Alertas de 3 dias e do dia emitidos pra todo item sem decisão registrada
- [ ] Decisões do Felipe gravadas no status, com data
- [ ] Marco da varredura (data/hora) atualizado no topo do registro

## Critérios de aceite
- O registro reflete 100% dos e-mails de trial/renovação/cobrança encontrados na varredura, cada um com fonte relível.
- Nenhum item dentro da janela de 3 dias fica sem alerta; nenhum alerta sai com valor ou data sem fonte.
- Zero cancelamentos, pagamentos ou alterações de assinatura executados por esta skill.

## Limites
- **Depende do e-mail:** serviço que não manda e-mail (ou manda de remetente/domínio inesperado) pode escapar da varredura — a busca reduz o risco, não o elimina. Cobrança em cartão sem e-mail correspondente só aparece se houver e-mail posterior de confirmação/recibo.
- **Nem toda caixa está conectada:** e-mails em caixas não conectadas ficam fora do radar até a conexão existir — declarar quais caixas a varredura cobriu.
- **Datas de trial mudam:** prorrogações e mudanças de plano aparecem em e-mails novos; o registro vale até a próxima varredura, e item `a verificar` é lacuna declarada, não fato.
- **A decisão continua humana e pode não vir:** item pode expirar sem decisão — o radar registra a consequência, não decide pelo Felipe.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro ciclo completo rodar — varredura executada nas caixas conectadas, registro criado/atualizado com fontes (incluindo a confirmação das entradas iniciais do Higgsfield e do ElevenLabs contra os e-mails reais), e pelo menos um alerta emitido dentro da janela correta — com o veredito do Felipe sobre o ciclo.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **E-mails de cobrança/assinatura das caixas conectadas do Felipe (Gmail)** — fonte primária de todo valor, data e cartão que entra no registro; cada item carrega remetente, data e assunto do e-mail de origem.
2. **Memória do Olympus (registros de 2026-11-26 a 2026-12-03):** entradas iniciais conhecidas — Higgsfield (trial → cobrança em 2026-12-06, US$79 no 1º mês Ultra, depois US$129/mês, apurado dos e-mails de billing) e ElevenLabs Starter (pago e ativo até 2026-12-23, reconciliado dos e-mails de 2026-11-26) — ambas a confirmar contra os e-mails na primeira varredura, conforme o procedimento.

## Changelog
- **v1.0 (2026-12-04):** criação da skill — uma das cinco aprovadas pelo Felipe em 2026-12-04 ("As 5"). Nasce DOCUMENTED.
