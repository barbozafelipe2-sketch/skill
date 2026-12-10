# SKILL-HERMES-CASA-001 — Casa que se Cuida

- **ID:** SKILL-HERMES-CASA-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Antecipar a manutenção **antes de virar emergência**. Casa (e a vida material ao redor dela) degrada em silêncio: filtro que vence, revisão que passa, vencimento que expira, conserto pequeno que vira grande. Esta skill mantém um **calendário vivo de manutenção** — itens físicos da casa e, na fronteira declarada abaixo, os vencimentos "da casa digital" dele — cada item com próxima data, fonte da data e alerta antes do vencimento. Manutenção lembrada a tempo é barata e chata; manutenção esquecida é cara e urgente. A skill existe pra tudo ficar no primeiro grupo.

## Quando usar (gatilho)
- Felipe registra um item com ciclo (comprou filtro, fez revisão, assinou algo da casa, trocou peça): entra no calendário com a próxima data.
- Varredura periódica do calendário (junto às rotinas de checagem): o que vence nos próximos 30 dias?
- Mudança de casa/apartamento: o calendário se reconstrói pro imóvel novo (a busca de moradia dele torna isso um caso real, não hipotético).
- Sintoma pequeno relatado ("a torneira tá pingando"): entra como conserto pequeno com prazo — pequeno com prazo não vira emergência sem prazo.

## Quando NÃO usar
- Pra executar o conserto: a skill lembra, agenda e alerta; quem conserta é ele ou profissional que ELE contratar — esta skill não contrata ninguém.
- Pra vencimentos puramente financeiros/assinaturas digitais de software: isso é do `radar-de-trials-e-renovacoes` (FIN-001). **Fronteira explícita:** o Radar vigia trials, renovações e cobranças de serviços digitais; esta skill vigia a **manutenção física** (casa, eletrodomésticos, itens materiais) e os vencimentos "de infraestrutura da vida dele" que não são assinatura de software (domínio, documentos, garantias) — item na fronteira entra numa skill só, decidido pelo tipo: cobra como assinatura → Radar; vence como coisa → Casa.
- Emergência acontecendo agora (vazamento ativo, falta de luz): isso é ação imediata dele, não calendário.

## Ferramentas e permissões
- **Ferramentas:** o calendário de manutenção desta skill em `~/workspace/custom-skills/casa-que-se-cuida/calendario.md`; memória (itens e datas que ele já mencionou); e-mail conectado, quando um vencimento chegar por e-mail (garantia, revisão) — leitura apenas.
- **Permissões:** leitura das fontes dele e escrita no calendário desta skill. Nenhuma contratação, compra de peça ou agendamento com terceiros.

## Entradas
- **Itens de manutenção:** o quê, último serviço/compra (data), ciclo (de quanto em quanto tempo), fonte da data.
- **Vencimentos únicos:** garantia que expira, documento, domínio — data e fonte.
- **O imóvel atual:** onde ele mora (o calendário é do lugar onde ele vive; mudou de casa, reconstrói).

## Saídas
- **Calendário de manutenção:** item, última vez, próximo vencimento, fonte, status (em dia / vence em X dias / vencido).
- **Alertas antes do vencimento:** padrão 30 dias e 7 dias, curtos (item, data, o que fazer) — alerta de manutenção é lembrete, não alarme.
- **Lista de vencidos:** o que passou, com a consequência prática declarada quando conhecida (ex.: domínio em janela de resgate custa mais) — fato, não bronca.

## Procedimento
### Etapa 1 — Registrar o item com ciclo
1. Todo item entra com: descrição, data-base (último serviço/compra), ciclo ou data única, fonte da data-base. Item sem data-base confiável entra como `a verificar` — nunca com data inventada.
2. Próximo vencimento = data-base + ciclo, calculado e mostrado.

### Etapa 2 — Varrer e alertar
1. Na varredura: itens vencendo em ≤30 dias geram o alerta de 30; em ≤7, o de 7; vencidos entram na lista de vencidos.
2. Alerta sai agrupado (um resumo de manutenção), não um ping por item — o `filtro-de-atencao` classifica a entrega.

### Etapa 3 — Fechar o ciclo
1. Serviço feito (ele conta, ou há registro): atualiza a data-base, recalcula o próximo vencimento, status volta a `em dia`. O histórico do item fica — calendário sem histórico não prova ciclo nenhum.
2. Item aposentado (vendeu a casa, trocou o aparelho): sai do ciclo ativo com o motivo registrado, sem apagar o histórico.

