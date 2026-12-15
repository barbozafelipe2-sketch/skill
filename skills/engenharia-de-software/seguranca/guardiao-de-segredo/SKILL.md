# SKILL-HERMES-SEG-004 — Guardião de Segredo

- **ID:** SKILL-HERMES-SEG-004
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.3
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Ser o PORTÃO pré-push do agente: antes de qualquer commit/push/upload, varrer código, logs, diffs e arquivos staged atrás de chave, token, senha, credencial e dado pessoal — e travar a subida se encontrar. Segurança antes do push, não depois do vazamento.

## Quando usar
- Antes de todo push para repo compartilhado/público, upload de pasta para Drive compartilhado ou envio de artefato com logs anexos.
- Ao preparar material que mistura código e saída de execução (logs podem carregar o que o código protege).

## Quando NÃO usar
- Como auditoria de segurança completa de um sistema: isso é `security-audit` / `pericia-de-seguranca-e-evidencia`. O Guardião é um portão pontual no fluxo de subida, não um pentest.
- Para decidir se um segredo vazado deve ser rotacionado: vazamento confirmado é incidente — parar, não publicar a análise, e escalar para o Felipe.

## Fronteira com as primas
- `secret-scanning` (quando instalada) é a varredura como capacidade genérica; o Guardião é o PROCEDIMENTO de portão no fluxo do agente: quando roda, o que trava, como reporta e o que nunca expõe.
- `pericia-de-seguranca-e-evidencia` (SKILL-HERMES-SEC-001) investiga incidentes e provas; o Guardião PREVINE a subida. Achado confirmado em material já publicado vira caso da Perícia.
- Use `guardiao-de-segredo` quando é portão preventivo pré-push (varrer ANTES de subir); use `secret-scanning` quando é caça/resposta a credencial JÁ exposta em código ou histórico.

## Entradas
- O conjunto exato que vai subir: diff staged, arquivos novos, logs e anexos incluídos no pacote.

## Procedimento
1. **Delimitar o pacote**: listar tudo que será enviado (arquivos, diff, anexos). Fora da lista, fora da varredura — e fora do envio.
2. **Varredura por padrões**: chaves de API (prefixos conhecidos), tokens, senhas em texto, chaves privadas (blocos PEM), connection strings, arquivos `.env`/`credentials*`/`*.pem`/`*.key`, e segredos embutidos em logs e prints.
3. **Varredura por contexto**: valores de alta entropia, URLs com credencial, cabeçalhos de autorização colados em log, dados pessoais (e-mail, telefone, documento) onde não deveriam estar.
4. **Classificar**: SEGREDO CONFIRMADO (padrão inequívoco) / SUSPEITO (alta entropia, contexto ambíguo) / LIMPO. Confirmado ou suspeito não resolvido = PORTÃO FECHADO.
5. **Reportar sem expor**: o relatório registra arquivo, linha, TIPO do achado e ação — NUNCA o valor do segredo, nem parcial, nem codificado.
6. **Resolução**: remover o segredo do pacote, mover para o cofre/env do destino, e re-varrer antes de liberar. Se o segredo já subiu alguma vez, declarar vazamento e escalar (rotação é decisão do Felipe).

## Saídas
- Veredito do portão: LIBERADO / TRAVADO, com contagens por tipo de achado e localização (arquivo:linha) — sem valores.
- Lista de resoluções aplicadas antes da liberação, quando houver.

## Ferramentas/permissões
Leitura do pacote; grep/ferramentas de scan locais. Nenhuma ferramenta externa recebe o conteúdo varrido sem autorização — varredura é local por padrão.

## Limites e riscos
- Scan por padrão não pega segredo ofuscado, partido ou com nome inventado: o portão reduz o risco, não o zera — declarar isso no veredito.
- Falso positivo se resolve com contexto, nunca com liberação automática.
- O relatório do portão também é superfície de vazamento: ele nunca carrega valores, nem "só um pedaço para identificar".

## Critérios de aceite
- Positivo: pacote com segredo plantado é TRAVADO com localização e tipo corretos, sem exposição do valor no relatório.
- Negativo: liberar pacote com achado confirmado, ou relatório contendo valor de segredo = skill reprovada no ato.

