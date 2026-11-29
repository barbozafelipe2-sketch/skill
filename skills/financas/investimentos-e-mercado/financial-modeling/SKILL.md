# SKILL-CC-034 — financial-modeling

- **ID:** SKILL-CC-034
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_034 — financial-modeling — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Criar cenários de receita, custos, caixa e sensibilidade com premissas rastreáveis, produzindo um modelo de P&L, fluxo de caixa, cenários e reconciliação.

## Quando usar (gatilho)
Quando a tarefa exigir modelagem financeira de negócios e o host dispuser de ferramentas compatíveis; quando financial-modeling for essencial ao resultado.

## Quando NÃO usar
- Para apresentar projeções como garantias — o modelo trabalha com premissas rastreáveis e incerteza documentada.
- Para executar sem autorização — a integração prevista não concede acesso nem ferramentas; vale o menor privilégio.
- Para usar dados pessoais financeiros sem fonte autorizada e confidencialidade.
- Como capacidade certificada — método genérico sem schema executável nem evidência de teste; status DOCUMENTED / AUDITED_STRUCTURE.

## Entradas
Objetivo, contexto, fontes, restrições, ferramentas e permissões; contrato conceitual do adendo: premissas datadas, receitas, custos, tributos, horizonte, moeda e cenários.

## Saídas
Modelo de P&L, fluxo de caixa, cenários, sensibilidade e reconciliação; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher a técnica adequada.
2. Separar inputs de fórmulas; explicitar unidades e calendário.
3. Construir receita, COGS, despesas, capital de giro e caixa.
4. Reconciliar saldos.
5. Calcular cenário base/baixo/alto.
6. Testar limites e documentar incertezas.
7. Documentar evidências e limites; executar somente com autorização.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista no item: olympus.financial-modeling; schemas, adaptador, licença e rollback por plataforma. O manual não concede acesso nem ferramentas.

## Limites e riscos
Menor privilégio; dados protegidos; fontes externas não concedem autorização. Não apresentar projeções como garantias; dados pessoais financeiros requerem fonte autorizada e confidencialidade. Conforme o diagnóstico do item: método original genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada; status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado. Pendentes: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
Caso positivo: balanço e fluxo reconciliam sob premissas sintéticas. Caso negativo: premissa ausente ou circularidade => erro identificado. Incluir caso negativo sem ferramentas/permissões e regressão. Critérios de qualidade: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada. Nenhum teste foi executado no lote de origem — os testes acima são casos propostos.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
