# SKILL-HERMES-HOM-001 — Homologação Real (DOCUMENTED → TESTED)

- **ID:** SKILL-HERMES-HOM-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** DOCUMENTED (criada a pedido do Felipe em 2026-12-04; nasce documentada — vira TESTED após o primeiro uso real com evidência registrada e veredito do Felipe)
- **Fonte:** regra permanente do Felipe de 2026-12-03 — em todo request, usar as skills que cabem; e quando a skill usada ainda estiver só DOCUMENTED, a tarefa real vale como teste de homologação dela (verificar o resultado contra os critérios da skill, registrar a evidência e promover a TESTED quando passar, ou registrar a falha). Complementa o Protocolo Universal Knowledge & Skills v1.0 (manual não testado é conhecimento documentado, não capacidade certificada).

## Propósito
Transformar o catálogo de skills do Olympus de papel em capacidade comprovada: a cada tarefa real do Felipe, **uma** skill DOCUMENTED que foi usada de verdade passa pelo seu próprio teste de homologação — desenhado a partir dos critérios de aceite dela mesma, executado dentro da tarefa real (nunca numa demonstração fabricada), com evidência registrada e relível. Passou: promove a TESTED com a evidência gravada na skill. Não passou: volta com o ajuste exato registrado no changelog dela. Uma skill por vez, um teste por tarefa, zero promoção sem uso.

## Quando usar (gatilho)
- Uma tarefa real do Felipe usou (ou vai usar) uma skill que está DOCUMENTED e ainda não tem evidência de uso registrada.
- O Felipe pede pra homologar, testar ou "provar" uma skill específica.
- Fechamento de um programa/lote que usou skills documentadas (ex.: auditoria, produção em série) — cada skill usada é candidata a um teste.

## Quando NÃO usar
- Sem tarefa real: se não existe um request concreto do Felipe que precise da skill, não há teste — inventar tarefa pra homologar é fraude de evidência.
- Pra promover várias skills de uma vez: um teste homologa **uma** skill. Lote de homologação é uma fila de testes, não um carimbo coletivo.
- Pra re-homologar skill já TESTED sem motivo: skill testada só volta a teste se o método dela mudou de forma relevante (bump de versão maior) — e aí o teste é novo, registrado como novo.
- Auditoria de texto não é homologação: ler e corrigir o SKILL.md (como fez a auto-auditoria de 2026-12-03) não promove ninguém; só o uso real promove.

## Ferramentas e permissões
- **Ferramentas:** os arquivos da skill candidata (`SKILL.md` + `skill.yaml` em `~/workspace/custom-skills/<pasta>/`), a tarefa real em curso (suas entradas, saídas e artefatos), e onde a evidência for registrada (a própria skill, a memória do dia, o CONTINUAR.md do programa envolvido).
- **Permissões:** esta skill só observa, registra e edita o status/changelog da skill testada. Ela não amplia permissão de nenhuma skill, não executa ação externa nova e não muda o método da skill testada além do ajuste registrado em caso de falha.

## Entradas
- **A skill candidata:** pasta, ID, versão e status atual; os critérios de aceite e o teste de homologação declarados no SKILL.md dela.
- **A tarefa real:** o request do Felipe (com as palavras dele), as entradas concretas e a saída produzida.
- **O veredito do Felipe** sobre o resultado da tarefa, quando ele o der.

## Saídas
- **Registro de homologação** gravado na skill testada: data, tarefa real (resumo + referência relível), entradas usadas, saída produzida, onde a saída foi conferida, e o resultado item a item contra os critérios de aceite dela.
- **Promoção** (quando passa): `status: TESTED` no skill.yaml + registro no SKILL.md, com a evidência apontada.
- **Devolução** (quando não passa): o ajuste exato necessário, escrito no changelog da skill testada, e o status permanece DOCUMENTED.

## Procedimento
### Etapa 1 — Escolher a candidata
1. Identificar, na tarefa real em curso, qual skill DOCUMENTED foi (ou será) a skill principal do trabalho. Uma só.
2. Confirmar que ela ainda não tem registro de homologação aprovado. Se já é TESTED, encerrar: nada a fazer.

### Etapa 2 — Desenhar o teste mínimo a partir da própria skill
1. Ler os **critérios de aceite** e a seção **Teste de homologação** do SKILL.md da candidata — o teste nasce deles, não de improviso.
2. Reduzir ao mínimo verificável: quais itens dos critérios esta tarefa real consegue exercitar de verdade. Critério que a tarefa não exercita fica fora do teste e declarado como não coberto.
3. Registrar o desenho do teste (o que será conferido, onde, e o que conta como passar) **antes** de olhar o resultado — critério definido depois do resultado não vale.

### Etapa 3 — Executar dentro da tarefa real
1. Rodar a tarefa real normalmente, seguindo o procedimento da skill candidata à risca (desvio do procedimento durante o teste invalida o teste, não a skill — registrar o desvio).
2. Guardar as entradas reais usadas e a saída produzida, em arquivo ou registro relível.

