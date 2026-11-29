# SKILL-CC-023 — paid-ads

- **ID:** SKILL-CC-023
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_023 — paid-ads — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Planejar anúncios pagos definindo público, evento de conversão, orçamento, criativos e métricas, testando sem prometer ROI.

## Quando usar (gatilho)
Quando a tarefa exigir planejamento de anúncios pagos, com fontes e ferramentas adequadas disponíveis; quando paid-ads for essencial ao resultado.

## Quando NÃO usar
- Para gastar orçamento ou publicar anúncios sem aprovação explícita (ver Limites e riscos).
- Para prometer ROI ou usar segmentação discriminatória.
- Como contrato executável: o item não apresenta schemas, licença confirmada ou evidências de teste (ver Limites e riscos).

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: plataforma, objetivo, público permitido, orçamento, criativos, evento de conversão e limites.

## Saídas
- Plano de campanha com segmentação, hipóteses, tracking, KPIs e critérios de parada.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso, conversão e economia unitária.
2. Verificar fontes/licença, escolher a técnica e conferir as políticas da plataforma.
3. Estruturar campanhas e grupos.
4. Criar criativos e UTM.
5. Validar consentimento e atribuição.
6. Executar teste controlado somente se autorizado.
7. Avaliar CPA, ROAS e incrementabilidade com ressalvas; documentar evidências e limites.

## Ferramentas/permissões
- Nenhuma ferramenta específica validada no item — integração prevista: `olympus.paid-ads`; antes de habilitar skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. A leitura não concede capacidades.

## Limites e riscos
- Manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste — status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado.
- Não gastar orçamento ou publicar anúncios sem aprovação explícita.
- Evitar segmentação discriminatória e promessas de ROI.
- Segurança: menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: plano rastreável com teto de gastos.
- Negativo: evento sem consentimento ou orçamento não aprovado => bloquear lançamento.
- Regressão conforme o método original.
- Qualidade: rastreabilidade de fontes e resultados, comparação com requisitos, erros e limites declarados, evidência de autorização, nenhuma alegação de execução não realizada. Nenhum teste foi executado no lote de origem — os cenários são especificações futuras.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As pendências do item (fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus) seguem abertas.
