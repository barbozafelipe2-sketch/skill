# SKILL-CC-REF-10 — SEO e descoberta: busca e IA (Apolo)

- **ID:** SKILL-CC-REF-10
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_10_SEO_E_DESCOBERTA — Busca e IA (Apolo).md`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a aplicar a base técnica e de conteúdo de SEO conforme o que o Google documenta (Search Essentials): páginas rápidas, acessíveis e indexáveis, títulos e descrições claros, conteúdo útil para perguntas reais e medição pelo Search Console antes de mudanças amplas — tratando fatores de ranking como hipótese, já que o Google não publica pesos.

## Quando usar (gatilho)
- Ao publicar ou revisar páginas de um site (ex.: sites no Netlify).
- Ao diagnosticar queda ou estagnação de cliques/impressões na busca.
- Ao preparar conteúdo para também ser descoberto em respostas de IA.

## Quando NÃO usar
- Como autoridade final sem conferir a documentação oficial do Google: o item é um rascunho baseado em conhecimento de treino (ver Limites e riscos).
- Tratando fatores de ranking como fato: o Google não publica pesos.
- Publicando páginas-espelho em massa ou texto gerado sem revisão.

## Entradas
- Propriedade verificada no Google Search Console.
- Sitemap do site e lista das páginas principais.
- Acesso para verificar Core Web Vitals em dispositivo móvel.

## Saídas
- Site com base técnica de SEO verificada, páginas principais indexadas e linha de base de cliques, impressões e consultas no Search Console.

## Procedimento
1. Verificar a propriedade no Search Console e medir primeiro (cliques, impressões, consultas) antes de mudar tudo.
2. Garantir a base técnica: página rápida, acessível e indexável, conforme o Google Search Essentials — o que é elegível para busca está documentado; pesos de ranking não são publicados.
3. Dar a cada página um título único e descritivo e uma URL legível.
4. Enviar o sitemap e confirmar que as páginas principais estão indexadas.
5. Verificar os Core Web Vitals em dispositivo móvel.
6. Adicionar texto alternativo (alt) às imagens com significado.
7. Produzir conteúdo útil para uma pergunta real, escrito por quem tem experiência no assunto; não usar páginas-espelho em massa nem texto gerado sem revisão.
8. Para descoberta em respostas de IA, manter as mesmas bases: conteúdo claro, indexado e confiável.

## Ferramentas/permissões
- Google Search Console; referências citadas no item: Google Search Essentials e documentação do Search Central, e web.dev (Core Web Vitals) — fontes oficiais, URL atual a verificar.

## Limites e riscos
- O item é um RASCUNHO baseado em conhecimento de treino do Apolo (Claude), 14/11/2026; as regras do Google devem ser conferidas na documentação oficial antes do uso.
- Fatores de ranking são hipótese (o Google não publica pesos); a hipótese do item "títulos específicos aumentam cliques" deve ser medida no Search Console.
- Nada nesta versão foi testado. Pendências do item: checklist técnico de SEO para os sites do Felipe (Netlify) com teste de indexação, e acompanhamento das mudanças da documentação oficial registrando a data de cada leitura.

## Critérios de aceite
- Checklist do item completo: propriedade verificada no Search Console, título único e descritivo por página, URL legível, sitemap enviado, páginas principais indexadas, Core Web Vitals verificados no móvel e alt em imagens com significado.
- Nenhuma página-espelho em massa nem texto gerado sem revisão publicado.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Nada nesta versão foi testado, conforme o próprio item; a hipótese 'títulos específicos aumentam cliques' deve ser medida no Search Console.
