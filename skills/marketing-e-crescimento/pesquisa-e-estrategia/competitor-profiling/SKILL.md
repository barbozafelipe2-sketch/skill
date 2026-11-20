# SKILL-CC-020 — competitor-profiling

- **ID:** SKILL-CC-020
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_020 — competitor-profiling — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Comparar posicionamento, oferta, canais e diferenciais de concorrentes com fontes datadas, sem copiar os concorrentes.

## Quando usar (gatilho)
Somente quando a tarefa exigir inteligência competitiva ética e o host tiver ferramentas adequadas; quando competitor-profiling for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: mercado, concorrentes, recorte geográfico, data e critérios de comparação.

## Procedimento
1. Definir sucesso e os competidores diretos/indiretos.
2. Coletar somente fontes públicas legítimas, verificando fontes/licença.
3. Datar preço e oferta.
4. Comparar atributos equivalentes.
5. Distinguir publicidade de evidência.
6. Registrar lacunas e diferenciação própria.
7. Executar somente com autorização; testar e documentar evidências e limites.

## Saídas
- Matriz de posicionamento, canais, preço datado, evidências e oportunidades.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica validada no item — integração prevista: `olympus.competitor-profiling`; antes de instalar, criar JSON Schemas de entrada/saída, adaptador para ferramentas realmente disponíveis, política de permissões, quotas, tratamento de erros e rollback. O manual não concede execução nem acesso.

## Limites
- Manual original breve e genérico; faltam contrato técnico validado, fontes externas datadas, licença verificada e evidências de execução — status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado.
- Não usar engenharia social, acesso não autorizado ou copiar propriedade intelectual.
- Não afirmar preços atuais sem verificação.
- Segurança: menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: auditoria de fontes e licenças, schemas específicos, exemplos reproduzíveis, testes em sandbox, revisão independente e aprovação de Zeus para instalação.

## Critério de pronto/teste
- Positivo: matriz com fontes verificáveis e datas.
- Negativo: alegação sem fonte => classificar como não verificada.
- Regressão conforme o método original.
- Qualidade: saída rastreável, critério de sucesso explícito, registro de ferramenta, versão, ambiente, custos e falhas, comparação com requisitos, sem alegar execução inexistente. Nenhum teste foi executado no lote de origem — os cenários são propostas.
