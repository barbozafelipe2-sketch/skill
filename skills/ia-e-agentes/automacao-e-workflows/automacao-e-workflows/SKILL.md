# SKILL-RAD-03 — Automação e workflows: n8n de workflow a automação vendável, com camada avançada

- **ID:** SKILL-RAD-03
- **Fonte:** Radar de Criadores — biblioteca temática, capítulo 3 — Automação e workflows
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacitar a construir automações e agentes no n8n do zero ao vendável — fundamentos da plataforma, APIs externas plugadas como ferramentas, builds-modelo reaproveitáveis e empacotamento como serviço — e a aplicar a camada avançada quando o no-code puro não basta: JavaScript dentro dos workflows, decisão de self-hosting e escolha entre n8n e Make por caso de uso.

## Quando usar (gatilho)
- Ao construir uma automação ou agente no n8n para uso interno do Olympus ou como oferta para clientes.
- Ao empacotar um workflow existente como serviço vendável.
- Quando um nó pronto do n8n não resolve o problema e é preciso decidir entre código, self-hosting ou outra plataforma.

## Quando NÃO usar

- Para reestudar os fundamentos/builds duplicados entre os dois cursos-fonte — o valor novo está só nos três blocos avançados (JavaScript, self-hosting, n8n × Make).
- Para decidir self-hosting por padrão ou preferência — a decisão é por custo, controle e soberania dos dados.
- Como método neutro de plataforma — o capítulo é centrado em n8n; o Make entra só como alternativa avaliada por caso de uso.

## Entradas
- Ambiente n8n (cloud ou self-hosted) e credenciais das APIs a integrar.
- O processo a automatizar e o resultado esperado de cada build.
- Para a camada avançada: o ponto exato em que o nó pronto falha, e os critérios de custo/controle/sensibilidade dos dados.

## Saídas
- Automações/agentes n8n funcionais, construídos sobre builds-modelo reaproveitáveis.
- Workflow empacotado como serviço vendável, com frontend via webhook quando aplicável.
- Decisões registradas e justificadas: onde entrou JavaScript, cloud vs self-hosting, n8n vs Make.

## Procedimento
1. **Domine a base do n8n:** tipos de dados, nós, credenciais e APIs — o agente é um workflow com APIs externas plugadas como ferramentas.
2. **Construa a partir de builds-modelo:** o Playbook reúne 15+ automações funcionais demonstradas — criador de conteúdo para LinkedIn, processamento de faturas, integrações com Firecrawl/Perplexity/Apify, geração de imagem e vídeo, frontend em Lovable via webhooks. Reaproveite os builds como biblioteca, em vez de começar do zero.
3. **Adicione frontend simples via webhook:** quando a automação precisa de interface, exponha um frontend (ex.: Lovable) chamando o workflow por webhook.
4. **Empacote como serviço:** sequência base → APIs como ferramentas → builds-modelo → empacotamento como serviço vendável, incorporando as "lições de 6 meses construindo agentes" do curso-fonte.
5. **Não reestude o duplicado:** os fundamentos e builds de agência do curso avançado de Nick Saraev se sobrepõem ao Playbook de Nate Herk; o valor novo está só nos três blocos avançados dos passos 6–8.
6. **Saia do no-code puro com JavaScript:** quando o nó pronto não resolver, use funções JavaScript dentro do próprio workflow do n8n (bloco 3:11–5:04 do curso avançado).
7. **Decida o self-hosting por critério:** pese custo, controle e soberania dos dados; comece no cloud para validar e migre quando volume ou sensibilidade justificar (bloco 5:04–5:28).
8. **Escolha n8n vs Make por caso de uso,** não por preferência (bloco 5:28–5:55).

## Ferramentas/permissões
n8n, APIs externas como ferramentas (Firecrawl, Perplexity, Apify), Lovable (frontend via webhooks), JavaScript dentro de workflows n8n, Make (como alternativa avaliada) — conforme citados nos cursos do capítulo.

## Limites e riscos
- Ambos os cursos-fonte são topo de funil de comunidades pagas (AI Automation Society, de Nate Herk; e o ecossistema de Nick Saraev), mas o capítulo registra o conteúdo técnico como real, completo e reaproveitável.
- A parte de fundamentos/builds é duplicada entre os dois cursos — reestudá-la é desperdício; só os três blocos avançados agregam.
- Self-hosting transfere a operação (manutenção, disponibilidade, segurança) para quem hospeda; a decisão é por custo/controle/soberania, não por padrão.

## Critérios de aceite
- A automação executa de ponta a ponta com as APIs plugadas como ferramentas e entrega o resultado do build-modelo correspondente.
- O empacotamento define o que é vendido (o serviço), não só o workflow interno.
- Cada decisão avançada (JS, self-hosting, n8n vs Make) está justificada pelo critério do capítulo, não por preferência.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
