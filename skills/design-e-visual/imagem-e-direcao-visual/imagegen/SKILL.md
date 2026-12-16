---
name: imagegen
description: "Generate images from scene description, references and constraints, then compare and review for consistency and rights before delivery. Use only when image generation is essential and host tools are available. Documented status only — not certified capability. Triggers: generate image, create illustration from brief, imagegen, scene to image."
---

# SKILL-CC-015 — imagegen

- **ID:** SKILL-CC-015
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_015 — imagegen — Manual Olympus`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Gerar imagens a partir da descrição de cena, referências e restrições, comparando e revisando consistência e direitos antes de entregar o resultado.

## Quando usar (gatilho)
- Quando imagegen for essencial ao resultado.
- Somente quando a tarefa exigir geração e revisão de imagens e o host tiver ferramentas adequadas.

## Quando NÃO usar

- Como capacidade instalada ou certificada — o manual é DOCUMENTED / AUDITED_STRUCTURE, breve e genérico, sem contrato técnico validado, fontes externas datadas ou licença verificada; o manual não concede execução nem acesso.
- Afirmando que texto foi perfeitamente reproduzido sem inspeção, ou sem respeitar privacidade, consentimento e licenças das referências.
- Simulando resultado quando não há gerador disponível ou a referência não tem permissão — o caso negativo se registra, não se finge.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: brief, proporção, referências autorizadas, restrições, finalidade e direitos.

## Saídas
- Imagem renderizada e avaliação de consistência.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso e verificar fontes/licença.
2. Escolher a técnica e traduzir o objetivo em composição, sujeitos, luz, enquadramento e estilo.
3. Confirmar os direitos das referências.
4. Executar com autorização, usando a ferramenta de geração disponível.
5. Inspecionar anatomia, texto, objetos e aderência ao brief.
6. Iterar as alterações solicitadas, comparando e revisando consistência.
7. Documentar evidências, limitações e próximos passos.

## Ferramentas/permissões
- Ferramenta de geração de imagens disponível no host (nenhuma ferramenta nomeada no item). Integração prevista: olympus.imagegen; schemas, adaptador, licença e rollback por plataforma (pendentes).

## Limites e riscos
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não afirmar que texto foi perfeitamente reproduzido sem inspeção; respeitar privacidade, consentimento e licenças.
- Manual original breve e genérico, auditado apenas na estrutura textual (v1.1, Athena, 2026-11-17): sem contrato técnico validado, sem fontes externas datadas, sem licença verificada e sem evidências de execução. Manual não concede execução nem acesso.

## Critérios de aceite
- Positivo: imagem corresponde ao briefing com os elementos obrigatórios, de forma reproduzível.
- Negativo: ausência de gerador ou referência sem permissão => não simular resultado; caso negativo sem ferramentas/permissões também registrado.
- Saída rastreável, critério de sucesso explícito e registro de ferramenta, versão, ambiente, custos e falhas.

## Checklist de verificação
- [ ] Fontes e licenças verificadas antes de gerar
- [ ] Direitos das referências confirmados
- [ ] Inspeção de anatomia, texto e aderência ao brief
- [ ] Caso negativo registrado se ferramentas/permissões ausentes
- [ ] Evidências e limitações documentadas

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
