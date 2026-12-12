---
name: source-verification-fact-checking
description: "Verifica alegações contra o artefato primário com proveniência, data, tipo de fonte e veredito fixo (confirmed/contradicted/unverifiable). Use ao auditar obra de outros agentes, avaliar alegação externa sem artefato, registrar fontes ou quando fontes conflitam e a alegação dirige pagamento, publicação ou build. Não converta ausência de evidência em falsidade nem repetção em corroboração."
type: workflow
lifecycle: active
---

# SKILL-SL-010 — Source Verification & Fact-Checking

- **ID:** SKILL-SL-010
- **Fonte:** Skills Library (Hermes) — manual local `Source Verification & Fact-Checking`
- **Versão:** 1.1 (2026-12-12)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a verificar alegações contra o artefato primário — não contra o relato sobre ele — com proveniência, data, tipo de fonte e veredito em formato fixo (confirmed / contradicted / unverifiable), incluindo direito de réplica, de modo que uma alegação não verificada não ganhe aparência de fato por circulação.

## Quando usar (gatilho)
- Ao auditar eventos/relatórios de outros agentes (regra da Auditoria Cruzada do Olympus: auditar a obra — commit, arquivo, documento — nunca o texto do log).
- Ao avaliar alegação externa sem artefato (ex.: reel/criador afirmando resultado "X em Y dias").
- Ao registrar fontes e rótulos tested vs. hypothesis em manuais, trackers e documentos compartilhados.
- Quando fontes conflitam ou quando uma alegação vai dirigir pagamento, publicação ou o build de outro agente.

## Quando NÃO usar
- Convertendo 'o artefato não menciona' em 'a alegação é falsa' — ausência de evidência é achado, não veredito; o veredito honesto é 'unverifiable'.
- Contando repetição como corroboração — dez páginas repetindo o mesmo press release são uma fonte; independência é não se copiarem.
- Checando contra resumo, thread ou relato sobre o artefato — verifica-se contra o artefato primário; snippet de busca e resumo de IA são ponteiros, nunca fontes.
- Mediando conflito pra um meio-termo confiante — divergências se preservam com as duas proveniências, e a disputa escala pro Felipe após dois ciclos de réplica.

## Entradas
- Alegação precisa: o que é afirmado, sobre o quê, referente a quando.
- Artefato primário (documento original, dado, filing, commit, gravação) ou constatação de sua inacessibilidade.
- Fontes independentes para leitura lateral e regras de precedência de versão (qual é o cânone corrente).

## Saídas
- Registro de veredito em formato fixo, arquivado e reproduzível, com evidência apontada e lacunas (NOT CHECKED) explícitas.
- Em disputa: posições de autor e auditor preservadas, com escalação a Felipe após dois ciclos.

## Procedimento
1. Extraia a alegação precisamente: reformule em uma frase com objeto e data. Se duas reformulações são possíveis, essa ambiguidade é o primeiro achado.
2. Encontre o artefato primário — não resumo, thread ou relato sobre ele. Se o artefato primário é inacessível, o teto do veredito é 'unverifiable': registre isso em vez de graduar o melhor resumo disponível como se fosse o artefato.
3. Leia lateralmente: antes de confiar numa fonte, cheque o que fontes independentes dizem sobre ela (movimento central do método SIFT). Leitura lateral é curta por design (quem é a fonte, se tem standing); seu output é um grau de confiança registrado ao lado do tipo da fonte.
4. Cheque data e versão: é o cânone corrente (ex.: v5.0) ou rascunho superado? A evidência de versão vem do próprio artefato (cabeçalho, metadados, changelog) — arquivo chamado "final-v2" é alegação, não prova. Em dúvida, a fonte primária datada mais nova vence e o conflito é logado.
5. Compare alegação e artefato linha a linha: anote coincidências, divergências e o que o artefato simplesmente não aborda, apontando a passagem/campo/linha exata que decide cada ponto ("o documento discorda" não é evidência).
6. Registre o veredito em formato fixo: alegação, veredito (confirmed / contradicted / unverifiable), ponteiro de evidência, data, checador, tipo de fonte, profundidade (full/light) e campo NOT CHECKED obrigatório. Aplique o rótulo tested vs. hypothesis e preserve divergências com ambas as proveniências, sem mediar para um meio-termo confiante.
7. Dê ao autor direito de réplica: disputas rodam no máximo dois ciclos e então escalam para Felipe com ambas as posições intactas. Réplica com evidência nova reabre só a etapa de comparação para essa evidência; réplica que só reafirma a alegação não muda nada e o ciclo avança mesmo assim.
8. Arquive o resultado onde o próximo checador o encontrará: o registro deve permitir a outro agente reproduzir o veredito sem ajuda; se não permite, é resumo, não auditoria.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental (método SIFT de Mike Caulfield; pesquisa Civic Online Reasoning do Stanford History Education Group; IFCN Code of Principles; orientação de verificação do First Draft News).

## Limites e riscos
- Ausência de evidência é achado, não veredito: "o artefato não menciona" ≠ "a alegação é falsa" — 'unverifiable' existe para relatar not-found honestamente, sem arredondar para "provavelmente ok".
- Repetição não é corroboração: dez páginas repetindo um press release são uma fonte; independência significa não se copiarem.
- Snippets de busca e resumos de IA são ponteiros para fontes, no máximo — nunca as fontes.
- Profundidade da checagem casa com o custo de errar, mas o rótulo registra a profundidade para alegação levemente checada nunca ser tomada por auditada.
- O checador também é fonte: a auditoria é ela mesma uma alegação, com os mesmos deveres de proveniência (o que foi aberto, quando, por quem, o que não foi checado).
- Hipótese do manual: o limite de dois ciclos de disputa é o limiar certo de escalação — definido pelo desenho do Felipe e ainda não estressado por auditoria genuinamente contestada.

## Critérios de aceite
- Alegação reformulada precisamente (objeto + data) antes de checar
- Artefato primário aberto, não um resumo dele
- Fonte datada e versão identificada a partir do próprio artefato
- Tipo de fonte registrado (official / statute / research / industry / vendor)
- Independência das fontes corroborantes confirmada
- Cada ponto decidido por ponteiro exato de passagem/campo
- Veredito registrado em formato fixo com ponteiro de evidência
- Rótulo tested vs. hypothesis aplicado
- Conflitos preservados com ambas as proveniências, não mediados
- Resultado arquivado onde o próximo checador o encontrará

## Checklist de verificação
- [ ] Alegação reformulada com objeto + data
- [ ] Artefato primário localizado ou inacessibilidade declarada
- [ ] Leitura lateral e tipo de fonte registrados
- [ ] Versão/cânone confirmados a partir do artefato
- [ ] Comparação com ponteiros exatos
- [ ] Veredito em formato fixo com NOT CHECKED
- [ ] Direito de réplica aplicado ou escalado
- [ ] Resultado arquivado de forma reproduzível

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
