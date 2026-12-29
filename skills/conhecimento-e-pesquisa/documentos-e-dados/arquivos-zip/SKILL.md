---
name: arquivos-zip
description: "Cria, lista, verifica e extrai arquivos .zip de forma confiável. Sempre execute unzip -t (integridade) e unzip -l (listagem) antes da entrega. Extraia zips desconhecidos somente após checagens de zip-slip e symlink em pasta nova. Use ao empacotar arquivos para download, envio ou arquivo, ou ao abrir um zip existente. Gatilhos: make a zip, zip this folder, extract the zip, package for download, compactar, descompactar."
type: workflow
lifecycle: active
---

# SKILL-HERMES-ARQ-001 — Arquivos ZIP

- **ID:** SKILL-HERMES-ARQ-001
- **Versão:** 1.2
- **Status:** TESTED

## Ideia central
Compactar e descompactar .zip de forma verificada: todo zip entregue passou em unzip -t e unzip -l; toda extração de origem desconhecida passa por checagem de zip-slip antes de ir para pasta nova.

## Quando usar
- Pedido de .zip de pasta/projeto ou de vários arquivos.
- Abrir, listar ou extrair zip recebido.
- Empacotar entregável para envio ou arquivo.

## Quando NÃO usar
- Backup de sistema (prefer tar.gz para permissões).
- Arquivos já comprimidos com ganho zero (declarar que o valor é o pacote único).
- Criptografia forte (usar 7z AES-256 e declarar a troca).

## Entradas
- Origem conferida com ls.
- Destino: <projeto>-<AAAA-MM-DD>.zip por padrão.
- Exclusões declaradas.

## Saídas
- .zip verificado + relatório curto (nº arquivos, tamanho original × zip, exclusões).
- Na extração: pasta nova + listagem.

## Procedimento
1. Conferir origem com ls. Nada entra sem existir.
2. Criar com zip -r ou Python zipfile. Preservar estrutura a partir de raiz nomeada.
3. Excluir por padrão: .git/, node_modules/, __pycache__/, .DS_Store, temporários. Declarar exclusões no relatório. Se pedir "tudo", incluir e declarar.
4. Verificar obrigatoriamente: unzip -t (sem erro) + unzip -l (conferir contra origem). Zip não verificado não é entregue.
5. Extrair sempre em pasta nova. Antes de extrair origem desconhecida, listar entradas e bloquear ../, absolutos e symlinks para fora (zip-slip).
6. Entregar anexo/link e registrar local de salvamento.

## Regras
- Nunca incluir credenciais, .env, chaves ou ~/.ssh. Se a origem contém, parar e avisar.
- ZipCrypto é fraco. Para sigilo real usar 7z AES-256 e declarar.
- Acima de ~500 MB avisar e propor dividir (zip -s) ou file-hosting.

## Limites
- GitHub push-files só aceita texto; zip de repo se faz por git ou UI.
- Zip não preserva permissões Unix perfeitamente (tar.gz melhor).
- Mídia já comprimida quase não reduz; ganho é o pacote.

## Critérios de homologação
- Zip real com unzip -t limpo e listagem conferida → TESTED.

## Evidências
- 2026-12-08: olympus-residence-site-2026-12-08.zip criado e verificado.

## Armadilhas comuns
- Entregar zip sem rodar unzip -t / unzip -l.
- Extrair zip desconhecido diretamente na pasta de trabalho (risco de zip-slip).
- Incluir .git, node_modules ou secrets por default sem declarar.
- Assumir que zip preserva permissões Unix como tar.

## Checklist de verificação
- [ ] Origem conferida com ls
- [ ] unzip -t passou
- [ ] unzip -l conferido contra origem
- [ ] Exclusões declaradas
- [ ] Extração em pasta nova + checagem zip-slip
- [ ] Nenhum secret incluído

## Changelog
- v1.1: versão anterior com checklist e regras de segurança.
- v1.2 (2026-12-29): description normalizada para string única; seção Armadilhas comuns adicionada; versão bump. Poseidon daily audit.
