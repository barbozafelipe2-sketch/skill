# SKILL-HERMES-NEG-002 — Operação de Campo do Turnover

**Status:** DOCUMENTED (criada em 2026-12-08; ainda não homologada)
**Versão:** 1.0

## Ideia central

Transformar cada turnover STR num processo repetível e auditável: inspeção fotográfica de entrada, checklist próprio da unidade, execução padronizada, controle de qualidade e relatório fotográfico de saída antes do check-in. A foto não é enfeite: é a prova operacional que sustenta a Garantia de Check-in, protege o anfitrião em disputas de dano e tira o padrão da memória de uma pessoa só.

Esta skill usa como fonte operacional o **DOSSIÊ TURNOVER v2** (`~/workspace/skill-testing/turnover-audit/DOSSIE-TURNOVER-v2.md`). Quando qualquer material antigo divergir, vale a v2 — especialmente a definição única da garantia, o lead de sábado e a matemática dos 20 clientes.

## Quando usar

- Antes e durante cada turnover dos pacotes desenhados por `create-service-packages`.
- Ao montar o dossiê operacional de uma unidade nova.
- Quando houver dano, item faltante, falha de checklist ou acionamento da garantia.
- Ao treinar e auditar a equipe formada por `equipe-de-campo`.

## Entradas

- Pacote contratado e checklist específico da unidade (acesso, enxoval, par levels, preferências, restrições do condomínio).
- Janela checkout → check-in; para a garantia integral da v2, janela mínima de **3h**.
- Escala com executante, QA e backup; no fim de semana, o dono operacional é o **lead de sábado**, não o Felipe.
- Canal único de exceções e claims: WhatsApp do negócio.
- Termos vigentes da Garantia de Check-in (DOSSIÊ v2, §2.2 — rascunho até revisão jurídica/seguradora).

## Método

### 1. Preparação antes de sair

1. Confirmar endereço, código/lockbox, regras do condomínio, pacote, janela e horário de check-in.
2. Confirmar kit completo, insumos, enxoval e rota; unidade coberta pela garantia só entra em operação com **3 jogos de enxoval por cama** ou exceção registrada antes do serviço.
3. Confirmar executante e backup **24h antes**; fim de semana sem lead nomeado não escala além do teto de segurança do piloto: **5 unidades**.

### 2. Inspeção fotográfica de entrada — antes de limpar

Fotos sem filtro, com timestamp, na mesma ordem em todas as unidades:

1. Porta de entrada e acesso (sem expor código de lockbox/teclado).
2. Plano aberto de cada ambiente, do batente, com os quatro cantos visíveis sempre que possível.
3. Cozinha: bancadas, pia, eletros principais abertos quando houver suspeita de alimento/erro.
4. Banheiros: vaso, box/banheira, pia, espelho e piso.
5. Quartos: cama como encontrada, armários abertos, janelas/varanda.
6. Close de qualquer dano, mancha, item quebrado, objeto esquecido ou condição pré-existente.
7. Inventário crítico: controles, chaves/cartões, itens de reposição e eletros portáteis.

Se houver dano ou condição relevante, enviar o alerta ao lead e ao canal do anfitrião **em até 20 minutos**, com foto e descrição factual — sem atribuir culpa ao hóspede antes da verificação.

### 3. Execução pelo checklist da unidade

- Trabalhar ambiente por ambiente, marcando item só depois de executado.
- Separar lixo, lavanderia e objetos esquecidos; objeto de valor não é descartado — foto, lacre/identificação e registro.
- Repor insumos até o par level do dossiê da unidade; falta que não possa ser resolvida vira exceção imediata, não surpresa no relatório.
- Não fotografar pessoas, documentos, telas desbloqueadas ou dados pessoais. Se aparecerem incidentalmente, descartar e refazer a foto.

### 4. Padrão fotográfico de saída

Repetir os mesmos enquadramentos da entrada, na mesma ordem:

1. Plano aberto de cada ambiente limpo, cama esticada e superfícies livres.
2. Banheiros com toalhas e amenities visíveis; cozinha pronta; sala com controles no lugar definido.
3. Close dos pontos críticos da unidade (box, fogão, cama principal, varanda, estação de café, itens premium).
4. Foto final da porta fechada/trancada, sem mostrar credencial de acesso.

O relatório só é válido se permitir comparar entrada × saída sem adivinhar ângulo.

### 5. Portão de QC antes do check-in

O lead (ou QA designado) confere:

