# SKILL-SL-080 — Git & GitHub Workflow

- **ID:** SKILL-SL-080
- **Fonte:** Skills Library (Hermes) — manual local `Git & GitHub Workflow`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a analisar, auditar e preparar mudanças em repositórios do GitHub tratando o repositório remoto — na branch `main`, salvo instrução contrária — como fonte única da verdade, com verificação observada de CI, commits e deploy antes de qualquer relato, e sem empilhar patches sobre correções do próprio Felipe.

## Quando usar
- Qualquer tarefa sobre um projeto que vive no GitHub (hercules-hub, zeus-proxy, olympus-hub, Hades-HUB, Mundo do Lorenzo).
- Antes de publicar, analisar ou relatar o estado de um projeto.
- Ao preparar uma proposta de mudança, auditar CI ou distinguir commit em `main` de produção homologada.

## Quando NÃO usar
- Tarefas que não envolvem um projeto que vive no GitHub, ou cuja fonte da verdade não é o repositório remoto.
- Para aplicar push, deleção, force push ou alteração de settings sem aprovação explícita de Felipe — nesses casos, preparar a proposta e aguardar.

## Entradas
- Nome exato do repositório (owner/nome, copiado caractere por caractere).
- Acesso autenticado ao repositório, ou constatação documentada de inacessibilidade.
- Escopo definido (por padrão, apenas a branch `main`).
- Aprovação explícita de Felipe para qualquer push, deleção, force push ou alteração de settings.

## Procedimento
1. Identifique o repositório exato — nome completo com owner, copiado caractere por caractere; nunca substitua por nome parecido (ex.: `hercules-hub` com hífen ≠ `herculeshub`).
2. Confirme acesso e estado: identidade autenticada, branch padrão, último commit em `main` e se o repo é público ou privado. Um 404 signed-out significa "não acessível por esta via", não "não existe". Se inacessível, pare na fronteira e relate o que foi tentado, a resposta e o que Felipe pode mudar para desbloquear — nunca substitua silenciosamente por cópia local.
3. Leia antes de tocar: histórico recente de commits, PRs abertos, status de CI nas execuções recentes e os scripts de verificação do próprio repo (testes, check, verify), se existirem.
4. Forme a análise a partir do código: estrutura, entry points, configuração, tratamento de segredos e cobertura de testes. Anote cada achado com caminho de arquivo e, quando relevante, o commit analisado — um achado deve ser localizável no repo em menos de um minuto.
5. Prepare qualquer mudança primeiro como proposta revisável — relatório, arquivo de patch ou resumo de diff — e aguarde aprovação antes de aplicar ao repo.
6. Após mudança aprovada, rode novamente os checks do repo e o CI, e verifique o resultado no repo (commit presente, checks verdes) antes de relatar sucesso.
7. Relate no formato permanente: solicitado, preparado, executado, verificado, pendente. Credite explicitamente as correções do próprio Felipe quando fizerem parte do estado.
8. Feche o deploy separadamente: se a mudança deveria chegar à produção, verifique o estado implantado por evidência do host (registros de deploy, comportamento da URL ao vivo) e relate como linha própria — nunca inferida do merge.

## Saídas
- Análise fundamentada no repo ao vivo, com achados citando caminhos de arquivo e commit analisado.
- Proposta revisável de mudança (relatório/patch/diff) antes de qualquer aplicação.
- Relato em vocabulário solicitado → preparado → executado → verificado → pendente, com estado de deploy como linha separada quando relevante.

## Ferramentas/permissões
- GitHub (docs, CLI e MCP server) para operações autenticadas de repo, issues e PRs.
- Comandos git: `git status`, `git log --oneline -5`, `git diff`.
- Scripts de verificação próprios de cada repositório.
- Permissão explícita de Felipe obrigatória para push, deleção de branch, force push, reescrita de histórico ou mudança de settings.

## Limites e riscos
- Escopo é `main` salvo instrução contrária; outras branches são contexto, não o produto.
- Nunca empilhar patch sobre correção de Felipe — a correção dele é a baseline.
- Commit em `main` não equivale a produção homologada; deploy é fato separado.
- Pacotes locais e zips são tratados como desatualizados até comparados ao repo; snapshot sem histórico é evidência não verificada, nunca nova baseline.
- Segredos pertencem a env vars/vaults desde o primeiro commit; segredo que já esteve no histórico é tratado como vazado (rotacionar, não só apagar a linha).

## Critérios de aceite
- Repositório identificado pelo nome exato completo, sem substituto parecido.
- Estado de acesso estabelecido honestamente; repo inacessível relatado como bloqueado, com opções de desbloqueio nomeadas.
- Branch padrão e último commit em `main` confirmados ao vivo antes da análise.
- Status de CI lido das execuções recentes reais, não presumido de relatório antigo.
- Achados com caminhos de arquivo e commit analisado.
- Mudança proposta entregue como proposta revisável antes de aplicada.
- Nenhum push, deleção, force push ou mudança de settings sem aprovação explícita de Felipe.
- Correções de Felipe reconhecidas como baseline e nunca sobrescritas silenciosamente.
- Verificação pós-mudança executada no repo antes de qualquer relato de sucesso.
- Commit-em-main nunca relatado como produção sem prova separada de deploy.

## Evidências e testes
Nenhum teste executado registrado nesta skill — status DOCUMENTED. A evidência exigida pelo procedimento é a verificação observada no repo (commit presente, checks de CI, estado de deploy quando relevante) antes de qualquer relato.
