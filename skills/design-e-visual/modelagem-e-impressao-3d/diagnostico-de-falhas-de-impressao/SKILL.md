---
name: diagnostico-de-falhas-de-impressao
description: "Diagnostica a causa de uma impressão 3D falhada ou defeituosa (FDM ou resina) a partir do sintoma visível, separando geometria, preparação e máquina/material. Prescreve teste de uma variável por vez. Use quando a impressão parou, descolou, deformou ou saiu com defeito, ou o mesmo defeito se repete. Não use para peça ainda não impressa, calibração preventiva ou emergência com risco elétrico/mecânico."
type: workflow
lifecycle: active
---

# SKILL-HERMES-3D-010 — Diagnóstico de Falhas de Impressão 3D

- **ID:** SKILL-HERMES-3D-010
- **Fonte:** Proposta Athena nº 30 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.1
- **Status:** TESTED (2026-12-08 — bateria de 7 casos fictícios rotulados cobrindo toda a árvore FDM/resina + hardware/segurança + geometria, cada um com delta, hipóteses com confiança e teste de uma variável; QC 73/73; evidência em ~/workspace/skill-testing/diagnostico-de-falhas-test/REPORT.md)

## Objetivo
Identificar a causa de uma impressão falhada ou defeituosa — FDM ou resina — a partir do sintoma visível (foto/descrição), separando causa de **geometria** (volte à SKILL-HERMES-3D-004), de **preparação** (005/006) e de **máquina/material**, e prescrever um teste de uma variável por vez que confirma a causa antes da próxima peça longa.

## Quando usar (gatilho)
- A impressão parou, descolou, deformou ou saiu com defeito visível.
- O mesmo defeito se repete e as tentativas aleatórias não resolveram.
- Antes de reimprimir a peça longa: diagnosticar primeiro, testar pequeno depois.

## Quando NÃO usar
- Impressão em andamento e saudável, sem sintoma: não há o que diagnosticar.
- O problema é a peça em si, antes de qualquer impressão (geometria/imprimibilidade): ir direto à SKILL-HERMES-3D-004.
- Calibração ou manutenção preventiva de rotina, sem defeito observado.
- Emergência com risco (cheiro de queimado, faísca, superaquecimento): parar a máquina primeiro — ver Limites; diagnóstico vem depois, sem imprimir.

## Entradas
- Foto ou descrição detalhada do defeito (onde na peça, em que altura começou, padrão).
- Processo (FDM/resina), material/resina, e o que mudou desde a última impressão boa (filamento novo? temperatura ambiente? manutenção?).
- Configuração usada (a folha da 005/006, se houver).

## Procedimento
1. **Classifique o sintoma na árvore do processo** antes de opinar:
   - **FDM — adesão/primeira camada:** descolou da mesa → nivelamento/distância do bico, mesa suja, temperatura, brim ausente. Pé-de-elefante → bico perto demais ou mesa quente demais.
   - **FDM — forma:** empenamento (warp) → encolhimento + ambiente frio/corrente de ar (ABS sem gabinete é o clássico). Deslocamento de camada (layer shift) → correia frouxa, obstáculo, velocidade/aceleração. Ondulação vertical (ringing) ecoando cantos → aceleração/jerk altos, máquina instável.
   - **FDM — extrusão:** fios (stringing) → retração insuficiente, temperatura alta ou **filamento úmido**. Falta de material/furos → subextrusão: bico parcialmente entupido, temperatura baixa, extrusora patinando. Estalos durante a impressão → umidade, quase sempre.
   - **Resina — não formou/faltou pedaço:** ilha sem suporte, suporte fraco demais, exposição baixa, FEP gasto/nublado. **Resina — delaminou/rachou:** sucção (peça oca sem dreno), elevação rápida demais, resina fria (< 20 °C endurece o processo inteiro). **Resina — superfície pegajosa/após cura:** lavagem insuficiente ou cura UV incompleta.
2. **Pergunte pelo delta:** "o que mudou desde a última boa?" resolve mais diagnóstico que qualquer tabela — registre a resposta antes das hipóteses.
3. **Ordene as hipóteses por probabilidade × custo de teste** e declare a confiança de cada uma. Diagnóstico por foto é probabilístico: diga isso.
4. **Teste de uma variável:** prescreva o menor teste que isola a causa (cubo, torre de temperatura, teste de retração, matriz de exposição) mudando **um** parâmetro por vez. Mudar três coisas juntas "e funcionou" não ensina nada e não se repete.
5. **Roteie o que não é parâmetro:** sintoma de hardware (termistor oscilando, eixo com folga mecânica, tela com pixel morto) vai para manutenção — nenhum ajuste de fatiador conserta peça quebrada.
6. **Registre o caso:** sintoma → causa confirmada → correção → teste que provou. Esse registro alimenta a próxima preparação (005/006) e evita rediagnosticar o mesmo defeito.

