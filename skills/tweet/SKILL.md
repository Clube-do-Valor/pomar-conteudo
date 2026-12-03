---
name: tweet
description: Especialista em tweets (X e Threads) do Sprint POMAR do Clube do Valor Negócios. Tira de 5 a 8 tweets da transcrição do tronco ou de uma ideia escolhida no cacar-ganchos, cada um de pé sozinho, até 280 caracteres, na voz de quem gravou e em formatos variados (opinião forte, lista curta, história em 3 linhas, antes e depois, pergunta que provoca); monta um fio quando a ideia pede. Marca quais têm cara de virar carrossel depois, porque na etapa R o que passa da média do perfil sobe de formato. Use quando alguém disser "tweet", "tweets", "post pro X", "post pro Threads", "fio", "thread", "tira uns tweets desse vídeo", "a ideia 2 vira tweet", "teste barato". Não é o carrossel em formato de tweet (isso é carrossel-tweet) nem post de LinkedIn (skill linkedin).
---

# /pomar-conteudo:tweet: o teste barato

**O que é:** o tweet é o jeito mais barato de descobrir qual ideia sua repercute. Esta skill
tira da sua fala de 5 a 8 tweets, cada um com uma ideia sua, na sua voz. Eles vão para o X e
para o Threads (e podem virar post estático: imagem com o texto). O que passar da média do
seu perfil, na etapa R, sobe de formato: carrossel, reels, anúncio.
Referência de formatos e exemplos: `references/tweet.md`.

**O método (o mesmo do Sistema POMAR):** se funcionou em A, funciona em B. Testa pequeno,
descobre o que repercute, escala. No tweet não precisa de gancho validado: o próprio tweet é o
teste. Se a ideia veio do cacar-ganchos com um gancho validado, ele entra na primeira frase.

**As regras do formato (não mudam):**
1. **Cada tweet fica de pé sozinho.** Quem lê não viu o vídeo. Sem "como eu disse", sem
   depender do tweet anterior.
2. **Até 280 caracteres** (conferido pelo script). Cabe no X e no Threads.
3. **Uma ideia por tweet**, sua, com as suas palavras.
4. **Formatos variados** no mesmo lote: opinião forte, lista curta, história em 3 linhas,
   antes e depois, pergunta que provoca. No máximo 2 do mesmo formato.
5. **Sem hashtag, sem link e sem emoji** no tweet (link da porta fica no perfil). Se você
   usa emoji no seu jeito de escrever, no máximo um.

**⚖️ A LEI: só usa o que você falou.** Número, resultado, cliente e caso só se estiverem na
transcrição ou nas raízes. Opinião em 1ª pessoa só se você disse. Faltou prova, a skill
pergunta. Nome de cliente só com a sua permissão.

**Regras de escrita:** português do Brasil; com você, a skill fala por "você"; o tweet vai na
SUA voz; **nunca travessão** (— ou –): dois-pontos, vírgula ou ponto; sem fecho do tipo "faz
sentido pra você?"; sem jargão de guru; nada de regra de algoritmo afirmada como fato (melhor
horário, frequência ideal).

**As etapas são 5.** As com ⛔ GATE terminam em: apresentar, esperar o OK, só então avançar.

---

## Etapa 0: Perfil ⛔ GATE só na primeira vez
**Onde:** `~/.pomar/perfil.json`, o mesmo das três skills do POMAR:
```json
{"nome": "", "nome_exibicao": "", "empresa": "", "oque_vende": "", "nicho": "",
 "programa": "", "porta_tipo": "", "porta_link": "",
 "instagram": "", "linkedin": "", "x": "", "historico": []}
```
- **Existe →** confirmar em UMA linha e seguir.
- **Não existe →** procurar antes `~/carrossel-tweet/perfis/*.json` e reaproveitar `nome`,
  `nome_exibicao` e `instagram`. Perguntar só o que faltar, numa mensagem: nome e empresa; o que
  vende e para quem; nicho; programa (CAN ou WSC); a porta de venda e o link; o @ no X e no
  Threads, se tiver. Gravar em UTF-8 e não perguntar de novo.

## Etapa 1: Entrada
- **Uma ou mais ideias do `ganchos-<tema>.md`** (da skill cacar-ganchos) na pasta em que você
  está: pegar pelo número e abrir a transcrição citada no arquivo para ter o contexto.
- **Ou a transcrição** (arquivo ou colada): ler inteira. Se veio colada, salvar como
  `transcricao-<tema>.txt` na pasta atual.
- O Documento de Raízes, se houver, entra como contexto e prova.

## Etapa 2: Garimpo
Listar, só para você ver, as ideias da fala que cabem num tweet, cada uma com o trecho literal:
opiniões contra o consenso, frases de efeito ditas de primeira, números que você falou, listas
que você enumerou, histórias curtas com virada, comparações antes e depois. Uma ideia por linha.

## Etapa 3: Os tweets ⛔ GATE
Escrever **de 5 a 8 tweets**, em formatos variados (`references/tweet.md`). Cada um com:
- o formato (opinião forte, lista curta, história em 3 linhas, antes e depois, pergunta que
  provoca);
- o texto, num bloco de código (para copiar e para o script conferir);
- o trecho da fala que sustenta;
- **"cara de carrossel"** quando tiver: história com passos, método, lista que dá para abrir,
  um caso com prova que ficaria melhor na tela. Dizer em meia frase por quê.

**Fio:** quando uma ideia pede mais espaço (um método em passos, um caso com começo, meio e
fim), montar um fio de 4 a 7 tweets: o primeiro de pé sozinho, com o gancho; um ponto por
tweet; o último com a lição e o próximo passo (a porta de venda, sem link no texto). Fio conta
como um item do lote e tem quase sempre cara de carrossel.

Salvar em `tweets-<tema>.md` na pasta atual (se já existir, acrescentar no fim com a data) e
rodar, a partir da pasta desta skill:
```
python scripts/conferir_tweets.py "<caminho do tweets-<tema>.md>"
```
(No Mac/Linux pode ser `python3`.) Corrigir o que o script marcar (passou de 280, travessão,
fecho proibido) antes de mostrar. **GATE:** você escolhe quais ficam, pede ajuste ou troca.

## Etapa 4: A semana e a memória
- Sugerir a ordem de publicação dos escolhidos na semana (um por dia, alternando formatos).
  Horário é escolha sua: não há regra comprovada.
- Lembrar: anotar o link de cada tweet no ar. Na etapa R (dia 14), compare com a média do seu
  perfil; o que passou da média e tem "cara de carrossel" vai para
  `/pomar-conteudo:carrossel-tweet`.
- Acrescentar no `historico` do perfil: `{"data", "tema", "formato": "tweet", "arquivo"}` e, no
  `ganchos-<tema>.md`, marcar as ideias usadas como "escrita: tweet".

---

## Armadilhas conhecidas
| Sintoma | Causa | Saída |
|---|---|---|
| Tweet que só faz sentido para quem viu o vídeo | referência ao contexto da gravação | reescrever com sujeito e assunto explícitos |
| Lote com 5 listas | um formato dominou | no máximo 2 do mesmo formato |
| Passou de 280 | frase de transição sobrando | cortar adjetivo e conectivo antes de cortar a ideia |
| Tweet "de coach", genérico | conselho sem nada da pessoa | trazer a palavra, o número ou o caso que ela usou |
| Número que a pessoa não disse | o modelo arredondou ou inventou | apagar e perguntar |
| Travessão no texto | hábito de escrita de IA | o script acusa; trocar por dois-pontos ou ponto |
