# SKILL-HERMES-FIN-008 — Scanner de Recibos

- **ID:** SKILL-HERMES-FIN-008
- **Versão:** 1.1 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente F, 2026-12-12; ainda não testada em tarefa real — não é TESTED)
- **Fonte da ideia:** post @alamin.8020ai, Threads, 2026-12-12 — ideia, não código. Nada foi copiado do post; esta skill foi escrita na casa, no padrão Olympus.

## Propósito
Transformar foto de recibo em registro financeiro confiável: leitura/OCR da imagem → extração de fornecedor, data, valor e categoria → conferência campo a campo → registro num ledger de despesas (planilha/CSV) → relatório de despesas por período sob demanda. O valor da skill não é o OCR — é a disciplina: campo ilegível nunca é inventado, duplicata nunca entra duas vezes, e todo registro aponta pra foto que o originou.

## Quando usar (gatilho)
- Felipe manda foto(s) de recibo/nota/cupom e quer registrar a despesa.
- Felipe pede relatório de despesas de um período ("quanto gastei em X em novembro?") a partir dos recibos registrados.
- Ao montar a pasta do ano fiscal: recibos organizados aqui viram evidência documental (ver fronteira com `us-taxes-for-individuals` abaixo).

## Quando NÃO usar
- Pra mostrar o custo agregado de um hábito a partir de extratos/contas conectadas: isso é do `espelho-de-gasto` (SKILL-HERMES-FIN-003) — ele soma transações do Plaid/extrato; esta skill registra despesa a despesa a partir do papel/foto. Uso combinado: o ledger desta skill pode alimentar a conta aberta do espelho quando a fonte for recibo, com a fonte declarada como "recibo/ledger".
- Pra decidir ANTES de uma compra: isso é do `freio-de-compra` (FIN-004).
- Pra orçamento completo ou plano de dívida: `financial-planning`.
- Como aconselhamento fiscal, preparação ou envio de declaração: **esta skill organiza registros, não faz a declaração nem dá aconselhamento fiscal.** Recibos registrados aqui podem servir como evidência de despesas potencialmente dedutíveis nos EUA no âmbito da `us-taxes-for-individuals` (SKILL-SL-085) — quem decide se uma despesa é dedutível, em qual schedule e com qual limite é a publicação atual do IRS e, em posição não rotineira, um preparador licenciado/CPA. Marcar um recibo como "potencialmente dedutível" neste ledger é uma etiqueta de organização, nunca uma conclusão fiscal.

## Ferramentas e permissões
- **Ferramentas:** a foto do recibo (câmera/upload do Felipe); leitura de imagem/OCR disponível no ambiente; o ledger local em `~/workspace/financas/recibos/ledger-recibos.csv` (criado na primeira execução, com backup da foto em `~/workspace/financas/recibos/fotos/`); planilha espelho opcional (Google Sheets) só se o Felipe pedir.
- **Permissões:** leitura das fotos enviadas e escrita **local** no ledger e na pasta de fotos. Nenhum envio externo, nenhuma nuvem de OCR de terceiro sem aprovação do Felipe (ver Privacidade), nenhum contato com fornecedor, banco ou IRS.

## Entradas
- **Foto(s) do recibo:** uma ou várias por vez; recibo inteiro no quadro, sem corte de topo/rodapé.
- **Período do relatório** (quando for relatório): datas de início/fim ou mês/ano; filtro opcional por categoria ou fornecedor.

## Saídas
- **Registro no ledger** — uma linha por recibo, colunas fixas:
  `id,data_compra,fornecedor,descricao,categoria,valor,moeda,forma_pagamento,confianca,revisao,potencial_dedutivel_us,arquivo_foto,observacoes`
  - `id`: sequencial do ledger (REC-0001, REC-0002, …).
  - `confianca`: `alta` / `baixa` por registro (campo a campo na conferência; o registro herda a menor confiança dos campos críticos — fornecedor, data, valor).
  - `revisao`: `ok` / `pendente` (pendente = algum campo crítico ilegível ou de baixa confiança).
  - `potencial_dedutivel_us`: `sim` / `nao` / `a_confirmar` — etiqueta organizacional apenas (ver Quando NÃO usar).
- **Confirmação de registro** ao Felipe: fornecedor, data, valor e categoria de cada recibo, com os campos pendentes de revisão destacados.
- **Relatório por período** (sob demanda): total geral, totais por categoria, totais por fornecedor, nº de recibos, lista dos pendentes de revisão e declaração do que o ledger não cobre (despesa sem recibo não existe pra esta skill).

## Categorias de despesa (alinhadas ao espelho-de-gasto)
Usar exatamente este conjunto — é o vocabulário de hábitos/categorias com que o `espelho-de-gasto` agrega, pra que ledger e espelho falem a mesma língua:
`alimentacao-mercado`, `alimentacao-fora`, `transporte-combustivel`, `transporte-outros`, `moradia-utilidades`, `saude`, `trabalho-negocio`, `assinaturas-servicos`, `lazer`, `vestuario`, `educacao`, `familia-filhos`, `outros`.
Categoria que não encaixa vai pra `outros` com a descrição preenchida — nunca inventar categoria nova sem registrar no Changelog.

