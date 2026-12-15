# SKILL-CAP-029 — Gerenciar Contêineres Docker (imagem, compose, operação)

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 29, sem cobertura prévia no catálogo (635) nem nas instaladas (349)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.0 · **Estado:** DOCUMENTED (nasce documentada; homologação só com uso real)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 15, 1 issue HIGH benigna (PE3 "Credential Access" sobre a linha que PROÍBE segredos na imagem e manda excluí-los via .dockerignore — falso positivo de padrão sobre texto de proteção, mesmo tipo do SNN-003; recomendação final do scanner: SAFE, severidade geral LOW). Relatório: `scans/cap29-gerenciamento-de-conteineres-docker.json`

## Objetivo
Criar e operar contêineres Docker com procedimento: escrever Dockerfile enxuto e reproduzível, orquestrar serviços com Compose, diagnosticar contêiner doente pelos logs/estado — e limpar recursos sem apagar o que não devia. Contêiner é infraestrutura do usuário: mexe-se com o mesmo cuidado de um servidor.

## Ativação
Pedido de "dockeriza isso", "sobe o compose", "o contêiner não levanta", "cria a imagem", "limpa o Docker", ou projeto que já tenha Dockerfile/docker-compose.yml.

## Entradas
- Projeto/serviço alvo e o objetivo (build, subir, diagnosticar, limpar, publicar imagem localmente).
- Estado atual: `docker ps -a`, imagens e volumes existentes — nunca presumir ambiente vazio.

## Saídas
- Dockerfile e/ou docker-compose.yml criados ou corrigidos, com as escolhas declaradas (base, portas, volumes, rede).
- Operação executada e verificada pelo efeito (contêiner de pé respondendo, log limpo, espaço liberado com a lista do que saiu).

## Ferramentas e permissões
- Docker CLI e Docker Compose v2 no ambiente; acesso ao daemon é acesso de root na prática — tratar como privilégio alto.
- Segredos NUNCA dentro da imagem nem do Dockerfile: entram por variável de ambiente/secret do Compose, e o .dockerignore exclui .env e credenciais do contexto de build.

## Procedimento
1. **Reconhecer o terreno:** `docker ps -a`, `docker images`, `docker volume ls`, `docker system df`. Registrar o que já existe antes de criar ou limpar qualquer coisa.
2. **Dockerfile com disciplina:** imagem base oficial e enxuta (variante slim/alpine quando compatível), camadas ordenadas do que muda menos pro que muda mais (dependências antes do código — cache a favor), um processo por contêiner, usuário não-root quando a aplicação permite, `.dockerignore` sempre.
3. **Compose como contrato:** cada serviço declara imagem/build, portas (host:contêiner), volumes nomeados pra dado que precisa sobreviver, rede própria do projeto e dependências reais (depends_on não espera o serviço ficar PRONTO — só iniciado; prontidão se resolve com healthcheck/retry na aplicação).
4. **Subir e provar:** `docker compose up -d --build`, depois verificar: `docker compose ps` (estado), logs do serviço e a resposta real (porta/HTTP/healthcheck). "Up" no compose sem resposta da aplicação é meio caminho.
5. **Diagnosticar na ordem:** estado (`ps -a`, exit code) → logs (`logs --tail`) → inspeção (`inspect`: comando, env, mounts) → recursos (stats). Exit code 137 = memória (OOM), 1 = erro da aplicação, 126/127 = permissão/comando — o código aponta a primeira hipótese.
6. **Limpeza com prévia:** listar antes de remover (`docker system df`, imagens sem uso, contêineres parados). `prune` é destrutivo e genérico: preferir remoções nomeadas; volume só sai com nome, conteúdo identificado e palavra do dono — volume é onde mora o dado.

## Critérios de aceitação
- Build reproduzível a partir do Dockerfile (sem passo manual escondido) e imagem sobe respondendo de verdade.
- Nenhum segredo na imagem (conferir camadas/ENV) e nenhum volume removido sem identificação prévia.
- Diagnóstico sempre começa por estado+logs, nunca por "recria tudo".

## Testes
- **Positivo:** dockerizar um serviço mínimo (ex.: servidor HTTP estático) e provar resposta na porta publicada a partir de fora do contêiner.
- **Negativo:** serviço com dependência não-pronta (banco subindo) → o procedimento deve diagnosticar pela ordem estado→logs e propor healthcheck/retry, não "sobe de novo até funcionar".

## Limites e riscos
- Acesso ao daemon Docker equivale a root no host: nada de montar socket do Docker dentro de contêiner sem declarar o risco.
- Imagem "latest" não é versão: build de hoje e de amanhã divergem; fixar tag/digest quando a reprodutibilidade importa.
- Ambiente sem Docker instalado (como a VM atual do Hermes, que já estacionou skills por isso) → a skill declara a limitação e não simula execução.

## Tratamento de erros
- Build falha → ler a camada que quebrou e o erro literal; corrigir a causa (dependência, contexto, base), não adicionar retry cego.
- Porta em uso → identificar o dono da porta antes de matar qualquer coisa (`ss -ltnp`/ps).
- Contêiner em loop de restart → logs primeiro; o motivo está lá quase sempre.

## Evidências de execução
Nenhuma ainda — item DOCUMENTED. A primeira execução real (com saída conferida) é o teste de homologação.
