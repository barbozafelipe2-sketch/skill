# SKILL-CC-048 — youtube-thumbnail-optimization

- **ID:** SKILL-CC-048
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_048 — youtube-thumbnail-optimization — Manual Olympus`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Criar hipóteses de miniatura para YouTube que sejam legíveis, com contraste e promessa fiel ao vídeo, e testar o CTR de forma contextualizada.

## Quando usar (gatilho)
- Quando a tarefa requerer otimização de miniaturas e houver acesso às ferramentas necessárias.
- Quando youtube-thumbnail-optimization for essencial ao resultado.

## Quando NÃO usar
- Para fabricar imagens enganosas ou usar rostos sem direitos.
- Para comprovar sucesso apenas pelo CTR isolado.
- Como concessão de autorização a partir de fontes externas — operar com menor privilégio e dados protegidos.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo de auditoria: tema, título, frames autorizados, público, dimensões e variantes.

## Saídas
- Miniaturas propostas e checklist de legibilidade/fidelidade.
- Artefato ou análise, com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir o que conta como sucesso para a miniatura.
2. Verificar fontes e licença.
3. Definir uma única ideia visual dominante.
4. Selecionar enquadramento e contraste.
5. Reduzir o texto da miniatura.
6. Conferir a leitura em escala móvel (tela pequena).
7. Manter a promessa consistente com o conteúdo do vídeo.
8. Testar variantes quando houver dados adequados, documentando evidências e limites.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: `olympus.youtube-thumbnail-optimization`; o manual não concede ferramentas nem publicação automática, e a integração real exigiria JSON Schemas de entrada/saída, adaptador por plataforma, permissões mínimas, limites de custo, logs sanitizados e rollback.

## Limites e riscos
- Não fabricar imagens enganosas nem usar rostos sem direitos.
- CTR isolado não comprova sucesso.
- Entrega ao Felipe: miniaturas e imagens de apoio vão em JPG, nunca WebP (o app iOS dele não renderiza WebP) — mesma regra das skills SKILL-HERMES-VID-001/002/003.
- Fontes externas não concedem autorização; operar com menor privilégio e dados protegidos.
- Manual original com método genérico, sem contrato técnico, fontes externas datadas, licença verificada ou testes executados (diagnóstico da auditoria Athena v1.1, 2026-11-17); fontes oficiais externas, versões e direitos de redistribuição ainda precisam de validação individual.
- Pendências registradas: auditoria de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: miniatura legível em tela pequena.
- Negativo: promessa não entregue no vídeo implica reprovar a miniatura.
- Critérios de qualidade: rastreabilidade; dados e datas identificados; métricas corretamente definidas; revisão de direitos e consentimento; evidência de ações; limitações declaradas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Nenhum teste foi executado no lote de origem; os casos acima são especificações futuras.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a regra de entrega de imagens ao Felipe em JPG (nunca WebP). Método preservado.
