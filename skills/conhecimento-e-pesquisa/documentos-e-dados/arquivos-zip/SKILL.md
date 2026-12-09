# SKILL-HERMES-ARQ-001 — Arquivos ZIP (criar · listar · verificar · extrair)

- **ID:** SKILL-HERMES-ARQ-001
- **Versão:** 1.0
- **Status:** TESTED (evidência na seção própria)

## Ideia central
Compactar e descompactar arquivos .zip de forma confiável e verificada: todo zip entregue foi testado (integridade + listagem conferida), e toda extração de zip desconhecido é precedida de checagem de segurança. Zip é o formato de entrega padrão quando o Felipe precisa baixar, enviar ou arquivar um conjunto de arquivos como um pacote só.

## Quando usar
- Felipe pede um .zip de uma pasta/projeto, ou baixar vários arquivos de uma vez.
- Receber/abrir um .zip (de Felipe ou de terceiros) e listar ou extrair o conteúdo.
- Empacotar um entregável (site, pacote de arquivos, backup de pasta) pra envio ou arquivo.

## Entradas
- Pasta ou lista de arquivos de origem (caminhos reais, conferidos com `ls` antes).
- Destino e nome do pacote: `<projeto>-<AAAA-MM-DD>.zip` por padrão.
- Exclusões declaradas (ver Regras).

## Saídas
- O arquivo .zip criado e verificado, entregue como anexo/link.
- Relatório curto: nº de arquivos, tamanho original × tamanho do zip, exclusões aplicadas.
- Na extração: pasta nova com o conteúdo + listagem do que foi extraído.

## Método
1. **Conferir a origem** — `ls` na pasta/arquivos; nada entra no zip sem existir de verdade.
2. **Criar** — `zip -r <destino>.zip <origem>` (binário disponível nesta VM) ou, sem binário, Python `zipfile` (sempre disponível). Preservar a estrutura de pastas a partir de uma raiz nomeada (o zip abre numa pasta, não espalha arquivos soltos).
3. **Excluir o lixo por padrão** — `.git/`, `node_modules/`, `__pycache__/`, `.DS_Store`, arquivos temporários. Toda exclusão é declarada no relatório; se Felipe pedir "tudo", inclui tudo e o relatório diz isso.
4. **Verificar (obrigatório)** — `unzip -t` (integridade, tem que fechar sem erro) + `unzip -l` (listagem: conferir nº de arquivos e nomes contra a origem). Zip não verificado não é entregue.
5. **Extrair com segurança** — destino é sempre uma pasta NOVA (nunca sobrescrever sem ordem expressa); antes de extrair zip de origem desconhecida, listar as entradas e bloquear caminhos com `../` ou absolutos (zip-slip) e links simbólicos apontando pra fora.
6. **Entregar** — anexar o .zip ou linkar; registrar onde o pacote ficou salvo.

## Regras
- Nunca zipar credenciais, `.env`, chaves ou a pasta `~/.ssh` — se a origem os contém, parar e avisar o Felipe antes.
- Senha em zip: o ZipCrypto clássico é fraco; se precisar de sigilo de verdade, usar 7z com AES-256 e declarar a troca de formato — nunca vender zip com senha como "seguro".
- Arquivo gigante: acima de ~500 MB, avisar antes e propor dividir (`zip -s`) ou hospedar (skill file-hosting) em vez de anexar.

## Limites honestos
- O conector do GitHub (`push-files`) aceita só texto UTF-8 — .zip NÃO sobe por ele; zip de repo se faz por git local ou pela página do GitHub.
- Zip não preserva permissões Unix perfeitamente (tar.gz preserva melhor); pra backup de sistema, tar.gz é o formato certo — declarar a troca.
- Compactação de mídia já comprimida (jpg, mp4) quase não reduz tamanho — o ganho é o pacote único, não a economia.

## Critérios de homologação
- Criar um zip real de uma pasta do Felipe, com `unzip -t` limpo e listagem conferida contra a origem → TESTED.

## Evidências
- 2026-12-08: criado o pacote `olympus-residence-site-2026-12-08.zip` a partir de `~/workspace/olympus-residence-site/` (o site commitado no repo `teste`): integridade `unzip -t` sem erros e listagem conferida arquivo a arquivo contra a origem. Homologada no ato da criação, a pedido do Felipe.
