# SKILL-HERMES-3D-010 — Diagnóstico de Falhas de Impressão 3D

- **ID:** SKILL-HERMES-3D-010
- **Fonte:** Proposta Athena nº 30 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Identificar a causa de uma impressão falhada ou defeituosa — FDM ou resina — a partir do sintoma visível (foto/descrição), separando causa de **geometria** (volte à SKILL-HERMES-3D-004), de **preparação** (005/006) e de **máquina/material**, e prescrever um teste de uma variável por vez que confirma a causa antes da próxima peça longa.

## Quando usar (gatilho)
- A impressão parou, descolou, deformou ou saiu com defeito visível.
- O mesmo defeito se repete e as tentativas aleatórias não resolveram.
- Antes de reimprimir a peça longa: diagnosticar primeiro, testar pequeno depois.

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
