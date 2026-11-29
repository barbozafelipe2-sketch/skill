# SKILL-CC-053 — product-demo-creator

- **ID:** SKILL-CC-053
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_053 — product-demo-creator — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Criar uma demonstração fiel de produto — com caso de uso, passos e limitações explícitas — comparando promessas com o comportamento realmente observado, sem fabricar resultados.

## Quando usar (gatilho)
- Quando a tarefa demandar demonstração fiel de produto e houver ferramentas adequadas.
- Quando product-demo-creator for essencial ao resultado pretendido.

## Quando NÃO usar

- Simulando função inexistente como se fosse real — feature ausente se marca como conceito na demo.
- Usando dados de clientes na demonstração — só dados fictícios.
- Como capacidade instalada — manual DOCUMENTED / AUDITED_STRUCTURE, sem contrato operacional validado nem licença confirmada.

## Entradas
- Build funcional do produto
- Caso de uso
- Público da demo
- Roteiro
- Ambiente de teste
- Limitações conhecidas do produto

## Saídas
- Demo reproduzível com passos, capturas, narração e evidências

## Procedimento
1. Definir o que conta como sucesso e verificar fontes e licenças aplicáveis.
2. Selecionar um fluxo realmente disponível no produto.
3. Preparar dados fictícios para a demonstração.
4. Gravar ou demonstrar as etapas do fluxo.
5. Comparar as promessas do produto com o comportamento observado.
6. Mostrar limites e falhas encontrados.
7. Revisar precisão e qualidade audiovisual da demo.
8. Documentar evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. A leitura do manual não instala skill nem concede acesso.

## Limites e riscos
- Não simular função inexistente como se fosse real; feature ausente deve ser marcada como conceito.
- Não expor dados de clientes — usar dados fictícios.
- Manual original com salvaguardas genéricas; o adendo de auditoria (Athena, 2026-11-17, v1.1) registra: sem contrato operacional validado, fontes externas datadas e licença não confirmada, sem evidências de teste; status DOCUMENTED / AUDITED_STRUCTURE — não testado, não certificado, não instalado.
- Pendências do item: validar fontes e licenças, schemas e exemplos, executar testes positivos/negativos em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Caso positivo: fluxo da demo reproduzido em build de teste.
- Caso negativo: feature ausente ⇒ demo marca o trecho como conceito, não como função real.
- Qualidade: rastreabilidade, requisitos mensuráveis, dados/versões/custos explicitados, autorização verificada, evidência reproduzível e falhas reportadas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
