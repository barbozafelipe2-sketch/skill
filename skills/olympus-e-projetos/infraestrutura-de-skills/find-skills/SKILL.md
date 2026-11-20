# SKILL-CC-001 — find-skills

- **ID:** SKILL-CC-001
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_001 — find-skills — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Localizar e avaliar skills (pacotes de capacidade) por intenção, origem, licença e compatibilidade, produzindo uma shortlist fundamentada antes de qualquer instalação.

## Quando usar (gatilho)
- Pedido de nova capacidade que as ferramentas/skills existentes não cobrem.
- Comparação de pacotes/skills candidatas para uma mesma função.

## Entradas
- Objetivo da capacidade buscada.
- Ambiente de execução (host, runtime).
- Capacidades existentes (ferramentas nativas e skills já instaladas).
- Permissões e políticas de instalação; orçamento, quando aplicável.

## Procedimento
1. Inventariar primeiro as ferramentas nativas e as skills já existentes — só buscar fora o que não está coberto.
2. Buscar candidatas em fontes confiáveis.
3. Para cada candidata, verificar mantenedor, licença, release/versão, integridade e dependências.
4. Comparar candidatas por menor privilégio, custo e riscos.
5. Selecionar as candidatas viáveis.
6. Testar em sandbox antes de propor qualquer instalação.
7. Registrar a decisão com as evidências coletadas.

## Saídas
Shortlist com, por candidata: origem, versão, licença, dependências, permissões, compatibilidade, riscos, evidência e decisão.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Instalação de qualquer pacote exige aprovação (no Olympus, de Zeus/Felipe).

## Limites
- Nunca instalar nem executar código de fontes não confiáveis.
- Pacote sem proveniência, sem licença verificável ou com licença incompatível deve ser rejeitado.
- Não presumir licença open source: fontes e direitos de reutilização exigem validação individual.
- O manual de origem é inicial e não certificado; schemas/adaptadores (JSON Schema, mapeamento de ferramentas do host, versionamento com hash) estão pendentes — a leitura deste texto não autoriza executar nada como plugin.

## Critério de pronto/teste
- Positivo: a partir de um pedido simulado, identificar uma skill compatível, com classificação reproduzível das candidatas (teste de aceite do manual: três candidatas simuladas).
- Negativo: pacote sem origem, licença ou hash é bloqueado/rejeitado.
- Resultados rastreáveis, entradas e saídas verificáveis e evidência reproduzível.
