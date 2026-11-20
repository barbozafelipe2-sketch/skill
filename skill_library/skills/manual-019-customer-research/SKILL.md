---
name: manual-019-customer-research
description: "Manual interno Olympus: customer-research. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1oYytLCEaVsskA2Trnbrnivm7gumop-vBpZc95PC6fRE/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 19 — customer-research
OBJETIVO: Objetivo e playbook: Entrevistar público, sintetizar dores e jobs-to-be-done, distinguir evidência de suposição.
ATIVAÇÃO: quando customer-research for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.customer-research; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.customer-research | Domínio: Pesquisa com clientes e jobs-to-be-done
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: manual original breve e genérico; faltam contrato técnico validado, fontes externas datadas, licença verificada e evidências de execução. Preservado texto original; este adendo define requisitos especializados, não certifica a habilidade.
ATIVAÇÃO: somente quando a tarefa exigir pesquisa com clientes e jobs-to-be-done e o host tiver ferramentas adequadas.
ENTRADAS — CONTRATO CONCEITUAL: pergunta de pesquisa, público, critérios de amostra, consentimento e roteiro.
SAÍDAS — CONTRATO CONCEITUAL: síntese de entrevistas com padrões, citações autorizadas e incerteza.
PROCEDIMENTO: Definir hipótese e amostragem; criar roteiro neutro; coletar respostas com consentimento; anonimizar; codificar dores, contexto e JTBD; buscar casos contraditórios; separar observação de recomendação.
SEGURANÇA E LIMITES: Não fabricar entrevistas, identidades ou consentimento; não coletar dados sensíveis desnecessários.
TESTES DE ACEITE A EXECUTAR: Positivo: entrevistas reais anonimizadas sustentam tema recorrente; negativo: dados simulados => identificar explicitamente como simulação.
QUALIDADE: saída rastreável; critério de sucesso explícito; registro de ferramenta, versão, ambiente, custos e falhas; comparação com requisitos; sem alegar execução inexistente.
INTEGRAÇÃO: antes de instalar, criar JSON Schemas de entrada/saída, adaptador para ferramentas realmente disponíveis, política de permissões, quotas, tratamento de erros e rollback. Manual não concede execução nem acesso.
PROVENIÊNCIA: documento Olympus consultado em 2026-11-17; autoria e licenciamento de eventuais técnicas/dependências externas ainda não auditados. Validar fontes oficiais e licenças antes de empacotar.
TESTES EXECUTADOS: nenhum neste lote; os cenários descritos são propostas.
ROLLBACK: reverter apenas este adendo por revisão controlada, sem apagar conteúdo original. Runtime inalterado.
PENDÊNCIAS: auditoria de fontes e licenças; schemas específicos; exemplos reproduzíveis; testes positivos e negativos em sandbox; revisão independente; aprovação de Zeus para instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
