# SKILL-HERMES-NEG-007 — Operação Comercial Ponta a Ponta (serviços locais / STR turnover, Miami)

- **ID:** SKILL-HERMES-NEG-007
- **Versão:** 1.1 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente E, 2026-12-12; ainda não testada em tarefa real — não é TESTED)
- **Fonte primária:** FUSÃO das 5 skills instaladas da casa: prospeccao-local-b2b (NEG-003), automacao-de-follow-up (AUTO-003), diagnostico-4l-e-ficha-de-precos (LOCAL-001), operacao-de-campo-turnover (NEG-002) e guardiao-de-pipeline (BIZ-002). Esta skill NÃO duplica nenhuma delas: ela costura as cinco num pipeline único, na ordem em que o dinheiro anda.

## Objetivo
Um pipeline comercial único e auditável para serviços locais em Miami — foco inicial STR turnover (corredor Collins, Sunny Isles–Miami Beach) — cobrindo lista → contato → diagnóstico/preço → proposta → follow-up → fechamento → entrega, com o guardião vigiando o funil inteiro. A skill orienta e prepara; quem autoriza qualquer contato externo é o Felipe, campanha por campanha.

## Quando usar
- Ao abrir ou revisar a frente comercial de turnover (ou outro serviço local recorrente: pool service, house cleaning recorrente, junk removal) do plano Miami.
- Quando leads existem mas ninguém sabe em que etapa cada um está, há quanto tempo, e qual é o próximo passo.
- Antes de qualquer campanha de contato: a skill monta o pacote completo pra aprovação.

## Quando NÃO usar
- Pra executar outreach sozinha: proibido. Nenhuma mensagem, e-mail, ligação ou DM sai sem aprovação expressa do Felipe pra aquela campanha e aquela lista.
- Pra operação do turnover em si (checklist da unidade, fotos) → `operacao-de-campo-turnover` (NEG-002) executa; aqui ela é só a etapa pós-fechamento.
- Pra diagnóstico financeiro profundo do negócio → `diagnostico-4l-e-ficha-de-precos` (LOCAL-001) e `financeiro-da-operacao` (NEG-004).

## Entradas
- ICP e território (de NEG-003): anfitriões remotos de 1–5 imóveis (Good/Better) e operadores de 6+ (Best), corredor Collins.
- Ficha de preços e pacotes (de LOCAL-001 / create-service-packages).
- Capacidade operacional real (de NEG-002): equipe, lead de sábado, teto de unidades atendíveis sem quebrar o padrão.
- Canal e lista propostos pra campanha, com fonte pública e data de cada registro.

## Procedimento
### Etapa 1 — Lista (prospeccao-local-b2b, NEG-003)
1. Coletar prospects só de fontes públicas, cada registro com nome/negócio, papel, território, nº estimado de imóveis, sinal de dor observável, fonte (URL) e data. Sem fonte, sem linha na lista.
2. Qualificar pelos 6 gates de NEG-003 (encaixe, território operável, dor, decisor alcançável, momento, capacidade interna) e classificar A/B/C com motivo registrado.
3. **PORTÃO 1:** a lista qualificada vai ao Felipe. Sem aprovação dele, ninguém da lista é contatado — a lista é material de pesquisa, não autorização de contato.

### Etapa 2 — Contato (só pós-aprovação)
1. Primeira conversa aprovada é entrevista (Mom Test, de NEG-003): comportamento passado do prospect, não pitch.
2. Registrar cada contato no funil no mesmo dia: data, canal, resposta, próximo passo combinado.
3. **PORTÃO 2:** campanha nova, canal novo ou lista nova = aprovação nova do Felipe. Aprovação de uma campanha não cobre a próxima.

### Etapa 3 — Diagnóstico e preço (diagnostico-4l-e-ficha-de-precos, LOCAL-001)
1. Com os números reais do prospect/da operação, classificar o gargalo 4L (Liquidez, Leads, Labor, Liderança) e declarar UMA restrição principal com evidência.
2. Precificar pela ficha: âncora regional, menu por item, pacotes separados, walkthrough manda no preço final. Sem números reais, não há diagnóstico — pedir os dados, nunca chutar.

