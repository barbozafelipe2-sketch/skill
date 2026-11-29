# SKILL-CC-050 — youtube-retention-analysis

- **ID:** SKILL-CC-050
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_050 — youtube-retention-analysis — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Interpretar curvas de retenção de vídeos do YouTube, localizar e diagnosticar quedas de audiência ao longo do vídeo e propor experimentos de ritmo e estrutura com guardrails.

## Quando usar (gatilho)
- Quando a tarefa requerer análise de retenção no YouTube e houver acesso às ferramentas/dados necessários.
- Quando youtube-retention-analysis for essencial ao resultado pretendido.

## Quando NÃO usar
- Quando não houver curva de retenção disponível — sem ela, não inventar diagnóstico.
- Para afirmar a causa comprovada de uma queda — quedas são hipóteses, não causalidade estabelecida.
- Para comparar vídeos de durações diferentes sem normalização.

## Entradas
- Curvas de retenção dos vídeos
- Duração dos vídeos
- Origem do tráfego
- Dados de audiência
- Vídeos comparáveis

## Saídas
- Diagnóstico temporal das quedas (com timestamps)
- Hipóteses testáveis e experimentos propostos de ritmo e estrutura

## Procedimento
1. Definir o que conta como sucesso da análise e verificar fontes e licenças aplicáveis.
2. Verificar a qualidade dos dados e o tamanho da amostra.
3. Alinhar as quedas da curva com os trechos correspondentes do vídeo.
4. Segmentar por origem de tráfego e por espectadores novos/recorrentes.
5. Distinguir problemas de abertura, de ritmo e de mismatch de expectativa (título/thumbnail vs. conteúdo).
6. Formular hipóteses sobre as quedas e propor testes/experimentos com guardrails.
7. Documentar evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. O manual não concede ferramentas nem publicação automática.

## Limites e riscos
- Não interpretar quedas como causa comprovada — são hipóteses, não causalidade estabelecida.
- Não comparar vídeos de durações diferentes sem normalização.
- Sem curva de retenção disponível, não inventar diagnóstico.
- Manual original com método genérico; o adendo de auditoria (Athena, 2026-11-17, v1.1) registra: sem contrato técnico validado, fontes externas datadas e licença não verificada; status DOCUMENTED / AUDITED_STRUCTURE — não testado, não certificado, não instalado.
- Pendências do item: auditoria de fontes/licenças, JSON Schemas de entrada/saída, adaptador real por plataforma, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critérios de aceite
- Caso positivo: queda identificada com timestamp e hipótese testável associada.
- Caso negativo: curva ausente ⇒ nenhum diagnóstico produzido.
- Qualidade: rastreabilidade, dados e datas identificados, métricas corretamente definidas, revisão de direitos e consentimento, evidência das ações e limitações declaradas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