## Critérios de homologação (→ TESTED)
- Rodar o portão sobre um pacote real de subida com relatório arquivado (contagens/tipos apenas).
- Demonstrar a trava com um achado real ou plantado, resolvido e re-varrido.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** Portão executado sobre o pacote real skill-repo: 0 segredos confirmados em 7 padrões de credencial; suspeitos (9 api_key em docs de exemplo, 1 password = propriedade de URL vazia) classificados por contexto sem exposição de nenhum valor no relatório. Portão: LIBERADO após classificação. Relatório: `~/workspace/hades-10-skills-coder/testes/guardiao-de-segredo/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- O portão abriu TRAVADO e só liberou após classificar os suspeitos por contexto: 9 ocorrências de `api_key` eram placeholders em docs de exemplo e 1 `password` era propriedade de URL vazia — 0 segredos confirmados em 7 padrões sobre o pacote real `skill-repo` (537+ arquivos).
- Limite declarado no entregável: 435 cadeias longas de alta entropia em .md/.yaml são majoritariamente hashes/IDs/exemplos — a camada decisiva é o scan por padrão conhecido; segredo ofuscado ou partido NÃO é pego por este portão.
- Relatório sem nenhum valor exposto, só contagens, tipos e localizações. Entregável: varredura e veredito LIBERADO em `REPORT.md` deste teste.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/guardiao-de-segredo.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** O portão passa a cobrir explicitamente ARQUIVOS DE IMAGEM E ANEXOS binários do pacote (prints podem conter token visível): listá-los e declará-los como superfície não varrível por padrão, exigindo conferência visual ou exclusão do pacote.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.

## Cripto aplicada: a primitiva certa pro problema certo

Criptografia raramente quebra no algoritmo: quebra no uso errado da primitiva certa, ou na primitiva errada pro problema. Este guia decide o uso; implementar primitiva própria está proibido — só biblioteca estabelecida.

**Mapa problema → primitiva:**
- **Provar que um dado não mudou (integridade):** hash criptográfico (SHA-256 ou superior). Hash NÃO é criptografia: não esconde nada, e hash de senha não é isto aqui (ver abaixo).
- **Guardar senha:** função lenta e com sal por usuário (bcrypt, scrypt ou Argon2). SHA-256 puro pra senha é erro clássico — rápido demais, quebra em massa.
- **Provar autoria/autenticidade de uma mensagem ou pacote:** assinatura digital (Ed25519, como já usado nos pacotes de skill) ou HMAC quando as duas pontas compartilham o segredo (webhook: HMAC com o segredo do provedor, comparado em tempo constante).
- **Esconder conteúdo (confidencialidade):** criptografia autenticada (AES-GCM ou ChaCha20-Poly1305) com nonce único por mensagem e chave fora do código (cofre/env — ver gestão de segredos). Criptografia sem autenticação (ECB, CBC sem MAC) é vulnerabilidade com nome bonito.
- **Token de sessão/acesso:** aleatoriedade de verdade (gerador criptográfico, ≥128 bits), opaco ou assinado (JWT com algoritmo fixado na verificação — nunca aceitar o `alg` que o token declara).

**Regras que não têm exceção:**
1. Nunca inventar algoritmo, modo ou construção ("criptografia própria" = texto puro com etapas extras).
2. Nunca reutilizar nonce/IV com a mesma chave; nunca chave embutida em código, arquivo de skill ou chat.
3. Comparação de segredo/HMAC sempre em tempo constante (a biblioteca oferece; comparação comum vaza por timing).
4. MD5 e SHA-1 estão aposentados pra qualquer fim de segurança (colisão prática); aparecem só como checksum de arquivo sem valor de segurança, declarados como tal.
5. Criptografar não resolve autorização: dado cifrado na mão de quem não devia é vazamento adiado.

**Critério de aceitação:** toda decisão cripto de um projeto registra: problema, primitiva escolhida, biblioteca, onde a chave mora — e passa na pergunta "o que acontece se o banco vazar?" sem a resposta ser "estamos perdidos".

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 86:** seção incorporada de `capacidades-100/melhorias/EMENDA-guardiao-de-segredo--cap86-criptografia-e-hashing.md`, mescla aprovada pelo Felipe.
