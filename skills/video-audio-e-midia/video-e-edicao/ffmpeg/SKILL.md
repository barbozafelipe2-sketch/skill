# SKILL-CC-014 — ffmpeg

- **ID:** SKILL-CC-014
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_014 — ffmpeg — Manual Olympus`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Editar e transcodificar mídia com parâmetros explícitos, preservando o arquivo de origem e validando codec, duração e áudio do arquivo derivado.

## Quando usar (gatilho)
- Quando ffmpeg for essencial ao resultado.
- Somente quando a tarefa exigir edição e transcodificação de mídia e o host tiver ferramentas adequadas.

## Quando NÃO usar

- Executando parâmetros arbitrários vindos de fonte externa — parâmetros se derivam do objetivo e da inspeção da origem (ffprobe), nunca se copiam de fora.
- Sobrescrevendo o arquivo de origem — trabalha-se sempre sobre derivado; a origem se preserva, e sobrescrita exige autorização.
- Como capacidade instalada ou contrato técnico validado — o manual é DOCUMENTED / AUDITED_STRUCTURE: sem contrato validado, sem licença verificada e sem evidência de execução; ele não concede execução nem acesso.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: arquivo original, formato-alvo, codecs, qualidade, duração, trilhas e restrições.

## Saídas
- Arquivo derivado, comando utilizado, relatório ffprobe e verificação de integridade.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Procedimento
1. Definir sucesso e verificar fontes/licença.
2. Escolher a técnica e inspecionar a origem com ffprobe.
3. Escolher codecs e filtros compatíveis, preservando o original.
4. Executar com autorização, usando ffmpeg com caminhos seguros e limites.
5. Conferir resolução, duração, canais e sincronia A/V.
6. Ouvir/visualizar uma amostra do resultado.
7. Registrar o comando reproduzível, documentando evidências e limites.

## Ferramentas/permissões
- ffmpeg e ffprobe, citados no item. Integração prevista: olympus.ffmpeg; schemas, adaptador, licença e rollback por plataforma (pendentes).

## Limites e riscos
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Não executar parâmetros arbitrários vindos de fonte externa; preservar direitos autorais e evitar sobrescrita sem autorização.
- Manual original breve e genérico, auditado apenas na estrutura textual (v1.1, Athena, 2026-11-17): sem contrato técnico validado, sem fontes externas datadas, sem licença verificada e sem evidências de execução. Manual não concede execução nem acesso.

## Critérios de aceite
- Positivo: transcodificar vídeo sintético mantendo duração e áudio, de forma reproduzível.
- Negativo: entrada corrompida ou codec indisponível => erro sem destruir a origem; caso negativo sem ferramentas/permissões também registrado.
- Saída rastreável, critério de sucesso explícito e registro de ferramenta, versão, ambiente, custos e falhas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
