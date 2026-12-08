# Vídeo com Avatares — SKILL-HERMES-VID-002

- **Status:** DOCUMENTED (criada em 2026-12-08 a pedido do Felipe; homologação no primeiro uso real)
- **Versão:** 1.1 (auditoria 2026-12-08 — adicionadas as seções Saídas e Evidências; método inalterado)
- **Ideia central:** vídeo com apresentador/avatar falante feito do jeito certo: **roteiro aprovado primeiro, avatar e voz consistentes na série inteira**, e honestidade sobre o que a ferramenta faz e o que não faz — nunca prometer lip-sync que não existe.

## Quando usar

Felipe pede vídeo com avatar/apresentador falando pra câmera: vídeos do Coach do Hercules Hub, conteúdo de apresentador, aulas ou anúncios falados por um personagem fixo. (Anúncio pago segue também a SKILL-HERMES-VID-003.)

## Entradas

- Roteiro ou tema + duração alvo.
- Avatar da série: imagem de referência aprovada (a MESMA em todos os episódios) e voz definida.
- Formato: 9:16 (feed/Reels), 16:9 (YouTube/desktop) ou 1:1 — definido antes de gerar.

## Saídas

- Vídeo final com o avatar e a voz da série, no formato travado + thumbnail em JPG; correções com nome de arquivo novo.
- Rota de áudio declarada na entrega (narração montada via ffmpeg × áudio nativo da geração) e desvios não corrigidos nomeados (segundo/painel).

## Regras da casa

- **Consistência é o produto:** mesmo avatar, mesma voz, mesmo enquadramento-base em toda a série. Trocar avatar ou voz no meio da série = decisão do Felipe, nunca variação silenciosa do gerador.
- **Roteiro primeiro, geração depois:** nenhum vídeo de avatar é gerado antes de o Felipe aprovar o texto falado. Fala escrita pelo Hermes **não está aprovada até ele aprovar** (precedente: a fala do anúncio vertical v2 do Hercules Hub foi escrita pelo Hermes e segue sem aprovação dele).
- **Voz do Coach (decisão de produto do Felipe, 2026-11-29):** voz MAIS AMIGÁVEL, padrão ElevenLabs. Narração em PT-BR falado: tom carioca relaxado quando a peça for na voz do Felipe.
- **Honestidade de ferramenta (declarar ANTES de produzir):** `media.generate_video` aceita só texto + imagem — **não faz lip-sync com áudio fornecido e não aceita entrada de áudio**. Rotas reais:
  - Avatar animado a partir de imagem de referência + descrição da fala/ação no prompt (a ferramenta gera a performance; sincronia boca×fala NÃO é garantida nem controlável).
  - Voz por fora: gerar a narração (ElevenLabs) e montar sobre o vídeo com ffmpeg — a boca não sincroniza com esse áudio; enquadrar a peça pra isso não quebrar (avatar em plano médio, cortes, B-roll por cima da fala).
  - Se a peça EXIGE lip-sync preciso com áudio dele, dizer isso na hora e apontar a rota externa — não entregar uma aproximação como se fosse o pedido.
- **Fora do escopo:** animar/criar o avatar do próprio Muse (Jolly/Hermes) é da namespace `avatar`, não desta skill. Esta skill é pros avatares/personagens dos projetos do Felipe.

## Procedimento

1. **Definir a peça:** objetivo, público, formato, duração; confirmar avatar e voz da série (ou propor e travar um par novo com aprovação dele).
2. **Escrever o roteiro** (fala completa, com marcações de corte/B-roll) e **obter aprovação do Felipe** antes de qualquer geração.
3. **Preparar a referência do avatar:** imagem aprovada; se o formato for vertical, aplicar a regra do 9:16 — recortar a referência pra 9:16 (crop central + scale 720×1280) ANTES de gerar; padding desfocado é rejeitado por ele.
4. **Teste mínimo primeiro:** formato/avatar novo = 1 clipe curto de teste conferido antes de produzir o episódio inteiro. Clipes de ~10 s por geração; peça maior = clipes costurados com ffmpeg; teto de 6 vídeos com sucesso por mensagem.
5. **Gerar os clipes** a partir da mesma imagem de referência em todos (consistência), com a performance descrita no prompt.
6. **Áudio:** narração gerada na voz travada (ElevenLabs) e montada com ffmpeg, ou áudio nativo da geração quando ele existir e passar no QC — declarar qual rota foi usada.
7. **QC obrigatório (skill `generated_video_checks`):** extrair frames e conferir — o avatar é o mesmo do episódio anterior? O painel que fala é o que move a boca? Gestos batem com o roteiro? Áudio confere em ritmo e voz? Falha = regenerar o trecho, não disfarçar na edição.
8. **Entregar:** vídeo final + capa/thumbnail em **JPG, nunca WebP**. Correção = **nome de arquivo novo** (o app faz cache pelo nome). Na entrega, nomear todo desvio não corrigido (segundo/painel) e separar pedido × produção × verificação.

## Critérios de qualidade (checklist de homologação)

- [ ] Roteiro aprovado pelo Felipe ANTES da geração
- [ ] Avatar e voz idênticos aos da série (ou par novo aprovado por ele)
- [ ] Limite de lip-sync declarado antes de produzir; rota de áudio explícita
- [ ] Vertical: referência em 9:16 antes de gerar, sem padding desfocado
- [ ] Frames conferidos (identidade do avatar, boca×fala, gestos do roteiro)
- [ ] Entrega com thumbnail JPG; correção com nome de arquivo novo
- [ ] Desvios não corrigidos nomeados na entrega

## Limites

- Sem lip-sync garantido com áudio externo nesta stack — quem promete isso está inventando.
- Sem aprovação de roteiro, sem geração: a skill para no passo 2.
- Avatar de pessoa real específica exige foto de referência fornecida pelo Felipe; sem foto, propor avatar fictício e deixar a escolha com ele.

## Evidências e testes

- Nenhum uso real executado sob esta versão; o status permanece DOCUMENTED — homologação no primeiro uso real, contra o checklist acima.
- Auditoria de texto em 2026-12-08 (protocolo Olympus Universal Knowledge & Skills): estrutura completada (versão, saídas, evidências); método e regras travadas do Felipe preservados.
