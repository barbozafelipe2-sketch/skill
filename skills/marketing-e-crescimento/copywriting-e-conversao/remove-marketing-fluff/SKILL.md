# SKILL-HERMES-MKT-014 — Remove Marketing Fluff

- **ID:** SKILL-HERMES-MKT-014
- **Versão:** 1.0.0 (2026-11-29)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada; vira TESTED só após execução numa tarefa real com evidência registrada)
- **Fonte:** prompt nº 14 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Reescrever copy de marketing removendo buzzwords, jargão e afirmações vagas, substituindo cada afirmação fraca por número, fato, cena ou prova — mantendo (e geralmente aumentando) a força persuasiva. Fluff não é "texto longo": é texto que não aponta para nada verificável. O alvo não é encurtar por encurtar; é fazer cada frase carregar significado concreto.

## Quando usar

- Landing page, anúncio, e-mail, bio, descrição de serviço ou post que soa "corporativo" e genérico.
- Copy com muitos adjetivos ("inovador", "completo", "de excelência") e nenhum fato.
- Revisão antes de publicar, quando o texto precisa passar no teste "o concorrente poderia assinar isto?".

## Quando NÃO usar

- Texto jurídico, técnico ou regulado em que o termo preciso é o termo técnico — plain language não remove informação necessária (a própria FDA lista esse mito) [3].
- Copy cuja vagueza é deliberada por motivo legal/contratual declarado — nesse caso, sinalize, não reescreva por conta própria.
- Para apagar a voz da marca: se a marca tem bordão, ritmo ou humor próprios e funcionais, preserve; fluff é vazio, não personalidade.
- Quando não há fatos disponíveis para substituir as afirmações: entregue a lista de lacunas de prova em vez de inventar números.

## Entradas

- **Copy original** completa, com o contexto (onde será publicada, para quem).
- **Fatos e provas disponíveis:** números, prazos, preços, nomes, casos, garantias, processo — com origem. O que não tiver lastro será marcado, não inventado.
- **Voz da marca:** exemplos aprovados, termos obrigatórios e proibidos.
- **Objetivo da peça:** clique, resposta, reserva, compra — para julgar o que é persuasão a preservar.

## Saídas

- Copy reescrita completa, pronta para uso.
- Tabela de trocas: trecho original → problema (buzzword / vago / passiva / verbo escondido) → substituição e o fato que a sustenta.
- Lista de afirmações sem lastro encontradas (para o dono buscar a prova ou autorizar o corte).

## Ferramentas/permissões

Nenhuma ferramenta externa é necessária: a skill trabalha sobre o texto e os fatos fornecidos na conversa. Publicar, enviar ou substituir a copy em qualquer canal exige aprovação do dono da peça — esta skill entrega a reescrita, a tabela de trocas e a lista de lacunas, não publica nada.

## Procedimento

1. **Leia em voz alta o original inteiro.** Marque onde você tropeça, onde soa "anúncio de qualquer empresa" e onde uma pergunta simples ("quanto?", "como?", "quem disse?") fica sem resposta no texto.
   - Critério: toda marcação vira item na tabela de trocas; nada é cortado em silêncio.
2. **Caçe buzzwords e palavras sem significado verificável.** Use a lista de caça da seção Método. Para cada ocorrência, aplique o teste de Orwell das palavras sem sentido: a palavra aponta para um objeto/fato descobrível? Se não, corte ou substitua [1].
3. **Aplique as 6 regras de Orwell como checklist de revisão** (texto completo na seção Método): metáfora gasta fora; palavra curta no lugar da longa; corte toda palavra cortável; ativa no lugar da passiva; equivalente cotidiano no lugar de jargão/estrangeirismo; e a regra 6 — quebre qualquer regra antes de escrever algo bárbaro [1][2].
4. **Desfaça verbos escondidos e construções nominais.** "Fazer uma análise" → "analisar"; "realizar a limpeza de" → "limpar". As diretrizes federais de plain language tratam isso explicitamente: verbo escondido infla a frase e exige verbo auxiliar extra [3].
   - Critério: nenhuma construção "realizar/fazer a + substantivo" sobrevive se existe o verbo direto.
