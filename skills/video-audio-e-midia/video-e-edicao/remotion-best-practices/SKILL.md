# SKILL-CC-013 — remotion-best-practices

- **ID:** SKILL-CC-013
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_013 — remotion-best-practices — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Planejar composição audiovisual programática com Remotion, cuidando de sincronismo, renderização e qualidade de saída, a partir de uma timeline definida por frames.

## Quando usar (gatilho)
- Quando remotion-best-practices for essencial ao resultado.
- Somente quando a tarefa exigir vídeo programático com Remotion e o host tiver ferramentas adequadas.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: roteiro, assets licenciados, fps, dimensões, duração, trilha e legendas.

## Procedimento
1. Definir sucesso e verificar fontes/licença.
2. Escolher a técnica e definir a timeline por frames.
3. Organizar componentes e assets.
4. Validar duração e fps.
5. Pré-visualizar quadros críticos.
6. Executar com autorização, renderizando em ambiente com Remotion disponível.
7. Inspecionar áudio, cortes, legendas e dimensões.
8. Registrar versão e parâmetros, documentando evidências e limites.

## Saídas
- Composição versionada, render e relatório de sincronismo.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Remotion, citado no item como ambiente necessário (não presumir instalado). Integração prevista: olympus.remotion-best-practices; schemas, adaptador, licença e rollback por plataforma (pendentes).

## Limites
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não assumir Remotion instalado; usar mídias licenciadas e evitar embed de segredos.
- Manual original breve e genérico, auditado apenas na estrutura textual (v1.1, Athena, 2026-11-17): sem contrato técnico validado, sem fontes externas datadas, sem licença verificada e sem evidências de execução. Manual não concede execução nem acesso.

## Critério de pronto/teste
- Positivo: render curto com fps e duração esperados, reproduzível.
- Negativo: asset ausente ou codec incompatível => falha explícita; caso negativo sem ferramentas/permissões também registrado.
- Saída rastreável, critério de sucesso explícito e registro de ferramenta, versão, ambiente, custos e falhas.
