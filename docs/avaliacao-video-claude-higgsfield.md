# Avaliação: vídeo "canal com milhões de views só com o Claude" (Higgsfield + ElevenLabs + Remotion)

**Data:** 27/11/2026. **Origem:** post de @larsholst_ no X, que repassa o vídeo de outro criador (12 min, em inglês).
**Como foi analisado:** o áudio foi baixado e transcrito pelo Whisper; a análise vem do que é falado. As imagens da tela não foram vistas.

## O que o vídeo mostra, em português

1. **Prova de resultado:** abre com a tela de estatísticas de um canal: cerca de 6,4 milhões de views em 48 horas, 3,5 milhões por dia, 10 mil inscritos novos, "explodiu em uma semana". **Esconde o nicho e o canal** ("para vocês não roubarem").
2. **Liga o Higgsfield ao Claude** como conector (MCP). O Higgsfield é um serviço pago de geração de imagens e vídeos por IA.
3. **Quatro prompts prontos**, num documento do Google com link na descrição:
   - Passo 1: o Claude planeja o roteiro e o vídeo a partir de uma ideia ("escreva sua ideia aqui").
   - Passo 2: o Claude escreve os prompts das imagens; o Higgsfield gera de 5 a 10 imagens, já sem fundo.
   - Passo 3: o Claude anima tudo com o **Remotion** e narra com voz sintética do **ElevenLabs**, sincronizada com a imagem.
   - Passo 4: o mesmo para um vídeo longo de 10 minutos.
4. **Exemplo mostrado:** um Short de 34 segundos sobre neurônios ("este é um cérebro humano..."), feito em 20 a 30 minutos, e dois minutos de um vídeo longo sobre o sódio no cérebro. Custo das imagens do Short: US$ 1,48.
5. **Recomenda** o Claude no esforço máximo.
6. **Fecha vendendo** uma comunidade paga de US$ 29 por mês.

## O que é verdade e o que é propaganda

- **A técnica é real, e é a mesma deste projeto:** Claude Code escrevendo roteiro e animação em Remotion. A diferença está em duas peças: imagens geradas por IA (Higgsfield) e voz sintética (ElevenLabs).
- **O resultado não dá para conferir.** O canal e o nicho estão escondidos, então não há como saber se os vídeos que fizeram as views foram feitos assim. A tela mostra views, não receita, nem se o canal é monetizado.
- **Pelo volume (milhões por dia), é quase certo que sejam Shorts.** Shorts pagam muito menos e não contam para as 4.000 horas da monetização (`docs/contexto-inicial.md`).
- **Os "prompts gerais" para "qualquer ideia"** são produção em molde, o padrão que a política de conteúdo inautêntico pune. Milhares de pessoas usando os mesmos prompts geram vídeos parecidos.
- **O tuíte que repassa** é isca de engajamento ("salve e me siga"), não análise.

## O que serve para nós

| Ideia do vídeo | Decisão proposta | Motivo |
|---|---|---|
| Fluxo em etapas (planejar → imagens → animar) | **Adotar.** Já é o nosso fluxo; formalizar como comandos do projeto (ver abaixo) | Reduz o seu trabalho sem tirar a autoria |
| Imagens geradas por IA (Higgsfield) | **Testar, com regras** | Resolve a sua crítica de "só número e gráfico": estádio, arquibancada, vestiário, campinho, jornal antigo |
| Voz sintética (ElevenLabs) | **Não adotar** | Regra do projeto: a sua voz é a principal proteção contra o rótulo de "conteúdo inautêntico" |
| Prompts prontos para "qualquer ideia" | **Não adotar** | Molde; o nosso roteiro sai de pesquisa com fonte |
| Esforço máximo do Claude | Usar nas etapas de roteiro e animação | Já disponível |

**Regras para imagem gerada por IA, se for adotada:**
- Estilo ilustrado e próprio do canal, igual em todos os vídeos. Nada de foto realista.
- **Nunca o rosto de pessoa real** (jogador, dirigente). Usar silhueta, camisa sem número, ou só o escudo.
- Nada de imitar lance de jogo ou imagem de TV.
- Se alguma imagem parecer real, declarar conteúdo alterado no upload, como exige o YouTube.

**Custo do Higgsfield:** as fontes divergem. A página do próprio Higgsfield fala em US$ 15 por mês (200 créditos) no plano de entrada; o conector exige plano pago. Uma imagem custa de 2 a 11 créditos conforme o modelo. Conferir em higgsfield.ai/pricing. Cabe no orçamento de R$ 200 por mês, mas é o primeiro gasto mensal do projeto.

## A oportunidade de automação de verdade

O "segredo" do vídeo é um documento com quatro prompts copiados e colados. Nós podemos fazer melhor, dentro do repositório: **comandos do Claude Code para cada etapa**, que já conhecem as regras, o estilo e as ferramentas do canal.

| Comando | O que faz | Onde o dono entra |
|---|---|---|
| `/pesquisar` | Pesquisa o tema com fontes e propõe três ganchos | Escolhe o gancho |
| `/roteiro` | Escreve o roteiro na estrutura do plano, com ficha e "valeu a pena?" | Revisa e reescreve no seu jeito |
| `/cenas` | Transforma o roteiro na lista de cenas e gera as imagens | Aprova a lista |
| `/montar` | Trata a gravação, transcreve, sincroniza, renderiza o vídeo longo e a legenda | Assiste e pede ajustes |
| `/cortes` | Gera os 3 cortes verticais e a embalagem (título, capa, descrição) | Escolhe título e capa e publica |

Isso entra na Fase 3 do roadmap (pipeline do vídeo longo). Reduz o seu trabalho a: escolher, revisar, gravar e publicar.

## Fontes

- Vídeo analisado: [post no X](https://x.com/larsholst_/status/2125989598983557627/video/1)
- Preço do Higgsfield: [Higgsfield, preços explicados](https://higgsfield.ai/blog/higgsfield-pricing-explained) · [Krea](https://www.krea.ai/blog/higgsfield-pricing-explained-2026-unlimited-credits-and-real-monthly-costs) · [ImagineArt](https://www.imagine.art/blogs/higgsfield-ai-pricing)
- Conector: [Creatify, o que é o Higgsfield MCP](https://creatify.ai/pt/blog/what-is-higgsfield-mcp-what-it-does-what-it-costs-and-how-to-use-it)
