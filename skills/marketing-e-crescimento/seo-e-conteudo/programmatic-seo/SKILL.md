# SKILL-CC-026 — programmatic-seo

- **ID:** SKILL-CC-026
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_026 — programmatic-seo — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Gerar páginas úteis por intenção de busca via SEO programático, evitando conteúdo duplicado e páginas vazias, e validar a indexação.

## Quando usar (gatilho)
Quando programmatic-seo for essencial ao resultado: tarefa que exige SEO programático de páginas úteis, com fontes e ferramentas adequadas disponíveis.

## Quando NÃO usar
- Produzindo conteúdo em massa sem valor, duplicado ou páginas vazias.
- Prometendo ranking ou indexação.
- Como capacidade testada/certificada: o item é DOCUMENTED / AUDITED_STRUCTURE, não testado (ver Limites e riscos).

## Entradas
- Inventário de intenções
- Dados estruturados
- Template
- Canonical
- Sitemap
- Critérios de qualidade
- Objetivo, contexto, fontes, restrições, ferramentas e permissões

## Saídas
Modelo de páginas, regras de geração, validação de duplicação e plano de indexação; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher técnica.
2. Agrupar intenções reais.
3. Validar fontes de dados.
4. Criar templates com valor único por página.
5. Gerar URLs estáveis, metadados e canonical.
6. Testar qualidade, links e indexação.
7. Limitar páginas vazias ou duplicadas.
8. Monitorar cobertura e utilidade.
9. Documentar evidências e limites.

## Ferramentas/permissões
Nenhuma ferramenta específica executável definida no item — conhecimento procedimental. Integração prevista: `olympus.programmatic-seo`; antes de habilitar como skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. Leitura não concede capacidades. Executar somente com autorização.

## Limites e riscos
- Status do item: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO (adendo Athena v1.1, 2026-11-17).
- O manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste.
- Não produzir conteúdo em massa sem valor; não prometer ranking ou indexação.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: páginas distintas úteis com canonicals corretos.
- Negativo: duplicata ou dados insuficientes => noindex ou não publicar.
- Critérios de qualidade: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.
- Testes gerais do item: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão. Nenhum teste foi executado neste lote — os cenários são especificações futuras.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As pendências do item (fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus) seguem abertas.
