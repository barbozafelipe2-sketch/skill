# SKILL-HERMES-AUD-002 — Preview de Entregável (mini-host controlado)

**Status:** DOCUMENTED (criada a pedido do Felipe em 2026-12-08 — nasce documentada; vira TESTED somente após a homologação abaixo, com evidência registrada)
**Versão:** 1.0

## Ideia central

Nenhum entregável é declarado "pronto" sem ter RODADO num ambiente controlado e gerado evidência que foi LIDA. A skill monta um mini-host descartável, executa o entregável dentro dele, captura a evidência visual/funcional e emite veredito. Ela é a irmã de execução da `auditoria-de-entregavel` (AUD-001): a auditoria julga alegações contra evidência; esta skill PRODUZ a evidência. O ambiente vem do `ambiente-virtual-do-agente` (SEG-002); o isolamento pesado, quando preciso, é da `sandbox-de-execucao` (SEG-001); a direção do navegador é da `webapp-testing`. Esta skill não duplica nenhuma das três — ela orquestra as três em torno de um entregável.

## Quando usar

- Antes de entregar qualquer site, app, documento, imagem, vídeo, modelo 3D ou copy cuja aparência/comportamento importa.
- Quando o construtor (humano ou agente) diz "terminei" — o preview é o portão entre "construído" e "entregue".
- Quando um defeito visual/funcional precisa ser provado com frame, não com opinião.

## Entradas

- O entregável (arquivos ou caminho) e sua classe (etapa 1 classifica quando não declarada).
- A superfície de revisão pretendida (ex.: link público, repo, anexo) — o preview roda ANTES dela.
- Estados que precisam existir na evidência (vazio/carregando/erro), quando o entregável os tem.

## Método

### 1. Classificar o entregável
Classe define o rig: **site/app web** · **documento** (PDF/deck/planilha) · **imagem/infográfico** · **vídeo** · **modelo 3D** · **texto/copy** · **código/skill**. Entregável de classe mista roda os rigs de cada classe que o compõe.

### 2. Montar o mini-host
Ambiente local descartável, nos níveis do `ambiente-virtual-do-agente`:
- **Web:** servidor estático local (ex.: `python3 -m http.server` numa porta livre) servindo a pasta do entregável; processo morto ao fim do preview.
- **Navegador:** Chromium headless via shell do Playwright desta VM. **Quirk registrado:** o Chrome principal da VM recusa porta de debug ("Hatch WebGL domain policy") — nunca tentar forçá-lo; o shell headless é o caminho. WebGL no shell pede `--use-angle=swiftshader-webgl`.
- **Documento:** renderizador de páginas (PDF → imagens de página; deck/planilha → render equivalente).
- **Vídeo:** `ffmpeg`/`ffprobe` pra metadados e extração de frames.
- **3D:** OpenSCAD/Blender headless quando disponíveis; indisponível = preview da classe declarado NÃO EXECUTADO, nunca simulado.
Condições controladas, sem exceção:
- **Viewports padrão:** desktop 1440px e mobile 390px (outros só quando o entregável pede).
- **Só dados de teste.** Nunca dado de produção, conteúdo real de usuário ou credencial real dentro de um preview.
- **Zero efeito externo:** nenhuma chamada que custe, envie, publique ou altere estado fora do mini-host.
- **Teardown:** servidor e processos do rig são encerrados ao fim; o que sobra é só a evidência.

### 3. Capturar a evidência — e LER a evidência
- Web: screenshot full-page + viewport, nos dois tamanhos; estados-chave quando existirem (vazio, carregando, erro, sucesso).
- Vídeo: tira de frames (início/meio/fim + costuras entre clipes) e metadados (duração, dimensões, fps).
- Documento: todas as páginas renderizadas (ou amostra declarada quando o documento é longo).
- Imagem/infográfico: a própria imagem em resolução real.
- 3D: render de 2 ângulos + checagem de escala/caixa delimitadora.
- **Formato:** evidência visual sai em **JPG** (o app iOS do Felipe não renderiza WebP — regra permanente).
- **Screenshot que ninguém leu não é preview.** O agente abre e examina cada evidência antes do veredito; defeito é descrito a partir do frame, com o frame anexado.