### Etapa 4 — Proposta
1. Proposta escrita com: escopo por item (da ficha), preço, garantia aplicável nos termos vigentes, janela mínima de operação (turnover coberto exige janela de 3h, de NEG-002), próximo passo único e prazo de validade.
2. **PORTÃO 3:** proposta com condição fora do padrão (desconto, garantia estendida, escopo novo) só sai com aprovação do Felipe.

### Etapa 5 — Follow-up (automacao-de-follow-up, AUTO-003)
1. Cadência desenhada por canal com tempos declarados, teto de toques e as condições de parada de AUTO-003 testadas: respondeu → para e vira conversa humana; opt-out → para na hora e supressão permanente; fechou → sai pro pós-venda; fim da sequência sem resposta → destino definido, nunca loop.
2. Idempotência e log auditável: nenhum lead recebe a mesma etapa duas vezes; cada envio e cada parada registrados com motivo.

### Etapa 6 — Fechamento e entrega
1. Fechou: registrar contrato/pacote, data de início e condições no funil; o item sai do pipeline comercial e entra na operação (NEG-002) e no financeiro (NEG-004).
2. Perdeu: registrar o motivo de perda declarado pelo prospect (ou `motivo não registrado`) — motivo inventado invalida a leitura do funil.

### Módulo — Gerador de Invoice (entre o fechamento e o follow-up de cobrança)
Encaixe: roda **depois da Etapa 6 (fechamento)** — cliente fechado vira invoice — e alimenta a Etapa 5 (follow-up) quando o pagamento atrasa: a cadência cobra a invoice, não "o serviço" no abstrato.

1. **Entrada:** cliente (nome/negócio e e-mail de cobrança, do registro do funil), serviço prestado (itens e escopo da proposta aceita, Etapa 4), valor por item e total, data de emissão, vencimento e condições de pagamento (ex.: due on receipt, Net 7/15, forma de pagamento aceita). Entrada incompleta: gerar não começa — pedir o que falta, nunca preencher por chute.
2. **Ficha de configuração do negócio (fonte única dos dados do emissor):** `~/workspace/custom-skills/operacao-comercial-ponta-a-ponta/ficha-negocio.md` — nome/razão do negócio, endereço, telefone/e-mail, EIN (se houver), logo/marca (caminho do arquivo) e **próximo número de invoice**. A ficha é preenchida pelo Felipe/usuário uma única vez. **Nunca inventar dado fiscal:** campo vazio na ficha (ex.: sem EIN) sai vazio ou omitido na invoice — inventar EIN, endereço ou número invalida o documento.
3. **Numeração sequencial:** formato `INV-AAAA-NNNN` (ex.: INV-2026-0001), tirado do campo "próximo número" da ficha; ao gerar, incrementar a ficha e registrar o número no ledger da operação (passo 5). Número nunca é reutilizado, nem de invoice cancelada — cancelada mantém o número e ganha status `cancelada`.
4. **Geração do PDF com a marca:** montar a invoice em HTML com a identidade da ficha (logo, nome, cores se declaradas) e converter pra PDF com ferramenta local — caminho declarado: **HTML → PDF via Chromium headless** (`chromium --headless --print-to-pdf=<saida> <html>`) ou equivalente local disponível na máquina (wkhtmltopdf/WeasyPrint), registrando qual foi usado na saída. Conteúdo mínimo da invoice: emissor (ficha), cliente, número, datas de emissão e vencimento, itens com descrição e valor, total, condições de pagamento e instruções de pagamento que constem da ficha/proposta. Sem dado fora da ficha, da proposta aceita ou da entrada — invoice não é lugar de texto improvisado.
5. **Registro no ledger da operação:** uma linha por invoice em `~/workspace/custom-skills/operacao-comercial-ponta-a-ponta/ledger-invoices.csv`, colunas: `numero,data_emissao,cliente,servico,valor,moeda,vencimento,status,arquivo_pdf,data_envio_aprovado` — `status`: `gerada` / `aprovada` / `enviada` / `paga` / `vencida` / `cancelada`. O fechamento da Etapa 6 referencia o número da invoice gerada.
6. **Envio — PORTÃO 4:** a skill deixa o **rascunho pronto** (PDF + texto de envio curto com número, valor e vencimento). **O envio real ao cliente — e-mail, WhatsApp ou qualquer canal — exige aprovação expressa do Felipe pra aquela invoice**, no mesmo espírito dos Portões 1–3: gerar não é enviar, e aprovação de uma invoice não cobre a próxima. Sem aprovação, status fica `gerada` e nada sai.
7. **Cobrança e baixa:** vencida sem pagamento → entra na cadência da Etapa 5 (follow-up) com as mesmas condições de parada (respondeu/pagou → para; opt-out → supressão). Pagamento confirmado → status `paga` no ledger e registro no financeiro da operação (NEG-004). Divergência de valor pago × valor da invoice: registrar a divergência como está — nunca ajustar a invoice retroativamente em silêncio; correção é invoice nova ou nota de crédito registrada.

