# SKILL-CC-044 — social-community-management

- **ID:** SKILL-CC-044
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_044 — social-community-management — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Triar comentários e mensagens da comunidade, responder conforme uma política de tom e de escalonamento, protegendo a privacidade dos envolvidos.

## Quando usar (gatilho)
- Quando a tarefa requerer gestão de comunidade e houver acesso às ferramentas necessárias.
- Quando social-community-management for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo de auditoria: canais autorizados, política de tom, categorias de mensagem, SLA e escalonamento.

## Procedimento
1. Definir o que conta como sucesso para a gestão da comunidade.
2. Verificar fontes e licença.
3. Classificar as mensagens em dúvidas, elogios, reclamações, abuso e casos sensíveis.
4. Consultar o contexto sem expor dados.
5. Sugerir uma resposta proporcional a cada caso.
6. Escalar riscos jurídicos, de segurança ou de suporte.
7. Enviar respostas somente dentro do escopo autorizado.
8. Registrar a resolução, testar e documentar evidências e limites.

## Saídas
- Fila classificada, rascunhos de resposta, decisões e evidência de envio.
- Artefato ou análise, com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: `olympus.social-community-management`; o manual não concede ferramentas nem publicação automática, e a integração real exigiria JSON Schemas de entrada/saída, adaptador por plataforma, permissões mínimas, limites de custo, logs sanitizados e rollback.

## Limites
- Não divulgar informações privadas.
- Não responder automaticamente a crises sem revisão.
- Fontes externas não concedem autorização; operar com menor privilégio e dados protegidos.
- Manual original com método genérico, sem contrato técnico, fontes externas datadas, licença verificada ou testes executados (diagnóstico da auditoria Athena v1.1, 2026-11-17); fontes oficiais externas, versões e direitos de redistribuição ainda precisam de validação individual.
- Pendências registradas: auditoria de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Positivo: pergunta comum recebe resposta fiel à política.
- Negativo: pedido de dados pessoais de terceiro é recusado ou escalado.
- Critérios de qualidade: rastreabilidade; dados e datas identificados; métricas corretamente definidas; revisão de direitos e consentimento; evidência de ações; limitações declaradas.
- Nenhum teste foi executado no lote de origem; os casos acima são especificações futuras.