### 4. QC por classe (checklist mínimo)
- **Web:** overflow horizontal, oclusão/sobreposição, imagem quebrada, erro de console, link morto, texto truncado ou vazando do contêiner, contraste ilegível, layout mobile sem quebra.
- **Documento:** página estourada/cortada, fonte substituída ou não embutida com render quebrado, tabela quebrada entre páginas, número desalinhado, página em branco não intencional.
- **Vídeo:** frame preto, proporção errada, primeiro frame já "no meio" sem intenção, frame final NÃO segurando a composição de encerramento, costura visível entre clipes, letterbox/padding não declarado.
- **3D:** malha não-watertight visível no render, escala absurda contra a referência, ângulo que esconde a face principal, material/textura faltando.
- **Imagem/infográfico:** texto com erro de letra (render HTML não pode ter; imagem gerada por IA exige leitura caractere a caractere), número divergente da fonte, corte nas bordas.
- **Texto/copy:** renderizado no layout real sempre que o layout afeta o sentido (headline, card, legenda) — copy aprovada em texto cru pode quebrar no layout.
- **Código/skill:** o "preview" é a execução de teste/smoke no ambiente do `ambiente-virtual` (ou da sandbox, se não confiável), com a saída capturada como evidência.

### 5. Veredito
Um de três, sempre com a evidência anexada:
- **PREVIEW APROVADO** — checklist limpo nos itens aplicáveis.
- **APROVADO COM RESSALVAS** — ressalvas NOMEADAS, cada uma com seu frame; quem decide aceitar é o Felipe ou a etapa seguinte, não o preview.
- **REPROVADO** — defeitos nomeados, cada um com o frame que o prova; o entregável volta pro construtor COM a evidência, e o re-preview é obrigatório após a correção.
Veredito sem evidência lida é inválido. **Evidência inconclusiva se declara inconclusiva** — "não consegui confirmar pelo screenshot" é um resultado legítimo e obrigatório quando verdade (lição do Olympus Residence: duas vezes o screenshot do construtor não fechou a questão e a confirmação final foi do olho do Felipe).

## Saídas

Pasta de evidência do preview (screenshots/frames em JPG + metadados relevantes) e o veredito curto: classe, rig usado, itens do checklist conferidos, defeitos/ressalvas nomeados com seus frames, e o estado do teardown.

## Regras

- Preview não corrige: defeito volta pro construtor com evidência; esta skill não edita o entregável.
- Preview não substitui a `auditoria-de-entregavel`: preview prova que roda e como aparece; auditoria prova que o prometido foi entregue. Entregável grande pede os dois, nesta ordem.
- Nada de produção dentro do mini-host: nem dado, nem login real, nem endpoint que escreve.
- Um preview por versão: entregável corrigido = preview novo, evidência nova (a app do Felipe cacheia por nome de arquivo — evidência corrigida sai com nome novo).

## Limites honestos

- **Headless ≠ o aparelho dele.** Fonte, WebGL, timing de animação e renderização podem diferir no iPhone/dispositivo real. O preview prova que o entregável renderiza e se comporta NO RIG; pra trabalho visualmente crítico, a confirmação final no aparelho continua sendo do Felipe.
- Classes sem rig disponível nesta VM (ex.: 3D sem OpenSCAD/Blender) têm o preview declarado NÃO EXECUTADO — a skill nunca finge um render que não rodou.
- Preview é evidência de execução, não de conteúdo: ele não julga se o texto está certo, se o número confere ou se a alegação é verdadeira — isso é da auditoria e das skills de pesquisa.

## Critérios de homologação (→ TESTED)

- Preview real de entregáveis de **pelo menos 2 classes** (ex.: um site em 1440/390 e as páginas de um documento), com evidência arquivada e veredito emitido por classe.
- Pelo menos **1 caso em que o preview pegou um defeito real** que teria chegado ao Felipe sem ele (defeito nomeado, frame arquivado, correção re-previewada).
- Registro das evidências nesta seção, com caminhos dos arquivos.

## Evidências

- (vazia — skill nasce DOCUMENTED em 2026-12-08; homologação pendente do primeiro uso real conforme os critérios acima)
