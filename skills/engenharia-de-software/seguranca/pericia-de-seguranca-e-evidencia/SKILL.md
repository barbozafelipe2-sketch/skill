# SKILL-HERMES-SEC-001 — Perícia de Segurança e Evidência (links · arquivos · vazamentos · provas)

- **ID:** SKILL-HERMES-SEC-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** TESTED (homologada em 2026-12-09 pelo programa horário de testes — perícia real Etapa 1 executada com evidência registrada; ver seção de evidências no fim deste arquivo)
- **Fonte:** seleção de 7 serviços gratuitos da lista citada, cruzados com os riscos reais do Olympus (alerta de recuperação de conta Google de 2026-12-03, segredos expostos apontados pelo Aikido, instalação de skills/repos de terceiros, claims de criadores do Radar).

## Propósito
Antes de confiar num link, arquivo, repositório, skill de terceiro, claim de criador ou serviço, rodar uma **triagem curta e evidenciada** com ferramentas públicas gratuitas — e, quando uma conta ou página importar, **congelar a prova** antes que ela mude ou suma. A skill responde uma pergunta só: *isso é seguro/confiável o bastante pro próximo passo, e qual é a evidência?*

## Quando usar (gatilho)
- Arquivo, anexo, instalador ou pacote recebido/baixado de fonte não verificada.
- Link suspeito (encurtado, de e-mail estranho, de comentário/DM, de página imitando serviço conhecido).
- Skill, repo ou ferramenta de terceiro candidata a entrar no Olympus (complementa o SkillSpector, que é scan estático de código).
- E-mail/conta do Felipe citada em alerta de segurança, login estranho ou recuperação de conta.
- Claim público que vai virar decisão, post ou dinheiro (Radar de Criadores, ofertas, "provas" de terceiros) — congelar a página antes de agir.
- Imagem do Felipe (capa, arte, foto de produto) possivelmente usada por terceiros.
- Serviço "fora do ar" durante uma operação — separar queda real de bloqueio local.

## Quando NÃO usar
- Como antivírus ou auditoria profunda: isto é triagem, não forense. Incidente confirmado (conta invadida, malware ativo) pede resposta a incidente, não esta skill.
- Pra investigar pessoas: nada de dossiê, doxxing ou busca de dados pessoais de terceiros.
- Com senhas: nunca digitar senha real em site de checagem (nem no campo de senhas do HIBP) sem ordem expressa do Felipe — a checagem padrão é por e-mail/username público.
- Com arquivo privado do Felipe: subir arquivo pro VirusTotal o expõe publicamente — só com aprovação dele, caso a caso. Sem aprovação, checar só o hash quando já existir no banco, ou a URL de origem.

## Ferramentas e permissões
- **virustotal.com** — reputação de URL, domínio, IP e arquivo (hash primeiro; upload só com aprovação). Leitura pública; sem conta pra consultas básicas.
- **haveibeenpwned.com** — checagem de e-mail/username em vazamentos conhecidos. Só consulta; nunca senha por padrão.
- **archive.ph (archive.today)** — snapshot público e datado de uma página. Criar snapshot é ato público e irreversível: só de página já pública e com relação clara com a tarefa.
- **archive.org (Wayback Machine)** — versões antigas de sites e páginas; leitura.
- **tineye.com** — busca reversa de imagem: onde uma imagem aparece na web. Subir imagem do Felipe só com aprovação (mesma regra do VirusTotal).
- **downdetector.com** — status coletivo de serviços (queda real × problema local). Leitura.
- **accountkiller.com** — instruções de encerramento de contas/trials por serviço. Só leitura de instruções; encerrar conta é ato do Felipe ou exige aprovação dele.
- **Permissões:** a skill só consulta e arquiva páginas públicas. Não faz login em nome do Felipe em nenhum desses serviços, não paga plano, não encerra conta, não apaga nada.

