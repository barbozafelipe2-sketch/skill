# SKILL-CC-045 — social-performance-analysis

- **ID:** SKILL-CC-045
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_045 — social-performance-analysis — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Medir alcance, retenção, compartilhamentos e conversões do conteúdo social, comparar períodos e explicar as incertezas da análise.

## Quando usar (gatilho)
- Quando a tarefa requerer análise de desempenho social e houver acesso às ferramentas necessárias.
- Quando social-performance-analysis for essencial ao resultado.

## Quando NÃO usar
- Não usar misturando métricas incompatíveis.
- Não usar para atribuir ROI sem dados de custo e de conversão.
- Não tratar fontes externas como autorização — operar com menor privilégio e dados protegidos.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo de auditoria: métricas por plataforma, datas, objetivos, campanhas, eventos e definições.

## Saídas
- Relatório de alcance, retenção, engajamento, conversão e limites.
- Artefato ou análise, com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir o que conta como sucesso para a análise.
2. Verificar fontes e licença; validar a fonte e a definição de cada métrica.
3. Normalizar períodos e formatos comparáveis.
4. Calcular taxas com denominadores corretos.
5. Segmentar resultados orgânicos e pagos.
6. Distinguir correlação de causalidade.
7. Executar somente com autorização, testar e documentar evidências e limites.
8. Propor os próximos testes a partir dos resultados.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: `olympus.social-performance-analysis`; o manual não concede ferramentas nem publicação automática, e a integração real exigiria JSON Schemas de entrada/saída, adaptador por plataforma, permissões mínimas, limites de custo, logs sanitizados e rollback.

## Limites e riscos
- Não misturar métricas incompatíveis.
- Não atribuir ROI sem dados de custo e de conversão.
- Fontes externas não concedem autorização; operar com menor privilégio e dados protegidos.
- Manual original com método genérico, sem contrato técnico, fontes externas datadas, licença verificada ou testes executados (diagnóstico da auditoria Athena v1.1, 2026-11-17); fontes oficiais externas, versões e direitos de redistribuição ainda precisam de validação individual.
- Pendências registradas: auditoria de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: taxas recalculadas corretamente com dados sintéticos.
- Negativo: denominador zero ou amostra pequena é sinalizado na análise.
- Critérios de qualidade: rastreabilidade; dados e datas identificados; métricas corretamente definidas; revisão de direitos e consentimento; evidência de ações; limitações declaradas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são especificações futuras propostas pelo manual de origem, não executados — nenhum teste foi executado no lote de origem.