## Procedimento
### Etapa 1 — Captura
1. Receber a(s) foto(s). Conferir legibilidade antes de qualquer leitura: recibo inteiro visível, sem sombra forte sobre os valores, texto focado.
2. Foto ilegível na origem: pedir nova foto na hora, dizendo o que falhou (cortado, borrado, escuro) — não tentar "salvar" no OCR o que a foto não mostra.
3. Múltiplos recibos: processar um por vez, na ordem recebida; foto com dois recibos pede separação (uma foto por recibo) ou recorte declarado.
4. Guardar a foto original em `fotos/` com nome `AAAA-MM-DD_fornecedor-slug_id.jpg` (campos desconhecidos viram `desconhecido` no nome, nunca chute).

### Etapa 2 — OCR e extração
1. Ler a imagem e extrair: fornecedor, data da compra, descrição/itens principais, valor total, moeda, forma de pagamento (se impressa no recibo).
2. Valor é o **total pago** impresso; subtotal, imposto/tax e troco entram em `observacoes` quando legíveis, nunca substituem o total.
3. Data ambígua (formato US MM/DD/YYYY vs BR DD/MM/YYYY): decidir pelo contexto do recibo (país/moeda/formato do fornecedor) e, se continuar ambígua, marcar baixa confiança e ir pra revisão — nunca escolher em silêncio.

### Etapa 3 — Conferência campo a campo (obrigatória)
1. Reapresentar cada campo extraído lado a lado com o que a foto mostra e conferir: fornecedor, data, valor (dígito a dígito), moeda.
2. **Campo ilegível ou incerto: registrar literalmente `ilegível` no campo e marcar `revisao: pendente` e `confianca: baixa`. Nunca inventar, completar por contexto ou "arredondar" valor ilegível** — um ledger com valor chutado é pior que um ledger com buraco declarado.
3. Soma de itens visíveis divergindo do total lido: sinal de erro de leitura — reler; persistindo, total vai como `ilegível` e o recibo fica pendente.
4. Categoria: propor pela natureza do fornecedor/itens usando o conjunto fixo acima; categoria incerta vai pra `outros` com observação, ou fica pendente se o Felipe estiver presente pra confirmar.

### Etapa 4 — Deduplicação
1. Antes de gravar, buscar no ledger por **mesmo fornecedor + mesma data + mesmo valor**: achou → provável duplicata (mesma foto reenviada ou foto repetida).
2. Duplicata provável: NÃO gravar; mostrar ao Felipe o registro existente (id, foto) e o novo, e só gravar se ele confirmar que são despesas distintas (ex.: duas compras iguais no mesmo dia — nesse caso, diferenciar em `observacoes`).
3. Mesmo recibo fotografado com enquadramento diferente continua duplicata: a chave é fornecedor+data+valor, não o arquivo.

### Etapa 5 — Registro no ledger
1. Gravar a linha no CSV com todas as colunas; `id` sequencial sem reutilizar número de linha removida.
2. Confirmar ao Felipe em uma linha por recibo: `REC-00xx — fornecedor — data — valor moeda — categoria` (+ `⚠ revisão pendente: <campo>` quando houver).
3. Linha pendente de revisão só vira `ok` com confirmação do Felipe ou nova foto legível — a skill não "resolve" pendência sozinha.

### Etapa 6 — Relatório por período (sob demanda)
1. Filtrar o ledger pelo período pedido (e categoria/fornecedor, se pedidos). Linhas pendentes entram no total **separadas e rotuladas**, nunca somadas em silêncio ao total confirmado.
2. Entregar: total confirmado do período, totais por categoria, totais por fornecedor (ordem decrescente), nº de recibos, e a lista de pendências.
3. Moedas diferentes nunca somam juntas: relatório separa por moeda, ou converte só com taxa e data declaradas na conta.
4. Fechar com o limite: "este relatório cobre só despesas com recibo registrado; gasto sem recibo não aparece."

## Travas (invioláveis)
- **Nunca inventar valor ilegível:** campo que o OCR não lê com confiança vai como `ilegível`, com revisão pendente. Sem exceção, sem "provavelmente é".
- **Privacidade — só uso local:** recibos podem conter dados pessoais e financeiros (nome, final de cartão, endereço, itens sensíveis como farmácia/saúde). Fotos e ledger ficam no ambiente local do Felipe; proibido enviar recibo pra serviço externo de OCR/nuvem, compartilhar ou publicar sem aprovação expressa dele pra aquele envio.
- **Não é aconselhamento fiscal:** a skill organiza registros e etiqueta potencial dedutível como hipótese de organização; não declara dedutibilidade, não prepara e não envia declaração (fronteira da `us-taxes-for-individuals`, SKILL-SL-085).
- **Duplicata não entra:** a chave fornecedor+data+valor é conferida antes de toda gravação.
- **Foto é a prova:** todo registro aponta pra foto arquivada (`arquivo_foto`); registro sem foto de origem é inválido e não entra no ledger.
- **Sem julgamento:** como no espelho-de-gasto, o relatório mostra números com a conta aberta — sem sermão, sem ironia, sem enquadrar gasto como vício.