## Entradas
- **Objeto da perícia:** URL, arquivo (ou hash), e-mail/username, página/claim, imagem ou serviço — um por perícia.
- **Contexto:** de onde veio (quem mandou, onde apareceu) e qual decisão depende do resultado.
- **Aprovações prévias, quando aplicável:** upload de arquivo/imagem privado; snapshot de página sensível.

## Saídas
- **Veredito em uma linha:** `SEGURO` / `CAUTELA` / `NÃO USAR` / `NÃO VERIFICÁVEL` — com o motivo em uma frase.
- **Evidência:** links dos resultados (VirusTotal, HIBP, snapshot, TinEye, Downdetector) e a data/hora da checagem (fuso America/New_York).
- **O que foi checado × o que ficou sem checar** — lacuna declarada, nunca escondida.
- **Próximo passo recomendado** (usar, descartar, escalar pro Felipe, repetir depois).

## Procedimento
### Etapa 0 — Classificar o objeto
Identificar o tipo (link/arquivo, conta, claim/página, imagem, serviço) e a decisão que depende dele. Objeto fora dos tipos = declarar e parar.

### Etapa 1 — Link ou arquivo
1. Expandir URL encurtada e registrar o destino real (domínio final).
2. VirusTotal: consultar a URL/domínio; pro arquivo, consultar o **hash** primeiro. Upload só com aprovação do Felipe registrada.
3. Sinais de alerta: domínio recém-criado ou imitando marca, detecções múltiplas, redirecionamentos em cadeia, arquivo com hash desconhecido e origem fraca.
4. Cruzar com o contexto: quem mandou × o que o link promete. Urgência/dinheiro/código de verificação no texto = tratar como phishing até prova contrária.

### Etapa 2 — Conta / e-mail
1. HIBP: consultar o e-mail/username; registrar em quais vazamentos aparece (nome do serviço, ano) — sem prometer o que o vazamento continha além do que a fonte declara.
2. Se houver alerta de login/recuperação recente: registrar data/hora e origem declarada do alerta e perguntar ao Felipe se foi ele **antes** de concluir qualquer coisa.
3. Recomendação padrão quando há vazamento + alerta: trocar a senha pelo fluxo oficial do serviço e revisar sessões ativas — execução é do Felipe ou com aprovação dele.

### Etapa 3 — Claim / página (congelar a prova)
1. archive.ph: criar ou localizar snapshot da página pública; registrar a URL do snapshot e a data.
2. Wayback: checar se há versões anteriores relevantes (o que a página dizia antes).
3. Guardar junto: autor, data da publicação e o trecho exato do claim — o snapshot é a prova, o resumo não.

### Etapa 4 — Imagem
1. TinEye: busca reversa (upload só com aprovação, se a imagem for do Felipe e não pública).
2. Registrar os domínios onde a imagem aparece e separar uso legítimo (repost com crédito) de uso indevido (venda, golpe, conta falsa).

### Etapa 5 — Serviço fora do ar
1. Downdetector: pico de relatos no serviço = queda real provável; sem pico = suspeitar de problema local/bloqueio.
2. Registrar o horário do pico e não repetir a operação às cegas enquanto a queda estiver ativa.

### Etapa 6 — Encerramento de conta/trial (quando a perícia terminar em "sair")
1. AccountKiller: localizar as instruções do serviço específico e registrar o caminho (direto, por suporte, impossível sem contato).
2. Encerrar é ato irreversível: executar só com aprovação do Felipe.

### Etapa 7 — Veredito e registro
Montar a saída no formato padrão (veredito, evidência, lacunas, próximo passo). Perícia que vira decisão do Olympus ganha registro na memória do dia ou no CONTINUAR.md do programa envolvido.

