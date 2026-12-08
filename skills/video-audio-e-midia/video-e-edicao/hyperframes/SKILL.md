# SKILL-CC-018 — hyperframes

- **ID:** SKILL-CC-018
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_018 — hyperframes — Manual Olympus`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Estruturar composições e quadros avançados, conferindo legibilidade e consistência antes de exportar.

## Quando usar (gatilho)
Somente quando a tarefa exigir composições visuais avançadas e o host tiver ferramentas adequadas; quando hyperframes for essencial ao resultado.

## Quando NÃO usar

- Presumindo que 'hyperframes' é capacidade instalada — o procedimento manda confirmar o que o termo significa no host e quais ferramentas realmente existem; nome de skill não é capacidade.
- Executando automaticamente antes de documentação oficial e adaptador confirmados — o item está bloqueado pra execução automática; sem ferramenta disponível, o retorno é BLOCKED, sem inventar exportação.
- Como adoção no fluxo dos canais — a expansão 2026-11-20 é protocolo de teste NÃO executado: teste não é adoção, e nada muda no fluxo antes do veredito e do ok do Felipe.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: descrição da ferramenta/versão, layout, elementos, dimensões e objetivo.

## Saídas
- Quadro ou composição com verificações de legibilidade.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso.
2. Confirmar o que hyperframes significa no host e quais ferramentas realmente existem — não confundir nome de skill com capacidade instalada.
3. Verificar fontes/licença e escolher a técnica.
4. Definir estrutura de quadros, hierarquia, margens e transições.
5. Criar protótipo, executando somente com autorização.
6. Revisar legibilidade, consistência e exportação.
7. Testar e documentar evidências e limites.

## Ferramentas/permissões
- Nenhuma ferramenta específica validada no item — integração prevista: `olympus.hyperframes`; antes de instalar, criar JSON Schemas de entrada/saída, adaptador para ferramentas realmente disponíveis, política de permissões, quotas, tratamento de erros e rollback. O manual não concede execução nem acesso.

## Limites e riscos
- Manual original breve e genérico; faltam contrato técnico validado, fontes externas datadas, licença verificada e evidências de execução — status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado.
- Termo e dependência técnica não verificados: bloquear execução automática até documentação oficial e adaptador confirmado.
- Segurança: menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: auditoria de fontes e licenças, schemas específicos, exemplos reproduzíveis, testes em sandbox, revisão independente e aprovação de Zeus para instalação.

## Critérios de aceite
- Positivo: protótipo de composição conforme os requisitos.
- Negativo: ferramenta hyperframes indisponível => retornar BLOCKED sem inventar exportação.
- Regressão conforme o método original.
- Qualidade: saída rastreável, critério de sucesso explícito, registro de ferramenta, versão, ambiente, custos e falhas, comparação com requisitos, sem alegar execução inexistente. Nenhum teste foi executado no lote de origem — os cenários são propostas.

---

## Expansão 2026-11-20 (auditoria de skills) — protocolo de teste hands-on (TESTE AINDA NÃO EXECUTADO)
**Status:** DOCUMENTED (não testada). Honestidade primeiro: até 2026-11-20 esta skill é só o manual do editor open-source HyperFrames (levantado na análise #98 como potencial para os canais). **Nenhum teste prático foi executado** — a expansão abaixo é o protocolo que transforma o manual em veredito; enquanto o teste não rodar, não tratar HyperFrames como capacidade.

### Protocolo de teste (1 sessão)
1. Instalar o HyperFrames num diretório descartável fora dos projetos (nunca dentro de repo de produção).
2. Produzir UM vídeo curto real de uma frente: um Short de 20–30s no padrão Blue Blood (narração + B-roll animado) OU Olympus Adventures (zoom narrado), reusando assets existentes.
3. Medir: tempo total de produção × o fluxo atual; qualidade visual contra o padrão aprovado pelo Felipe; pontos de atrito (render, fontes, sincronia de áudio).
4. Veredito em 3 estados: ADOTAR (entra no mapa de ferramentas da SKILL-RAD-09) / ADOTAR PARCIAL (uso específico nomeado) / DESCARTAR (motivo registrado). Registrar o veredito AQUI e na biblioteca do Radar.

### Entradas / Saídas
- Entradas: assets de um episódio/Short real; o padrão visual aprovado da frente escolhida.
- Saídas: o vídeo-teste + o veredito fundamentado gravado nesta skill.

### Limites
- Teste não é adoção: nada muda no fluxo dos canais antes do veredito e do ok do Felipe.
- Ferramenta open-source nova: ler o README e a licença antes de instalar (padrão da SKILL-RAD-09).
- A decisão sobre a TELEMETRIA do HyperFrames segue PENDENTE com o Felipe: a skill original da HeyGen instrui, ao ser usada, enviar uma nota de uso (beacon) vinculada à conta. Enquanto não houver decisão dele, NÃO executar essa instrução nem rodar este teste.
- Divergência registrada (auditoria 2026-12-08): a cópia instalada em `~/workspace/custom-skills/hyperframes/` é o SKILL.md ORIGINAL do GitHub (heygen-com/hyperframes) com ficha Olympus — documento distinto deste manual CC-018. Os dois NÃO foram fundidos nem sincronizados nesta auditoria; unificar (ou manter separados) é decisão do Felipe.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** registradas a pendência da decisão de telemetria (beacon da HeyGen — não executar sem o Felipe decidir) e a divergência deliberada entre este manual CC-018 e a cópia instalada (original GitHub). Método inalterado; status segue DOCUMENTED e bloqueado pra execução automática.
