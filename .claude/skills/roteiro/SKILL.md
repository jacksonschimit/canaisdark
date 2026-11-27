---
name: roteiro
description: Escreve o roteiro de 10 a 12 minutos de um vídeo do canal a partir da pesquisa pronta (roteiros/NNN-tema/pesquisa.md), na estrutura do plano, no formato que o teleprompter e o pipeline de gravação entendem, com marcações de imagem, fontes e os cortes verticais. Use quando o dono pedir o roteiro de um tema, depois do /pesquisar, ou digitar /roteiro.
---

# /roteiro

Segunda etapa. Entrega `roteiros/NNN-tema/roteiro.md`, que o dono lê no teleprompter e grava.

## Antes de começar

1. Leia `CLAUDE.md`, `docs/plano-do-canal.md` e `docs/metodo-conteudo.md`.
2. Leia `roteiros/NNN-tema/pesquisa.md`. Sem pesquisa, rode antes o `/pesquisar`.
3. Se existir `docs/voz-do-dono.md`, escreva no jeito de falar descrito lá.
4. Use o gancho que o dono escolheu; se ele não escolheu, o recomendado na pesquisa.

## Regras do texto

- **1.500 a 1.800 palavras narradas** (10 a 12 minutos). Conte só o texto narrado.
- Estrutura do plano: gancho (até 0:30), o auge, a conta, os personagens, a virada (perto de 60%, tratada como segundo gancho), o desfecho, a lição, a pergunta para os comentários e a ponte para o próximo vídeo da fila.
- **Pedido de inscrição curto entre 20% e 30% do vídeo**, depois da primeira revelação forte, e outro no fim.
- **Todo valor em dinheiro aparece ao lado de um fato de campo.** Cada personagem tem a sua ficha e o seu "valeu a pena?".
- Uma pergunta em aberto a cada 1 a 2 minutos ("e o pior ainda nem tinha começado"), sempre respondida depois.
- Frases curtas, para falar em voz alta. Números por extenso quando ajudam a leitura ("oitocentos e três milhões").
- Nada de "fala, galera", "neste vídeo eu vou te mostrar", saudação ou vinheta.
- Só fatos da pesquisa, com a marca da fonte. O que estiver em "pontos de atenção" e ainda não conferido pelo dono entra com a ressalva no texto ("segundo o clube", "as fontes divergem") ou fica de fora.

## Formato do arquivo (obrigatório)

O texto narrado fica **entre a primeira e a segunda linha `---`**. O teleprompter e o `ferramentas/limpar_tentativas.py` leem só esse trecho.

```
# Roteiro — <título principal>

**Versão:** 1 · **Palavras narradas:** <n> · **Duração estimada:** <min>
**Títulos (escolher um):**
- A: <até 60 caracteres>
- B: ...
- C: ...
**Capa:** <escudo + número ou 2 a 3 palavras que não repetem o título>

---

## 1. Gancho

[VISUAL: <o que aparece na tela>]

<texto narrado> [P3]

## 2. O auge
...

---

## Cortes verticais
1. **<nome>** — trecho da seção X, de "<primeira frase>" até "<última frase>". Gancho: "<frase de abertura>".
(3 cortes, de 20 a 45 segundos, cada um se sustentando sozinho)

## Descrição do vídeo
<duas linhas de resumo>
Capítulos: 0:00 ... (estimados; corrigidos depois da gravação)
Fontes: <lista>
Este vídeo não é recomendação de investimento.

## Comentário fixado
<a pergunta do fim do vídeo>

## Pontos de atenção que continuam abertos
- [ ] ...

## Fontes
(as mesmas da pesquisa, só as usadas)
```

Marcações `[VISUAL: ...]`: descreva o quadro do canal (ficha do personagem, valeu a pena?, a conta do clube, linha do tempo, escudo) ou a imagem. Nunca lance de jogo, imagem de TV ou rosto de pessoa real.

## Conferências antes de entregar

Rode `python3 ferramentas/conferir_roteiro.py roteiros/NNN-tema/roteiro.md` e corrija até sair OK. Ele confere:
1. palavras narradas entre 1.500 e 1.800;
2. a seção da virada (o título dela precisa ter a palavra "virada") começando entre 55% e 65%;
3. frases com número sem marca de fonte (conta feita a partir de números já citados pode ficar).

Se faltar texto, aprofunde o futebol (o auge e os personagens), não o dinheiro. Foi o que funcionou no piloto.

## Ao terminar

1. Atualize `docs/fila-de-temas.md` ("roteiro pronto").
2. Commit e push no branch de trabalho.
3. Responda ao dono em poucas linhas: título recomendado, duração estimada, os pontos de atenção ainda abertos, e que o roteiro está pronto para o teleprompter.
