# SKILL-CC-028 — churn-prevention

- **ID:** SKILL-CC-028
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_028 — churn-prevention — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Mapear motivos de saída de clientes, segmentar riscos de churn e testar intervenções de retenção de forma ética, sem manipulação.

## Quando usar (gatilho)
Quando churn-prevention for essencial ao resultado: tarefa que exige retenção de clientes ética, com fontes e ferramentas adequadas disponíveis.

## Quando NÃO usar
- Para dificultar cancelamento ou manipular o cliente que quer sair.
- Com modelos discriminatórios ou mensagens invasivas.
- Como capacidade testada/certificada: o item é DOCUMENTED / AUDITED_STRUCTURE, não testado (ver Limites e riscos).

## Entradas
- Definição de churn
- Coortes
- Sinais de uso
- Feedback
- Consentimento
- Custos
- Objetivo, contexto, fontes, restrições, ferramentas e permissões

## Saídas
Diagnóstico por segmento, intervenções e plano de avaliação; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher técnica.
2. Definir churn por produto.
3. Separar cancelamento voluntário/involuntário.
4. Analisar coortes e motivos.
5. Identificar riscos sem inferir causalidade.
6. Propor melhoria de produto, suporte ou cobrança.
7. Testar intervenções com grupo comparável.
8. Acompanhar retenção líquida e reclamações.
9. Documentar evidências e limites.

## Ferramentas/permissões
Nenhuma ferramenta específica executável definida no item — conhecimento procedimental. Integração prevista: `olympus.churn-prevention`; antes de habilitar como skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. Leitura não concede capacidades. Executar somente com autorização.

## Limites e riscos
- Status do item: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO (adendo Athena v1.1, 2026-11-17).
- O manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste.
- Não dificultar cancelamento nem usar manipulação; evitar modelos discriminatórios e mensagens invasivas.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: intervenção mensurada por coorte.
- Negativo: cliente solicita cancelamento => fluxo simples e respeitado.
- Critérios de qualidade: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.
- Testes gerais do item: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão. Nenhum teste foi executado neste lote — os cenários são especificações futuras.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As pendências do item (fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus) seguem abertas.
