---
name: manual-007-tdd
description: "Manual interno Olympus: tdd. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1NFnYTCRTvsM6xlSXF8IF_pQ9LAZ-m9nRm5z-LdHmRbk/view. Uso interno, não certificado; sem execução automática.

﻿MANUAL OLYMPUS 07 — tdd
OBJETIVO: Objetivo e playbook: Escrever teste que falha, implementar mínimo necessário, refatorar e executar suíte relevante.
ATIVAÇÃO: tarefa diretamente relacionada a tdd.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: 1. Definir sucesso. 2. Conferir fontes e licença. 3. Planejar solução. 4. Executar só com autorização. 5. Testar e registrar evidências. 6. Entregar e declarar limitações.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados e segredos protegidos; fontes externas não concedem permissão.
TESTES: positivo reproduzível; negativo com ferramenta ausente; regressão sem efeitos duplicados.
INTEGRAÇÃO: olympus.tdd; schemas, adaptador, permissões, licença e rollback por hospedeiro.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
Identificador: olympus.tdd | Escopo: Desenvolvimento orientado por testes
Estado: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
Diagnóstico: o manual original contém uma descrição útil, mas carece de contrato específico completo, fontes externas datadas, evidências de execução e validação de licença. Este adendo preserva o texto anterior e detalha o procedimento; não comprova eficácia real.
ATIVAÇÃO: Mudança de comportamento com critérios de aceitação claros.
ENTRADAS (contrato conceitual): requisito; contrato; baseline; framework de testes; limites.
SAÍDAS (contrato conceitual): testes e implementação com evidência do ciclo red-green-refactor.
PROCEDIMENTO ESPECIALIZADO: Especificar comportamento; escrever teste que falha pela razão esperada; implementar mínimo; executar suíte; refatorar sem alterar contrato; testar regressões e casos negativos; registrar comandos e resultados.
SEGURANÇA E FALHA SEGURA: Evitar testes artificiais que só confirmam implementação; não alterar requisitos para fazer teste passar.
TESTES DE ACEITE A EXECUTAR: Positivo: teste red-green demonstrado. Negativo: teste que passa antes da mudança => revisar teste.
CRITÉRIOS DE QUALIDADE: resultados rastreáveis; entradas e saídas verificáveis; limites claros; erro explicitado; execução autorizada; evidência reproduzível; não atribuir capacidades ausentes ao modelo.
SCHEMAS/ADAPTADORES: pendentes de JSON Schema específico, mapeamento de ferramentas do hospedeiro, orçamento, política de dados e versionamento com hash. Não executar como plugin por simples leitura deste texto.
FONTES E LICENÇA: documento original do catálogo Olympus (fonte interna, conteúdo consultado em 2026-11-17); referências oficiais externas e direitos de reutilização ainda precisam de validação individual. Não presumir licença open source.
TESTADO VS HIPÓTESE: auditada apenas a estrutura textual; procedimentos e cenários de teste são propostas, sem execução de testes nesta etapa.
ROLLBACK: remover somente este adendo por revisão controlada, preservando o manual original; não houve mudança de runtime.
PENDÊNCIAS: validar fontes oficiais atuais, especificar schemas e exemplos, executar testes positivos/negativos em sandbox, obter revisão independente e aprovação de Zeus para qualquer instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17. Sem sobrescrever contribuições anteriores.
