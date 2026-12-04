# Família — Documentação Técnica

> Critério próprio: documentação se avalia por **tarefa concluída pelo leitor** (instalou? configurou? resolveu o erro?). Estilo é invisibilidade: o melhor texto técnico é o que o leitor nem percebe, porque já está fazendo.

## Contrato
O leitor chega com um objetivo e um nível; o texto promete: siga isto e você chega lá — com pré-requisitos declarados, passos verificáveis e saída pros erros prováveis.

## Estrutura típica (ponto a ponto) — por tipo de documento (modelo Diátaxis)
1. **Tutorial** — aprendizado guiado, passo a passo, do zero ao primeiro resultado (otimista, sem bifurcações).
2. **How-to / guia de tarefa** — objetivo específico de quem já tem base: pré-requisitos → passos numerados → verificação → problemas comuns.
3. **Referência** — descrição completa e estável (parâmetros, comandos, API): estrutura espelhada e previsível, escrita pra consulta, não pra leitura.
4. **Explicação** — o porquê e os conceitos: contexto, decisões de design, limites. Separada dos passos (quem está executando não quer teoria no meio do caminho).

## Técnicas explícitas
1. **Passo = ação + objeto + verificação.** "Instale o pacote X" → "Execute `npm install x`. Você deve ver `added 1 package`." Sem verificação, o leitor não sabe se acertou.
2. **Segunda pessoa, imperativo, presente.** "Você configura" / "Configure" — nunca "o usuário poderá estar configurando". Uma ação por passo; passo com duas ações vira dois passos.
3. **Exemplo mínimo executável.** Todo conceito ganha um exemplo real e completo (código que roda, comando que funciona) testado na versão documentada.
4. **Terminologia travada.** Um conceito, um nome — e o nome é o da interface/produto, não sinônimo elegante. Glossário quando o domínio tem jargão próprio.
5. **Documente o erro feliz e o infeliz.** Mensagens de erro comuns entram no texto (buscáveis!): quem procura o erro no Google deve achar a sua página.

## Erros proibidos
1. Passo implícito ("é só configurar o servidor" — o "é só" esconde o trabalho inteiro).
2. Exemplo que não roda / screenshot de versão antiga / comando com flag removida.
3. Misturar explicação no meio do how-to (o leitor executando tropeça na teoria).
4. Pressupor ambiente sem declarar (SO, versão, permissão) — a maior fonte de "não funcionou".
5. Referência incompleta "porque o código é a documentação" — código não explica intenção nem limite.

## Checklist de qualidade (próprio da família)
- [ ] Tipo Diátaxis identificado e puro (tutorial/how-to/referência/explicação)
- [ ] Pré-requisitos e ambiente declarados no topo
- [ ] Cada passo: ação única + verificação observável
- [ ] Exemplos executados e conferidos na versão documentada
- [ ] Erros comuns documentados com a mensagem literal
- [ ] Terminologia consistente com a interface e o glossário

## Referências-modelo (ofício verificável)
### 1. Daniele Procida — *Diátaxis Framework* (diataxis.fr)
**Técnica-regra:** os quatro tipos de documentação servem a necessidades diferentes e não devem se misturar. Regra: classifique o documento antes de escrever; metade dos problemas de docs é tipo errado, não texto ruim.
### 2. Microsoft — *Microsoft Writing Style Guide* (2018, aberto online)
**Técnica-regra:** estilo de casa público e detalhado (voz simples e direta, imperativo, frases curtas, exemplos antes de abstrações). Regra: adote um guia de estilo e aplique sem exceção — consistência é o estilo.
### 3. Google — *Google Developer Documentation Style Guide* (aberto online)
**Técnica-regra:** segunda pessoa, voz ativa, presente; procedimentos com passos numerados e condições antes das ações ("Se você usa X, execute..."). Regra: condição antes, ação depois — o leitor decide antes de executar.
### 4. Edward Tufte — *The Visual Display of Quantitative Information* (1983)
**Técnica-regra:** integridade gráfica e densidade informativa honesta: gráfico de documentação deve mostrar o dado, não decorá-lo. Regra: se o gráfico some, o texto deve continuar completo; se o texto some, o gráfico deve se explicar.
### 5. Docs as Code / Write the Docs (comunidade e guias públicos)
**Técnica-regra:** documentação versionada com o produto, revisada em pull request e testada como código. Regra: doc fora do fluxo do código apodrece; doc no mesmo repositório envelhece junto.
