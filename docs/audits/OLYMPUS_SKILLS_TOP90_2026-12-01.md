# Auditoria complementar — 90 skills do Top 100

- Data: 2026-12-01 (America/New_York)
- Agente: Athena / ChatGPT (OpenAI)
- Projeto: `barbozafelipe2-sketch/skill`
- Baseline: `7a7756eeddebf371081784386a9cc50e923fd306`, catálogo 433 skills canônicas
- Método: inspeção estática de árvores, SKILL.md, licenças e duplicações; nenhuma execução de CLI, scripts ou uso de credenciais
- Estado: **3 aprovadas apenas para DOCUMENTED**, não testadas em runtime nem instaladas no Zeus

Legenda: A = aprovada documental; P = já presente; C = condicional; L = licença sem comprovação; M = fonte SKILL.md não localizada; R = rejeitada por escopo.

**Totais:** A 3, P 13, C 56, L 6, M 10, R 2 = 90.

## Lote 1/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 3 | `hyperframes-cli` | **C** | HyperFrames CLI e telemetria |
| 4 | `hyperframes` | **P** | Existe no catálogo |
| 5 | `design-mobile-apps` | **P** | Existe, mas carece de arquivos auxiliares |
| 6 | `media-use` | **C** | HeyGen e autenticação externa |
| 7 | `grill-me` | **C** | Alias de grilling |
| 8 | `reddit-automation` | **C** | Rascunhos seguros, revisar regras e integração |
| 9 | `hyperframes-registry` | **C** | Catálogo HyperFrames externo |
| 10 | `grill-with-docs` | **C** | Alias composto dependente de outras skills |
| 13 | `setup-matt-pocock-skills` | **C** | Altera issues/rótulos do repositório |
| 14 | `grilling` | **P** | Existe no catálogo |

## Lote 2/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 17 | `prototype` | **C** | Criar e isolar protótipos; testar |
| 18 | `triage` | **P** | Existe no catálogo |
| 19 | `ai-video-generation` | **L** | Origem sem licença comprovada, requer inference.sh |
| 20 | `ai-image-generation` | **L** | Origem sem licença comprovada, requer inference.sh |
| 21 | `twitter-automation` | **L** | Origem sem licença comprovada, envia a serviço externo |
| 22 | `ai-avatar-video` | **L** | Origem sem licença comprovada, requer inference.sh |
| 23 | `domain-modeling` | **A** | MIT, documental, autônoma, sem execução |
| 24 | `codebase-design` | **A** | MIT, documental, autônoma, sem execução |
| 25 | `teach` | **C** | Dependente de interação/CLI do host |
| 26 | `hyperframes-animation` | **M** | SKILL.md ausente na main da origem |

## Lote 3/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 30 | `vercel-react-best-practices` | **L** | Repositório sem licença identificada |
| 31 | `hyperframes-core` | **M** | SKILL.md ausente na main da origem |
| 32 | `web-design-guidelines` | **L** | Repositório sem licença; referência externa |
| 33 | `implement` | **C** | Efeitos de escrita e execução |
| 34 | `hyperframes-creative` | **M** | SKILL.md ausente na main da origem |
| 35 | `ask-matt` | **P** | Existe no catálogo |
| 36 | `to-spec` | **P** | Existe no catálogo |
| 37 | `wayfinder` | **P** | Existe no catálogo |
| 38 | `to-tickets` | **P** | Existe no catálogo |
| 40 | `design-taste-frontend` | **C** | MIT, manual extenso e arquivos de apoio |

## Lote 4/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 41 | `microsoft-foundry` | **C** | Azure/Foundry não homologado no Zeus |
| 42 | `ai-music` | **C** | RunComfy, tokens e possíveis custos |
| 43 | `video-edit` | **C** | RunComfy, tokens e possíveis custos |
| 44 | `image-to-video` | **C** | RunComfy, tokens e possíveis custos |
| 45 | `azure-diagnostics` | **C** | Azure MCP/CLI não homologado |
| 46 | `azure-prepare` | **C** | Provisionamento de Azure |
| 47 | `azure-ai` | **C** | Serviços Azure e autenticação |
| 48 | `azure-deploy` | **C** | Deploy Azure com efeitos externos |
| 49 | `azure-validate` | **C** | Scripts/dependências Azure |
| 50 | `azure-storage` | **C** | Credenciais de dados Azure |

## Lote 5/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 51 | `azure-compliance` | **C** | Auditoria e permissões Azure |
| 52 | `appinsights-instrumentation` | **C** | Altera telemetria Azure |
| 53 | `azure-resource-lookup` | **C** | Consulta Azure via CLI/MCP |
| 54 | `azure-resource-visualizer` | **C** | Inventário Azure |
| 55 | `entra-app-registration` | **C** | Criação de identidade OAuth |
| 56 | `azure-kusto` | **C** | Consultas KQL com credenciais |
| 57 | `azure-aigateway` | **C** | Configura API Management |
| 58 | `azure-messaging` | **C** | SDK e filas Azure |
| 59 | `hyperframes-keyframes` | **M** | SKILL.md ausente na main da origem |
| 60 | `azure-compute` | **C** | Cria/gerencia máquinas virtuais |

