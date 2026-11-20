# SKILL-CC-017 — algorithmic-art

- **ID:** SKILL-CC-017
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_017 — algorithmic-art — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Gerar arte procedural reprodutível com semente (seed), parâmetros e revisão estética, de forma que o mesmo gerador, na mesma seed e ambiente, reproduza o mesmo resultado rastreável.

## Quando usar (gatilho)
Somente quando a tarefa exigir arte procedural reprodutível e o host tiver ferramentas adequadas; quando algorithmic-art for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: algoritmo, seed, dimensões, paleta, parâmetros e formato.

## Procedimento
1. Definir sucesso e o gerador determinístico, fixando a seed.
2. Verificar fontes e licença antes de usar técnicas ou dependências externas.
3. Separar parâmetros de implementação; limitar tempo e memória.
4. Escolher a técnica e executar somente com autorização.
5. Renderizar amostras e comparar diversidade e coerência, com revisão estética.
6. Exportar com metadados de reprodução (código, parâmetros, seed).
7. Testar, documentar evidências, custos e limites.

## Saídas
- Código, parâmetros e imagem/artefato reproduzível.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica validada no item — integração prevista: `olympus.algorithmic-art`; antes de instalar, criar JSON Schemas de entrada/saída, adaptador para ferramentas realmente disponíveis, política de permissões, quotas, tratamento de erros e rollback. O manual não concede execução nem acesso.

## Limites
- Manual original breve e genérico; faltam contrato técnico validado, fontes externas datadas, licença verificada e evidências de execução — status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado.
- Não executar código não confiável fora de sandbox.
- Declarar variações dependentes de versão/renderer.
- Segurança: menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: auditoria de fontes e licenças, schemas específicos, exemplos reproduzíveis, testes em sandbox, revisão independente e aprovação de Zeus para instalação.

## Critério de pronto/teste
- Positivo: mesma seed e ambiente reproduzem o resultado.
- Negativo: parâmetro inválido ou consumo excessivo => falha controlada.
- Regressão conforme o método original.
- Qualidade: saída rastreável, critério de sucesso explícito, registro de ferramenta, versão, ambiente, custos e falhas, comparação com requisitos, sem alegar execução inexistente. Nenhum teste foi executado no lote de origem — os cenários são propostas.
