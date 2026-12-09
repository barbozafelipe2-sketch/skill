# SKILL-HERMES-NEG-003 — Prospecção Local B2B

**Status:** DOCUMENTED (criada em 2026-12-08; ainda não homologada)
**Versão:** 1.0

## Ideia central

Construir, qualificar e preparar a abordagem de anfitriões, property managers e realtors/operadores de temporada em Miami sem transformar prospecção em spam. A skill separa duas coisas que não se misturam: **pesquisa e preparação são livres; contatar qualquer pessoa exige autorização expressa do Felipe para cada campanha**.

O alvo inicial segue o DOSSIÊ TURNOVER v2: corredor Collins (Sunny Isles–Miami Beach), anfitriões remotos de 1–5 imóveis para Good/Better e operadores de 6+ para Best. A meta de governo é 20 clientes recorrentes, com rampa corrigida de **≥ +3,3 clientes/mês entre jan–jun/2027** — ou a meta desliza para cerca de set/2027.

## Quando usar

- Para montar uma lista real e qualificada de prospects do negócio de turnover.
- Para preparar uma campanha de entrevistas Mom Test ou de pilotos pagos.
- Para desenhar sequências de contato antes de pedir autorização ao Felipe.
- Para revisar por que um funil B2B local não está convertendo.

## Entradas

- ICP e pacotes de `create-service-packages` (na leitura corrigida do DOSSIÊ v2).
- Território, capacidade operacional e restrições de `operacao-de-campo-turnover` e `equipe-de-campo`.
- Mapa psicológico e objeções de `psicologia-do-consumidor` e `vendas-psicologia-do-cliente`.
- Lista de canais e limites aprovados para a campanha específica.

## Método

### 1. Onde encontrar — pesquisa sem violar a plataforma

Fontes permitidas, sempre com URL e data da observação:

- **Airbnb/Vrbo:** sinais públicos de anfitrião/operador, número de imóveis, localização, reviews que mencionem limpeza/check-in e presença multi-imóvel. Pesquisa manual ou ferramenta expressamente permitida; nada de scraping automatizado onde os Termos de Uso proibirem, contorno de login/paywall ou coleta de dados pessoais não públicos.
- **Google Maps e web pública:** property managers, vacation-rental managers, cleaning partners e realtors com atuação em temporada no corredor.
- **Grupos e comunidades locais:** grupos públicos de hosts/operadores e associações locais, respeitando regras do grupo; participação não é permissão para DM em massa.
- **Indicações e prova própria:** somente depois que `motor-de-reputacao` tiver permissão documentada para usar o ativo.

Cada registro guarda: nome/negócio, papel, território, nº estimado de imóveis, plataformas, sinal de dor, fonte pública, data, contato público comercial e nível de confiança. Sem fonte, sem linha na lista.

### 2. Qualificação

Um prospect é qualificado quando preenche os gates:

1. **Encaixe:** anfitrião remoto de 1–5 imóveis, ou operador 6+ para Best; fora do ICP inicial (ex.: anfitrião ocasional que mora ao lado de 1 imóvel) não entra como prioridade.
2. **Território operável:** unidade no corredor atendido ou densidade que faça a rota fechar.
3. **Dor observável:** reviews/comentários sobre limpeza, falta de cleaner, check-in, lavanderia ou escala; ausência de dor não desqualifica operador grande, mas baixa a prioridade.
4. **Decisor alcançável:** dono/operador identificado e canal público comercial legítimo.
5. **Momento:** operação ativa, calendário/negócio vivo ou expansão recente.
6. **Capacidade interna:** a operação consegue atender sem quebrar o padrão; prospect bom sem capacidade vira lista de espera, não promessa.

Classificar A/B/C e registrar o motivo de qualquer desqualificação. Não estimar receita do prospect como fato.

### 3. Preparação da conversa — Mom Test primeiro

A primeira conversa aprovada não é pitch. Perguntas sobre comportamento passado:

- “Me conta do último sábado em que a limpeza quase atrasou o check-in. O que aconteceu?”
- “Quem é seu backup hoje quando a cleaner principal falta?”
- “Como você confere que a unidade está pronta antes do hóspede entrar?”
- “Quanto tempo e dinheiro uma falha de check-in custou na última vez?”
- “Se nada mudar, o que acontece na alta temporada?”