### Etapa 4 — O caso-escola permanente
1. O domínio **olympus-hub.live** (expirado em 2026-11-15, decisão de renovar/resgatar ainda aberta) é o exemplo fundador desta skill: um vencimento sem alerta virou resgate caro e decisão pendente. Ele fica citado no calendário como lição registrada — manutenção ignorada não some, encarece.

## Travas (invioláveis)
- **Data só com fonte:** vencimento sem data-base relível entra como `a verificar`; ciclo presumido se rotula como presumido (padrão do fabricante ≠ ciclo real dele).
- **Alerta não é bronca:** vencido se apresenta com fato e consequência, nunca com "eu avisei" ou tom de negligência.
- **Não contrata, não compra, não agenda com terceiros:** a execução é dele; a skill entrega o quê e o quando.
- **Um item, uma skill:** item de fronteira (assinatura × coisa) mora numa skill só, pela regra da fronteira — duplicar item no Radar e na Casa gera alerta dobrado, que é ruído.
- **Calendário é do imóvel atual:** item de casa onde ele não mora mais sai do ciclo ativo na mudança — alerta de casa antiga é ruído puro.

## Checklist do calendário
- [ ] Todo item com data-base, ciclo e fonte (ou `a verificar`)
- [ ] Próximos vencimentos calculados e conferidos
- [ ] Alertas de 30/7 dias emitidos pros itens na janela
- [ ] Vencidos listados com consequência factual, sem bronca
- [ ] Serviços feitos fecharam o ciclo com histórico preservado
- [ ] Nenhum item duplicado com o radar-de-trials (fronteira respeitada)

## Critérios de aceite
- 100% dos itens do calendário têm fonte de data ou selo `a verificar`.
- Zero alertas de itens de outro imóvel ou de itens aposentados.
- Zero itens presentes simultaneamente neste calendário e no registro do radar-de-trials.

## Limites
- **O calendário nasce incompleto:** ele só contém o que foi registrado — item nunca mencionado não é vigiado, e a skill declara isso em vez de fingir cobertura total. A cobertura cresce a cada registro.
- **Ciclo real varia:** o intervalo real de um filtro depende de uso e ambiente; o ciclo registrado é o ponto de partida e se ajusta com o histórico dos serviços.
- **Ele está em busca de moradia:** parte dos itens de casa está em transição (o que é do imóvel atual × o que vai pro próximo) — o calendário marca itens em transição em vez de fingir estabilidade.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro calendário real for montado por este procedimento — itens reais com datas e fontes (incluindo os vencimentos reais próximos dele), fronteira com o radar-de-trials aplicada item a item, e os alertas da janela calculados.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "Antecipa manutenção antes de virar emergência. Lembra filtro, revisão, vencimento e conserto pequeno."
2. **Caso real fundador:** domínio olympus-hub.live expirado em 2026-11-15 sem decisão — registrado em `~/MEMORY.md`; o padrão de falha que esta skill existe pra não repetir.
3. **Skills primas (fronteiras):** `radar-de-trials-e-renovacoes` SKILL-HERMES-FIN-001 (assinaturas e cobranças digitais; esta cuida da manutenção física e dos vencimentos-coisa), `filtro-de-atencao` SKILL-HERMES-FOC-001 (classifica como os alertas chegam).

**Delimitação (v1.2):** Use `casa-que-se-cuida` quando for manutenção física da casa e vencimentos-coisa (garantia, domínio, documento); use `radar-de-trials-e-renovacoes` quando forem trials e renovações digitais varridos do e-mail e assinaturas de software.

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- O braço de manutenção física nasceu vazio declarado (ele busca moradia; nenhum item físico registrado): a homologação cobre o calendário de vencimentos-coisa e a fronteira, não a manutenção física (entregável `calendario.md` da skill).
- A fronteira com o Radar foi aplicada item a item: assinaturas (ElevenLabs, trials GitHub, ChatGPT Plus) só no Radar; domínio como vencimento-coisa na Casa; o item de fronteira Netlify foi resolvido com regra escrita — cobrança no Radar, efeito-manutenção aqui, alerta por um canal só, sem duplicidade.
- 100% dos itens com data e fonte; o preço de resgate do domínio olympus-hub.live ficou marcado como não verificado, como a fonte manda.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — completude do skill mode confirmada; regra de fronteira com FIN-001 conferida nas Travas e nos Critérios. Scan SkillSpector SAFE.
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: calendario.md criado com itens reais datados e fronteira aplicada item a item (domínio vencido = caso-escola; ElevenLabs/GitHub trials → Radar; físico declarado vazio). Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/casa-que-se-cuida/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
