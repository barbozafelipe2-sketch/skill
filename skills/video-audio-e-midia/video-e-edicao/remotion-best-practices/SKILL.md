# SKILL-CC-013 — remotion-best-practices

- **ID:** SKILL-CC-013
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_013 — remotion-best-practices — Manual Olympus`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Planejar composição audiovisual programática com Remotion, cuidando de sincronismo, renderização e qualidade de saída, a partir de uma timeline definida por frames.

## Quando usar (gatilho)
- Quando remotion-best-practices for essencial ao resultado.
- Somente quando a tarefa exigir vídeo programático com Remotion e o host tiver ferramentas adequadas.

## Quando NÃO usar

- Assumindo Remotion instalado no host — o manual registra o ambiente como necessário e não presumido; sem ele, não há render.
- Com mídia sem licença ou segredo embutido na composição — só assets licenciados e nenhum embed de segredos.
- Como contrato técnico validado — manual breve e genérico, auditado só na estrutura (Athena v1.1): sem licença verificada e sem evidência de execução.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: roteiro, assets licenciados, fps, dimensões, duração, trilha e legendas.

## Saídas
- Composição versionada, render e relatório de sincronismo.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso e verificar fontes/licença.
2. Escolher a técnica e definir a timeline por frames.
3. Organizar componentes e assets.
4. Validar duração e fps.
5. Pré-visualizar quadros críticos.
6. Executar com autorização, renderizando em ambiente com Remotion disponível.
7. Inspecionar áudio, cortes, legendas e dimensões.
8. Registrar versão e parâmetros, documentando evidências e limites.

## Ferramentas/permissões
- Remotion, citado no item como ambiente necessário (não presumir instalado). Integração prevista: olympus.remotion-best-practices; schemas, adaptador, licença e rollback por plataforma (pendentes).

## Limites e riscos
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não assumir Remotion instalado; usar mídias licenciadas e evitar embed de segredos.
- Composição programática alternativa neste catálogo: `hyperframes` (SKILL-CC-018) — igualmente DOCUMENTED e sem validação de execução; nenhum dos dois é capacidade instalada neste workspace até teste real e decisão do Felipe.
- Manual original breve e genérico, auditado apenas na estrutura textual (v1.1, Athena, 2026-11-17): sem contrato técnico validado, sem fontes externas datadas, sem licença verificada e sem evidências de execução. Manual não concede execução nem acesso.

## Critérios de aceite
- Positivo: render curto com fps e duração esperados, reproduzível.
- Negativo: asset ausente ou codec incompatível => falha explícita; caso negativo sem ferramentas/permissões também registrado.
- Saída rastreável, critério de sucesso explícito e registro de ferramenta, versão, ambiente, custos e falhas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a referência cruzada pra `hyperframes` (SKILL-CC-018) como alternativa de composição programática, ambos não validados. Método preservado.
