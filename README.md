# skill — Biblioteca Única de Skills do Olympus

Repositório único e instalável com **todas as skills de Felipe Barboza Cavalcante (Olympus)**: **567 skills únicas**, deduplicadas e organizadas por categoria/subcategoria em `skills/<categoria>/<subcategoria>/<skill>/SKILL.md`.

Fontes consolidadas: Skills Library (SL), Conhecimento Compartilhado (CC — séries Manual Olympus, Zeus Proxy, REF, KAIROS, pacotes ETAPA), Radar de Criadores (RAD), skills de sistema do Muse, skills customizadas Hermes e as skills públicas mais populares do GitHub (via auditoria Top-200 de 2026-11-20).

**Status de todas: DOCUMENTED** — conhecimento documentado no Protocolo Olympus; skill só vira capacidade certificada após teste com evidência.

**Selo APROVADO (Library):** toda skill presente neste catálogo carrega `library_status: "aprovado"` no `catalogo.json`. APROVADO significa apenas que a skill **está disponível na Skill Library** — passou pela Skill Factory, foi aceita e está na prateleira pra uso. O selo **não** substitui os estados de evidência (DOCUMENTED / TESTED / VERIFIED), que são registrados separadamente: uma skill pode estar APROVADA (disponível) e ainda DOCUMENTED (não testada).

O índice máquina-legível está em [`catalogo.json`](catalogo.json) (nome, categoria, subcategoria, fonte, caminho).

## Como instalar

### Claude Code / agentes compatíveis com SKILL.md
```bash
git clone <este-repo>
cp -r skill/skills/<categoria>/<subcategoria>/<skill> ~/.claude/skills/
```

### Muse (Hermes)
Copie a pasta da skill para `~/workspace/custom-skills/` — ela passa a ser descoberta pela busca de skills do Muse.

### ChatGPT, Gemini, Grok e outras IAs (Athena, Artemis, Poseidon, Hades)
Skills são arquivos Markdown (`SKILL.md`). Para usar em outra IA: (1) abra o `SKILL.md` da skill desejada; (2) carregue o conteúdo como conhecimento/instrução da conversa ou do projeto (Projects no ChatGPT, Gems no Gemini, instruções do sistema onde houver); (3) uma skill por tarefa, para não misturar procedimentos. Arquivos auxiliares na mesma pasta (`references/`, `scripts/`) acompanham a skill quando existirem.

## Índice por categoria

| Categoria | Skills | Subcategorias |
|---|---:|---|
| Engenharia de Software (`engenharia-de-software`) | 79 | arquitetura-e-codebase (20), deployment-e-verificacao (1), git-prs-e-colaboracao (6), implementacao-e-refatoracao (17), performance-e-otimizacao (2), seguranca (10), spec-planejamento-e-tickets (11), testes-e-qualidade (12) |
| Olympus & Projetos (`olympus-e-projetos`) | 67 | infraestrutura-de-skills (35), interfaces-e-agentes-pessoais (2), muse-e-produto (4), sistema-olympus (4), zeus-proxy (22) |
| Marketing & Crescimento (`marketing-e-crescimento`) | 98 | ads-e-midia-paga (11), copywriting-e-conversao (15), email-e-retencao (7), pesquisa-e-estrategia (21), seo-e-conteudo (8), social-media-e-canais (36) |
| Finanças (`financas`) | 50 | aviacao-e-carreira (4), credito-e-orcamento (14), investimentos-e-mercado (32) |
| IA & Agentes (`ia-e-agentes`) | 55 | arquitetura-e-orquestracao (11), automacao-e-workflows (20), memoria-e-contexto (9), modelos-e-avaliacao (6), prompts-e-instrucoes (9) |
| Negócios & Operações (`negocios-e-operacoes`) | 46 | ecommerce-e-marketplaces (7), modelos-e-validacao (8), operacoes-e-produtividade (16), servicos-locais-e-imoveis (4), vendas-e-receita (11) |
| Vida, Viagens & Casa (`vida-viagens-e-casa`) | 46 | casa-e-dispositivos (4), compras-e-alimentacao (6), comunicacao-e-rotina (12), saude-e-fitness (16), viagens-e-hospedagem (8) |
| Design & Visual (`design-e-visual`) | 52 | design-grafico-e-marca (11), diagramas-e-visualizacao (5), imagem-e-direcao-visual (4), modelagem-e-impressao-3d (10), ui-ux-e-frontend (22) |
| Livros & Publicação (`livros-e-publicacao`) | 24 | escrita-e-storytelling (8), livros-infantis-e-educacao (9), publicacao-e-formatos (7) |
| Vídeo, Áudio & Mídia (`video-audio-e-midia`) | 31 | animacao (2), video-e-edicao (22), voz-e-audio (7) |
| Conhecimento & Pesquisa (`conhecimento-e-pesquisa`) | 19 | aprendizado-e-ensino (3), documentos-e-dados (9), pesquisa-e-investigacao (7) |

## Notas de curadoria

- **Deduplicação:** as 100 cópias idênticas dos manuais SL-001–100 dentro da pasta Conhecimento Compartilhado foram unificadas — a cópia canônica é a da Skills Library.
- **Fora do repositório (não são skills ou foram substituídas):** 130 backups pré-auditoria (SKILL-CC-BKP-*), 3 versões iniciais arquivadas (SKILL-CC-ARQ-*), 2 cards de pasta, 1 teste de upload, índices (SL-000, REF-21) e o MANIFEST original. Nada foi apagado das bibliotecas locais — apenas não entra no repositório.
- **Pendentes:** `agent-payment-x402` e `cloud-sync` (GitHub) foram colocados em quarentena pela revisão de segurança da instalação de 2026-11-20 e não estão neste repositório.
- **Privacidade:** este repositório contém material interno do Olympus (série Zeus Proxy, cânone de Olympus Adventures e Blue Blood) e exemplos com contexto pessoal. **Mantenha o repositório privado.** Nenhuma credencial ou segredo foi incluído (varredura automática em 2026-11-20).
- **Skills de terceiros (GitHub):** mantêm autoria e licenças dos repositórios de origem, registrados no campo `source` do `catalogo.json`.

## Curadoria Athena — 2026-12-01

Auditoria estática complementar de 90 skills populares: 3 referências documentais MIT incorporadas, 13 já existentes, 56 condicionais, 6 bloqueadas por licença, 10 sem fonte localizável e 2 não priorizadas. Ver [`docs/audits/OLYMPUS_SKILLS_TOP90_2026-12-01.md`](docs/audits/OLYMPUS_SKILLS_TOP90_2026-12-01.md). Inclusão documental (`DOCUMENTED`), sem homologação de execução.
