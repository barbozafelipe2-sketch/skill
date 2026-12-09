# SKILL-HERMES-AUTO-009 — Automação de Backup e Sincronia (a verdade mora num lugar só — o resto é cópia conferida)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Arquivo que vive em três lugares sem dono definido não está protegido — está divergindo em silêncio. Esta skill define, pra cada classe de artefato, onde é a **fonte da verdade**, e opera a sincronia entre local, GitHub e Drive como ritual verificado: sincronizar é copiar + **reler o destino e conferir**; código de saída de comando não é prova de nada. Divergência encontrada é reparada a partir da fonte da verdade — nunca "empatada" por média.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** antes de gastar, publicar ou enviar em escala — e, nesta skill, antes de qualquer reparo que SOBRESCREVA uma cópia divergente: a divergência é mostrada ao dono antes de ser resolvida por cima.
2. **Idempotência** — rodar a sincronia duas vezes produz o mesmo estado uma vez: cópia é por conteúdo (hash/contagem), não por "rodei de novo".
3. **Log auditável** — cada ciclo registra o que foi comparado, o que divergiu, o que foi reparado e de onde pra onde; ciclo sem divergência também é registrado (ausência comprovada ≠ ausência presumida).
4. **Kill switch** — pausar a sincronia em 1 ação; destino que falha repetido sai do ciclo com alarme, nunca com retry infinito silencioso.

## O caso de referência (o mapa de fontes da verdade)

O catálogo de skills do Olympus vive em 4 lugares e é o exemplo permanente desta skill:

| Classe de artefato | Fonte da verdade | Cópias |
|---|---|---|
| Skill instalada (uso diário) | `~/workspace/custom-skills/` | espelho local, repo GitHub, pasta no Drive |
| Código de projeto | repo GitHub do projeto | clone/staging local |
| Documento do Felipe | Drive (pasta do projeto) | cópia local de trabalho |
| Registro operacional (estado, filas) | arquivo local da frente | — (não sincroniza; é estado, não documento) |

Regra que o mapa ensina: **estado vivo não é documento** — fila, watermark e CONTINUAR.md não entram em sincronia de cópias; entram em backup, que é outra coisa (cópia pra recuperação, não pra edição).

## Quando usar

- Artefato importante vivendo em 2+ lugares (local × nuvem, repo × pasta, original × espelho).
- Pra desenhar o ritual de sincronia de uma frente nova antes da primeira divergência.
- Pra auditar sincronia existente: sem fonte da verdade declarada, sem verificação por releitura, ou com divergência conhecida e ignorada.

## Entradas

- Inventário das classes de artefato e seus lugares (o mapa acima, por frente).
- Fonte da verdade declarada por classe — classe sem fonte declarada bloqueia o desenho: primeiro o dono decide onde a verdade mora.
- Cadência por classe (a cada mudança, diária, semanal) e retenção (quantas versões/cópias antigas ficam, onde, por quanto tempo).

## Método

1. **Mapear antes de copiar.** O mapa de fontes da verdade é escrito e aprovado; sincronia sem mapa copia a divergência com eficiência.
2. **Comparar por conteúdo.** Contagem + identidade (hash quando o meio permite; nome+tamanho+data quando não). Arquivo que existe nos dois lugares com conteúdo diferente é divergência, não detalhe.
3. **Sincronizar da verdade pras cópias.** A direção é sempre fonte → cópia. Cópia editada fora da fonte é detectada na comparação e tratada como divergência (ver passo 4), nunca promovida a verdade por ter sido tocada por último.
4. **Reparar divergência com o dono no circuito.** O reparo mostra: os dois conteúdos (ou o diff), qual é a fonte, e o que se perde em cada direção. Decisão registrada no log. Divergência em arquivo sensível (código em produção, documento assinado) nunca é reparada por automação sozinha.
5. **Verificar por releitura.** Depois de copiar, o destino é RELIDO (listagem, contagem, leitura de amostra ou do arquivo inteiro conforme o tamanho) e conferido contra a origem. "O comando retornou sucesso" sem releitura = sincronia não verificada = não sincronizou.
6. **Backup separado de sincronia.** Backup é cópia datada pra recuperação (snapshot), com retenção declarada e teste de restauração periódico — backup nunca restaurado é hipótese, não proteção. Restaurar também é verificado por releitura.

## Saídas

- Mapa de fontes da verdade por frente, ciclos de sincronia executados com log (comparado/divergiu/reparou), divergências resolvidas com decisão registrada, backups datados com teste de restauração.

## Encadeia (não duplica)

- `arquivos-zip` (SKILL-HERMES-ARQ-001) é o pacote de transporte/arquivo quando a cópia viaja como .zip verificado.
- `vigia` (SKILL-HERMES-VIGIA-001) opera ciclos longos de sincronia com CONTINUAR.md e retomada após falha; esta skill define a política — a VIGIA garante a execução.
- `ancora` (SKILL-HERMES-ANCORA-001) guarda o estado vivo das frentes — que esta skill trata como backup, nunca como documento sincronizável.

## Regras

- Nunca apagar a cópia divergente antes do reparo registrado: divergência se resolve, não se varre.
- Credenciais e segredos não entram em sincronia de documentos — segredo mora no cofre, e a sincronia carrega no máximo a referência a ele.
- Retenção tem número: "guardar pra sempre" não é política; cada classe declara quantas versões e por quanto tempo, e o excedente é removido no ciclo (com log).

## Limites honestos

- Sincronia não resolve edição simultânea de verdade nos dois lados (conflito real de conteúdo): ela detecta e escala — merge de conteúdo é trabalho humano ou de skill de domínio, não desta.
- Meios com API limitada (conectores que só aceitam texto, limites de tamanho) impõem o que é sincronizável; a skill declara a classe como parcialmente sincronizada em vez de fingir cobertura total.
- Backup protege contra perda e erro, não contra a fonte da verdade estar errada: se a verdade corrompeu, a sincronia replica a corrupção fielmente — por isso retenção de versões antigas faz parte do desenho.

## Critérios de homologação (→ TESTED)

- Um ciclo completo de sincronia real executado por esta skill (o catálogo de skills em 4 lugares é o candidato natural): comparação por conteúdo, divergência encontrada e reparada com decisão registrada — ou ausência de divergência comprovada por releitura — com log do ciclo arquivado.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