- 100% dos itens obrigatórios do checklist marcados com evidência quando o item é fotografável.
- Álbum de entrada e álbum de saída completos, legíveis e com timestamp.
- Nenhuma exceção aberta sem dono e prazo.
- Relatório enviado ao anfitrião **antes** do horário contratado de check-in.

**QC reprovado = turnover não concluído.** Se ainda houver janela, disparar retorno corretivo imediato. Se não houver, seguir a escada da garantia e registrar a falha — nunca maquiar o relatório.

### 6. Lavanderia, insumos e logística

- Enxoval sujo sai contado por jogo/peça; retorno confere contra a mesma contagem.
- Lavanderia parceira é overflow validado, não plano implícito: preço, peso, prazo e rota vêm do processo de validação de `financeiro-da-operacao`.
- Kit por equipe com lista de saída/retorno; consumo anormal vira dado de custo por turnover.
- Unidade nova só fica “pronta para recorrência” quando acesso, par levels, enxoval, preferências e fotos-base estiverem no dossiê da unidade.

### 7. Procedimento da garantia — retorno corretivo

Usar somente a definição única da v2:

- **Gatilhos:** (a) relatório fotográfico completo não entregue antes do check-in contratado; ou (b) item contratado reportado como não executado em até **2h após o check-in** e verificado contra as fotos ou em visita de retorno.
- **Janela ≥3h:** 1) havendo tempo, retorno corretivo imediato sem custo, despachado na detecção; 2) impossível corrigir antes do check-in, aquele turnover não é cobrado (reembolso integral se pré-pago).
- **Janela <3h:** vale o retorno corretivo; não se aplica o remédio de não cobrança — condição declarada na proposta.
- **Limites:** teto = preço do turnover afetado; 1 claim por turnover; sem danos consequenciais.
- **Exclusões da v2:** condição pré-existente/dano registrado na entrada; sujeira ou dano após o check-in; item fora do checklist; acesso negado por falha do anfitrião em registrar a equipe apesar de COI/documentos fornecidos; força maior.
- **Fechamento:** verificação concluída em até **24h**; remédio financeiro executado no ciclo de faturamento seguinte e lançado por `financeiro-da-operacao`.

## Saídas

- Checklist concluído e dossiê da unidade atualizado.
- Álbuns de entrada e saída comparáveis.
- Decisão de QC: aprovado / retorno corretivo / falha coberta.
- Registro de exceções, danos, consumo e tempo real de execução.
- Log de claim quando houver: gatilho, prova, decisão, remédio e horário de cada etapa.

## Encadeamento

- Recebe escopo e preço de `create-service-packages`.
- Recebe escala, treinamento e backup de `equipe-de-campo`.
- Entrega tempos, consumo, claims e custos reais para `financeiro-da-operacao` e `build-kpi-dashboard`.
- Usa `atendimento-ao-cliente` para mensagens operacionais e recuperação; usa `vendas-psicologia-do-cliente` e `psicologia-do-consumidor` apenas fora da execução, para entender expectativas e comunicação do anfitrião — psicologia não altera checklist nem prova.

## Regras

- **Sem foto, sem “concluído”.** Item crítico sem evidência volta para verificação.
- Foto boa é comparável: mesma ordem, mesmo ângulo, sem filtro e sem encenação.
- Dano é relatado com fato e foto, nunca com acusação automática.
- A garantia não é prometida além dos termos escritos; dúvida sobre cobertura sobe para o lead/Felipe, não é decidida pela cleaner no local.
- Nenhuma foto de hóspede, criança, documento ou bem pessoal identificável entra no relatório.

## Limites honestos

- O padrão reduz disputa e retrabalho, mas não prova itens invisíveis à câmera (cheiro, funcionamento interno de eletros, qualidade do ar); esses itens exigem teste/check específico no checklist.
- Os termos da garantia seguem **rascunho** até advogado da Flórida e seguradora validarem a estrutura.
- Sem lead de sábado, backup e COI, esta skill descreve a operação-alvo — não autoriza escalar o piloto.

## Critérios de homologação (→ TESTED)

- Executar um turnover real — ou uma simulação física completa e declarada como simulação — do acesso ao relatório final usando esta skill.
- Entregar checklist, álbuns de entrada/saída, decisão de QC, tempos e exceções num único pacote auditável.
- Demonstrar ao menos um desvio detectado pelo QC e sua correção, ou registrar explicitamente que nenhum desvio ocorreu.

## Evidências

- Nenhuma ainda. Skill DOCUMENTED na criação.
