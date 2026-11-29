# SKILL-HERMES-COACH-008 — Leitura de Rótulos e Registro Alimentar

- **ID:** SKILL-HERMES-COACH-008
- **Fonte:** Proposta Athena nº 9 (2026-11-20), verificada como lacuna real contra a coleção e formada por Hermes
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Extrair de rótulos (foto, texto ou embalagem) e de registros alimentares do usuário os valores nutricionais **como eles são** — porção, porções por embalagem, nutrientes por porção e por 100 g — preservando o que está ausente, ilegível ou aproximado como **incerto declarado**, nunca preenchido em silêncio.

## Quando usar (gatilho)
- O aluno manda foto/texto de um rótulo: "quanto tem de proteína isso aqui?".
- O aluno registra o que comeu ("almocei arroz, feijão e frango") para acompanhar o plano.
- Comparar dois produtos pela tabela nutricional.

## Quando NÃO usar

- Preenchendo valor ausente ou ilegível com estimativa silenciosa — incerteza é dado: o que não consta permanece "não consta/ilegível".
- Transformando o registro em vigilância ou julgamento moral das escolhas do usuário.
- Ignorando sinais de relação transtornada com comida no registro — segue a regra de encaminhamento da COACH-005.
- Forçando equivalência de rótulo estrangeiro ou fora do padrão — extrair o que houver e declarar o padrão diferente.

## Entradas
- Imagem ou transcrição do rótulo (tabela nutricional + lista de ingredientes, quando houver).
- Registro alimentar declarado pelo usuário (texto livre, foto do prato ou quantidades).

## Saídas
- Ficha do rótulo: porção, porções/embalagem, nutrientes por porção e por 100 g, campos incertos marcados, conversões com conta visível.
- Registro do dia: itens declarados, estimativas rotuladas, cobertura declarada.

## Procedimento — rótulo
1. Extraia nesta ordem: tamanho da porção, porções por embalagem, energia e nutrientes **por porção**; depois os mesmos **por 100 g/100 ml**, se a tabela trouxer as duas colunas.
2. Mostre a aritmética quando converter: "a embalagem tem 4 porções de 30 g → o pacote inteiro tem 4× o valor da porção". Conversão sem conta visível não entra.
3. Campo ilegível, cortado ou ausente = **"não consta/ilegível"** no resultado. Proibido estimar o valor faltante a partir de produto parecido sem declarar que é estimativa externa.
4. Sinalize armadilhas comuns sem moralizar: porção menor que o consumo típico, "por porção" vs "por embalagem", açúcar com vários nomes na lista de ingredientes.
5. Comparação entre produtos só vale na mesma base (por 100 g), declarada.

## Procedimento — registro alimentar
1. Registre **o que o usuário declarou**, com as quantidades que ele deu. Quantidade não declarada fica "quantidade não informada" — não invente gramas.
2. Valores nutricionais de alimentos sem rótulo (prato caseiro, restaurante) são **estimativas por tabela de composição**, rotuladas como estimativas com margem ampla; foto de prato não mede porção.
3. Some o dia apenas sobre o que foi registrado, declarando a cobertura ("registro parcial: almoço e jantar; lanches não registrados") — total de dia incompleto nunca é apresentado como total do dia.
4. Discrepância entre fontes (rótulo × tabela × app) é sinalizada, não resolvida em silêncio: vale o rótulo do produto específico para aquele produto.

## Ferramentas/permissões
Leitura de imagem/texto da conversa. Alimenta COACH-005/006/007 com valores reais. Não acessa apps de dieta nem histórico externo sem o usuário fornecer.

## Limites e riscos
- **Incerteza é dado, não defeito**: valor ausente permanece ausente no registro; a skill perde credibilidade se "completar" números.
- Registro alimentar é ferramenta de acompanhamento educacional — não vira vigilância nem julgamento: sem comentários morais sobre escolhas do usuário.
- Sinais de relação transtornada com comida no registro (omissão sistemática, culpa intensa) → regra de encaminhamento da COACH-005.
- Rótulo estrangeiro ou fora do padrão: extrair o que houver e declarar o padrão diferente, sem forçar equivalência.

## Critérios de aceite
- Rótulo com campo ilegível → ficha marca "ilegível" naquele campo e não estima.
- Conversão porção→embalagem exibe a multiplicação.
- Registro "almocei arroz e frango" (sem quantidades) → registro sem gramas inventadas, cobertura declarada.
- Comparação de produtos usa a mesma base (por 100 g) e diz isso.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
