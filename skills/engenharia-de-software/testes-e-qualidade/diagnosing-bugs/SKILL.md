# SKILL-CC-006 — diagnosing-bugs

- **ID:** SKILL-CC-006
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_006 — diagnosing-bugs — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Diagnosticar defeitos reproduzindo o erro, coletando logs sanitizados, isolando a causa raiz e acrescentando um teste de regressão que impeça o retorno do bug.

## Quando usar
- Falha reproduzível em código, serviço ou UI.
- Regressão de comportamento previamente funcional.

## Quando NÃO usar
- Para corrigir sem reproduzir: sem reprodução, o diagnóstico é apenas provisório (ver Limites e riscos) — não alegar correção sem teste e evidência.
- Em produção sem autorização: não alterar produção nem expor credenciais durante o diagnóstico.
- Como certificação: manual documentado, não certificado; o status é DOCUMENTED.

## Entradas
- Sintoma observado.
- Versão/commit e ambiente.
- Logs sanitizados (sem segredos).
- Passos de reprodução, quando conhecidos.
- Ferramentas e permissões disponíveis.

## Procedimento
1. Definir o que conta como sucesso (comportamento correto esperado).
2. Confirmar branch/commit e o ambiente da falha.
3. Reproduzir a falha.
4. Distinguir sintoma de causa.
5. Isolar o menor caso que reproduz o problema.
6. Formular hipóteses e falsificá-las sistematicamente.
7. Implementar a correção mínima.
8. Executar os testes pertinentes e acrescentar teste de regressão.
9. Verificar que o comportamento original/correto foi restaurado e registrar as evidências.

## Saídas
Causa raiz com evidência, patch mínimo e teste de regressão; fontes, custos, status e próximos passos.

## Ferramentas/permissões
Ferramentas de desenvolvimento/teste do projeto afetado, com autorização. Schemas, adaptador, permissões, licença e rollback são definidos por hospedeiro, conforme o manual.

## Limites e riscos
- Não alterar produção nem expor credenciais durante o diagnóstico.
- Não alegar correção sem teste e evidência.
- Sem reprodução, o diagnóstico é apenas provisório.
- Menor privilégio; fontes externas não concedem permissão.
- Manual documentado, não certificado.

## Critérios de aceite
- Positivo: bug conhecido reproduzido, com teste que falha antes da correção e passa depois.
- Negativo: sem reprodução, entregar diagnóstico marcado como provisório.
- Regressão verificada sem efeitos duplicados.

---

## Expansão 2026-11-20 (auditoria de skills) — método completo com padrão de evidência

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada). Manual condensado da skill `diagnosing-bugs` do mattpocock/skills (328K★), expandido com o padrão de evidência da Auditoria Cruzada do Olympus: diagnostica-se sobre a OBRA (o comportamento reproduzido), não sobre o relato.

### O método
1. **Reproduzir antes de teorizar**: obter a falha de forma determinística (entrada, ambiente, passos). Bug que não reproduz não se "corrige" — se instrumenta e se espera.
2. **Declarar o esperado × observado** em uma frase cada. Metade dos "bugs" morre aqui (era comportamento especificado ou ambiente errado).
3. **Reduzir**: menor caso que ainda falha (bisect de entrada, de código, de histórico — `git bisect` quando o regresso tem janela).
4. **Hipóteses ordenadas por probabilidade × custo de teste**: testar a mais provável e barata primeiro; cada teste elimina ou confirma com evidência, não com impressão.
5. **Corrigir a causa, não o sintoma**: a correção precisa explicar TODAS as observações, inclusive as que pareciam ruído.
6. **Travar com teste**: o caso reduzido vira teste permanente (skill `tdd`) antes de fechar o diagnóstico.

### Entradas / Saídas
- Entradas: relato da falha, acesso ao ambiente, histórico recente de mudanças.
- Saídas: causa-raiz declarada com a evidência que a sustenta, correção aplicada, teste de regressão permanente.

### Limites
- Sem acesso ao ambiente que falha, o diagnóstico é HYPOTHESIS e se declara como tal.
- Não corrigir o que não foi reproduzido "por via das dúvidas": patch especulativo esconde a causa e polui o histórico.

### Critérios / Testes (critério de pronto)
- Positivo: falha reproduzida → causa demonstrada → correção → mesmo caso agora passa + teste permanente na suíte.
- Negativo: "corrigi" sem reprodução anterior e posterior → diagnóstico inválido, reabrir.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; os critérios de aceite acima (manual e expansão) são os casos propostos pelos próprios textos.
- Status mantido: DOCUMENTED.
