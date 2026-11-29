# SKILL-CC-027 — analytics-tracking

- **ID:** SKILL-CC-027
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_027 — analytics-tracking — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Definir eventos e taxonomia de analytics com consentimento, qualidade dos dados e painel de conversões, garantindo instrumentação confiável e minimização de dados.

## Quando usar (gatilho)
Quando analytics-tracking for essencial ao resultado: tarefa que exige instrumentação e qualidade analítica, com fontes e ferramentas adequadas disponíveis.

## Quando NÃO usar
- Para rastrear antes do consentimento quando ele é exigido.
- Enviando PII ou segredos em URLs/eventos.
- Como capacidade testada/certificada: o item é DOCUMENTED / AUDITED_STRUCTURE, não testado (ver Limites e riscos).

## Entradas
- Objetivos
- Mapa de eventos
- Propriedades permitidas
- Consentimento
- Ferramentas
- Ambientes
- Contexto, fontes, restrições e permissões

## Saídas
Taxonomia versionada, plano de implementação, testes e painel de indicadores; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher técnica.
2. Definir eventos por ação e versão.
3. Padronizar nomes e parâmetros.
4. Separar ambientes.
5. Implementar consentimento e minimização.
6. Testar firing, deduplicação e atribuição.
7. Reconciliar eventos com registros de origem.
8. Monitorar perdas e alterações de schema.
9. Documentar evidências e limites.

## Ferramentas/permissões
Nenhuma ferramenta específica executável definida no item — conhecimento procedimental. Integração prevista: `olympus.analytics-tracking`; antes de habilitar como skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. Leitura não concede capacidades. Executar somente com autorização.

## Limites e riscos
- Status do item: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO (adendo Athena v1.1, 2026-11-17).
- O manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste.
- Não enviar PII ou segredos em URLs/eventos; não rastrear antes do consentimento quando exigido.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: evento disparado uma vez por ação válida.
- Negativo: opt-out ou retry => sem tracking proibido ou duplicação.
- Critérios de qualidade: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.
- Testes gerais do item: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão. Nenhum teste foi executado neste lote — os cenários são especificações futuras.

---

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As pendências do item (fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus) seguem abertas.

## Expansão 2026-11-20 (auditoria de skills) — skill-mestra de analytics/attribution

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada).

### Estrutura da skill-mestra (3 coberturas parciais fundidas)
- **Esta camada (CC-027)** = plano de medição: o que medir, com que eventos, para responder qual decisão.
- **Anexo Apolo (abaixo)** = medição e eventos na prática dos projetos (ex-`dados-e-analytics-medicao-e-eventos-apolo`, REF_APOLO_13), fundido aqui.
- **`attribution`** (original Haines instalado, 22,8K) = o método executável de atribuição entre canais. Esta skill decide O QUE atribuir; `attribution` executa COMO.
- Pergunta que esta skill existe para responder nas frentes do Felipe: **qual canal traz o cliente** (Miami) e **qual conteúdo traz a audiência** (canais) — sem ela, CRO (`page-cro`) e pricing otimizam no escuro.

### Regras
1. Nenhuma página/oferta nova entra no ar sem o evento de conversão definido ANTES (nome, propriedades, destino).
2. Uma única fonte de verdade por métrica: se dois dashboards divergem, a divergência é o primeiro bug a corrigir.
3. Relatório que não muda decisão é ruído: cada métrica do plano responde a uma pergunta nomeada.

### Anexo fundido — `dados-e-analytics-medicao-e-eventos-apolo` (texto preservado)

# SKILL-CC-REF-13 — Dados e Analytics: medição e eventos (Apolo)

- **ID:** SKILL-CC-REF-13
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_13_DADOS_E_ANALYTICS — Medição e eventos (Apolo).md`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacita a estruturar a medição de um produto partindo da pergunta de negócio: definir métricas com nome, fórmula, fonte e dono, padronizar eventos e UTMs e respeitar a LGPD, para que os relatórios sejam confiáveis e comparáveis.

## Quando usar (gatilho)
- Ao instrumentar um produto/site novo ou revisar a medição existente.
- Quando uma métrica gera disputa por falta de definição escrita.
- Ao criar links de campanha ou eventos de uma ação importante.

## Entradas
- A pergunta de negócio que a medição deve responder e a métrica que a responde.
- As ações importantes a transformar em eventos.
- Referências citadas no item: documentação do Google Analytics 4 e LGPD (Lei 13.709/2018) com orientações da ANPD.

## Procedimento
1. Antes de medir, definir a pergunta de negócio e a métrica que responde a ela.
2. Criar o dicionário de métricas: cada métrica com nome, fórmula, fonte e dono — métrica sem definição escrita vira disputa.
3. Criar um evento por ação importante, com nome padronizado (ex.: `cadastro_concluido`), e definir a convenção de nomes de evento e de parâmetros.
4. Padronizar as UTMs (source, medium, campaign) em todo link de campanha e usar o padrão escrito — sem padrão, a origem se perde.
5. Verificar os eventos em modo de depuração antes de confiar no relatório.
6. Garantir conformidade com a LGPD — consentimento, finalidade e minimização de dados pessoais — incluindo banner de consentimento e política de privacidade quando houver rastreamento.

## Saídas
- Dicionário de métricas com nome, fórmula e fonte.
- Convenção de nomes de eventos/parâmetros e padrão de UTM escritos e em uso.
- Eventos verificados em depuração e rastreamento com consentimento/política quando aplicável.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Fontes citadas no item: documentação do Google Analytics 4 [verificar] e LGPD/ANPD (oficiais).

## Limites
- Item marcado como RASCUNHO, com base em conhecimento de treino do Apolo (14/11/2026), não testado.
- A hipótese de que o dicionário de métricas reduz discussão sobre número ainda é a validar em um projeto.
- Pendência declarada: modelo de dicionário de métricas com 5 métricas do Olympus preenchidas.

## Critério de pronto/teste
- Checklist do item cumprido: dicionário de métricas existe com nome/fórmula/fonte; convenção de eventos e parâmetros definida; padrão de UTM escrito e usado; eventos verificados em modo de depuração; banner de consentimento e política de privacidade presentes quando há rastreamento.