### Etapa 7 — Vigia do funil (guardiao-de-pipeline, BIZ-002)
1. A cada ciclo: mapa etapa × quantidade × tempo parado × valor em jogo; vazamento principal com números; itens vencidos ou sem próximo passo.
2. UMA ação de hoje: verbo + objeto + item nomeado, atacando o vazamento principal.

## Saídas
- Lista qualificada A/B/C com fonte e data por registro, pronta pro Portão 1.
- Pacote de campanha (canal, roteiro de entrevista, cadência desenhada) pronto pros Portões 2–3.
- Proposta no formato da Etapa 4.
- Mapa do funil do ciclo com vazamento principal e a ação de hoje.
- Invoice em PDF com a marca do negócio (módulo Gerador de Invoice): numeração sequencial `INV-AAAA-NNNN`, registrada no ledger de invoices, com rascunho de envio pronto — envio real só com aprovação do Felipe (Portão 4).

## Critérios de aceite / QC
- [ ] Zero contato externo sem aprovação registrada do Felipe pra aquela campanha/lista
- [ ] Todo registro da lista com fonte pública e data; toda etapa do funil com data de entrada e próximo passo (ou ausência declarada)
- [ ] Preço sempre derivado da ficha (LOCAL-001), nunca improvisado na conversa
- [ ] Condições de parada da cadência testadas antes do primeiro envio
- [ ] Motivo de perda registrado ou declarado como não registrado
- [ ] Invoice: dados do emissor só da ficha de configuração (zero dado fiscal inventado), numeração sequencial sem reuso, linha no ledger de invoices, e envio ao cliente só com aprovação expressa do Felipe (Portão 4)

## Limites
- A skill orienta e prepara; NÃO executa outreach, envio, ligação ou publicação por conta própria.
- Ângulo comercial de referência (do plano Miami): vender a garantia do check-in, não a faxina — posicionamento, não promessa contratual; termos da garantia seguem o documento vigente da frente.
- Regras anti-spam e de plataforma (CAN-SPAM/TCPA nos EUA, políticas do WhatsApp/Meta, termos das plataformas de temporada) são conferidas na fonte oficial na data de cada campanha — a skill manda conferir, não memoriza a lei.
- Capacidade manda no funil: prospect bom sem capacidade vira lista de espera, nunca promessa.

## Fontes
1. Skills-fonte da casa (fusão): `prospeccao-local-b2b` (SKILL-HERMES-NEG-003), `automacao-de-follow-up` (SKILL-HERMES-AUTO-003), `diagnostico-4l-e-ficha-de-precos` (SKILL-HERMES-LOCAL-001), `operacao-de-campo-turnover` (SKILL-HERMES-NEG-002), `guardiao-de-pipeline` (SKILL-HERMES-BIZ-002) — todas em ~/workspace/custom-skills/.
2. DOSSIÊ TURNOVER v2 (~/workspace/skill-testing/turnover-audit/DOSSIE-TURNOVER-v2.md) — ICP, garantia e matemática da frente, via as skills-fonte.

## Changelog
- **v1.0 (2026-12-12):** criação — Missão Faz Tudo, Frente E. Nasce DOCUMENTED.
- **v1.1 (2026-12-12):** módulo Gerador de Invoice — Missão Faz Tudo, Frente F (adendo, ideia @alamin.8020ai): invoice em PDF com a marca a partir da ficha de configuração do negócio, numeração sequencial, ledger de invoices e Portão 4 (envio só com aprovação do Felipe).