5. **Troque adjetivo vago por número, fato ou prova.** Escada de substituição, da mais forte à mais fraca: número medido → fato verificável → cena/exemplo concreto → depoimento/caso nomeado → corte da afirmação. Nunca desça inventando: sem lastro, a afirmação vai para a lista de lacunas.
   - Critério: ao final, conte os adjetivos avaliativos restantes ("ótimo", "completo", "premium"): cada um precisa estar ancorado num fato na mesma frase ou na seguinte.
6. **Concretize no padrão Made to Stick.** Para cada afirmação abstrata sobrevivente, pergunte: "dá para ver/tocar/contar isso?" O exemplo das diretrizes Heath via SCORE: em vez de "melhoramos resultados educacionais", "ajudamos alunos da 3ª série em Tulsa a ler no nível da série até junho" — sujeito, lugar e prazo [4]. Aplique o mesmo molde: quem, onde, quanto, até quando.
7. **Corte com a régua de plain language.** Frases em torno de ~20 palavras ou menos; palavras comuns do dia a dia ("usar" em vez de "utilizar", "enviar" em vez de "submeter", "mostrar" em vez de "demonstrar", nas tabelas da FDA/plainlanguage.gov) [3]; pronomes diretos ("você", "nós"); um assunto por parágrafo.
   - Critério: se uma frase precisa ser relida para ser entendida, ela volta para revisão.
8. **Teste de preservação da persuasão.** Compare antes/depois: a oferta, o benefício central, a prova mais forte e o CTA continuam presentes e no mesmo destaque? A reescrita pode mudar tudo, menos enfraquecer a promessa verdadeira.
   - Teste do concorrente: se um concorrente pudesse colar a copy reescrita no site dele sem mudar nada, ainda há fluff — volte ao passo 5.
9. **Leia a versão final em voz alta, inteira.** Se soa como pessoa falando com outra pessoa (e não como folheto), aprove. Entregue com a tabela de trocas e a lista de lacunas.

## Método e frameworks

### 1. As 6 regras de Orwell (1946)

George Orwell encerra "Politics and the English Language" (*Horizon*, abril de 1946) com seis regras para escrever com clareza [1][2]:

1. Nunca use metáfora, comparação ou figura que você está acostumado a ver impressa (metáforas moribundas: clichês que já não evocam imagem nenhuma).
2. Nunca use palavra longa onde uma curta serve.
3. Se dá para cortar uma palavra, corte sempre.
4. Nunca use a voz passiva onde pode usar a ativa.
5. Nunca use frase estrangeira, palavra científica ou jargão se existe equivalente cotidiano.
6. Quebre qualquer uma dessas regras antes de dizer algo absolutamente bárbaro.

No ensaio, Orwell diagnostica os vícios que a skill caça: imagens gastas, falta de precisão, "operadores" (frases que substituem verbos simples, ex.: trocar um verbo por substantivo + verbo genérico), dicção pretensiosa e palavras sem significado — palavras usadas sem apontar para objeto descobrível, aceitas pelo leitor só como diferença de opinião [1]. A regra 6 é o freio do método: clareza manda mais que a regra.

### 2. Plain language (plainlanguage.gov / Plain Writing Act, 2010)

Linguagem simples é comunicação que o público entende na primeira leitura. Pela síntese da FDA das diretrizes federais: documento em plain language permite ao leitor encontrar o que precisa, entender o que encontrou e usar isso para sua necessidade [3]. Elementos operacionais usados nesta skill:

- Palavras comuns e cotidianas, com tabelas de troca (implement → start; submit → send/give; demonstrate → show/prove; obtain → get) [3].
- Frases curtas (referência: 20 palavras ou menos) e parágrafos curtos [3].
- Voz ativa e pronomes ("nós revisamos o seu pedido", não "o pedido foi revisado") [3].
- Eliminar verbos escondidos (conduct an analysis → analyze) [3].
- Organização lógica na ordem das perguntas do leitor [3].

E o limite oficial: plain language **não** é remover informação técnica ou legal necessária, nem "conversa de bebê" [3]. Precisão manda; simplicidade serve à precisão.

### 3. Concretude — Made to Stick (Heath & Heath, 2007)

No framework SUCCESs de Chip e Dan Heath (*Made to Stick*, 2007) — Simples, Inesperado (Unexpected), Concreto, Credível, Emocional, Histórias (Stories) — o princípio que opera esta skill é o **Concreto**: linguagem abstrata é esquecível; imagens concretas grudam porque ativam sentidos e experiência vivida; a instrução prática é trocar ideias vagas por detalhes tangíveis e linguagem sensorial/cotidiana, testando "a pessoa consegue visualizar isso?" [4]. Credível é o apoio: afirmação concreta sem prova continua fraca — por isso a escada do passo 5 termina em prova ou corte, nunca em adjetivo melhor.

### 4. Lista de caça (buzzwords e vaguidões frequentes em marketing PT/EN)

Caçar e exigir fato para cada um: solução completa / end-to-end, inovador(a), revolucionário, disruptivo, de última geração / cutting-edge, excelência, qualidade premium, atendimento diferenciado, experiência única, resultados incríveis, líder de mercado, referência no segmento, robusto, escalável, sinérgico / synergy, alavancar / leverage, otimizar (sem dizer o quê nem quanto), "os melhores profissionais", "preços competitivos", "e muito mais", "entre outros benefícios", world-class, best-in-class, seamless, hassle-free, game-changer.

Regra de decisão: buzzword com fato ao lado pode ficar uma vez ("turnover em 90 minutos — medido nos últimos 30 serviços"); buzzword sozinha sai.

## Fontes

1. George Orwell — "Politics and the English Language", texto completo (Horizon, abril de 1946), com os vícios catalogados e as seis regras: https://orwell.ru/library/essays/politics/english/e_polit
2. Duke Graduate School, Scientific Writing Resource — "Orwell's 6 Rules" (transcrição das seis regras): https://sites.duke.edu/scientificwriting/orwells-6-rules/
3. U.S. FDA — "In Plain English, Please" (princípios de plain language do Plain Writing Act de 2010, tabelas de troca de palavras, verbos escondidos, frases ≤20 palavras, mitos do que plain language não é): https://www.fda.gov/animal-veterinary/animal-health-literacy/plain-english-please
4. SCORE (Marc L. Goldberg) — "6 Ways to Make your Business Message More Powerful" (síntese do SUCCESs de *Made to Stick*, Heath & Heath, com a definição operacional de Concreto e o exemplo de Tulsa): https://www.score.org/ma/se-massachusetts-cape-cod-the-islands/news/tips-score-6-ways-make-your-business-message-more-powerful/

## Exemplo trabalhado

Negócio: pool service recorrente em Miami.

Original: "Oferecemos uma solução completa e inovadora de manutenção de piscinas, com profissionais altamente qualificados e atendimento diferenciado, garantindo uma experiência premium e resultados incríveis para você aproveitar sua piscina sem preocupações."

Diagnóstico: 6 buzzwords (solução completa, inovadora, altamente qualificados, diferenciado, premium, incríveis), zero fatos, "garantindo experiência" sem objeto verificável.

Reescrita (com fatos hipotéticos marcados — numa tarefa real, só entram fatos fornecidos): "Limpamos sua piscina toda semana, no mesmo dia: escovação, aspiração, teste e ajuste de cloro e pH. Você recebe foto da piscina pronta e o relatório dos químicos no WhatsApp no mesmo dia. Se a água não estiver cristalina na visita seguinte, voltamos sem custo."

