# SKILL-CC-REF-05 — Automação: princípios e padrões (Apolo)

- **ID:** SKILL-CC-REF-05
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_05_AUTOMACAO — Princípios e padrões (Apolo).md`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a desenhar automações seguras e auditáveis a partir do padrão gatilho → condição → ação, com idempotência, logs por execução, tratamento de erro e aprovação humana (ou limite de segurança) para qualquer ação que saia para fora.

## Quando usar (gatilho)
- Ao automatizar um processo repetitivo em Zapier, Make, n8n ou ferramenta equivalente.
- Ao revisar uma automação existente quanto a duplicações, falhas silenciosas ou credenciais expostas.
- Antes de colocar em produção um fluxo que envia e-mail, mensagem ou pagamento.

## Quando NÃO usar

- Para automação que envia e-mail, mensagem ou pagamento sem aprovação humana ou limite de segurança.
- Com credenciais em texto dentro do fluxo — cofre ou variável de ambiente, sempre.
- Como padrão validado em produção — é rascunho do Apolo (14/11/2026), hipótese ainda não validada num processo real.

## Entradas
- Descrição do processo manual atual.
- Ferramenta de automação escolhida (Zapier, Make, n8n — intercambiáveis; o desenho importa mais).
- Cofre ou variáveis de ambiente para credenciais.
- Dados de teste para validação antes do dado real.

## Saídas
- Automação desenhada e testada com dado de teste, com log por execução, tratamento de erro notificado e credenciais fora do fluxo.

## Procedimento
1. Descrever o processo manual atual em 5 passos antes de automatizar.
2. Desenhar o fluxo como gatilho → condição → ação, lembrando que quanto mais passos, mais pontos de falha.
3. Definir o gatilho e o comportamento quando o dado estiver incompleto.
4. Garantir idempotência: rodar duas vezes não pode duplicar a ação; usar ID único por evento.
5. Exigir aprovação humana ou limite de segurança em toda automação que envia algo para fora (e-mail, mensagem, pagamento).
6. Incluir etapa de erro com notificação.
7. Logar cada execução com data, entrada, saída e erro.
8. Guardar credenciais em cofre ou variável de ambiente, nunca em texto no fluxo.
9. Testar com dado de teste antes do dado real.
10. Revisar o custo mensal das tarefas de automação.

## Ferramentas/permissões
- Zapier, Make ou n8n (documentação oficial de cada uma, citada no item); padrões de idempotência e retry da documentação de APIs de pagamento (ex.: Stripe).

## Limites e riscos
- O item é um RASCUNHO baseado em conhecimento de treino do Apolo (Claude), 14/11/2026, não testado em produção.
- A hipótese "automação com log e aprovação reduz retrabalho" ainda precisa ser validada num processo real.
- Pendências do item: escolher um processo repetitivo do dia a dia como piloto, com métrica de tempo economizado, e criar um modelo de log padrão.

## Critérios de aceite
- Checklist do item completo: processo manual descrito em 5 passos, gatilho e caso de dado incompleto definidos, etapa de erro com notificação, teste com dado de teste feito, credenciais em cofre/variável de ambiente e custo mensal revisado.
- Teste de idempotência: executar o fluxo duas vezes com o mesmo evento não duplica a ação.
- Cada execução gera registro de log com data, entrada, saída e erro.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
