# skill — Biblioteca Única de Skills do Olympus

Repositório único e instalável com **todas as skills de Felipe Barboza Cavalcante (Olympus)**: **403 skills únicas**, deduplicadas e organizadas por categoria/subcategoria em `skills/<categoria>/<subcategoria>/<skill>/SKILL.md`.

Fontes consolidadas: Skills Library (SL), Conhecimento Compartilhado (CC — séries Manual Olympus, Zeus Proxy, REF, KAIROS, pacotes ETAPA), Radar de Criadores (RAD), skills de sistema do Muse, skills customizadas Hermes e as skills públicas mais populares do GitHub (via auditoria Top-200 de 2026-11-20).

**Status de todas: DOCUMENTED** — conhecimento documentado no Protocolo Olympus; skill só vira capacidade certificada após teste com evidência.

**Selo APROVADO (Library):** toda skill presente neste catálogo carrega `library_status: "aprovado"` no `catalogo.json`. APROVADO significa apenas que a skill **está disponível na Skill Library** — passou pela Skill Factory, foi aceita e está na prateleira pra uso. O selo **não** substitui os estados de evidência (DOCUMENTED / TESTED / VERIFIED), que são registrados separadamente: uma skill pode estar APROVADA (disponível) e ainda DOCUMENTED (não testada).

O índice máquina-legível está em [`catalogo.json`](catalogo.json) (nome, categoria, subcategoria, fonte, caminho).

## Athena Skill Loader (read-only)

A biblioteca agora possui um adaptador para seleção de skills sob demanda,
sem carregar todos os manuais no contexto e sem executar scripts:

```bash
python -m pip install .
olyskill-context search "anatomia exercícios" --limit 5
olyskill-context load anatomia-funcional-exercicios
```

O comando `search` retorna metadados classificados; `load` retorna
um `SKILL.md` específico com integridade SHA-256 verificada. Consulte
[AGENTS.md](AGENTS.md) e [docs/ATHENA_SKILL_LOADER.md](docs/ATHENA_SKILL_LOADER.md).

**Importante:** isso não instala skills permanentemente dentro do ChatGPT.
O GitHub não altera o modelo hospedado. Para uso automático entre conversas,
é necessário conectar um serviço privado que exponha essas duas operações
como ferramentas autenticadas. Skills experimentais ficam bloqueadas por
padrão e todo conteúdo recuperado é tratado como referência não confiável.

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
| Engenharia de Software (`engenharia-de-software`) | 59 | arquitetura-e-codebase (14), deployment-e-verificacao (1), git-prs-e-colaboracao (5), implementacao-e-refatoracao (15), performance-e-otimizacao (1), seguranca (5), spec-planejamento-e-tickets (11), testes-e-qualidade (7) |
| Olympus & Projetos (`olympus-e-projetos`) | 61 | infraestrutura-de-skills (30), interfaces-e-agentes-pessoais (2), muse-e-produto (4), sistema-olympus (3), zeus-proxy (22) |
| Marketing & Crescimento (`marketing-e-crescimento`) | 53 | ads-e-midia-paga (7), copywriting-e-conversao (5), email-e-retencao (3), pesquisa-e-estrategia (8), seo-e-conteudo (5), social-media-e-canais (25) |
| Finanças (`financas`) | 45 | aviacao-e-carreira (4), credito-e-orcamento (9), investimentos-e-mercado (32) |
| IA & Agentes (`ia-e-agentes`) | 36 | arquitetura-e-orquestracao (9), automacao-e-workflows (9), memoria-e-contexto (7), modelos-e-avaliacao (5), prompts-e-instrucoes (6) |
| Negócios & Operações (`negocios-e-operacoes`) | 27 | ecommerce-e-marketplaces (7), modelos-e-validacao (6), operacoes-e-produtividade (5), servicos-locais-e-imoveis (1), vendas-e-receita (8) |
| Vida, Viagens & Casa (`vida-viagens-e-casa`) | 36 | casa-e-dispositivos (3), compras-e-alimentacao (6), comunicacao-e-rotina (6), saude-e-fitness (13), viagens-e-hospedagem (8) |
| Design & Visual (`design-e-visual`) | 33 | design-grafico-e-marca (11), diagramas-e-visualizacao (4), imagem-e-direcao-visual (4), modelagem-e-impressao-3d (10), ui-ux-e-frontend (4) |
| Livros & Publicação (`livros-e-publicacao`) | 21 | escrita-e-storytelling (6), livros-infantis-e-educacao (9), publicacao-e-formatos (6) |
| Vídeo, Áudio & Mídia (`video-audio-e-midia`) | 19 | animacao (1), video-e-edicao (11), voz-e-audio (7) |
| Conhecimento & Pesquisa (`conhecimento-e-pesquisa`) | 12 | aprendizado-e-ensino (1), documentos-e-dados (8), pesquisa-e-investigacao (3) |

## Notas de curadoria

- **Deduplicação:** as 100 cópias idênticas dos manuais SL-001–100 dentro da pasta Conhecimento Compartilhado foram unificadas — a cópia canônica é a da Skills Library.
- **Fora do repositório (não são skills ou foram substituídas):** 130 backups pré-auditoria (SKILL-CC-BKP-*), 3 versões iniciais arquivadas (SKILL-CC-ARQ-*), 2 cards de pasta, 1 teste de upload, índices (SL-000, REF-21) e o MANIFEST original. Nada foi apagado das bibliotecas locais — apenas não entra no repositório.
- **Pendentes:** `agent-payment-x402` e `cloud-sync` (GitHub) foram colocados em quarentena pela revisão de segurança da instalação de 2026-11-20 e não estão neste repositório.
- **Privacidade:** este repositório contém material interno do Olympus (série Zeus Proxy, cânone de Olympus Adventures e Blue Blood) e exemplos com contexto pessoal. **Mantenha o repositório privado.** Nenhuma credencial ou segredo foi incluído (varredura automática em 2026-11-20).
- **Skills de terceiros (GitHub):** mantêm autoria e licenças dos repositórios de origem, registrados no campo `source` do `catalogo.json`.
