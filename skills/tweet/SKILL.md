---
name: tweet
description: Especialista em tweets (X e Threads) do Sprint POMAR do Clube do Valor Negócios. Escreve o tweet de uma ideia escolhida no cacar-ganchos ("Tweet 2", "a ideia número 2 de tweet" no ganchos-<tema>.md) ou tira de 5 a 8 tweets da transcrição do tronco, cada um de pé sozinho, até 280 caracteres, na voz de quem gravou e em formatos variados (opinião forte, lista curta, história em 3 linhas, antes e depois, pergunta que provoca, duas partes, escada); monta um fio quando a ideia pede. Dá 3 aberturas para o tweet mais forte, mostra a contagem, marca quais têm cara de virar carrossel e termina com o TÍTULO e o TEXTO DO TWEET separados para colar no Sistema POMAR. Use quando alguém disser "tweet", "tweets", "post pro X", "tweet para o X", "post pro Threads", "fio", "thread", "escreva o tweet da ideia número N", "tira uns tweets desse vídeo", "teste barato". Não é o carrossel em formato de tweet (isso é carrossel-tweet) nem post de LinkedIn (skill linkedin).
---

# /pomar-conteudo:tweet: o teste barato

**O que é:** o tweet é o jeito mais barato de descobrir qual ideia sua repercute. Esta skill
escreve, a partir da sua fala, tweets com uma ideia sua cada, na sua voz. Eles vão para o X e
para o Threads (e podem virar post estático: imagem com o texto). O que passar da média do
seu perfil, na etapa R, sobe de formato: carrossel, reels, anúncio.
Referência de formatos, fio e exemplos: `references/tweet.md`. Sinais de "cara de IA" a
evitar: `../_comum/sinais-de-ia.md` (a pasta `_comum` fica ao lado da pasta desta skill).

**O método (o mesmo do Sistema POMAR):** se funcionou em A, funciona em B. Testa pequeno,
descobre o que repercute, escala. No tweet não precisa de gancho validado: o próprio tweet é o
teste. Se a ideia veio do cacar-ganchos com um gancho validado, ele entra na primeira frase.

**As regras do formato (não mudam):**
1. **Cada tweet fica de pé sozinho.** Quem lê não viu o vídeo. Sem "como eu disse", sem
   depender do tweet anterior.
2. **Até 280 caracteres** no X (o Threads aceita até 500; a skill escreve para caber nos dois,
   e só passa de 280 se você pedir uma versão só para o Threads).
3. **Uma ideia por tweet**, sua, com as suas palavras.
4. **As 7 primeiras palavras** já dizem do que é o tweet e por que ler. É o que o olho pega
   rolando o feed.
5. **Sem hashtag, sem link e sem emoji** no tweet (link da porta fica no perfil ou numa resposta
   ao fio). Se você usa emoji no seu jeito de escrever, no máximo um.

**⚖️ A LEI: só usa o que você falou.** Número, resultado, cliente e caso só se estiverem na
transcrição ou nas raízes. Opinião em 1ª pessoa só se você disse. Faltou prova, a skill
pergunta. Nome de cliente só com a sua permissão.

