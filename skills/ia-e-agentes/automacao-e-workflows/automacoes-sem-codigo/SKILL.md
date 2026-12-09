# SKILL-HERMES-AUTO-001 — Automações Sem Código (Zapier · Make · n8n)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Transformar processo manual repetitivo de pequeno negócio em fluxo automatizado sem escrever código: mapear o processo como ele é, escolher a plataforma por critério (não por moda), construir com tratamento de erro e portão humano onde dinheiro ou mensagem sai, e documentar o fluxo de um jeito que o DONO do negócio consiga operar, auditar e desligar sem depender de quem construiu. É a skill vendável do pacote de serviços de Miami: automação como produto entregável, não como truque interno.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** antes de gastar, publicar ou enviar em escala — automação propõe, humano aprova o que sai do envelope.
2. **Idempotência** — rodar duas vezes nunca é fazer duas vezes: cada fluxo tem chave de deduplicação ou checagem de estado antes de agir.
3. **Log auditável** — toda execução registra quando rodou, o que fez, com quais dados e onde falhou; log que humano não lê não conta como log.
4. **Kill switch** — todo fluxo nasce com um jeito óbvio e documentado de desligar em menos de 1 minuto, e o dono sabe onde ele fica.

## Quando usar

- Pequeno negócio (do Felipe ou de cliente dele) perde horas em processo manual repetitivo: copiar dado entre sistemas, avisar, agendar, cobrar, registrar.
- Pra desenhar a automação ANTES de assinar qualquer plataforma — a escolha errada de plataforma é o custo escondido clássico.
- Pra auditar automação existente sem dono, sem log ou sem jeito de desligar.

## Escolha de plataforma (por critério, nunca por preferência)

| Critério | Zapier | Make | n8n |
|---|---|---|---|
| Curva de entrada | Menor — dono não-técnico opera | Média — visual, mais poderoso | Maior — exige quem mantenha |
| Custo em volume | Mais caro por tarefa | Intermediário | Menor (self-hosted) / médio (cloud) |
| Onde os dados vivem | Nuvem do fornecedor (EUA) | Nuvem do fornecedor | Pode ser servidor do próprio cliente |
| Lógica complexa (branches, loops, erro) | Limitada | Boa | Melhor das três |
| Quando é a escolha certa | Fluxo simples, dono opera sozinho | Fluxo com ramificações e volume médio | Dado sensível, volume alto ou cliente quer soberania |

Regra de decisão: começar pela plataforma que o DONO consegue manter. Automação que só o construtor entende é passivo, não ativo. Preço e limites de plano mudam — conferir na página oficial no dia da proposta, nunca citar de memória.

## Entradas

- O processo manual descrito por quem executa (não por quem acha que executa): gatilho, passos, sistemas envolvidos, volume/semana, onde dói.
- Contas e acessos do cliente nas ferramentas envolvidas (credencial é do cliente, coletada pelo fluxo seguro — nunca por chat).
- O que NÃO pode ser automatizado naquele negócio (decisões, exceções, contatos sensíveis) — declarado antes de desenhar.

## Método

1. **Mapear o processo real.** Acompanhar/entrevistar a execução de verdade: cada passo, cada "aí eu olho e decido", cada exceção. Exceção não mapeada vira erro silencioso depois. Saída: mapa do processo com passos numerados e pontos de decisão marcados.
2. **Separar o automatizável do humano.** Passo mecânico (mover, copiar, avisar, registrar) → automação. Passo de julgamento (aprovar valor, responder reclamação, negociar) → portão humano ou fora do fluxo. O desenho marca explicitamente onde o humano entra.
3. **Escolher a plataforma** pela tabela de critérios + onde os dados do cliente já vivem. Registrar a justificativa na documentação — troca de plataforma depois é retrabalho cobrado de alguém.
4. **Construir com erro em mente.** Cada passo com caminho de falha: o que acontece se a API cair, o dado vier vazio, o destinatário não existir. Falha NUNCA é silêncio: vai pro log e, se bloquear o processo, avisa um humano no canal combinado.
5. **Idempotência e teste de repetição.** Rodar o fluxo 2× com os mesmos dados de teste e provar que o efeito é 1×. Teste com dado real de produção só depois disso, em volume mínimo.
6. **Portão onde sai dinheiro/mensagem.** Cobrança, envio em massa e publicação nascem atrás de aprovação humana até o fluxo ter histórico limpo — e a promoção pra "sem portão" é decisão registrada do dono, não padrão.
7. **Documentar pro dono.** Um documento por fluxo: o que faz, diagrama simples dos passos, onde estão as credenciais (referência, não o segredo), como ver o log, como desligar (kill switch), o que fazer quando falhar. Entrega sem esse documento está incompleta.

## Saídas

- Mapa do processo (antes/depois), plataforma escolhida com justificativa, fluxo construído e testado (incl. teste de idempotência), documento de operação do dono.

## Encadeia (não duplica)

- `automacao-de-follow-up` (AUTO-003) quando o fluxo for cadência comercial; `automacao-de-documentos` (AUTO-005) quando a saída for documento gerado.
- `vigia` (SKILL-HERMES-VIGIA-001) quando o fluxo virar programa longo com fila e retomada — esta skill desenha automação de processo; a VIGIA governa job de agente de longa duração.
- `atendimento-ao-cliente` (SKILL-HERMES-NEG-001) define os níveis de autonomia quando o fluxo toca cliente final — o envelope dela manda no que o fluxo pode responder sozinho.

## Regras

- Credencial de cliente nunca em chat, arquivo de documentação ou log — referência ao cofre, jamais o valor.
- Nenhum fluxo entra em produção sem teste de falha simulada (desligar uma integração e ver o fluxo avisar, não sumir).
- Custo recorrente da plataforma é apresentado ao dono ANTES da construção, com o volume estimado dele — surpresa na fatura destrói a confiança que vende o próximo fluxo.
- Fluxo que o dono não consegue desligar sozinho não é entregue.

## Limites honestos

- Sem código tem teto: lógica muito ramificada, volume muito alto ou integração sem conector pronto podem exigir código — a skill declara o teto quando ele aparece em vez de forçar gambiarra visual.
- Plataformas mudam preço, limite e conector sem avisar; fluxo entregue precisa de revisão periódica (sugerida no documento do dono), não é "instalar e esquecer".
- Esta skill desenha e documenta; ativar fluxo real em conta de cliente é ato externo que segue a aprovação do Felipe e do cliente.

## Critérios de homologação (→ TESTED)

- Um fluxo real desenhado de ponta a ponta pra um negócio do Felipe (mapa → plataforma justificada → desenho com erros, portões e idempotência → documento do dono), revisado e aceito por ele.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
