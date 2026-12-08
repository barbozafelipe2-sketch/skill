# Anúncios em Vídeo — SKILL-HERMES-VID-003

- **Status:** DOCUMENTED (criada em 2026-12-08 a pedido do Felipe; homologação no primeiro uso real)
- **Versão:** 1.1 (auditoria 2026-12-08 — adicionadas as seções Saídas e Evidências e a fronteira com a SL-055; método inalterado)
- **Ideia central:** anúncio em vídeo curto que vende UMA coisa só: **gancho nos primeiros 2 segundos, uma mensagem, um CTA** — com roteiro e claims aprovados pelo Felipe antes de renderizar. Uso principal: anúncios do Hercules Hub (Google Ads e sociais).

## Quando usar

Felipe pede um anúncio em vídeo, criativo pago, ou variação de anúncio pra um produto dele. (Vídeo com avatar apresentando o produto usa também a SKILL-HERMES-VID-002; clipe cinematográfico puro, a VID-001.)

## Entradas

- Produto/oferta e a ação desejada (instalar, assinar, clicar).
- Plataforma e formato: **9:16** (vertical, feed/Stories/Shorts), **1:1** (feed quadrado), **16:9** (YouTube/Google Ads horizontal). Sem formato definido, perguntar ou entregar o vertical primeiro.
- Duração alvo da plataforma (ex.: Google Ads ~10 s).

## Saídas

- Vídeo(s) de anúncio nos formatos pedidos (9:16 / 1:1 / 16:9) com a mesma mensagem e o mesmo CTA + thumbnail em JPG; correções com nome de arquivo novo.
- Na entrega: desvios não corrigidos nomeados e a separação pedido × produção × verificação.

## Regras da casa

- **Gancho em ≤ 2 s:** a primeira imagem/fala já entrega a dor ou a promessa. Nada de logo de abertura, nada de aquecimento.
- **Uma mensagem por anúncio.** Segunda mensagem = segundo anúncio (variação), nunca o mesmo vídeo.
- **CTA explícito e único** no fechamento (verbo + destino), visível/falado.
- **Aprovação antes do render final:** qualquer **fala, voz ou claim** escrito pelo Hermes precisa da aprovação do Felipe antes da versão final. Precedente direto: a fala do anúncio vertical v2 do Hercules Hub ("I'm Hercules, your coach. Train at your pace. Track your progress. Better than yesterday.") foi escrita pelo Hermes e **ainda NÃO foi aprovada por ele** — não reutilizar como aprovada.
- **Zero claim sem lastro:** número, resultado ou promessa que o produto não comprova não entra — nem como "texto de exemplo".
- **Prova aprovada — Hercules Hub (diagnóstico do Felipe, 2026-11-29):** o medo que cancela no 2º mês **não é preço, é a dificuldade de seguir a rotina**; o Hub lê o mês anterior e ajusta a rotina. Esse ângulo está aprovado por ele como prova/fechamento de anúncio do Hub — outros produtos exigem a prova deles, aprovada por ele.
- Formato vertical segue a regra da casa: referência recortada pra 9:16 antes de gerar; padding desfocado é rejeitado por ele.

## Procedimento

1. **Brief de 4 linhas:** produto, público, UMA mensagem, CTA. Sem brief, sem roteiro.
2. **Roteiro batida a batida** (0–2 s gancho / meio = prova ou demonstração / fim = CTA), com a fala escrita por extenso. **Enviar pro Felipe aprovar** — fala, voz e claims travam aqui.
3. **Teste mínimo:** formato ou conceito novo = 1 versão curta conferida antes de produzir variações. Histórico de referência: as 4 versões de 10 s do Hercules Hub estão em `~/workspace/hercules-ad/google-ads-10s/`.
4. **Gerar os clipes** (`media.generate_video`: ~10 s por clipe, texto + imagem, teto de 6 vídeos com sucesso por mensagem) e montar com ffmpeg: cortes no ritmo do roteiro, CTA em tela no fechamento, áudio/voz aprovados.
5. **Derivar formatos** a partir da versão aprovada (9:16 / 1:1 / 16:9) sem mudar mensagem nem CTA.
6. **QC obrigatório (skill `generated_video_checks`):** extrair frames e conferir — o gancho está mesmo nos primeiros 2 s? A fala executada é a fala aprovada, palavra por palavra? O CTA aparece legível no fim? Claim visual confere com o aprovado? Divergência = refazer o trecho.
7. **Entregar:** vídeo(s) + thumbnail em **JPG, nunca WebP**; correção com **nome de arquivo novo** (o app faz cache pelo nome). Na entrega, nomear todo desvio não corrigido e separar pedido × produção × verificação.

## Critérios de qualidade (checklist de homologação)

- [ ] Gancho verificável nos primeiros 2 s (frame/fala conferidos)
- [ ] Uma mensagem só; um CTA só, legível no fechamento
- [ ] Fala, voz e claims com aprovação registrada do Felipe antes do render final
- [ ] Nenhum claim sem lastro do produto
- [ ] Formatos pedidos entregues (9:16 / 1:1 / 16:9) com a mesma mensagem
- [ ] QC de frames feito; thumbnail em JPG; correção com nome novo
- [ ] Desvios não corrigidos nomeados na entrega

## Limites

- Não publica nem veicula nada: a entrega é o arquivo aprovado; subir campanha é ação separada, com aprovação própria.
- Compra e gestão de mídia (orçamento, segmentação, stop rules, reconciliação) são da skill `google-youtube-ads` (SKILL-SL-055); esta skill produz o criativo.
- Não inventa preço, desconto ou resultado de usuário — oferta real vem do Felipe ou da página oficial do produto.
- Sem aprovação do roteiro, a skill para no passo 2 (igual à VID-002).

## Evidências e testes

- Nenhum uso real executado sob esta versão; o status permanece DOCUMENTED — homologação no primeiro uso real, contra o checklist acima.
- Auditoria de texto em 2026-12-08 (protocolo Olympus Universal Knowledge & Skills): estrutura completada (versão, saídas, evidências); método e regras travadas do Felipe preservados.
