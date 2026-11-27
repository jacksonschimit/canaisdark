---
name: pesquisar
description: Pesquisa um tema da fila do canal (futebol e dinheiro) com fontes, confere cada número em duas fontes e entrega a ficha de pesquisa com personagens, fatos de campo, a conta do "valeu a pena?", três ganchos e a lista de pontos de atenção para o dono. Use quando o dono pedir para pesquisar um tema, o próximo vídeo da fila, ou digitar /pesquisar.
---

# /pesquisar

Primeira etapa da produção de um vídeo. Entrega `roteiros/NNN-tema/pesquisa.md`, que alimenta o `/roteiro`.

## Antes de começar

1. Leia `CLAUDE.md`, `docs/plano-do-canal.md`, `docs/metodo-conteudo.md` e `docs/fila-de-temas.md`.
2. Tema: o que o dono pediu; se ele não disse, o próximo da fila sem pesquisa pronta. Diga em uma linha qual tema e por quê.
3. Pasta: `roteiros/NNN-tema/`, com NNN = número na fila (001, 002...) e o tema em poucas palavras, sem acento.

## O que pesquisar

O vídeo tem 10 a 12 minutos e segue a estrutura do plano: gancho, auge em campo, a conta, os personagens, a virada, o desfecho, a lição. Junte material para cada parte:

- **Linha do tempo** do caso, com datas.
- **O campo:** títulos, campanhas, rebaixamentos, placares decisivos, técnicos.
- **O dinheiro:** receita, despesa, dívida, salários, transferências, punições. Sempre com o ano e o critério (dívida bruta, líquida...). Valores em moeda de outra época: registre a cotação de qual data.
- **De 3 a 5 personagens** (jogadores, técnicos, dirigentes, negócios), cada um com ficha:
  - quem era e de onde veio;
  - o que fez em campo (jogos, gols, títulos, lesões, se foi titular);
  - quanto custou;
  - **valeu a pena?** Uma conta que o torcedor entende (custo por jogo, por gol, por ponto) e um veredito.
- **O desfecho** e a situação hoje.

## Regras de fonte

- **Todo número e toda data em duas fontes independentes.** Uma fonte só, ou fontes que divergem: vai para "pontos de atenção", com as duas versões.
- Prefira balanço do clube, decisão oficial, imprensa esportiva reconhecida. Blog e rede social só como pista.
- Acusação contra pessoa real: só o que foi documentado, sempre atribuído, com o desfecho (arquivado, absolvido, condenado, em andamento) e a resposta do citado. Se não achar o desfecho ou a resposta, é ponto de atenção obrigatório.
- Pessoas vivas e casos em andamento: registre a data da informação mais recente.
- Não invente número. Faltou: escreva "não encontrado".

## Ganchos

Escreva **três ganchos** de até 30 segundos (cerca de 75 palavras), com mecanismos diferentes (contradição, lacuna, cena, prova; ver `metodo-conteudo.md`). Recomende um e diga por quê.

## Entrega: `roteiros/NNN-tema/pesquisa.md`

```
# Pesquisa — <tema>
Data: <hoje> · Tema <n> da fila

## Pontos de atenção para o dono   ← primeiro, curto, no máximo 8 itens
- [ ] <o que conferir, por quê, as versões encontradas>

## Ganchos
### A (recomendado) — <mecanismo>
### B — ...
### C — ...

## Linha do tempo
| Data | Fato | Fontes |

## Personagens
### <nome>
- Quem era / O que fez em campo / Quanto custou / Valeu a pena? / Fontes

## A conta do clube
| Ano | Receita | Despesa | Dívida | Critério | Fontes |

## Desfecho e hoje

## Fontes
- [P1] <veículo, título, data> — <link>
```

Cada fato cita a fonte como [P1], [P2]... e a lista no fim dá o link.

## Ao terminar

1. Atualize o estado do tema em `docs/fila-de-temas.md` ("pesquisa pronta").
2. Faça commit e push no branch de trabalho.
3. Responda ao dono em poucas linhas: o tema, o gancho recomendado, quantos pontos de atenção e onde está o arquivo. Os pontos de atenção vão escritos na resposta, para ele conferir sem abrir o arquivo.
