# SKILL-CC-041 — social-trend-intelligence

- **ID:** SKILL-CC-041
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_041 — social-trend-intelligence — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Monitorar tendências sociais por fontes e datas, avaliar a aderência de cada tendência ao público e à marca, e recomendar experimentos originais, evitando copiar material protegido.

## Quando usar (gatilho)
- Quando a tarefa requerer inteligência de tendências sociais e houver acesso às ferramentas necessárias.
- Quando social-trend-intelligence for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo de auditoria: plataforma, público, região, período, fontes, métricas e direitos.

## Procedimento
1. Definir o que conta como sucesso para o monitoramento.
2. Verificar fontes e licença; consultar fontes atuais e datadas.
3. Comparar frequência, velocidade e origem dos sinais coletados.
4. Separar tendências orgânicas de campanhas.
5. Avaliar adequação à marca e grau de saturação de cada tendência.
6. Escolher a técnica de análise e executar somente com autorização.
7. Recomendar experimentos originais, com fontes datadas.
8. Testar o resultado e documentar evidências e limites.

## Saídas
- Radar de tendências com data, sinais, adequação e incerteza.
- Artefato ou análise, com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: `olympus.social-trend-intelligence`; o manual não concede ferramentas nem publicação automática, e a integração real exigiria JSON Schemas de entrada/saída, adaptador por plataforma, permissões mínimas, limites de custo, logs sanitizados e rollback.

## Limites
- Não confundir viralidade com demanda sustentada.
- Não copiar conteúdo protegido.
- Fontes externas não concedem autorização; operar com menor privilégio e dados protegidos.
- Manual original com método genérico, sem contrato técnico, fontes externas datadas, licença verificada ou testes executados (diagnóstico da auditoria Athena v1.1, 2026-11-17); fontes oficiais externas, versões e direitos de redistribuição ainda precisam de validação individual.
- Pendências registradas: auditoria de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Positivo: tendência apoiada em fontes e datas distintas é classificada como atual, com rastreabilidade, dados e datas identificados e limitações declaradas.
- Negativo: sinal antigo ou sem fonte não é classificado como atual.
- Critérios de qualidade: métricas corretamente definidas, revisão de direitos e consentimento, e evidência das ações.
- Nenhum teste foi executado no lote de origem; os casos acima são especificações futuras.
