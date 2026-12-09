# SKILL-HERMES-NEG-006 — Motor de Reputação

**Status:** DOCUMENTED (criada em 2026-12-08; ainda não homologada)
**Versão:** 1.0

## Ideia central

Reputação não se pede no desespero nem se fabrica: ela é o subproduto registrado de uma operação que deu certo, capturado no momento certo, respondido com disciplina e — com permissão — transformado em prova para a próxima venda. No negócio de turnover, quem avalia no Google é o **cliente pagante** (anfitrião/operador), não o hóspede da plataforma; a review do hóspede pertence à relação dele com o anfitrião no Airbnb/Vrbo e não é ativo desta empresa.

## Quando usar

- Depois de um turnover aprovado no QC, de um piloto bem-sucedido ou de uma recuperação bem resolvida.
- Para responder reviews do Google e organizar prova social autorizada.
- Quando uma review ruim expuser falha operacional real.
- Para alimentar `prospeccao-local-b2b` com prova verdadeira, datada e permitida.

## Entradas

- Relatório e decisão de QC de `operacao-de-campo-turnover`.
- Histórico do cliente, claims e resolução de `financeiro-da-operacao` e `atendimento-ao-cliente`.
- Link oficial de review do Google e identidade pública correta do negócio.
- Permissões escritas para qualquer depoimento, nome/logo ou foto usada fora da plataforma de review.

## Método

### 1. O momento peak-end certo

Pedir review somente quando o ciclo fechou bem na experiência do cliente:

- Relatório fotográfico entregue antes do check-in e anfitrião confirmou recebimento; ou
- Primeiro ciclo de turnovers/piloto concluído sem exceção aberta; ou
- Problema real foi resolvido e o cliente reconheceu a resolução.

Não pedir durante atraso, claim aberto, disputa de dano ou cobrança confusa. O pedido é feito a **todos os clientes elegíveis** que concluíram o ciclo, com a mesma neutralidade — sem selecionar só quem “parece feliz”, sem incentivo, sem desconto, sem presente e sem review de funcionário, família ou parceiro com conflito não declarado.

### 2. Pedido por canal (kit base)

**WhatsApp — após confirmação do check-in:**
> “[Nome], obrigado por confiar o turnover de [unidade] à nossa equipe. O relatório foi entregue antes do check-in e o ciclo fechou sem pendências. Se esse padrão ajudou sua operação, uma avaliação no Google ajuda outros anfitriões a nos encontrarem: [link]. Se algo ficou abaixo do esperado, me diga aqui primeiro para eu corrigir.”

**E-mail — fechamento de piloto/mês:**
> Assunto: Como foi o padrão dos turnovers de [mês]?
>
> [Nome], fechamos [nº] turnovers de [unidade] com relatórios antes do check-in. Se o serviço merecer, sua avaliação pública no Google é a prova mais útil que você pode nos dar: [link]. E se houver qualquer ponto que não mereça 5 estrelas, responda este e-mail — prefiro corrigir com você a descobrir pela internet.

**Pessoalmente/na call de revisão:**
> “Se hoje você fosse recomendar a gente para outro anfitrião, o que diria? Se essa frase puder virar uma avaliação no Google, te mando o link agora; só publico qualquer uso fora do Google com sua autorização.”

Registrar data, canal e cliente de cada pedido para medir conversão sem transformar o pedido em perseguição: **um pedido e, no máximo, um lembrete curto**.

### 3. Responder a toda review

Meta interna: 100% respondidas em até 48h (mais rápido em review negativa). Resposta pública é curta, específica e sem dados privados.

**5 estrelas:**
> “[Nome], obrigado. O padrão que você citou — relatório antes do check-in e unidade pronta sem você precisar cobrar — é exatamente o que a equipe treina para repetir. Obrigado por confiar suas unidades a nós.”

**4 estrelas:**
> “[Nome], obrigado pela avaliação e pelo ponto sobre [tema]. Ajustamos [ação concreta] para o próximo ciclo. Obrigado por nos mostrar onde apertar o padrão.”

**3 estrelas ou mista:**
> “[Nome], obrigado por ser específico. Você tem razão em cobrar [ponto verificável]. Já abri a revisão do relatório daquele dia e quero fechar a correção com você diretamente em [canal].”

**Negativa:**
> “[Nome], sinto muito por [falha reconhecida sem discutir detalhes]. Isso não é o padrão que vendemos. Já estou revisando as fotos e o checklist daquele turnover; quero falar com você ainda hoje em [canal] para corrigir o que for corrigível.”

