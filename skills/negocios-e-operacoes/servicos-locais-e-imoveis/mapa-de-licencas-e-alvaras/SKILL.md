# SKILL-HERMES-LOCAL-003 — Mapa de Licenças e Alvarás (o que a operação precisa, onde, até quando)

- **ID:** SKILL-HERMES-LOCAL-003
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "mapa de licenças (operações)"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Mapear, por negócio e localidade, todas as licenças, alvarás, registros e seguros obrigatórios da operação — com órgão emissor, custo, prazo de obtenção, validade e renovação — num mapa único que avisa antes de vencer e prova o que já está regular.

## Quando usar
- Ao abrir negócio, nova unidade, novo serviço ou entrar numa cidade/condado novo.
- Ao revisar a regularidade de uma operação existente (o mapa é a revisão).
- Antes de assinar contrato que exige licença (ex.: operar em condomínio/plataforma).

## Quando NÃO usar
- Pra licença profissional específica já coberta → `florida-real-estate-licensing` (catálogo) trata da licença imobiliária FL em profundidade; o mapa aponta pra ela.
- Pra status imigratório/documentos pessoais → `documentacao-imigratoria-us` (PESQ-005).
- Pra emitir parecer sobre exigência duvidosa → NEG-011 tria e o advogado/contador confirma; o mapa registra exigência de fonte oficial, não interpretação.

## Entradas
- Negócio e atividades concretas (o que vende/faz, onde, com que estrutura).
- Localidade exata (cidade/condado/estado — exigência é local).
- Licenças atuais com números e validades, se existirem.

## Procedimento
### Etapa 1 — Levantamento por esfera
1. Listar exigências nas esferas aplicáveis: federal, estadual, condado, cidade, e regras do local/plataforma (HOA, marketplace, seguradora).
2. Cada item só entra no mapa com fonte oficial (página do órgão) — exigência 'que todo mundo pede' sem fonte entra marcada 'confirmar com o órgão'.
### Etapa 2 — Ficha por licença
1. Por item: órgão, quem deve tirar (pessoa/empresa), custo oficial, documentos, prazo típico, validade, regra de renovação, penalidade declarada na fonte.
2. Dependências na ordem: o que precisa existir antes (ex.: registro da empresa antes da licença local) vira caminho crítico numerado.
### Etapa 3 — Calendário e alertas
1. Toda validade entra no calendário com alerta de renovação (antecedência = prazo típico de renovação + 15 dias).
2. Renovação concluída atualiza a ficha com novo número/validade e comprovante (roteiro em NEG-012 quando for portal).
### Etapa 4 — Revisão anual
1. Uma vez por ano (ou a cada mudança de atividade/local): revalidar o mapa inteiro nas fontes — lei local muda e licença extinta continua no mapa de quem não revisa.

## QC / Critérios de aceite
- [ ] Todo item do mapa com fonte oficial localizada (ou marca explícita 'confirmar')
- [ ] Caminho crítico de obtenção numerado, sem dependência implícita
- [ ] Toda validade com alerta de renovação calculado e ativo
- [ ] Revisão anual registrada, inclusive quando conclui 'nada mudou'

## Limites
- **Mapa não é licença:** estar no mapa não regulariza nada; obtenção é ato no órgão, com os documentos reais.
- Exigência varia por rua (cidade × condado): mapa de uma localidade não se transporta pra outra sem revalidação.
- Atividade nova no meio do caminho (novo serviço, funcionário, veículo) pode criar exigência nova — o mapa se revisa no evento, não só no ano.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
