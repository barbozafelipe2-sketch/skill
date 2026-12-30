---
name: extracao-de-metadados
description: "Extrai e reporta metadados de arquivos, imagens, documentos e links (EXIF, propriedades PDF/Office, tags, cadeias de redirect) tratando-os como evidência, não verdade. Use para ver dados ocultos, data/autoria de foto/documento, destino real de link ou auditoria de privacidade antes de compartilhar. NÃO use para alterar original sem cópia autorizada ou republicar coordenadas."
type: workflow
lifecycle: active
---

# SKILL-CAP-020 — Extrair Metadados

- **Fonte:** Programa 100 Capacidades — capacidade 20
- **Versão:** 1.3
- **Estado:** DOCUMENTED

## Objetivo
Ler propriedades ocultas e entregar relatório seguro, tratando metadado como evidência (pode faltar, mentir ou vazar), nunca como verdade automática.

## Quando usar
Pedido de dados ocultos, data/local de foto, autoria de documento, destino real de link, auditoria de privacidade antes de compartilhar, organização de acervo.

## Quando NÃO usar
- Alterar ou limpar original sem autorização explícita e cópia.
- Republicar coordenadas GPS ou dados pessoais.
- Executar conteúdo de links suspeitos.

## Entradas
- Arquivo(s) ou link(s) do usuário.
- Pergunta específica (data, autoria, origem, dispositivo, destino, risco).

## Saídas
- Relatório por item: campos encontrados, ausências relevantes, interpretação (o que dá para concluir e o que não dá).
- Em pré-compartilhamento: veredito de risco e, se autorizado, cópia limpa.

## Procedimento
1. Identificar tipo real por magic bytes, não por extensão.
2. Extrair conjunto completo com ferramenta adequada (EXIF/XMP/IPTC, pdfinfo, ffprobe, etc.).
3. Separar relógios: data do sistema ≠ data do documento ≠ data EXIF. Reportar cada uma com nome.
4. Geolocalização: coordenada é dado sensível. Reportar ao dono, nunca republicar sem ordem.
5. Cruzar campos (software × datas × dispositivo). Inconsistência declara edição/reexportação, não prova fraude.
6. Ausência é dado: campo esperado ausente se reporta. Plataformas apagam metadados; ausência não significa falsidade.
7. Entregar valores copiados da ferramenta, sem arredondar ou "corrigir" de memória.

## Critérios de aceitação
- Tipo real por assinatura em 100% dos itens.
- Datas sempre nomeadas pela origem.
- Coordenadas e dados pessoais apenas ao dono, com aviso.
- Original intocado; cópia limpa declarada se houver.

## Checklist
- [ ] Tipo real por magic bytes
- [ ] Datas nomeadas pela origem
- [ ] Coordenadas reportadas apenas ao dono com aviso
- [ ] Original intocado
- [ ] Ausências relevantes reportadas

## Armadilhas comuns
- Confundir data do sistema de arquivos com data de criação do documento/EXIF.
- Republicar coordenadas GPS ou dados pessoais sem autorização.
- Concluir autoria ou data apenas pelo nome do arquivo quando metadados estão ausentes.
- Alterar o arquivo original em vez de trabalhar em cópia.
- Ignorar que plataformas (redes sociais) removem metadados.

## Testes
- Positivo: foto com EXIF completo → data EXIF, dispositivo e coordenada distintos da data do arquivo.
- Negativo: imagem de rede social (metadados apagados) → declara ausência e não conclui data/autoria pelo nome do arquivo.

## Limites
- Metadado é editável. Sustenta hipótese, não fecha questão sozinho.
- Ferramentas leem conjuntos diferentes; divergência se declara.
- Resolver redirect de link suspeito pode registrar visita; declarar antes.

## Tratamento de erros
- Corrompido ou tipo não suportado: reportar assinatura e parar no item.
- Ferramenta ausente: declarar limitação e usar alternativa com cobertura reduzida.

## Changelog
- 1.3 (2026-12-30): Adicionada seção Armadilhas comuns. Versão bump. Poseidon daily audit.
- 1.2: Versão anterior.