**Regras de escrita:** português do Brasil; com você, a skill fala por "você"; o tweet vai na
SUA voz; **nunca travessão** (— ou –): dois-pontos, vírgula ou ponto; sem fecho do tipo "faz
sentido pra você?"; sem os sinais de `../_comum/sinais-de-ia.md`, salvo se você fala assim na
transcrição (na mesma frequência); nada de regra de algoritmo afirmada como fato (melhor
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

## Etapa 1: Entrada (dois modos)
- **Modo ideia** (o mais comum, vindo do Sistema POMAR): uma ideia do `ganchos-<tema>.md` na
  pasta em que você está. O número é **dentro do formato**: "a ideia número 2 de tweet" é a
  `### Tweet 2`. Ler gancho, átomo, trecho e minuto, e abrir a transcrição citada no arquivo
  (em geral o `transcricao.txt`) para o contexto. Se houver mais de um `ganchos-*.md`,
  perguntar qual.
- **Modo lote:** a transcrição (o `transcricao.txt`, formato `[m:ss] texto`, ou a do YouTube
  colada, salva como `transcricao.txt` na pasta atual). Aqui a skill tira de 5 a 8 tweets.
- O Documento de Raízes, se houver, entra como contexto e prova.

## Etapa 2: Garimpo
Listar, só para você ver, as ideias da fala que cabem num tweet, cada uma com o trecho literal
e o minuto: opiniões contra o consenso, frases de efeito ditas de primeira, números que você
falou, listas que você enumerou, histórias curtas com virada, comparações antes e depois.
(No modo ideia, o garimpo é só o trecho da ideia e o que está perto dele na fala.)

## Etapa 3: Os tweets ⛔ GATE
**Modo ideia:** escrever o tweet da ideia com **3 aberturas de tipos diferentes** (ex.: a cena,
o número da fala, a tese dita direto), cada uma com a contagem. Você escolhe uma.
**Modo lote:** escrever **de 5 a 8 tweets**, no máximo 2 do mesmo formato
(`references/tweet.md`); para o **mais forte** do lote, as mesmas 3 aberturas com contagem.

Cada tweet leva:
- o formato (opinião forte, lista curta, história em 3 linhas, antes e depois, pergunta que
  provoca, duas partes, escada);
- o texto, num bloco de código (para copiar e para o conferidor);
- o trecho da fala que sustenta, com o minuto;
- **"cara de carrossel"** quando tiver: história com passos, método, lista que dá para abrir,
  um caso com prova que ficaria melhor na tela. Dizer em meia frase por quê.

**Fio:** quando a ideia pede mais espaço (um método em passos, um caso com começo, meio e fim),
montar um fio de 4 a 7 tweets, com as regras de `references/tweet.md`: o primeiro de pé
sozinho, sem "Fio:" e sem "1/N", e com 3 aberturas para escolher; os do meio até 250
caracteres, um ponto cada; link só numa resposta depois do fio; um único próximo passo, no
último. Fio conta como um item do lote e tem quase sempre cara de carrossel.

**Antes de mostrar, dois testes em cada tweet:**
1. **As 7 primeiras palavras:** lendo só elas, dá para saber do que é e querer o resto?
2. **O teste do print:** alguém tiraria print e mandaria no grupo dos sócios? Se não, falta o
   detalhe da fala (a palavra, o número, o caso) que faz o tweet ser seu.

Salvar em `tweets-<tema>.md` na pasta atual (se já existir, acrescentar no fim com a data) e
rodar o conferidor, a partir da pasta desta skill:
```
python ../_comum/conferir.py "<caminho do tweets-<tema>.md>" --formato tweet --voz "<transcricao.txt>"
```
(Para o fio, salvar os tweets do fio num arquivo à parte, `fio-<tema>.md`, e usar
`--formato fio`. No Mac/Linux pode ser `python3`.) O conferidor mostra a contagem e acusa
tamanho, travessão e os sinais de IA. **Rodar, corrigir e rodar de novo até zerar.**
**GATE:** você escolhe quais ficam (e qual abertura), pede ajuste ou troca.

## Etapa 4: Entrega, a semana e a memória
**Terminar SEMPRE com o bloco separado**, um por tweet escolhido, para colar no Sistema POMAR:
```
TÍTULO
<a ideia do tweet em poucas palavras, até ~90 caracteres>

TEXTO DO TWEET
<o tweet, igual ao aprovado>
```
(Num fio, o TEXTO DO TWEET traz os tweets do fio em ordem, separados por uma linha em branco.)
- No modo lote, sugerir a ordem de publicação dos escolhidos na semana (um por dia,
  alternando formatos). Horário é escolha sua: não há regra comprovada.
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
| Passou de 280 (ou 250 no meio do fio) | frase de transição sobrando | cortar adjetivo e conectivo antes de cortar a ideia |
| Tweet "de coach", genérico | conselho sem nada da pessoa | teste do print: trazer a palavra, o número ou o caso dela |
| "Não é X, é Y", "O segredo? ..." | vício de texto de IA | o conferidor acusa; dizer direto, com o fato |
| Fio que abre com "Fio:" ou "1/7" | hábito | o primeiro tweet tem que funcionar sozinho |
| Número que a pessoa não disse | o modelo arredondou ou inventou | apagar e perguntar |