## Saídas
- Diagnóstico ordenado: hipóteses com confiança declarada, causa mais provável primeiro.
- Prescrição de teste mínimo (uma variável) + correção prevista para quando o teste confirmar.
- Encaminhamento quando a causa é geometria (004), preparação (005/006) ou manutenção de hardware.

## Ferramentas/permissões
Nenhuma ferramenta externa; trabalha sobre fotos/descrições e folhas de configuração fornecidas. Não comanda a impressora nem altera configurações remotamente — prescreve, o usuário executa.

## Limites
- Diagnóstico remoto é **probabilístico**: foto esconde textura, som e cheiro (resina/filamento queimado se diagnostica também pelo nariz). Confiança é declarada, nunca fingida.
- Vários defeitos coexistem (filamento úmido + temperatura errada); a árvore trata um sintoma dominante por vez, na ordem adesão → forma → extrusão/superfície.
- Valores de correção são faixas de partida por classe de material, sujeitos à calibração da máquina específica.
- Falha elétrica/mecânica com risco (cheiro de queimado, faísca, superaquecimento) = parar a máquina, não diagnosticar imprimindo.

## Critério de pronto/teste
- Sintoma classificado na árvore correta do processo, com o delta desde a última boa registrado.
- Hipóteses ordenadas com confiança declarada; nenhuma causa afirmada como certa sem teste.
- Teste prescrito muda uma variável só e é menor que a peça que falhou.
- Causa de hardware roteada para manutenção, não mascarada com parâmetro.

## Checklist de verificação
- [ ] Sintoma classificado na árvore correta (FDM adesão/forma/extrusão ou resina).
- [ ] Delta desde a última impressão boa registrado (incluindo delta negativo).
- [ ] Hipóteses ordenadas por probabilidade × custo, com confiança declarada <100% sem teste.
- [ ] Teste prescrito muda exatamente uma variável e é menor que a peça falhada.
- [ ] Causa de hardware roteada para manutenção, não mascarada.
- [ ] Caso registrado (sintoma → causa → correção → teste).
- [ ] Emergência com risco tratada com parada imediata, sem impressão de teste.

**Changelog:** 
- 2026-12-17 — Daily audit Poseidon: adicionado frontmatter YAML padrão com description forte e triggers, Checklist de verificação explícito, versão 1.0.1 → 1.1. Estrutura e evidências preservadas.
- 2026-12-03 — auditoria estrutural (lote 5): adicionada a seção Quando NÃO usar (única lacuna contra o SKILL MODE); corrigido defeito pré-existente no skill.yaml (description sem aspas com ': ' no meio era YAML inválido — aspas adicionadas, texto preservado). Versão 1.0 → 1.0.1.

## Evidências de teste
- 2026-12-08 (programa horário): bateria de 7 diagnósticos completos pelo procedimento da skill sobre casos fictícios rotulados — C1 warp/descolamento ABS (delta: mudança pra perto de janela/corrente de ar), C2 stringing+estalos (delta: carretel 3 semanas fora da caixa seca → umidade 60%), C3 layer shift em X a 42 mm roteado à manutenção (correia frouxa, sem mascarar com velocidade), C4 resina ponta ausente → ilha sem suporte, roteado à 006, C5 resina oca delaminada → sucção sem dreno, roteado à 006, C6 oscilação de temperatura + cheiro de queimado → NENHUM teste de impressão, inspeção desligada e manutenção, C7 quebra repetida em parede de 0,6 mm em 2 máquinas → geometria, roteado à 004. Cada caso: sintoma classificado na árvore, delta registrado (incl. delta negativo no C7), hipóteses ordenadas com confiança <100%, teste mínimo menor que a peça mudando uma variável só, correção prevista e registro do caso. QC por script 73/73 contra os 4 critérios de pronto da skill. Ressalva: casos fictícios — o procedimento de diagnóstico foi exercitado e conferido; nenhuma impressora real foi operada nesta VM. Entregável: ~/workspace/skill-testing/diagnostico-de-falhas-test/DIAGNOSES.md