Nunca discutir culpa em público, expor hóspede, revelar endereço completo, inventar ação corretiva ou oferecer benefício em troca de editar a review.

### 4. Recuperação de review ruim — privado primeiro

1. **Reconhecer e conter:** contato privado no mesmo dia útil, por `atendimento-ao-cliente`, com resumo do que foi entendido.
2. **Investigar com prova:** checklist, fotos de entrada/saída, escala, claim e mensagens. Separar fato, percepção e ponto sem evidência.
3. **Corrigir o corrigível:** retorno, crédito/remédio quando couber nos termos e política aprovados, ajuste de processo e dono da mudança.
4. **Responder em público:** uma vez, com responsabilidade e ação real, sem litigar.
5. **Fechar o loop:** depois da correção entregue, perguntar ao cliente se a experiência final mudou sua leitura; ele pode atualizar a review se quiser — pedir atualização não é condicionar benefício nem pressionar.
6. **Aprender:** tema da review entra no ranking de defeitos de `operacao-de-campo-turnover`; review repetida sobre o mesmo tema é defeito de sistema, não “cliente difícil”.

### 5. Virar prova em ativo — só com permissão

- Review pública do Google pode ser citada com nome/plataforma conforme as regras da plataforma e sem editar o sentido.
- Depoimento editado, logo do cliente, estudo de caso, foto de unidade ou antes/depois exigem **permissão escrita** do anfitrião/proprietário e remoção de dados pessoais, objetos do hóspede e sinais de endereço quando necessário.
- Todo ativo guarda: cliente, data, serviço real, permissão, onde pode ser usado e quando expira/revogar.
- Ativo aprovado alimenta `prospeccao-local-b2b`, `create-service-packages` e conversas de `vendas-psicologia-do-cliente`. Sem permissão, o ativo não existe para marketing.

### 6. Métricas e volante

Acompanhar semanalmente e no painel de `build-kpi-dashboard`:

- Reviews novas, nota média e distribuição (não só a média).
- Taxa de pedido → review, tempo e cobertura de resposta.
- Temas positivos/negativos recorrentes e defeitos gerados.
- Leads e conversas que citam review/prova (atribuição declarada pelo prospect, registrada em `prospeccao-local-b2b`).
- Recuperações concluídas e atualizações espontãs de review.

O volante só é real quando a prova reduz atrito na prospecção: review → conversa mais fácil → piloto → operação boa → nova review. Se a operação piora, o motor para de pedir e volta para correção.

## Saídas

- Kit de reviews do negócio: scripts por canal, modelos de resposta, fluxo de recuperação e registro de pedidos.
- Biblioteca de prova autorizada com fonte, data e permissão.
- Relatório de temas e defeitos para operação e prospecção.

## Encadeamento

- Nasce de `operacao-de-campo-turnover` (qualidade e prova fotográfica) e de `atendimento-ao-cliente` (relacionamento e recuperação).
- Usa `psicologia-do-consumidor` para entender prova e momento peak-end, e `vendas-psicologia-do-cliente` para transformar prova verdadeira em conversa — nunca em exagero.
- Entrega ativos permitidos para `prospeccao-local-b2b`; métricas e defeitos voltam para `build-kpi-dashboard`, `equipe-de-campo` e `financeiro-da-operacao`.

## Regras

- Nada de review falsa, incentivada, comprada, de funcionário/família ou obtida por seleção só de clientes felizes.
- Não pedir ao hóspede do Airbnb/Vrbo review para esta empresa nem interferir na review da estadia.
- Não usar foto, nome, logo ou depoimento sem permissão rastreável.
- Review negativa não é apagada com pressão; é tratada com correção real.
- Se a qualidade cair, suspender pedidos e corrigir a operação primeiro.

## Limites honestos

- Reputação leva tempo e depende de clientes reais; esta skill não cria prova antes do piloto.
- Políticas do Google e das plataformas mudam; conferir a política vigente antes de ativar o kit e sempre que um formato novo de pedido for criado.
- Uma boa média com poucas reviews é frágil; mostrar sempre o número de reviews junto da nota.

## Critérios de homologação (→ TESTED)

- Entregar o kit completo para o negócio de turnover: scripts de pedido para WhatsApp, e-mail e conversa, modelos de resposta para 5/4/3/negativa, fluxo privado de recuperação e folha de registro/métricas.
- Kit revisado contra a política vigente de reviews do Google na data da homologação.
- Nenhuma review solicitada de verdade antes de existir cliente real e autorização do Felipe para ativar o fluxo.

## Evidências

- Nenhuma ainda. Skill DOCUMENTED na criação; o kit acima é o modelo inicial a ser validado no critério de homologação.
