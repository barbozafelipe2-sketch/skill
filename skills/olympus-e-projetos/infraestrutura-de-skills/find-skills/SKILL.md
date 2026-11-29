# SKILL-CC-001 — find-skills

- **ID:** SKILL-CC-001
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_001 — find-skills — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Localizar e avaliar skills (pacotes de capacidade) por intenção, origem, licença e compatibilidade, produzindo uma shortlist fundamentada antes de qualquer instalação.

## Quando usar
- Pedido de nova capacidade que as ferramentas/skills existentes não cobrem.
- Comparação de pacotes/skills candidatas para uma mesma função.

## Quando NÃO usar
- Quando a capacidade já está coberta por ferramentas nativas ou skills instaladas — inventariar primeiro (passo 1 do Procedimento).
- Para instalar ou executar diretamente um pacote — esta skill produz a shortlist fundamentada; instalação exige aprovação e teste prévio em sandbox.
- Quando a candidata não tem proveniência, licença verificável ou integridade — nesses casos, rejeitar, não usar.

## Entradas
- Objetivo da capacidade buscada.
- Ambiente de execução (host, runtime).
- Capacidades existentes (ferramentas nativas e skills já instaladas).
- Permissões e políticas de instalação; orçamento, quando aplicável.

## Saídas
Shortlist com, por candidata: origem, versão, licença, dependências, permissões, compatibilidade, riscos, evidência e decisão.

## Procedimento
1. Inventariar primeiro as ferramentas nativas e as skills já existentes — só buscar fora o que não está coberto.
2. Buscar candidatas em fontes confiáveis.
3. Para cada candidata, verificar mantenedor, licença, release/versão, integridade e dependências.
4. Comparar candidatas por menor privilégio, custo e riscos.
5. Selecionar as candidatas viáveis.
6. Testar em sandbox antes de propor qualquer instalação.
7. Registrar a decisão com as evidências coletadas.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Instalação de qualquer pacote exige aprovação (no Olympus, de Zeus/Felipe).

## Limites e riscos
- Nunca instalar nem executar código de fontes não confiáveis.
- Pacote sem proveniência, sem licença verificável ou com licença incompatível deve ser rejeitado.
- Não presumir licença open source: fontes e direitos de reutilização exigem validação individual.
- O manual de origem é inicial e não certificado; schemas/adaptadores (JSON Schema, mapeamento de ferramentas do host, versionamento com hash) estão pendentes — a leitura deste texto não autoriza executar nada como plugin.

## Critérios de aceite
- Positivo: a partir de um pedido simulado, identificar uma skill compatível, com classificação reproduzível das candidatas (teste de aceite do manual: três candidatas simuladas).
- Negativo: pacote sem origem, licença ou hash é bloqueado/rejeitado.
- Resultados rastreáveis, entradas e saídas verificáveis e evidência reproduzível.

## Evidências e testes
Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED. O teste de aceite registrado em Critérios de aceite (três candidatas simuladas, conforme o manual de origem) é o teste previsto para promoção de estado.
