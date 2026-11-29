# SKILL-CC-REF-06 — Coding: práticas de entrega web (Apolo)

- **ID:** SKILL-CC-REF-06
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_06_CODING — Práticas de entrega web (Apolo).md`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a entregar aplicações web com segurança e confiabilidade: segredos fora do código e do front-end, validação de entrada no servidor, autenticação/autorização por endpoint, testes automatizados no CI, cabeçalhos de segurança, cache versionado e rollback definido por deploy.

## Quando usar (gatilho)
- Ao revisar ou fazer deploy de um projeto web (ex.: funções e cabeçalhos no Netlify).
- Ao auditar um repositório quanto a segredos expostos, validação ou permissões.
- Ao preparar um release com etapas de teste, cache e rollback.

## Quando NÃO usar
- Quando a entrega não é uma aplicação web — o checklist trata de segredos, validação, cabeçalhos, cache e rollback de projetos web.
- Como regra definitiva de segurança sem verificar a fonte oficial antes — o item de origem é um rascunho baseado em conhecimento de treino, com pontos que merecem fonte oficial antes de virar regra (ver Limites e riscos).

## Entradas
- Código-fonte e configuração do projeto (repositório, variáveis de ambiente do servidor).
- Pipeline de CI para rodar os testes antes do deploy.
- Plano de rollback do deploy.

## Saídas
- Entrega web revisada contra o checklist de segurança e release, com testes no CI e rollback definido.

## Procedimento
1. Garantir que nenhum segredo (chave de API, token) esteja no código, no repositório ou no bundle público: segredos ficam em variável de ambiente no servidor, nunca no front-end.
2. Validar no servidor toda entrada vinda do usuário (ex.: com schema), mesmo que o front-end também valide.
3. Checar autenticação e autorização em cada endpoint, não só na tela.
4. Cobrir com testes automatizados o caminho feliz e os erros esperados, rodando no CI antes do deploy.
5. Aplicar cabeçalhos de segurança (Content-Security-Policy, HSTS, nosniff) para reduzir a superfície de ataque.
6. Versionar o cache de assets de forma coerente, para o usuário não ver versão mista (problema que já ocorreu em projetos reais, segundo o item).
7. Manter revisão de dependências com alerta de vulnerabilidade ativo.
8. Definir o rollback de cada deploy antes de publicar.

## Ferramentas/permissões
- Referências citadas no item: OWASP Top 10 e OWASP ASVS, MDN Web Docs (CSP, cabeçalhos HTTP) e documentação do Netlify (funções, cabeçalhos) — fontes oficiais/comunidade de referência, versão atual a verificar.

## Limites e riscos
- O item é um RASCUNHO baseado em conhecimento de treino do Apolo (Claude), 14/11/2026, com pontos de segurança que merecem fonte oficial antes de virar regra.
- O próprio item registra que os princípios foram aplicados em projetos do Felipe, mas sem testes específicos registrados nesta nota: tratar como "aplicado", não "testado".
- Pendências do item: criar o checklist de release com as etapas de cache, teste e rollback, e adicionar um exemplo mínimo de validação com schema.

## Critérios de aceite
- Checklist do item completo: nenhum segredo no código/bundle, validação de entrada no servidor, permissão checada por endpoint, testes rodando no CI antes do deploy, alerta de vulnerabilidade de dependências ativo e rollback definido.
- Usuário final recebe uma única versão coerente dos assets (sem versão mista por cache).

## Evidências e testes
Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED. Conforme os Limites e riscos, os princípios foram aplicados em projetos do Felipe sem testes específicos registrados na nota de origem — tratar como "aplicado", não "testado"; as evidências previstas são o checklist de release completo e os testes rodando no CI antes do deploy.
