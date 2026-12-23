---
name: extracao-de-metadados
description: "Extrai e reporta metadados de arquivos, imagens, documentos e links (EXIF, propriedades PDF/Office, tags, cadeias de redirect) tratando-os como evidência, não verdade. Use para ver dados ocultos, data/autoria de foto/documento, destino real de link ou auditoria de privacidade antes de compartilhar. NÃO use para alterar original sem cópia autorizada ou republicar coordenadas."
---

# SKILL-CAP-020 — Extrair Metadados de Arquivos, Imagens e Links

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 20, sem cobertura prévia no catálogo (635) nem nas instaladas (349)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.1 · **Estado:** DOCUMENTED (nasce documentada; homologação só com uso real)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap20-extracao-de-metadados.json`

## Objetivo
Ler as propriedades ocultas de arquivos, imagens, documentos e links — EXIF de fotos, propriedades de PDFs e documentos Office, tags de áudio/vídeo, cabeçalhos e destinos de links — e entregar um relatório de metadados útil e seguro, tratando metadado como evidência (que pode faltar, mentir ou vazar privacidade), nunca como verdade automática.

## Quando usar
- Pedido de "ver os dados ocultos", "quando/onde essa foto foi tirada", "quem criou este documento", "pra onde esse link realmente vai", auditoria de privacidade antes de compartilhar um arquivo, ou organização de acervo por data/autor/dispositivo.

## Quando NÃO usar
- Para alterar ou limpar o arquivo original sem autorização explícita e cópia.
- Para republicar coordenadas GPS ou dados pessoais em entregas compartilhadas.
- Para executar conteúdo de links suspeitos.

## Entradas
- Arquivo(s) local(is) ou link(s) fornecidos pelo usuário.
- A pergunta: o que se quer saber (data, autoria, origem, dispositivo, destino real, risco de privacidade).

## Saídas
- Relatório de metadados por item: campos encontrados com valores, campos ausentes relevantes e interpretação (o que dá pra concluir e o que NÃO dá).
- Quando o pedido é pré-compartilhamento: veredito de risco (o que o arquivo revela) e, se autorizado, a cópia limpa com os metadados removidos.

## Ferramentas e permissões
- Ferramentas locais de leitura: exiftool ou equivalente, ffprobe (áudio/vídeo), pdfinfo/inspeção de propriedades, `stat`/propriedades do sistema de arquivos.
- Links: inspeção de cabeçalhos e da cadeia de redirecionamentos SEM executar conteúdo perigoso; encurtadores são resolvidos até o destino final e o destino é reportado antes de qualquer visita.
- Leitura por padrão: esta skill não altera o arquivo original. Remoção de metadados só em CÓPIA e só com a palavra do dono.

## Procedimento
1. **Identificar o tipo real do arquivo** pela assinatura (magic bytes), não pela extensão — extensão é um rótulo, não um fato.
2. **Extrair o conjunto completo** de metadados com a ferramenta adequada ao tipo (imagem: EXIF/XMP/IPTC; PDF/Office: título, autor, software, datas internas; áudio/vídeo: tags e codec; link: cabeçalhos + cadeia de redirects).
3. **Separar os relógios:** data do arquivo no sistema ≠ data interna do documento ≠ data EXIF da foto. Reportar cada uma com seu nome — fundir as três é o erro clássico de metadado.
4. **Geolocalização com cuidado:** coordenada EXIF é dado pessoal sensível; reportar ao dono, nunca republicar nem embutir em entrega compartilhada sem ordem explícita.
5. **Consistência:** cruzar os campos entre si (software × datas × dispositivo). Inconsistência não prova fraude — prova que o arquivo foi editado/reexportado, e é isso que se declara.
6. **Ausência também é dado:** campo esperado e ausente (ex.: foto sem EXIF) se reporta como ausente — plataformas costumam apagar metadados, e ausência não significa que a foto é falsa.
7. **Entregar** o relatório com valores copiados da ferramenta, sem arredondar coordenada nem "corrigir" data de memória.

## Critérios de aceitação
- Tipo real verificado por assinatura em 100% dos itens.
- Datas sempre nomeadas pela origem (sistema, documento, EXIF) — nenhuma data sem sobrenome.
- Coordenadas e dados pessoais presentes no relatório apenas pro dono, com aviso de sensibilidade.
- Arquivo original intocado; qualquer cópia limpa é declarada como cópia.

## Checklist de verificação
- [ ] Tipo real identificado por magic bytes (não só extensão)
- [ ] Datas nomeadas pela origem (sistema / documento / EXIF)
- [ ] Coordenadas reportadas apenas ao dono com aviso de sensibilidade
- [ ] Arquivo original intocado; cópia limpa declarada se houver
- [ ] Ausências relevantes reportadas explicitamente

## Testes
- **Positivo:** foto de celular com EXIF completo → relatório traz data EXIF, dispositivo e coordenada, distintos da data do arquivo no disco.
- **Negativo:** imagem baixada de rede social (metadados apagados pela plataforma) → o relatório declara a ausência e NÃO conclui data/autoria a partir do nome do arquivo.

## Limites e riscos
- Metadado é editável: qualquer campo pode ter sido alterado; metadado sustenta hipótese e corrobora outras evidências, não fecha questão sozinho.
- Ferramentas diferentes leem conjuntos diferentes de campos; divergência entre ferramentas se declara, não se escolhe a mais conveniente.
- Links: resolver redirecionamento pode registrar a visita no destino; pra link suspeito, declarar isso antes de resolver.

## Tratamento de erros
- Arquivo corrompido ou tipo não suportado → reportar o que a assinatura mostra e parar naquele item, sem adivinhar o resto.
- Ferramenta ausente no ambiente → declarar a limitação e usar a alternativa disponível (propriedades do sistema) com cobertura reduzida declarada.

## Evidências de execução
Nenhuma ainda — item DOCUMENTED. A primeira execução real (com saída conferida) é o teste de homologação.
