# SKILL-CC-055 — product-feed-optimization

- **ID:** SKILL-CC-055
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_055 — product-feed-optimization — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Validar e otimizar feeds de produtos por marketplace — catálogo, identificadores, atributos, disponibilidade, preços, imagens e políticas — comparando o feed com a origem e bloqueando divergências antes da publicação.

## Quando usar (gatilho)
- Quando a tarefa demandar otimização de feed de produtos e houver ferramentas adequadas.
- Quando product-feed-optimization for essencial ao resultado pretendido.

## Entradas
- Catálogo de produtos
- Identificadores (IDs)
- Preços
- Estoque/disponibilidade
- Imagens
- Atributos dos produtos
- Regras do canal/marketplace

## Procedimento
1. Definir o que conta como sucesso e verificar fontes e licenças aplicáveis.
2. Normalizar IDs e atributos obrigatórios.
3. Conferir moeda, impostos, disponibilidade e URLs.
4. Validar imagens e políticas do canal.
5. Detectar duplicatas no feed.
6. Comparar o feed com a fonte de origem.
7. Testar a importação em sandbox, quando possível.
8. Documentar evidências, custos, status e próximos passos.

## Saídas
- Feed validado
- Relatório de erros, cobertura e divergências

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. A leitura do manual não instala skill nem concede acesso.

## Limites
- Não publicar preço ou estoque não confirmado; divergência de preço bloqueia a publicação.
- Respeitar direitos sobre as imagens utilizadas.
- Manual original com salvaguardas genéricas; o adendo de auditoria (Athena, 2026-11-17, v1.1) registra: sem contrato operacional validado, fontes externas datadas e licença não confirmada, sem evidências de teste; status DOCUMENTED / AUDITED_STRUCTURE — não testado, não certificado, não instalado.
- Pendências do item: validar fontes e licenças, schemas e exemplos, executar testes positivos/negativos em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Caso positivo: feed aceito em teste de importação (sandbox, quando possível).
- Caso negativo: preço divergente da origem ⇒ publicação bloqueada.
- Qualidade: rastreabilidade, requisitos mensuráveis, dados/versões/custos explicitados, autorização verificada, evidência reproduzível e falhas reportadas.
