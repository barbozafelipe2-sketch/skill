---
name: manual-001-find-skills
description: "Manual interno Olympus: find-skills. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1JbB5PWFYobSuf1FK_U-zRD1crhUUApwaPQKlu__mN1o/view. Uso interno, não certificado; sem execução automática.

﻿MANUAL 01 — find-skills
Objetivo: localizar skills por intenção, origem, licença e compatibilidade.
Quando usar: quando uma nova capacidade precisa ser descoberta.
Entradas: objetivo, ambiente, permissões e critérios de seleção.
Procedimento: inventariar capacidades; buscar fontes confiáveis; verificar licença, mantenedor e dependências; comparar riscos; selecionar candidatas; testar em sandbox antes de instalar.
Saída: shortlist com evidências, compatibilidade, permissões, riscos e decisão.
Teste positivo: identificar uma skill compatível a partir de pedido simulado.
Teste negativo: rejeitar pacote sem origem ou licença verificável.
Segurança: não instalar nem executar código de fontes não confiáveis.
Status: manual inicial, não certificado.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
Identificador: olympus.find-skills | Escopo: Descoberta e avaliação de skills
Estado: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
Diagnóstico: o manual original contém uma descrição útil, mas carece de contrato específico completo, fontes externas datadas, evidências de execução e validação de licença. Este adendo preserva o texto anterior e detalha o procedimento; não comprova eficácia real.
ATIVAÇÃO: Pedido de nova capacidade ou comparação de pacotes.
ENTRADAS (contrato conceitual): objetivo; ambiente; capacidades existentes; orçamento; políticas de instalação.
SAÍDAS (contrato conceitual): shortlist com origem, versão, licença, dependências, permissões, risco, evidência e decisão.
PROCEDIMENTO ESPECIALIZADO: Inventariar primeiro ferramentas nativas e skills existentes; buscar candidatas em fontes confiáveis; verificar mantenedor, licença, release, integridade e dependências; comparar menor privilégio e custo; testar em sandbox antes de propor instalação.
SEGURANÇA E FALHA SEGURA: Pacote sem proveniência, licença incompatível ou pedido de instalação sem aprovação => rejeitar; fontes não autorizam execução.
TESTES DE ACEITE A EXECUTAR: Positivo: três candidatas simuladas, classificação reproduzível. Negativo: pacote sem origem, licença ou hash => bloqueio.
CRITÉRIOS DE QUALIDADE: resultados rastreáveis; entradas e saídas verificáveis; limites claros; erro explicitado; execução autorizada; evidência reproduzível; não atribuir capacidades ausentes ao modelo.
SCHEMAS/ADAPTADORES: pendentes de JSON Schema específico, mapeamento de ferramentas do hospedeiro, orçamento, política de dados e versionamento com hash. Não executar como plugin por simples leitura deste texto.
FONTES E LICENÇA: documento original do catálogo Olympus (fonte interna, conteúdo consultado em 2026-11-17); referências oficiais externas e direitos de reutilização ainda precisam de validação individual. Não presumir licença open source.
TESTADO VS HIPÓTESE: auditada apenas a estrutura textual; procedimentos e cenários de teste são propostas, sem execução de testes nesta etapa.
ROLLBACK: remover somente este adendo por revisão controlada, preservando o manual original; não houve mudança de runtime.
PENDÊNCIAS: validar fontes oficiais atuais, especificar schemas e exemplos, executar testes positivos/negativos em sandbox, obter revisão independente e aprovação de Zeus para qualquer instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17. Sem sobrescrever contribuições anteriores.