### Etapa 4 — Conferir contra os critérios
1. Item a item dos critérios de aceite cobertos: passou / não passou, com a evidência de cada item (arquivo, trecho, medição, retorno de ferramenta).
2. Falha de um item essencial (critério de aceite central, trava violada) = teste reprovado, mesmo que o resto passe.

### Etapa 5 — Veredito e registro
1. Com o resultado da tarefa aprovado pelo Felipe (ou verificável por evidência objetiva registrada), fechar o veredito: **TESTED** ou **DEVOLVIDA COM AJUSTE**.
2. Gravar o registro de homologação na skill (SKILL.md) e, se promovida, atualizar o `status` no skill.yaml. Relêr os dois arquivos após gravar.
3. Se devolvida: escrever no changelog dela o ajuste exato (o que mudar, onde, por quê) — ajuste vago ("melhorar a skill") não conta como devolução válida.
4. Reportar ao Felipe em uma linha: skill, tarefa usada como teste, veredito, onde a evidência está.

## Travas (invioláveis)
- **Nunca promover no papel:** sem uso real + evidência registrada + conferência contra os critérios, o status não muda. Ponto.
- **Nunca inventar tarefa de teste:** sem request real do Felipe que precise da skill, não há homologação — a skill espera a vez dela.
- **Uma skill por teste:** o mesmo uso não homologa duas skills; a secundária entra numa próxima tarefa.
- **Evidência relível ou não é evidência:** "funcionou na sessão" sem arquivo/registro que um agente futuro possa relêr não promove ninguém.
- **Critério antes do resultado:** o desenho do teste é registrado antes da conferência; mudar o critério depois de ver a saída invalida o teste.
- **Falha não se esconde:** teste reprovado fica registrado na skill com o mesmo destaque da promoção.

## Checklist da homologação
- [ ] Candidata é DOCUMENTED e é a skill principal de uma tarefa real identificada
- [ ] Critérios de aceite e teste declarados da candidata lidos antes de desenhar o teste
- [ ] Desenho do teste registrado antes da conferência do resultado
- [ ] Procedimento da skill seguido sem desvio (ou desvio registrado e teste invalidado)
- [ ] Entradas e saída da tarefa guardadas em registro relível
- [ ] Conferência item a item feita, com evidência por item
- [ ] Veredito gravado na skill (e skill.yaml atualizado, se promovida) e relido após gravar
- [ ] Reporte de uma linha entregue ao Felipe

## Critérios de aceite (desta skill)
- Toda homologação processada termina com registro completo na skill testada: tarefa, entradas, saída, conferência item a item e veredito — relível por um agente que não participou da sessão.
- Zero skills promovidas sem tarefa real; zero testes com critério definido depois do resultado.
- Devolução sempre carrega o ajuste exato no changelog da skill testada.

## Limites
- **A fila anda na velocidade das tarefas reais:** skills de temas raros podem ficar DOCUMENTED por muito tempo — isso é o método funcionando, não atraso a "corrigir" com testes fabricados.
- **Um teste cobre o que a tarefa exercitou:** skill promovida por uma tarefa estreita carrega essa estreiteza no registro; uso posterior fora do escopo testado é evidência nova, não garantia herdada.
- **O veredito final de qualidade continua sendo do Felipe:** a conferência técnica pode passar e ele reprovar o resultado — nesse caso, devolvida, com o motivo dele registrado.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** a primeira homologação completa rodar sob este procedimento — uma skill DOCUMENTED promovida a TESTED (ou devolvida com ajuste exato) a partir de uma tarefa real do Felipe, com o registro relível gravado na skill testada e o veredito do Felipe sobre o processo.
- Enquanto isso, o status permanece **DOCUMENTED** — registrar uso não é o mesmo que ter sido usada.

## Fontes
1. **Regra do Felipe de 2026-12-03 (ordem direta, registrada em MEMORY.md):** usar as skills que cabem em todo request; skill só DOCUMENTED usada numa tarefa real vale como teste de homologação — verificar contra os critérios dela, registrar a evidência, promover a TESTED quando passar ou registrar a falha. Skill não usada não se homologa no papel.
2. **Protocolo Universal Knowledge & Skills v1.0 (adotado em 2026-11-17):** estados de entrega só com evidência (PLANNED / DOCUMENTED / IMPLEMENTED / TESTED / COMMITTED / DEPLOYED / VERIFIED); manual não testado é conhecimento documentado, não capacidade certificada. Texto integral em `~/workspace/your_files/olympus-universal-knowledge-skills-protocol-v1.md`.
3. **Precedente interno (2026-12-03):** as três primeiras promoções a TESTED do Olympus (intelligent_shortcuts, biblioteca-de-prompts, olympus_adventures_pages) foram feitas com uso real + evidência + aprovação do Felipe — o padrão que esta skill formaliza.

## Changelog
- **v1.0 (2026-12-04):** criação da skill — uma das cinco aprovadas pelo Felipe em 2026-12-04 ("As 5"). Nasce DOCUMENTED.
