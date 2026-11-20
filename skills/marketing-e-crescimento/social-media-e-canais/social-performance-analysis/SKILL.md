# SKILL-CC-045 — social-performance-analysis

- **ID:** SKILL-CC-045
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_045 — social-performance-analysis — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Medir alcance, retenção, compartilhamentos e conversões do conteúdo social, comparar períodos e explicar as incertezas da análise.

## Quando usar (gatilho)
- Quando a tarefa requerer análise de desempenho social e houver acesso às ferramentas necessárias.
- Quando social-performance-analysis for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo de auditoria: métricas por plataforma, datas, objetivos, campanhas, eventos e definições.

## Procedimento
1. Definir o que conta como sucesso para a análise.
2. Verificar fontes e licença; validar a fonte e a definição de cada métrica.
3. Normalizar períodos e formatos comparáveis.
4. Calcular taxas com denominadores corretos.
5. Segmentar resultados orgânicos e pagos.
6. Distinguir correlação de causalidade.
7. Executar somente com autorização, testar e documentar evidências e limites.
8. Propor os próximos testes a partir dos resultados.

## Saídas
- Relatório de alcance, retenção, engajamento, conversão e limites.
- Artefato ou análise, com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: `olympus.social-performance-analysis`; o manual não concede ferramentas nem publicação automática, e a integração real exigiria JSON Schemas de entrada/saída, adaptador por plataforma, permissões mínimas, limites de custo, logs sanitizados e rollback.

## Limites
- Não misturar métricas incompatíveis.
- Não atribuir ROI sem dados de custo e de conversão.
- Fontes externas não concedem autorização; operar com menor privilégio e dados protegidos.
- Manual original com método genérico, sem contrato técnico, fontes externas datadas, licença verificada ou testes executados (diagnóstico da auditoria Athena v1.1, 2026-11-17); fontes oficiais externas, versões e direitos de redistribuição ainda precisam de validação individual.
- Pendências registradas: auditoria de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Positivo: taxas recalculadas corretamente com dados sintéticos.
- Negativo: denominador zero ou amostra pequena é sinalizado na análise.
- Critérios de qualidade: rastreabilidade; dados e datas identificados; métricas corretamente definidas; revisão de direitos e consentimento; evidência de ações; limitações declaradas.
- Nenhum teste foi executado no lote de origem; os casos acima são especificações futuras.