## Lote 6/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 61 | `azure-cloud-migrate` | **C** | Migração com efeitos operacionais |
| 62 | `remotion-to-hyperframes` | **C** | Depende do runtime HyperFrames |
| 63 | `azure-quotas` | **C** | Consulta ou solicita quotas |
| 64 | `wizard` | **P** | Existe no catálogo |
| 65 | `azure-upgrade` | **C** | Upgrade operacional |
| 66 | `hyperframes-audio` | **M** | SKILL.md ausente na main da origem |
| 67 | `general-video` | **M** | SKILL.md ausente na main da origem |
| 68 | `caveman` | **R** | Modo estilístico redundante |
| 69 | `azure-enterprise-infra-planner` | **C** | Provisionamento Azure/Terraform |
| 70 | `azure-kubernetes` | **C** | AKS e credenciais |

## Lote 7/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 71 | `to-questionnaire` | **P** | Existe no catálogo |
| 72 | `writing-for-agents` | **A** | MIT, documental, autônoma, sem execução |
| 73 | `google-agents-cli-adk-code` | **C** | Google ADK CLI não homologado |
| 74 | `google-agents-cli-deploy` | **C** | Deploy Google Cloud com custos |
| 75 | `google-agents-cli-publish` | **C** | Publicação externa |
| 76 | `slideshow` | **C** | Runtime HyperFrames |
| 77 | `google-agents-cli-workflow` | **C** | Depende de Google agents-cli |
| 78 | `google-agents-cli-eval` | **C** | Dependência do ambiente Google |
| 79 | `google-agents-cli-scaffold` | **C** | Geração de projetos Google ADK |
| 80 | `google-agents-cli-observability` | **C** | Telemetria Google Cloud |

## Lote 8/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 81 | `git-guardrails-claude-code` | **C** | Hooks específicos Claude Code |
| 82 | `setup-pre-commit` | **P** | Existe no catálogo |
| 83 | `wait-what` | **R** | Comando conversacional sem diferencial |
| 84 | `writing-beats` | **C** | Origem em in-progress |
| 85 | `writing-shape` | **C** | Origem em in-progress |
| 86 | `writing-fragments` | **P** | Existe no catálogo |
| 87 | `airunway-aks-setup` | **C** | Provisiona AKS |
| 88 | `scaffold-exercises` | **C** | Depende de ai-hero-cli |
| 89 | `migrate-to-shoehorn` | **C** | Dependência TypeScript específica |
| 90 | `entra-agent-id` | **C** | Identidade e credenciais Microsoft |

## Lote 9/9

| # Top 100 | Skill | Resultado | Fundamentação |
|---:|---|:---:|---|
| 91 | `resolving-merge-conflicts` | **M** | SKILL.md ausente na main da origem |
| 92 | `product-launch-video` | **M** | SKILL.md não localizada na árvore da origem |
| 93 | `loop-me` | **C** | Origem em in-progress; similar a grilling |
| 94 | `faceless-explainer` | **M** | SKILL.md ausente na main da origem |
| 95 | `claude-handoff` | **P** | Existe no catálogo |
| 96 | `azure-reliability` | **C** | Azure, permissões e infraestrutura |
| 97 | `figma` | **C** | Figma token e HyperFrames |
| 98 | `motion-graphics` | **M** | SKILL.md ausente na main da origem |
| 99 | `paper-context-resolver` | **C** | Foco em reprodução acadêmica de ML |
| 100 | `repo-intake-and-plan` | **C** | Foco em reprodução acadêmica de ML |

## Proveniência das três adições

| Skill | Origem imutável | Licença |
|---|---|---|
| `domain-modeling` | [mattpocock/skills@fe3b143d](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/domain-modeling/SKILL.md) (blob `a4438c6879c517d1a08e2b5fbca049b632688dfe`) | MIT, aviso preservado no diretório da skill |
| `codebase-design` | [mattpocock/skills@fe3b143d](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/codebase-design/SKILL.md) (blob `3f63c8146dd2604b419c929e9876b90c30d410e9`) | MIT, aviso preservado no diretório da skill |
| `writing-for-agents` | [mattpocock/skills@fe3b143d](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/writing-for-agents/SKILL.md) (blob `a37608daf6e835e767deecfb498facecaaba82ba`) | MIT, aviso preservado no diretório da skill |

## Regras de promoção

- O selo `library_status: aprovado` significa apenas publicação na biblioteca, **não** homologação operacional.
- Sem substituição de skills existentes, instalação externa ou ativação automática de ferramentas.
- Para `TESTED` ou `VERIFIED`, executar testes do host, validar integridade do empacotamento, permissões e casos de abuso.
- Skills condicionais exigem integração/ambiente isolado, aprovação de operações externas e testes; fontes sem licença não são importáveis.
- A integração Zeus depende do workflow próprio; eventual falha de sincronização não pode ser ocultada.
