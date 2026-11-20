# SKILL-CC-023 — paid-ads

- **ID:** SKILL-CC-023
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_023 — paid-ads — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Planejar anúncios pagos definindo público, evento de conversão, orçamento, criativos e métricas, testando sem prometer ROI.

## Quando usar (gatilho)
Quando a tarefa exigir planejamento de anúncios pagos, com fontes e ferramentas adequadas disponíveis; quando paid-ads for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: plataforma, objetivo, público permitido, orçamento, criativos, evento de conversão e limites.

## Procedimento
1. Definir sucesso, conversão e economia unitária.
2. Verificar fontes/licença, escolher a técnica e conferir as políticas da plataforma.
3. Estruturar campanhas e grupos.
4. Criar criativos e UTM.
5. Validar consentimento e atribuição.
6. Executar teste controlado somente se autorizado.
7. Avaliar CPA, ROAS e incrementabilidade com ressalvas; documentar evidências e limites.

## Saídas
- Plano de campanha com segmentação, hipóteses, tracking, KPIs e critérios de parada.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica validada no item — integração prevista: `olympus.paid-ads`; antes de habilitar skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. A leitura não concede capacidades.

## Limites
- Manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste — status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado.
- Não gastar orçamento ou publicar anúncios sem aprovação explícita.
- Evitar segmentação discriminatória e promessas de ROI.
- Segurança: menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Positivo: plano rastreável com teto de gastos.
- Negativo: evento sem consentimento ou orçamento não aprovado => bloquear lançamento.
- Regressão conforme o método original.
- Qualidade: rastreabilidade de fontes e resultados, comparação com requisitos, erros e limites declarados, evidência de autorização, nenhuma alegação de execução não realizada. Nenhum teste foi executado no lote de origem — os cenários são especificações futuras.
