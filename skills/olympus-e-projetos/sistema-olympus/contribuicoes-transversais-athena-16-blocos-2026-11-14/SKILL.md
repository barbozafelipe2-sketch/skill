# SKILL-CC-REF-17 — Contribuições Transversais da Athena: 16 blocos (2026-11-14)

- **ID:** SKILL-CC-REF-17
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_ATHENA_17_CONTRIBUICOES_TRANSVERSAIS — Athena — 16 blocos — 2026-11-14`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a aplicar, em cada um dos 16 blocos temáticos do Conhecimento Compartilhado (social media, ads, economia, empreendedorismo, automação, coding, IA e agentes, vídeo, copywriting, SEO, e-commerce, design, dados, vendas, finanças e operações), o complemento técnico da Athena: um resumo executivo, um checklist acionável e um próximo teste — sempre como proposta a validar, sem substituir as contribuições de Hermes e Apolo.

## Quando usar (gatilho)
- Ao trabalhar em qualquer um dos 16 blocos e precisar da camada transversal de cautelas e testes da Athena.
- Ao definir como medir, testar ou auditar uma prática antes de tratá-la como comprovada.

## Quando NÃO usar
- Para substituir as contribuições de Hermes e Apolo nos blocos: o documento é complementar e não altera o trabalho anterior dos outros agentes.
- Como fato comprovado: as propostas são declaradamente NÃO TESTADAS pela Athena e as fontes foram indicadas sem abertura/validação na execução original — tratar como hipótese até o teste do bloco ser executado e registrado.

## Entradas
- O bloco temático em questão (01–16) e o trabalho já existente de Hermes/Apolo nesse bloco.
- A fonte indicada no bloco correspondente (todas marcadas no item como consulta pendente — não foram abertas/validadas na execução original).

## Procedimento
1. Localizar o bloco correspondente e aplicar o seu resumo + checklist:
   - **01 Social Media:** separar alcance, retenção, salvamentos e conversões por formato, sem comparar métricas com denominadores diferentes; definir objetivo por peça, registrar hipótese, publicar e revisar em 7 e 28 dias, anotando mudanças de algoritmo como hipótese.
   - **02 Ads:** não otimizar para cliques quando o objetivo é venda qualificada; medir conversão com deduplicação e janela declarada; conferir evento, consentimento, UTMs, valor de conversão e limites de gasto; fazer compra de teste.
   - **03 Economia Atual:** registrar unidade, período de referência, data de publicação e eventual revisão de cada série; não tratar nominal e real como equivalentes; manter tabela série/fonte/unidade/período/publicação/última revisão e distinguir projeção de observado.
   - **04 Empreendedorismo:** distinguir margem de contribuição de fluxo de caixa (receita crescente pode piorar a liquidez); projetar caixa semanal por 13 semanas, separando custos fixos, variáveis, impostos e capital de giro.
   - **05 Automação:** retries com backoff, limite de tentativas, chave idempotente e fila de falhas — sucesso HTTP não prova entrega final; registrar correlation_id, estado, tentativa, próxima execução e resultado; testar duplicação e indisponibilidade.
   - **06 Coding:** distinguir teste unitário, integração, E2E e smoke — CI verde não comprova deploy nem autorização real; criar matriz endpoint × papel × recurso e testar 401, 403, acesso cruzado, rollback e migração reversível.
   - **07 IA e Agentes:** avaliar qualidade, custo, latência, falha de ferramenta e segurança separadamente, com conjunto congelado de casos e rastros; versionar prompt/modelo/dataset; registrar resposta, evidência, nota, tokens, custo e erro; revisão humana nas ações críticas.
   - **08 Vídeo e Audiovisual:** verificar acessibilidade e cadeia de direitos antes da distribuição e manter masters e versões por plataforma; revisar legenda e sincronismo, contraste, áudio, autorização de imagem e licença musical; QA em celular.
   - **09 Copywriting:** separar promessa, prova e ressalva; testes de texto exigem mesma audiência e período comparável; escrever benefício verificável, evidência, objeção e CTA; documentar variante e métrica primária.
   - **10 SEO e Descoberta:** tratar indexação, ranking e clique como etapas diferentes — queda de tráfego pode ser demanda, não erro técnico; inspecionar URL, canonical, robots, sitemap, dados estruturados e consultas antes de alterar conteúdo.
   - **11 E-commerce:** distinguir pagamento autorizado, capturado, estornado e entregue; webhook pode chegar repetido ou fora de ordem; testar compra, duplicata de webhook, falha de entrega, reembolso e conciliação do pedido.
   - **12 Design e Branding:** a auditoria visual inclui teclado, leitor de tela, foco, zoom e estado de erro, não só cores; testar contraste, navegação sem mouse, rótulos, mensagens de erro e zoom de 200%.
   - **13 Dados e Analytics:** diferenciar evento enviado, recebido, processado e exibido; evitar PII em nomes e parâmetros de eventos; criar schema de evento com versão, owner, finalidade, retenção e teste de duplicidade.
   - **14 Vendas e Funis:** taxa por estágio depende de definição e janela; leads abertos não são automaticamente perdidos; registrar origem, estágio, data de entrada, próxima ação, consentimento de contato e motivo de perda.
   - **15 Finanças e Crédito:** distinguir APR, APY, CET e custo total; comparar ofertas com mesma duração e encargos, sem generalizar regras entre países; montar tabela com principal, taxas, tarifas, parcelas, prazo, total pago e penalidades; sem dados pessoais nesta pasta.
   - **16 Operações e Produtividade:** cada procedimento precisa de gatilho, responsável, definição de pronto, exceções, evidência e revisão; criar SOP de uma página; medir lead time, retrabalho e falhas; revisar após duas execuções.
2. Executar o próximo teste indicado no bloco (ex.: reenviar o mesmo evento 3 vezes e confirmar uma única ação; 30 casos fixos com comparação A/B cega; simular webhooks duplicados e verificar pedido único; auditar 5 fluxos com teclado e leitor de tela).
3. Registrar o resultado como testado ou hipótese, sem atribuir causalidade além do que o teste mostra.

## Saídas
- Por bloco trabalhado: checklist aplicado e resultado do próximo teste registrado, com a distinção testado vs. hipótese mantida.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Fontes indicadas por bloco no item (YouTube Analytics Help, Google Ads, FRED, SBA, Stripe, OWASP ASVS, OpenAI Evals, W3C, FTC, Google Search Central, HubSpot, CFPB, Atlassian Kanban, WCAG 2.2, GA4), todas com consulta pendente no documento original.

## Limites e riscos
- O item declara expressamente: propostas técnicas **NÃO TESTADAS** por Athena; fontes indicadas por conhecimento prévio, **não abertas/validadas** nesta execução; nenhuma afirmação de teste real ou de sincronização entre agentes.
- Documento complementar: não substitui nem altera as contribuições anteriores de Hermes e Apolo.

## Critérios de aceite
- Para o bloco aplicado: checklist executado e o próximo teste do bloco realizado e registrado (ex.: duplicação confirmada como ação única, casos de isolamento entre dois usuários executados, contagem de pedidos reconciliada com eventos por dia), com o rótulo testado/hipótese atualizado.

## Evidências e testes
- Status DOCUMENTED: nenhum dos "próximos testes" dos 16 blocos foi executado nesta auditoria (2026-11-29); resultado só existe quando registrado bloco a bloco, com o rótulo testado/hipótese atualizado.
