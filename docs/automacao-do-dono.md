# O que ainda depende do dono, e como reduzir

**Data:** 27/11/2026. **Pedido do dono:** diminuir o que ainda está com ele, sem chegar a 100% automático, aceitando investimento pequeno.

**Princípio:** o dono deixa de *fazer* e passa a *aprovar por exceção*. A máquina prepara, avisa e segue sozinha, a menos que ele vete. O que continua com ele é o que protege o canal: a voz e o sim final aos fatos.

Os tempos são estimativas; medir nas primeiras semanas.

## Mapa

| Etapa | Hoje (proposta do plano) | Automatizado | Ferramenta | Custo |
|---|---|---|---|---|
| Dar a partida | O dono pede cada etapa | A semana roda sozinha e o avisa no celular | Tarefas agendadas do Claude Code | Nenhum extra |
| Escolher tema | A cada vídeo | Uma vez por mês, aprova 4 temas de uma lista | Pesquisa automática do nicho (API oficial do YouTube) | Grátis |
| Escolher gancho e título | A cada vídeo | O Claude escolhe; o dono só veta | — | — |
| Escolher capa | A cada vídeo | 3 capas geradas; o "Testar e comparar" do YouTube escolhe a vencedora | Remotion + YouTube Studio | Grátis |
| Revisar fatos | Ler o roteiro todo | Ler só a lista "pontos de atenção" | Checagem com duas fontes por número | — |
| Reescrever no seu jeito | Reescrever o roteiro | O Claude já escreve no jeito dele | Perfil de fala tirado das gravações | — |
| Gravar | Gravar sem errar, um vídeo por vez | Gravar 2 ou 3 de uma vez, errando à vontade | Teleprompter + corte automático de erros | Grátis (microfone já existe) |
| Publicar | Subir e agendar à mão em 4 redes | Agendado sozinho, com aviso e prazo para cancelar | Zernio | US$ 0 a 6 por mês |
| Responder comentários | Ler e responder | Rascunhos prontos; aprova em lote | Claude + caixa de entrada do Zernio | — |
| Acompanhar números | Abrir o Studio | Relatório semanal no celular | API de Analytics do YouTube + tarefa agendada | Grátis |

## 1. A semana roda sozinha

O Claude Code em nuvem aceita tarefas agendadas. Exemplo de semana:

- **Sexta de manhã:** o Claude pesquisa o próximo tema da fila, escreve o roteiro e manda aviso: "roteiro pronto, 4 pontos para conferir".
- **Depois que a gravação chega:** monta o vídeo, os cortes, as capas e a descrição, agenda tudo e avisa: "agendado para quinta às 18h; cancele até lá se quiser mudar algo".
- **Segunda de manhã:** relatório da semana.

O dono só entra quando é avisado.

## 2. Escolher: de toda semana para uma vez por mês

- Uma sessão por mês para aprovar 4 temas da fila (`decisoes-pendentes.md`).
- **Pesquisa de tema automática:** a API oficial do YouTube (grátis) lista os vídeos do nicho e permite o cálculo "views ÷ inscritos" do método, sem raspagem e sem Apify.
- **Gancho e título:** o Claude escolhe e justifica; o dono só veta.
- **Capa:** três versões; o YouTube mostra cada uma para parte do público e fica com a que tem mais clique.

## 3. Revisar: ler 5 itens, não o roteiro inteiro

- Todo número e toda data conferidos em **duas fontes**. Divergência ou fonte única vira item da lista "pontos de atenção".
- O dono confere só essa lista: o que ele sabe de futebol e o que a pesquisa não fechou. A regra de revisão continua, mas fica concentrada no que importa.

## 4. Reescrever: o Claude aprende o jeito dele falar

As gravações já são transcritas. Com 2 ou 3 delas, dá para montar um perfil de fala (palavras que ele usa, ritmo, expressões) e escrever o roteiro já nesse jeito. A reescrita vira, no máximo, troca de algumas frases.

