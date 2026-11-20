---
name: manual-015-imagegen
description: "Manual interno Olympus: imagegen. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1C9gFyuQyItLCPWjxipY-0wVB3miiZhl2MNp7d6mazbg/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 15 — imagegen
OBJETIVO: Objetivo e playbook: Descrever cena, referências e restrições; gerar, comparar e revisar consistência e direitos.
ATIVAÇÃO: quando imagegen for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.imagegen; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.imagegen | Domínio: Geração e revisão de imagens
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: manual original breve e genérico; faltam contrato técnico validado, fontes externas datadas, licença verificada e evidências de execução. Preservado texto original; este adendo define requisitos especializados, não certifica a habilidade.
ATIVAÇÃO: somente quando a tarefa exigir geração e revisão de imagens e o host tiver ferramentas adequadas.
ENTRADAS — CONTRATO CONCEITUAL: brief, proporção, referências autorizadas, restrições, finalidade e direitos.
SAÍDAS — CONTRATO CONCEITUAL: imagem renderizada e avaliação de consistência.
PROCEDIMENTO: Traduzir objetivo em composição, sujeitos, luz, enquadramento e estilo; confirmar direitos de referências; usar ferramenta de geração disponível; inspecionar anatomia, texto, objetos e aderência; iterar alterações solicitadas; documentar limitações.
SEGURANÇA E LIMITES: Não afirmar que texto foi perfeitamente reproduzido sem inspeção; respeitar privacidade, consentimento e licenças.
TESTES DE ACEITE A EXECUTAR: Positivo: imagem corresponde ao briefing com elementos obrigatórios; negativo: ausência de gerador ou referência sem permissão => não simular resultado.
QUALIDADE: saída rastreável; critério de sucesso explícito; registro de ferramenta, versão, ambiente, custos e falhas; comparação com requisitos; sem alegar execução inexistente.
INTEGRAÇÃO: antes de instalar, criar JSON Schemas de entrada/saída, adaptador para ferramentas realmente disponíveis, política de permissões, quotas, tratamento de erros e rollback. Manual não concede execução nem acesso.
PROVENIÊNCIA: documento Olympus consultado em 2026-11-17; autoria e licenciamento de eventuais técnicas/dependências externas ainda não auditados. Validar fontes oficiais e licenças antes de empacotar.
TESTES EXECUTADOS: nenhum neste lote; os cenários descritos são propostas.
ROLLBACK: reverter apenas este adendo por revisão controlada, sem apagar conteúdo original. Runtime inalterado.
PENDÊNCIAS: auditoria de fontes e licenças; schemas específicos; exemplos reproduzíveis; testes positivos e negativos em sandbox; revisão independente; aprovação de Zeus para instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
