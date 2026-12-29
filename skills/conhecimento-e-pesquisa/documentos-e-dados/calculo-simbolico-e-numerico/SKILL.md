---
name: calculo-simbolico-e-numerico
description: "Resolve problemas matemáticos além da aritmética (equações, sistemas, derivadas, integrais, otimização, probabilidades, combinatória, juros) com ferramenta de cálculo (SymPy/NumPy/SciPy) e verificação independente obrigatória. Use para qualquer conta cuja complexidade torne o cálculo mental não-confiável. Gatilhos: resolve equação, calcula integral/derivada, quantas combinações, probabilidade, otimiza X sujeito a Y, cálculo simbólico."
type: workflow
lifecycle: active
---

# SKILL-CAP-033 — Cálculo Matemático Simbólico e Numérico com Verificação

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 33; cobertura prévia só em finanças (financial-modeling, valuation), sem skill de matemática geral
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.3 · **Estado:** TESTED (homologada em 2026-12-15 — ver Evidências de execução)
- **Classificação interna:** TESTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap33-calculo-simbolico-e-numerico.json`

## Objetivo
Resolver problemas matemáticos além da aritmética — equações e sistemas, derivadas e integrais, otimização, probabilidades e combinatória, juros compostos como caso particular — com ferramenta de cálculo (nunca de cabeça) e verificação independente do resultado. O produto desta skill não é o número: é o número conferido.

## Quando usar
Pedido de "resolve essa equação", "calcula a integral/derivada", "quantas combinações", "qual a probabilidade", "otimiza X sujeito a Y", ou qualquer conta cuja complexidade torne o cálculo mental não-confiável.

## Quando NÃO usar
- Cálculo mental simples de aritmética básica.
- Decisão (financeira, médica, estrutural) com o número — aqui se garante a conta, não o uso.
- Problemas mal-postos sem declarar o caráter (infinitas soluções, nenhuma, dados insuficientes).

## Entradas
- O problema formalizado: variáveis, o que se procura, restrições e unidades.
- Precisão esperada (exata/simbólica × numérica com quantas casas) e o uso do resultado (decisão, aula, documento).

## Saídas
- Resultado com o caminho: formulação, método, solução e a verificação feita (substituição, caso particular, método alternativo ou ordem de grandeza).
- Pressupostos declarados (domínio, aproximações) quando o problema os esconde.

## Ferramentas e permissões
- Executor de código do ambiente com biblioteca simbólica/numérica (SymPy/NumPy/SciPy em Python) — cálculo de cabeça é proibido nesta skill além de estimativa de ordem de grandeza.
- Sem credenciais, sem custo, execução local.

## Procedimento
1. **Formalizar antes de calcular:** escrever o problema em notação explícita (incógnitas, equações, restrições, domínio). Metade dos "erros de cálculo" são erros de formulação — problema mal formalizado com conta certa continua errado.
2. **Escolher o caminho:** simbólico quando se quer a forma exata ou a estrutura (fatoracao, solução geral); numérico quando a forma exata não existe ou não serve (equações transcendentais, integrais sem primitiva). Declarar a escolha e o porquê.
3. **Calcular com a ferramenta**, registrando o código/entrada usada — resultado sem entrada registrada não é reproduzível.
4. **Verificar por um segundo caminho, sempre:** substituir a solução na equação original; testar um caso particular com resposta conhecida; derivar a integral obtida; ou estimar a ordem de grandeza por raciocínio independente. Verificação que usa o mesmo caminho do cálculo não verifica nada.
5. **Entregar** resultado + formulação + verificação + pressupostos, com a precisão prometida (nem uma casa a mais de falsa precisão).

## Critérios de aceitação
- Nenhum resultado sem verificação por caminho independente.
- Formulação registrada permite a um terceiro reproduzir o cálculo e chegar ao mesmo resultado.
- Aproximação numérica sempre declara método e tolerância.

## Testes
- **Positivo:** resolver um sistema linear 3×3 e conferir substituindo a solução nas três equações (resíduo zero).
- **Negativo:** integral definida calculada numericamente com tolerância frouxa demais → a verificação por caso particular (integral conhecida) deve expor o erro acima da tolerância declarada.

## Limites e riscos
- Problemas mal-postos (infinitas soluções, nenhuma solução, dados insuficientes) são resultados legítimos: declarar o caráter do problema em vez de forçar "a" resposta.
- Numérico perto de singularidade/descontinuidade mente com confiança: declarar o comportamento da função no intervalo quando ele importa.
- Esta skill calcula; decisão (financeira, médica, estrutural) com o número é de outra skill/profissional — aqui se garante a conta, não o uso.

## Tratamento de erros
- Ferramenta devolve forma inesperada → simplificar/fatorar e comparar numericamente em pontos de teste antes de declarar divergência.
- Verificação falha → o resultado está errado até prova em contrário: voltar à formulação (passo 1), não "ajustar" a verificação.

## Armadilhas comuns
- Calcular de cabeça ou com calculadora simples em problemas que exigem ferramenta.
- Verificar usando o mesmo método do cálculo principal.
- Entregar número sem formalização e sem código registrado.
- Forçar resposta única em problema mal-posto (infinitas soluções, nenhuma, dados insuficientes).
- Declarar mais casas decimais do que a precisão real do método.

## Checklist de verificação
- [ ] Problema formalizado em notação explícita antes de calcular.
- [ ] Caminho (simbólico/numérico) declarado com justificativa.
- [ ] Código/entrada da ferramenta registrado.
- [ ] Verificação por caminho independente executada e documentada.
- [ ] Precisão e pressupostos declarados; sem falsa precisão.
- [ ] Problemas mal-postos caracterizados em vez de forçados.

## Evidências de execução
- TESTED em 2026-12-15 pelo programa horário — testes definidos na própria skill executados com SymPy 1.12/NumPy 1.26.4/SciPy 1.11.4: positivo sistema 3×3 exato x=2, y=3, z=−1 com resíduos de substituição 0/0/0 e NumPy LU diff 4,44e−16; integral simbólica ∫t·eᵗ=(t−1)eᵗ verificada por derivação (diferença 0); integral numérica ∫₀¹e^(−x²)dx quad 0,7468241328124271 × Simpson 200k diff 1,11e−16 < tolerância declarada 1e−9; negativo trapézio N=4 de ∫₀^π sin x dx = 1,8961 com erro 0,10388 exposto pela verificação contra o valor conhecido 2 (tolerância 1e−3), correção quad = 2,0 — QC 3/3 critérios de aceite; falhas só do harness (np.trapezoid ausente no NumPy 1.26 → np.trapz) corrigidas com regressão — ~/workspace/skill-testing/calculo-simbolico-e-numerico-test/REPORT.md + CALCULOS.md + solve.py + results.json

## Changelog
- v1.2 (anterior): corpo denso, testes e evidências completas.
- v1.3 (2026-12-29): seção Armadilhas comuns adicionada; versão bump. Poseidon daily audit.