Só depois de dor confirmada nas palavras do prospect apresentar a hipótese: checklist + relatório fotográfico + garantia nos termos do DOSSIÊ v2. Objeções são tratadas com evidência por `vendas-psicologia-do-cliente`; nenhuma prova social é usada sem existir e sem permissão.

### 4. Sequências por canal — rascunho até autorização

Sequência é documento de campanha, não permissão de envio. Estrutura padrão:

- **Toque 1:** contexto específico e observável + pergunta de dor, sem anexo e sem promessa exagerada.
- **Toque 2 (2–3 dias úteis depois):** processo/prova real disponível (ex.: exemplo anonimizado de relatório, quando existir e for permitido).
- **Toque 3 (4–5 dias úteis depois):** convite curto para conversa de 15 minutos ou entrevista Mom Test.
- **Toque 4 (7–10 dias depois):** encerramento educado, porta aberta e registro do motivo.

Adaptar ao canal: e-mail comercial público, LinkedIn, mensagem permitida pela plataforma ou WhatsApp comercial público. Nunca usar canal pessoal obtido indiretamente, nunca driblar regra de plataforma para “falar fora dela” quando isso violar os termos, e parar no primeiro opt-out, recusa ou pedido de não contato.

### 5. Disciplina de funil

Estágios obrigatórios:

`Identificado → Qualificado → Aguardando autorização → Aprovado para contato → Contatado → Respondeu → Conversa Mom Test → Proposta de piloto → Piloto pago → Recorrente / Perdido / Lista de espera`

- Cada estágio tem próxima ação e data; prospect sem próxima ação está parado, não “em andamento”.
- Cadência máxima: 4 toques por sequência, salvo resposta que abra conversa real.
- Encerrar após silêncio completo na sequência ou quando o encaixe/capacidade mudar.
- Registrar objeção literal e resultado; `build-kpi-dashboard` lê conversão por estágio, não vaidade de volume.
- Marcos da v2: **5 entrevistas Mom Test** com Dores 1–3 confirmadas em ≥4/5 e ≥1 compromisso concreto; depois, portão pago de **≥3 entre 10** aceitando piloto pago em 14 dias. Esses marcos não autorizam contato por si sós.

## Saídas

- Lista qualificada com fonte, data, encaixe, sinal de dor e próximo passo.
- Lista de desqualificados com motivo (para não repetir pesquisa).
- Roteiro Mom Test e sequência por canal prontos para aprovação.
- Relatório de funil por estágio quando a campanha autorizada rodar.

## Encadeamento

- Recebe ICP/pacotes de `create-service-packages`; usa `psicologia-do-consumidor` para segmentar por motivação e `vendas-psicologia-do-cliente` para conversa e objeções.
- Entrega clientes e expectativas reais para `operacao-de-campo-turnover`, `equipe-de-campo` e `financeiro-da-operacao`.
- Recebe prova autorizada de `motor-de-reputacao` e devolve a ele os clientes satisfeitos no momento certo do relacionamento.
- Contatos e respostas seguem os níveis de autonomia e o tom de `atendimento-ao-cliente` quando a conversa virar atendimento.

## Regras

- **Preparar ≠ contatar.** Nenhuma mensagem, e-mail, DM, ligação ou comentário é enviado sem o “vai” do Felipe para aquela campanha e aquele canal.
- Nada de spam, lista comprada sem procedência, scraping proibido, mensagem enganosa ou falsa familiaridade.
- Opt-out é imediato e permanente para a campanha.
- Não prometer garantia, preço, prazo ou capacidade fora do DOSSIÊ v2 e da disponibilidade real da equipe.
- Dados pessoais mínimos: só contato comercial público e informação necessária ao funil.

## Limites honestos

- Lista qualificada não é demanda provada. A disposição a pagar só aparece em entrevista e piloto pago.
- Sinais de plataformas mudam e podem estar incompletos; a skill registra confiança em vez de fingir precisão.
- Regras de plataforma, mensagens comerciais e privacidade mudam; antes de cada campanha, conferir os termos atuais do canal.

## Critérios de homologação (→ TESTED)

- Construir uma lista real de prospects de Miami usando esta skill, somente com pesquisa.
- Cada linha ter fonte pública datada, classificação e motivo de qualificação/desqualificação.
- Entregar roteiro Mom Test e sequência prontos, com **zero contato realizado** antes da autorização do Felipe.

## Evidências

- Nenhuma ainda. Skill DOCUMENTED na criação.
