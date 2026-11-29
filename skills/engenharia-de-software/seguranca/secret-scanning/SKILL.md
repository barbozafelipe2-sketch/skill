# SKILL-CC-030 — secret-scanning

- **ID:** SKILL-CC-030
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_030 — secret-scanning — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Buscar credenciais expostas em código e histórico sem exibir valores, classificando a exposição e acionando revogação e rotação quando necessário.

## Quando usar
Quando secret-scanning for essencial ao resultado: tarefa que exige detecção e resposta a credenciais expostas, com fontes e ferramentas adequadas disponíveis.

## Quando NÃO usar
- Para imprimir, copiar, transmitir ou registrar valores de tokens/segredos — a varredura reporta localização e classificação, nunca o valor (ver Limites e riscos).
- Sem autorização sobre o repositório/branch/histórico a varrer, ou para prometer rotação/revogação real sem acesso e autorização do proprietário da credencial.
- Como garantia de ausência de vazamentos: o status é DOCUMENTED, não testado nem certificado — a verificação do passo 7 limita-se ao escopo varrido.

## Entradas
- Repositório/branch/histórico autorizado
- Padrões de detecção
- Política de classificação
- Canais seguros
- Objetivo, contexto, fontes, restrições, ferramentas e permissões

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher técnica.
2. Fazer varredura de código e histórico autorizado.
3. Validar falsos positivos sem reproduzir segredo.
4. Classificar exposição e alcance.
5. Acionar proprietário para revogação/rotação.
6. Remover referências e fortalecer CI.
7. Verificar ausência de novos vazamentos.
8. Documentar evidências e limites.

## Saídas
Relatório sem valores secretos, com localização, risco, status de revogação e prevenção; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
Nenhuma ferramenta específica executável definida no item — conhecimento procedimental. Integração prevista: `olympus.secret-scanning`; antes de habilitar como skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. Leitura não concede capacidades. Rotação e revogação reais dependem de autorização e acesso.

## Limites e riscos
- Status do item: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO (adendo Athena v1.1, 2026-11-17).
- O manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste.
- Não imprimir, copiar, transmitir ou registrar tokens.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Positivo: credencial fictícia detectada sem revelar valor.
- Negativo: falso positivo classificado sem exposição.
- Critérios de qualidade: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.

## Evidências e testes
- Testes gerais do item: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão. Nenhum teste foi executado neste lote — os cenários são especificações futuras.
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
