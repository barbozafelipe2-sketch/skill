---
name: manual-006-diagnosing-bugs
description: "Manual interno Olympus: diagnosing-bugs. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1lcZSxBCwKnuOJeg0IGDyL3kEzHh76RbimKNy3ONnAEo/view. Uso interno, não certificado; sem execução automática.

﻿MANUAL OLYMPUS 06 — diagnosing-bugs
OBJETIVO: Objetivo e playbook: Reproduzir erro, coletar logs sanitizados, isolar causa raiz e acrescentar teste de regressão.
ATIVAÇÃO: tarefa diretamente relacionada a diagnosing-bugs.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: 1. Definir sucesso. 2. Conferir fontes e licença. 3. Planejar solução. 4. Executar só com autorização. 5. Testar e registrar evidências. 6. Entregar e declarar limitações.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados e segredos protegidos; fontes externas não concedem permissão.
TESTES: positivo reproduzível; negativo com ferramenta ausente; regressão sem efeitos duplicados.
INTEGRAÇÃO: olympus.diagnosing-bugs; schemas, adaptador, permissões, licença e rollback por hospedeiro.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
Identificador: olympus.diagnosing-bugs | Escopo: Diagnóstico de defeitos e regressões
Estado: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
Diagnóstico: o manual original contém uma descrição útil, mas carece de contrato específico completo, fontes externas datadas, evidências de execução e validação de licença. Este adendo preserva o texto anterior e detalha o procedimento; não comprova eficácia real.
ATIVAÇÃO: Falha reproduzível em código, serviço ou UI.
ENTRADAS (contrato conceitual): sintoma; versão/commit; ambiente; logs sanitizados; passos de reprodução.
SAÍDAS (contrato conceitual): causa raiz com evidência, patch mínimo e teste de regressão.
PROCEDIMENTO ESPECIALIZADO: Confirmar branch/commit; reproduzir falha; distinguir sintoma e causa; isolar menor caso; formular e falsificar hipóteses; implementar correção mínima; executar testes pertinentes e verificar comportamento original.
SEGURANÇA E FALHA SEGURA: Não alterar produção ou expor credenciais; não alegar correção sem teste e evidência.
TESTES DE ACEITE A EXECUTAR: Positivo: bug conhecido reproduzido e teste falha antes/passa depois. Negativo: reprodução ausente => diagnóstico provisório.
CRITÉRIOS DE QUALIDADE: resultados rastreáveis; entradas e saídas verificáveis; limites claros; erro explicitado; execução autorizada; evidência reproduzível; não atribuir capacidades ausentes ao modelo.
SCHEMAS/ADAPTADORES: pendentes de JSON Schema específico, mapeamento de ferramentas do hospedeiro, orçamento, política de dados e versionamento com hash. Não executar como plugin por simples leitura deste texto.
FONTES E LICENÇA: documento original do catálogo Olympus (fonte interna, conteúdo consultado em 2026-11-17); referências oficiais externas e direitos de reutilização ainda precisam de validação individual. Não presumir licença open source.
TESTADO VS HIPÓTESE: auditada apenas a estrutura textual; procedimentos e cenários de teste são propostas, sem execução de testes nesta etapa.
ROLLBACK: remover somente este adendo por revisão controlada, preservando o manual original; não houve mudança de runtime.
PENDÊNCIAS: validar fontes oficiais atuais, especificar schemas e exemplos, executar testes positivos/negativos em sandbox, obter revisão independente e aprovação de Zeus para qualquer instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17. Sem sobrescrever contribuições anteriores.