## Travas de segurança (invioláveis)
- **Nenhuma senha** em campo de checagem sem ordem expressa do Felipe.
- **Nenhum upload** de arquivo/imagem privado sem aprovação caso a caso (VirusTotal e TinEye tornam o material consultável por terceiros).
- **Nenhum snapshot** de página privada ou atrás de login — só página pública.
- **Nenhuma conclusão além da fonte:** "0 detecções" não é "seguro", é "nenhum motor detectou"; "não está no HIBP" não é "nunca vazou".
- **Fontes piratas fora:** LibGen, Sci-Hub, Anna's Archive e similares, embora apareçam em listas de "sites úteis", não entram em nenhum procedimento do Olympus.

## Checklist da perícia
- [ ] Objeto classificado e decisão dependente declarada
- [ ] Destino real do link registrado (sem encurtador)
- [ ] Consulta feita na ferramenta certa pro tipo de objeto
- [ ] Aprovações obtidas antes de qualquer upload/snapshot sensível
- [ ] Evidência linkada com data/hora
- [ ] Lacunas declaradas (o que não deu pra checar e por quê)
- [ ] Veredito em uma linha + próximo passo

## Critérios de aceite
- Toda perícia termina com veredito no formato padrão e pelo menos um link de evidência (ou a declaração explícita de por que não há).
- Nenhuma trava de segurança violada.
- Nenhuma afirmação além do que a fonte consultada sustenta.

## Limites
- Ferramentas gratuitas têm cotas e atrasos: o banco do HIBP e do VirusTotal não é instantâneo nem completo — resultado negativo é ausência de registro, não garantia.
- Snapshot congela o que a página mostrava ao robô do archive.ph; conteúdo atrás de interação/login pode ficar fora.
- TinEye não cobre redes sociais fechadas; ausência de resultado não prova uso exclusivo.
- A skill decide **triagem**, não mérito: um criador pode passar na perícia e ainda assim vender um funil (isso é trabalho do Radar/filtro de 3 perguntas).

## Teste de homologação
Primeira perícia real pedida pelo Felipe (um link, arquivo, conta ou claim concreto) executada por estas etapas, com veredito entregue e evidência linkada. Passando, a skill sobe pra TESTED com o registro da evidência; falhando, o ajuste entra no changelog antes de qualquer promoção.

## Fontes (verificadas no post e no uso público conhecido, 2026-12-04)
- Lista de origem: "50 sites úteis" — post de @linojpx (Lino Yt) no Threads, 2026-12-03, carrossel creditado a @dicascomluciano; itens usados: #5 archive.org, #23 haveibeenpwned, #24 virustotal, #27 archive.ph, #28 accountkiller, #45 downdetector, #46 tineye.
- Natureza de cada serviço conforme sua página pública oficial (consulta gratuita, sem login pra uso básico).

## Changelog
- **v1.0 (2026-12-04):** criação da skill (proposta do Hermes a partir da lista dos 50 sites, aprovada pelo Felipe com "Cria essa agora"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** homologação TESTED pelo programa horário (ver evidências abaixo). Sem mudança de procedimento.

## Evidências de homologação
- **2026-12-09 — TESTED:** perícia real Etapa 1 (link/arquivo) sobre o arquivo de teste oficial EICAR (`https://secure.eicar.org/eicar.com.txt`): destino real sem redirects (200, 68 bytes, HSTS), hash primeiro sem upload — SHA-256/MD5/SHA-1 idênticos aos valores-padrão publicados —, VirusTotal por hash 65/67 sinalizando com rótulo `EICAR-Test-File` lido corretamente como assinatura de teste (não malware), snapshot Wayback de 2026-12-07 localizado, veredito CAUTELA em uma linha com lacunas e próximo passo; checklist 7/7, QC por script 14/14, nenhuma trava violada. Entregável: `~/workspace/skill-testing/pericia-test/PERICIA.md`; relatório: `~/workspace/skill-testing/pericia-test/REPORT.md`. Limite: Etapas 2/4/5/6 não exercitadas (não aplicáveis ao objeto / dependem de insumos do Felipe); Etapa 3 exercitada só como localização de snapshot existente.
