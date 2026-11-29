# SKILL-CC-019 — customer-research

- **ID:** SKILL-CC-019
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_019 — customer-research — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Entrevistar o público e sintetizar dores e jobs-to-be-done (JTBD), distinguindo evidência de suposição.

## Quando usar (gatilho)
Somente quando a tarefa exigir pesquisa com clientes e jobs-to-be-done e o host tiver ferramentas adequadas; quando customer-research for essencial ao resultado.

## Quando NÃO usar
- Para fabricar entrevistas, identidades ou consentimento.
- Coletando dados sensíveis desnecessários.
- Tratando suposição como evidência: a skill existe para distinguir as duas coisas.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: pergunta de pesquisa, público, critérios de amostra, consentimento e roteiro.

## Saídas
- Síntese de entrevistas com padrões, citações autorizadas e incerteza.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso, hipótese e amostragem.
2. Verificar fontes/licença e escolher a técnica.
3. Criar roteiro neutro.
4. Coletar respostas com consentimento, executando somente com autorização.
5. Anonimizar as respostas.
6. Codificar dores, contexto e JTBD.
7. Buscar casos contraditórios.
8. Separar observação de recomendação; testar e documentar evidências e limites.

## Ferramentas/permissões
- Nenhuma ferramenta específica validada no item — integração prevista: `olympus.customer-research`; antes de instalar, criar JSON Schemas de entrada/saída, adaptador para ferramentas realmente disponíveis, política de permissões, quotas, tratamento de erros e rollback. O manual não concede execução nem acesso.

## Limites e riscos
- Manual original breve e genérico; faltam contrato técnico validado, fontes externas datadas, licença verificada e evidências de execução — status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado.
- Não fabricar entrevistas, identidades ou consentimento.
- Não coletar dados sensíveis desnecessários.
- Segurança: menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: auditoria de fontes e licenças, schemas específicos, exemplos reproduzíveis, testes em sandbox, revisão independente e aprovação de Zeus para instalação.

## Critérios de aceite
- Positivo: entrevistas reais anonimizadas sustentam tema recorrente.
- Negativo: dados simulados => identificar explicitamente como simulação.
- Regressão conforme o método original.
- Qualidade: saída rastreável, critério de sucesso explícito, registro de ferramenta, versão, ambiente, custos e falhas, comparação com requisitos, sem alegar execução inexistente. Nenhum teste foi executado no lote de origem — os cenários são propostas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As pendências do item (auditoria de fontes e licenças, schemas específicos, exemplos reproduzíveis, testes em sandbox, revisão independente e aprovação de Zeus) seguem abertas.