## 5. Gravar: a maior economia sem perder a voz

A gravação é a maior proteção do canal contra o rótulo de "conteúdo inautêntico". Em vez de tirar a voz, tirar o trabalho em volta dela:

- **Teleprompter:** página com o roteiro rolando no ritmo dele, aberta no celular ou no computador.
- **Errou, repete a frase e segue.** O pipeline compara a gravação com o roteiro e fica com a última tentativa de cada frase. Sem edição e sem regravar tudo. **Feito em 27/11/2026:** `ferramentas/limpar_tentativas.py`.
- **Gravar 2 ou 3 roteiros na mesma sessão**, uma vez a cada duas ou três semanas.

**Voz clonada do próprio dono:** é possível (ElevenLabs, plano pago) e é a voz dele, mas sintética. Contraria a regra atual do projeto e aumenta o risco de o canal ser lido como produção automática. Opção para reavaliar depois de 10 vídeos publicados, talvez só para os cortes.

## 6. Publicar: o Zernio

**O que é:** API de agendamento e publicação em várias redes, com YouTube, Instagram, TikTok e Facebook, e conector para o Claude.

**Preço atual (site do Zernio):** cobra por conta conectada, com todos os recursos incluídos. As duas primeiras contas são grátis; da terceira à décima, US$ 6 por conta por mês. YouTube + Instagram + TikTok = 3 contas ≈ **US$ 6 por mês**. Listagens antigas mostram preços por plano, que o próprio Zernio diz ter abandonado.

**Por que ajuda no YouTube:** vídeo enviado pela API do YouTube por um projeto não auditado fica travado como privado. Fazer a nossa própria auditoria no Google é grátis, mas lenta e incerta. Um serviço já auditado resolve isso. **Ponto a confirmar no teste:** se o Zernio publica no YouTube como público ou agendado.

**Riscos:**
- Ele recebe permissão para postar no canal. A permissão é revogável a qualquer momento nas configurações da conta Google.
- Não encontrei avaliação independente; o selo de parceiro da Meta é declarado por ele mesmo.
- É empresa pequena: se fechar, volta-se ao agendamento manual, sem perder nada.

**Como testar com segurança:**
1. Conectar primeiro um canal de teste, não o principal.
2. Publicar um vídeo agendado e um corte.
3. Conferir se saiu público, no horário, com título, descrição, capa e legenda.
4. Só então conectar as contas do canal.

**Trava de segurança:** tudo é agendado com 24 horas ou mais de antecedência, e o dono recebe o aviso antes de sair.

## 7. Comentários

O Claude lê os comentários e prepara as respostas; o dono aprova em lote, uma vez por semana. Resposta automática sem revisão não é recomendada: comentário de torcida é terreno de provocação, e uma resposta errada pesa mais que a falta de resposta.

## 8. Números

A API de Analytics do YouTube é oficial e grátis, só de leitura. Uma tarefa semanal gera o relatório (views, retenção, clique na capa, inscritos por vídeo) e manda para o celular. Usa autorização só de leitura, separada da de publicação.

## Ordem de construção

1. Corte automático de erros de gravação e teleprompter. Vale desde o piloto.
2. Checagem com duas fontes e lista de pontos de atenção.
3. Comandos do projeto por etapa (decisão 8).
4. Tarefas agendadas e avisos no celular.
5. Zernio, quando o canal existir, primeiro em teste.
6. Relatório semanal, depois do primeiro vídeo publicado.

## Fontes

- Zernio, preço por conta: [página de preços](https://zernio.com/pricing) · [blog do Zernio](https://zernio.com/blog/pay-per-account-pricing)
- YouTube, vídeo de projeto não auditado fica privado: [Google, Videos: insert](https://developers.google.com/youtube/v3/docs/videos/insert) · [Google, auditoria de cota e conformidade](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits)
