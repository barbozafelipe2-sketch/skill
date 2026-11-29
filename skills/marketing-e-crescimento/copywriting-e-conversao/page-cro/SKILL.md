# SKILL-CC-024 — page-cro

- **ID:** SKILL-CC-024
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_024 — page-cro — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Auditar landing pages identificando fricções e problemas em formulários, e formular hipóteses de teste A/B com métrica primária definida.

## Quando usar (gatilho)
Quando a tarefa exigir otimização de conversão em páginas, com fontes e ferramentas adequadas disponíveis; quando page-cro for essencial ao resultado.

## Quando NÃO usar
- Para afirmar uplift sem experimento válido.
- Com dark patterns ou violação de privacidade.
- Como contrato executável ou capacidade testada: método genérico, sem evidências de teste (ver Limites e riscos).

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: URL ou build, funil, público, métricas-base, tráfego, hipótese e restrições.

## Saídas
- Diagnóstico de fricções e backlog de testes com métrica primária.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso; verificar fontes/licença e escolher a técnica.
2. Inspecionar clareza da oferta, CTA, prova, performance, formulários e acessibilidade.
3. Analisar funil e dados.
4. Priorizar hipóteses por impacto/esforço.
5. Definir experimento, amostra e guardrails.
6. Executar somente com autorização, evitando conclusão prematura.
7. Verificar resultados após a implementação; documentar evidências e limites.

## Ferramentas/permissões
- Nenhuma ferramenta específica validada no item — integração prevista: `olympus.page-cro`; antes de habilitar skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. A leitura não concede capacidades.

## Limites e riscos
- Manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste — status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado.
- Não afirmar uplift sem experimento válido.
- Respeitar privacidade e evitar dark patterns.
- Segurança: menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: teste A/B com evento consistente e critério pré-definido.
- Negativo: amostra insuficiente ou instrumentação quebrada => resultado inconclusivo.
- Regressão conforme o método original.
- Qualidade: rastreabilidade de fontes e resultados, comparação com requisitos, erros e limites declarados, evidência de autorização, nenhuma alegação de execução não realizada. Nenhum teste foi executado no lote de origem — os cenários são especificações futuras.

---

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As pendências do item (fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus) seguem abertas; uplift só se afirma com experimento válido.

## Expansão 2026-11-20 (auditoria de skills) — skill-mestra de CRO

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada).

### Estrutura da skill-mestra (família CRO/Analytics/SEO do Haines + camada Olympus)
Esta skill é a porta de entrada de otimização de conversão da coleção. Ela NÃO duplica os originais instalados — ela os orquestra:
- **Esta camada (CC-024)** = diagnóstico Olympus: onde a página perde conversão e em que ordem atacar.
- **`ab-testing`** (original instalado, 12,9K) = o método executável de desenho e leitura de testes A/B. Hipótese gerada aqui se testa lá.
- **`attribution`** (original instalado, 22,8K) = de onde veio a conversão; sem attribution, CRO otimiza o canal errado.
- **`directory-submissions`** (original instalado, 32,1K) = distribuição/descoberta para ofertas novas (relevante ao lançar a página da oferta de Miami).

### Fluxo
1. Diagnosticar a página com esta camada (oferta, prova, fricção, CTA) e listar hipóteses ordenadas por impacto × esforço.
2. Antes de testar, confirmar a medição (skill-mestra `analytics-tracking`): evento de conversão instrumentado e attribution lendo a mesma verdade.
3. Testar uma hipótese por vez com `ab-testing`; registrar resultado e decisão (manter/reverter) com os números.
4. Aplicação imediata prevista: a página da oferta STR de Miami (a garantia do check-in) — a primeira página real desta frente.

### Limites / Critérios
- CRO sem tráfego suficiente é opinião: abaixo do volume mínimo do teste, otimizar por clareza (skill `copywriting`), não por experimento.
- Critério de pronto: hipótese registrada ANTES do teste, resultado lido contra ela, decisão documentada.