Na tabela de trocas: "solução completa" → lista dos 4 serviços nomeados; "sem preocupações" → foto + relatório + retorno sem custo (prova operacional); "profissionais qualificados" → cortado por falta de lastro e registrado na lista de lacunas ("há certificação CPO? quantos anos? — buscar prova ou manter cortado").

### 5. Antes/depois por tipo de vício (modelos de decisão)

- **Metáfora gasta (Orwell, regra 1):** "sua parceira de jornada rumo ao sucesso" → corte a metáfora; diga o serviço e o resultado: "cuidamos da sua piscina toda semana".
- **Palavra longa (regra 2):** "utilizar" → "usar"; "proporcionar" → "dar"; "efetuar o pagamento" → "pagar".
- **Passiva (regra 4):** "a limpeza é realizada por nossa equipe" → "nossa equipe limpa".
- **Verbo escondido:** "fazemos a realização da manutenção preventiva" → "fazemos a manutenção preventiva" → melhor: "trocamos o filtro e testamos a água a cada visita" (o verbo direto abriu espaço para o fato).
- **Afirmação sem sentido verificável (Orwell, palavras sem significado):** "qualidade que você sente" → ou mede-se (tempo, garantia, taxa) ou sai.
- **Superlativo sem base:** "o melhor de Miami" → só com fonte/prêmio nomeado; sem isso, troque pelo fato que sustentaria a fama ("4,9 em 212 avaliações" — somente se real e citável).

### 6. O que NÃO é fluff (não cortar)

- Termo técnico que o público procura e reconhece (ex.: "turnover", "pH", "CPO" para o público certo) — plain language manda explicar, não banir [3].
- Número, prazo, garantia e condição comercial — são o oposto de fluff; se estiverem escondidos no fim, suba-os.
- Bordão e assinatura verbal da marca com reconhecimento real.
- Repetição estrutural intencional (refrão, paralelismo) que carrega ritmo — corte é da regra 3 de Orwell, mas a regra 6 protege a frase que funciona.

## Limites e riscos

- Reescrever sem fatos novos tem teto: a skill expõe lacunas de prova; não as preenche. Copy honesta e curta pode revelar que a oferta precisa de prova, não de texto.
- Excesso de corte pode apagar diferenciação real expressa em linguagem incomum mas verdadeira — a regra 6 de Orwell e o teste de voz (passo 8) são os contrapesos.
- Em inglês e português os vícios mudam de forma (nominalização é mais comum em PT corporativo); a lista de caça precisa ser aplicada no idioma da peça.
- Números de terceiros (mercado, concorrentes) exigem fonte citada; sem fonte, saem junto com o fluff.

## Critérios de aceite

- [ ] Copy reescrita entregue completa, não só trechos.
- [ ] Tabela de trocas cobre 100% das marcações da leitura inicial.
- [ ] Nenhum adjetivo avaliativo restante sem fato ancorado na mesma frase ou na seguinte.
- [ ] Afirmações sem lastro listadas separadamente — nenhuma prova inventada.
- [ ] Oferta, benefício central, prova mais forte e CTA preservados (teste do passo 8 registrado).
- [ ] Leitura em voz alta da versão final realizada e declarada.

## Evidências e testes

Nenhuma execução real ainda. Status DOCUMENTED: método pesquisado e documentado, não testado numa tarefa real com evidência registrada. Vira TESTED só após uso real (ex.: copy reescrita publicada com antes/depois e, se houver, métrica anexados a esta seção).

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 9: adicionada a seção Ferramentas/permissões (nenhuma ferramenta externa; publicar/enviar exige aprovação do dono da peça), única seção do SKILL MODE que faltava. Versão **Versão:** 1.0.0 (2026-11-29) → **Versão:** 1.0.1 (2026-11-29). Nenhuma promoção a TESTED (auditar o texto não é usar a skill).
