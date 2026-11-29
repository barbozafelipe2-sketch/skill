# Etapa 21/40 — Catalog-gated pipeline (protótipo local)

O `CatalogPipeline` conecta o catálogo SQLite da etapa 20 ao pipeline de admissão, orçamento, fila e subprocesso das etapas 15–19. A admissão exige skill instalada, ativada para realm+tenant, versão instalada e módulo local confiável explicitamente mapeado. A execução revalida ativação, versão e dependências fixadas antes de iniciar o subprocesso. Desativação ou upgrade entre admissão e execução impedem executar o trabalho antigo. A reserva de orçamento continua obrigatória e somente custo zero é executável.

Executar testes: `python -m unittest discover -p 'test_*.py' -q` (100 testes locais, incluindo 12 novos nesta etapa).

**Limites:** não há autenticação HTTP, sandbox para código hostil, assinatura digital, execução distribuída PostgreSQL, medição de custos externos, nem garantia transacional entre bancos SQLite separados do catálogo e da fila. A validação de catálogo antes do subprocesso tem janela de corrida caso um administrador desative a skill simultaneamente; uma solução de produção precisa de snapshot/lease transacional e verificação de identidade do artefato executável. O dicionário de módulos é confiável e não aceita upload de código. A mutação dos catálogos internos do executor não é segura para múltiplas submissões concorrentes no mesmo objeto: o host deve serializar chamadas ou instanciar executores por operação até essa lacuna ser corrigida.

Não implantado em produção; não conectado ao Zeus Proxy nem às aplicações comerciais.