## Checklist do registro
- [ ] Foto legível e inteira, arquivada com nome padrão e caminho na linha do ledger
- [ ] Fornecedor, data e valor conferidos campo a campo contra a foto
- [ ] Todo campo ilegível/incerto registrado como `ilegível` + revisão pendente (zero chute)
- [ ] Deduplicação (fornecedor+data+valor) conferida antes de gravar
- [ ] Categoria dentro do conjunto fixo alinhado ao espelho-de-gasto
- [ ] Confirmação entregue ao Felipe, pendências destacadas

## Critérios de aceite
- Todo valor no ledger é reconstruível a partir da foto arquivada indicada na linha.
- Zero valores inventados: 100% dos campos incertos estão marcados `ilegível`/pendentes.
- Zero duplicatas silenciosas: toda colisão fornecedor+data+valor foi mostrada ao Felipe.
- Relatório por período separa confirmados × pendentes e USD × BRL, e declara o limite de cobertura.

## Limites
- **OCR erra:** dígito trocado em valor é o erro clássico — por isso a conferência da Etapa 3 é obrigatória, e mesmo assim o ledger carrega a foto como prova final.
- **Recibo térmico apaga:** papel térmico desbota em meses; a foto arquivada na captura é a cópia durável — registrar cedo vale mais que registrar perfeito tarde.
- **Só existe o que tem recibo:** dinheiro vivo sem recibo, gorjeta não impressa e despesa em nome de terceiro ficam fora — o relatório declara isso.
- **Dedutibilidade é de outra skill/profissional:** a etiqueta `potencial_dedutivel_us` organiza a conversa com a `us-taxes-for-individuals` e com o preparador/CPA; não garante dedução nenhuma.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro lote real rodar — foto(s) real(is) do Felipe processadas pelo procedimento inteiro (captura → OCR → conferência com ilegíveis marcados sem chute → deduplicação → ledger → confirmação), e um relatório de período gerado a partir desse ledger, com veredito dele.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Ideia:** post @alamin.8020ai, Threads, 2026-12-12 — ideia, não código (skills de Claude Code pra foto de recibo → despesa registrada). Procedimento, travas e formato escritos na casa.
2. **Skills primas (fronteiras):** `espelho-de-gasto` (SKILL-HERMES-FIN-003 — agrega o hábito a partir de transações; esta registra a despesa a partir do recibo; categorias compartilhadas), `us-taxes-for-individuals` (SKILL-SL-085 — recibos contemporâneos como evidência e organização fiscal nos EUA; educação geral, sem aconselhamento), `freio-de-compra` (SKILL-HERMES-FIN-004 — decide antes; esta registra depois).
3. **Padrão da casa:** modelo `dossie-de-decisao` (SKILL-HERMES-DEC-001) — estrutura, travas e estados de entrega.

## OCR geral de documentos (além de recibos)

Recibo é o caso fácil: curto, estruturado, números grandes. Documento geral exige o mesmo motor com outra disciplina — o risco muda de "valor errado" pra "texto plausível que não é o texto".

**Antes de extrair:**
1. **Avaliar a fonte:** resolução, inclinação, contraste, sombras/dobras. Foto ruim declarada = expectativa calibrada; OCR sobre fonte ruim sem aviso produz texto confiante e errado.
2. **Preparar quando possível:** endireitar, recortar a área de texto, melhorar contraste — na CÓPIA; o original fica intacto.
3. **Idioma e tipo declarados:** PT/EN/ES e o tipo de documento (contrato, formulário, carta) — o motor e a conferência dependem disso.

**Extração e conferência:**
1. Extrair preservando a ESTRUTURA (títulos, parágrafos, tabelas como tabelas) — texto corrido sem estrutura destrói formulário e contrato.
2. **Conferência por amostragem obrigatória:** reler trechos do original contra o extraído (início, meio, fim + todos os trechos com números, datas e nomes próprios). Números e nomes são onde o OCR erra com mais custo.
3. **Marcar o incerto:** trecho ilegível sai como [ilegível] ou [leitura incerta: X?] — nunca completado por plausibilidade. Um buraco declarado vale mais que um texto inventado com cara de original.
4. Campos críticos (valores, prazos, CPF/CNPJ, assinaturas) conferidos caractere a caractere contra a imagem, um a um — é o padrão já usado nos recibos, estendido.

**Saída:** texto estruturado + lista de trechos incertos/ilegíveis + declaração da qualidade da fonte. Documento que vai sustentar decisão (contrato, cobrança) exige conferência integral dos campos críticos, não amostragem.

**Critério de aceitação:** nenhum trecho incerto entregue sem marca; 100% dos campos críticos conferidos contra a imagem; qualidade da fonte declarada na entrega.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 61:** seção incorporada de `capacidades-100/melhorias/EMENDA-scanner-de-recibos--cap61-ocr-geral.md`, mescla aprovada pelo Felipe.

## Changelog
- **v1.0 (2026-12-12):** criação da skill — Missão Faz Tudo, Frente F. Nasce DOCUMENTED.
