# SKILL-CC-PKG-22 — Catálogo com pinning local (Etapa 22)

- **ID:** SKILL-CC-PKG-22
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_CATALOG_PINNING_ETAPA_22.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a fixar (pinning) a versão ativa de uma skill durante a execução: a etapa 22 adiciona `execution_leases` ao catálogo SQLite e exige verificação atômica da versão ativada + criação do lease via `BEGIN IMMEDIATE` antes do subprocesso, bloqueando activate/deactivate da skill enquanto houver execução ativa no mesmo realm/tenant e conferindo o SHA-256 do arquivo executado.

## Quando usar (gatilho)
- Para fechar a janela de corrida da etapa 21 entre a validação do catálogo e o início do subprocesso.
- Quando activate/deactivate precisa ser impedido enquanto uma execução daquela skill está em curso num realm/tenant.

## Quando NÃO usar
- Para executar código desconhecido ou hostil — o pinning não é sandbox nem assinatura digital.
- Como atestado de origem do arquivo executado — o SHA-256 protege contra alteração acidental, não comprova autoria.
- Para recuperar leases órfãos deixados por crash abrupto do processo — essa recuperação é da etapa 23 (fencing).

## Entradas
- Todo o pipeline da etapa 21 (`CatalogPipeline`, `BudgetStore`, catálogo, módulos confiáveis, `trusted_identity`).
- Arquivo Python autorizado da skill, cujo SHA-256 o executor calcula ao inicializar e reverifica antes de executar.

## Saídas
- Execuções que rodam exatamente a versão e o arquivo verificados, com o catálogo impedido de mudar a ativação durante a execução.
- Lease liberado ao fim da execução normal ou de exceção Python comum.

## Procedimento
1. Extrair o pacote, ler o `README.md` de `skill_catalog_pinning_step22/` e montar o pipeline como na etapa 21.
2. Antes do subprocesso, adquirir o lease: verificação atômica da versão ativada + criação do registro em `execution_leases` na mesma transação `BEGIN IMMEDIATE`.
3. Durante o lease, `activate` e `deactivate` daquela skill no mesmo realm/tenant são rejeitados.
4. O executor calcula o SHA-256 do arquivo Python autorizado na inicialização e o verifica novamente antes da execução; divergência impede executar.
5. Liberar o lease em `finally`, em qualquer desfecho da execução.
6. Manter também as verificações de versão e dependências do pipeline da etapa 21 — o pinning se soma a elas, não as substitui.

## Ferramentas/permissões
- Python, SQLite (`BEGIN IMMEDIATE`), SHA-256, subprocessos locais; suíte do pacote inclui `test_pinning.py` e `test_catalog_pipeline.py`.

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 22 de um pipeline de 40 etapas; pacote cumulativo do pipeline. Não é seguro para código desconhecido, não implementa assinatura de desenvolvedor nem publicação comercial.
- Um crash abrupto do processo durante a execução pode deixar um lease sem expiração no catálogo, exigindo recuperação por fencing/heartbeat ainda não implementada nesta etapa (vem na etapa 23); exceção Python comum libera o lease.
- Catálogo e fila continuam em arquivos SQLite distintos, sem transação atômica entre os dois; o bloqueio vale para mutações feitas por esta API, não para acesso SQL administrativo direto.
- O SHA-256 protege contra alteração acidental de arquivo — **não** é assinatura digital, atestado de origem ou isolamento de código hostil.
- O catálogo de módulos do executor segue mutável e compartilhado entre threads; a concorrência de submissões no mesmo objeto não foi corrigida.

## Critérios de aceite
- Tentar `activate`/`deactivate` com execução ativa no mesmo realm/tenant deve ser rejeitado.
- Alterar o arquivo após a inicialização deve ser detectado pela reverificação de SHA-256.

## Evidências e testes
- Comando de teste do pacote: `python -m unittest discover -p 'test_*.py' -q` na pasta do pacote, com a suíte aprovada incluindo `test_pinning.py` e `test_catalog_pipeline.py`.
- Status permanece DOCUMENTED: nenhuma evidência de teste executado acompanha esta skill.
