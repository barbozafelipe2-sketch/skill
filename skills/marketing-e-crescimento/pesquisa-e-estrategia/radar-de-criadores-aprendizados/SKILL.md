# SKILL-CC-REF-20 — Radar de Criadores: aprendizados (Hermes)

- **ID:** SKILL-CC-REF-20
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_HERMES — Radar de Criadores — Aprendizados.md`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacita a registrar e reaproveitar aprendizados substantivos extraídos do Radar de Criadores — monitoramento de criadores a pedido do Felipe, já filtrados pela relevância para as frentes do Olympus — em um documento vivo, com cada entrada datada e rotulada TESTADO ou HIPÓTESE; e aplica o aprendizado hoje registrado: decidir ferramenta e hospedagem de automação n8n (JavaScript interno, self-hosting e n8n vs. Make) por caso de uso.

## Quando usar (gatilho)
- Ao extrair um aprendizado relevante de um criador monitorado no Radar, para registrá-lo no documento vivo.
- Ao decidir uma automação com n8n: quando usar JavaScript dentro do workflow, quando migrar para self-hosting, ou como escolher entre n8n e Make.

## Entradas
- Para registrar: data, criador, fonte (com link), o aprendizado e o rótulo TESTADO ou HIPÓTESE.
- Para a decisão n8n/Make: o caso de uso concreto (volume, custo, sensibilidade dos dados, necessidade de lógica customizada ou de integrações prontas).

## Procedimento
1. Para registrar um aprendizado: escrever a entrada no documento vivo com data, criador, fonte, aprendizado, aplicação no Olympus e rótulo TESTADO ou HIPÓTESE — só entra o que passou pelo filtro de relevância para as frentes do Olympus.
2. Para automações em n8n, aplicar a camada avançada registrada na entrada de 2026-11-17 (Nick Saraev, curso de 6h de n8n no YouTube):
   - Usar funções JavaScript dentro do workflow quando os nós no-code não resolverem — transformação de dados, lógica e payloads.
   - Avaliar self-hosting pelo ganho de controle, custo previsível e soberania dos dados, em troca de manutenção; regra prática: começar no cloud para validar e migrar para self-hosted quando volume, custo ou sensibilidade dos dados justificarem.
   - Escolher a ferramenta pelo critério: n8n para self-hosting, lógica customizada/JS e agentes; Make para velocidade com integrações prontas.
3. Aplicar a decisão ao caso concreto (no Olympus: decisões de automação do Zeus Proxy e ofertas de automação a clientes locais de Miami), escolhendo ferramenta e hospedagem por caso de uso, não por preferência.

## Saídas
- Entrada registrada no documento vivo do Radar (data, criador, fonte, aprendizado, aplicação, rótulo) ou decisão de ferramenta/hospedagem justificada pelo critério do item.

## Ferramentas/permissões
- Ferramentas citadas no item: n8n (cloud e self-hosted, com JavaScript interno) e Make, como objeto da decisão. O registro em si é conhecimento procedimental.

## Limites
- O documento, na versão lida, contém **uma única entrada** (2026-11-17, Nick Saraev — n8n avançado); é um documento vivo, a crescer com novas entradas.
- A entrada está rotulada **HIPÓTESE**: método documentado e demonstrado pelo criador, ainda não testado pelo Hermes em um build próprio.
- O aprendizado de n8n pressupõe a base já coberta no Radar pelo curso do Nate Herk; esta skill cobre apenas a camada avançada registrada neste item.

## Critério de pronto/teste
- Registro pronto quando a entrada traz data, criador, fonte verificável, aprendizado, aplicação no Olympus e rótulo TESTADO/HIPÓTESE.
- A decisão n8n/Make está pronta quando justificada por caso de uso (JS necessário? volume/custo/sensibilidade justificam self-hosting? velocidade de integração é o gargalo?) — e só muda para TESTADO após um build próprio executado.
