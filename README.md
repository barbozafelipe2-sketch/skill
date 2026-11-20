# skill — Biblioteca Única de Skills do Olympus

Repositório privado, com pacote Python instalável contendo **391 skills catalogadas** (390 habilitadas na instalação padrão; 1 em quarentena), deduplicadas e organizadas por categoria/subcategoria em `skills/<categoria>/<subcategoria>/<skill>/SKILL.md`.

Fontes consolidadas: Skills Library (SL), Conhecimento Compartilhado (CC — séries Manual Olympus, Zeus Proxy, REF, KAIROS, pacotes ETAPA), Radar de Criadores (RAD), skills de sistema do Muse, skills customizadas Hermes e as skills públicas mais populares do GitHub (via auditoria Top-200 de 2026-11-20).

**Status de todas: DOCUMENTED** — conhecimento documentado no Protocolo Olympus; skill só vira capacidade certificada após teste com evidência.

O índice máquina-legível está em [`catalogo.json`](catalogo.json) (nome, categoria, subcategoria, fonte, caminho).

## Instalação (pacote Python 0.2.0)

Repositório **privado**; o clone requer acesso autorizado ao GitHub.

```bash
git clone git@github.com:barbozafelipe2-sketch/skill.git
cd skill
python -m pip install .
olyskill verify                   # 391 skills catalogadas e assets
olyskill search anatomia
olyskill show anatomia-funcional-exercicios
olyskill install anatomia-funcional-exercicios --target ~/.agents/skills
olyskill install all --dry-run     # 390 elegíveis; uma quarentenada
olyskill install all               # instalação explícita, sem execução de scripts
```

Para outro agente, selecione as skills pelo catálogo e copie o diretório instalado. O instalador copia também `references/`, `scripts/` e demais assets, mas **nunca executa código de terceiros**. `--replace` só atualiza arquivos reconhecidos e não editados localmente.

A única fonte de verdade é `catalogo.json` + `skills/`. No build, a distribuição gera um manifesto SHA-256 e inclui as 391 skills. O catálogo anterior de 184 é legado e não é mais usado. `agent-payment-x402` permanece visível, mas em quarentena: só pode ser instalado com `--include-experimental` explícito. `cloud-sync` não está no catálogo.

## Índice por categoria

| Categoria | Skills | Subcategorias |
|---|---:|---|
| Engenharia de Software (`engenharia-de-software`) | 59 | arquitetura-e-codebase (14), deployment-e-verificacao (1), git-prs-e-colaboracao (5), implementacao-e-refatoracao (15), performance-e-otimizacao (1), seguranca (5), spec-planejamento-e-tickets (11), testes-e-qualidade (7) |
| Olympus & Projetos (`olympus-e-projetos`) | 61 | infraestrutura-de-skills (30), interfaces-e-agentes-pessoais (2), muse-e-produto (4), sistema-olympus (3), zeus-proxy (22) |
| Marketing & Crescimento (`marketing-e-crescimento`) | 53 | ads-e-midia-paga (7), copywriting-e-conversao (5), email-e-retencao (3), pesquisa-e-estrategia (8), seo-e-conteudo (5), social-media-e-canais (25) |
| Finanças (`financas`) | 45 | aviacao-e-carreira (4), credito-e-orcamento (9), investimentos-e-mercado (32) |
| IA & Agentes (`ia-e-agentes`) | 36 | arquitetura-e-orquestracao (9), automacao-e-workflows (9), memoria-e-contexto (7), modelos-e-avaliacao (5), prompts-e-instrucoes (6) |
| Negócios & Operações (`negocios-e-operacoes`) | 27 | ecommerce-e-marketplaces (7), modelos-e-validacao (6), operacoes-e-produtividade (5), servicos-locais-e-imoveis (1), vendas-e-receita (8) |
| Vida, Viagens & Casa (`vida-viagens-e-casa`) | 36 | casa-e-dispositivos (3), compras-e-alimentacao (6), comunicacao-e-rotina (6), saude-e-fitness (13), viagens-e-hospedagem (8) |
| Design & Visual (`design-e-visual`) | 22 | design-grafico-e-marca (11), diagramas-e-visualizacao (4), imagem-e-direcao-visual (4), ui-ux-e-frontend (3) |
| Livros & Publicação (`livros-e-publicacao`) | 21 | escrita-e-storytelling (6), livros-infantis-e-educacao (9), publicacao-e-formatos (6) |
| Vídeo, Áudio & Mídia (`video-audio-e-midia`) | 19 | animacao (1), video-e-edicao (11), voz-e-audio (7) |
| Conhecimento & Pesquisa (`conhecimento-e-pesquisa`) | 12 | aprendizado-e-ensino (1), documentos-e-dados (8), pesquisa-e-investigacao (3) |

## Notas de curadoria

- **Deduplicação:** as 100 cópias idênticas dos manuais SL-001–100 dentro da pasta Conhecimento Compartilhado foram unificadas — a cópia canônica é a da Skills Library.
- **Fora do repositório (não são skills ou foram substituídas):** 130 backups pré-auditoria (SKILL-CC-BKP-*), 3 versões iniciais arquivadas (SKILL-CC-ARQ-*), 2 cards de pasta, 1 teste de upload, índices (SL-000, REF-21) e o MANIFEST original. Nada foi apagado das bibliotecas locais — apenas não entra no repositório.
- **Quarentena:** `agent-payment-x402` está presente na árvore/catálogo, mas é marcado como `experimental` no instalador e excluído da instalação padrão. `cloud-sync` não está catalogada.
- **Privacidade:** este repositório contém material interno do Olympus (série Zeus Proxy, cânone de Olympus Adventures e Blue Blood) e exemplos com contexto pessoal. **Mantenha o repositório privado.** Nenhuma credencial ou segredo foi incluído (varredura automática em 2026-11-20).
- **Skills de terceiros (GitHub):** mantêm autoria e licenças dos repositórios de origem, registrados no campo `source` do `catalogo.json`.

## Sincronização com Zeus Proxy

O workflow [`Sync Olympus Skill Library to Zeus Proxy`](.github/workflows/sync-zeus-proxy.yml) usa o resultado **aprovado** do `Skill Library CI` na `main` para manter o catálogo `catalogo.json` sincronizado com o Zeus Proxy, sem executar skills e sem usar a Netlify.

Antes de funcionar, configurar o secret `ZEUS_PROXY_SYNC_TOKEN` em **Settings → Secrets and variables → Actions** deste repositório. O token deve ter permissão `Contents: read/write` **apenas** no repositório privado `barbozafelipe2-sketch/zeus-proxy`. Sem ele, o workflow **falha fechado** e nenhuma sincronização ocorre.

A Action faz checkout da versão de `skill` aprovada pelo CI, valida catálogo e arquivos `SKILL.md` com o script de segurança mantido no Zeus, executa os testes de integração, e envia somente os dois arquivos de snapshot (`catalog.v1.json` e `provenance.v1.json`) para a `main` do Zeus, sem force-push e com `[skip netlify]`.

**Limites:** isso atualiza o catálogo e o commit fixado usado para leitura dos documentos; não autoriza a execução de skills nem ativa o download de conteúdo privado na Netlify. Consulta ao conteúdo completo pelo Zeus requer uma sessão R0 verificada e a credencial read-only `SKILL_LIBRARY_GITHUB_READ_TOKEN` configurada separadamente no servidor. Confira [o runbook no Zeus Proxy](https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/OLYMPUS_SKILL_LIBRARY_AUTO_SYNC_2026-11-20.md).
