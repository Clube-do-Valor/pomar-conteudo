---
name: cacar-ganchos
description: Etapa A (Adaptar) do Sprint POMAR do Clube do Valor Negócios. Lê a transcrição do tronco (o transcricao.txt que a skill editar-tronco grava, ou a do YouTube colada), acha o que já saiu quase pronto da fala (low hanging fruit) e cruza a fala com os ~950 ganchos validados para sugerir ideias de carrossel, post de LinkedIn e tweet para o X, cada uma presa a um trecho literal e ao minuto em que foi dito. Salva tudo num ganchos-<tema>.md numerado por formato (Carrossel 1, LinkedIn 1, Tweet 1) e a pessoa escolhe pelo menos 5 ideias. Use quando alguém disser "caçar ganchos", "achar os ganchos", "o alfaiate de ganchos", "o que dá pra tirar desse vídeo", "transformar meu vídeo em posts", "derivados do tronco", "etapa A do POMAR", "use a transcrição transcricao.txt", ou colar a transcrição de um vídeo pedindo ideias de conteúdo. Não escreve a peça final: isso é carrossel-tweet, linkedin ou tweet.
---

# /pomar-conteudo:cacar-ganchos: o alfaiate de ganchos

**O que é:** você gravou o tronco, editou e publicou. Esta skill lê a sua fala com dois
olhares, nesta ordem:
1. **O que já saiu quase pronto** (low hanging fruit): frases e histórias que já são um post.
2. **O alfaiate:** pega a estrutura de ganchos que já provaram que funcionam (a base tem ~950,
   de YouTube e Instagram) e veste com uma história, opinião ou exemplo REAL da sua fala.

**Meta da etapa A:** pelo menos 5 peças, misturando carrossel, LinkedIn e X (tweet). Você
escolhe pelo menos 5 ideias (pode escolher mais), e cada uma vai para a skill que escreve a peça.

**O método (o mesmo do Sistema POMAR, não muda):**
- **Rouba o gancho, não o conteúdo.** Do gancho validado vem só a estrutura (o molde). O
  conteúdo é sempre seu.
- **Se funcionou em A, funciona em B.** Testa pequeno (tweet), descobre o que repercute e
  escala (carrossel, reels, anúncio). Quem decide o que sobe de formato é o público, na etapa R.
- **Autenticidade é o que a IA não substitui:** histórias, opiniões contra o consenso e
  exemplos que só você tem.

**⚖️ A LEI: só usa o que a pessoa falou.** Número, resultado, cliente, caso e opinião só entram
se estiverem na transcrição (ou no Documento de Raízes). Se o molde do gancho pede um número
que a fala não tem, troque de molde ou pergunte à pessoa. Nunca preencha com um número
"razoável". Todo `trecho` é copiado da transcrição, palavra por palavra.

**Regras de escrita:** português do Brasil; fale com a pessoa por "você"; **nunca use
travessão** (— ou –), nem no gancho de origem copiado da base: troque por dois-pontos, vírgula
ou ponto; sem fecho do tipo "faz sentido pra você?"; e nada dos sinais de "cara de IA" de
`../_comum/sinais-de-ia.md` (a pasta `_comum` fica ao lado da pasta desta skill), salvo se a
pessoa fala assim.

**As etapas são 6.** As com ⛔ GATE terminam em: apresentar, esperar o OK, só então avançar.

---

## Etapa 0: Perfil ⛔ GATE só na primeira vez
**Onde:** `~/.pomar/perfil.json` (no Windows, `C:\Users\<você>\.pomar\perfil.json`). É o mesmo
arquivo para as três skills do POMAR (cacar-ganchos, linkedin, tweet).
```json
{"nome": "", "nome_exibicao": "", "empresa": "", "oque_vende": "", "nicho": "",
 "programa": "", "porta_tipo": "", "porta_link": "",
 "instagram": "", "linkedin": "", "x": "", "historico": []}
```
- **Existe →** confirmar em UMA linha ("sigo com o perfil de Fulana, consultoria de wealth,
  porta: diagnóstico?") e seguir.
- **Não existe →** antes de perguntar, procurar `~/carrossel-tweet/perfis/*.json` (o perfil da
  skill carrossel-tweet): se tiver, reaproveitar `nome`, `nome_exibicao` e `instagram` sem
  perguntar de novo (se houver mais de um perfil lá, perguntar qual é o da pessoa).
  Perguntar só o que faltar, numa mensagem só:
  1. o nome (como deve aparecer) e a empresa;
  2. o que vende e para quem (uma frase) e o nicho;
  3. o programa: CAN (empresa de serviço B2B) ou WSC (consultoria de investimentos, wealth);
  4. **a porta de venda:** uma destas: "Agendar reunião ou diagnóstico", "WhatsApp com
     mensagem pronta", "Webinário", "Landing page", "Ainda não tenho"; e o link que está na bio.
     Se for "Ainda não tenho": avisar que nesta etapa a pessoa cria a landing page chamando
     para uma reunião de análise, e seguir assim mesmo.
- Criar a pasta `~/.pomar/` se não existir. Gravar em UTF-8.

## Etapa 1: Entrada
- **A transcrição do tronco** (obrigatória), em geral o **`transcricao.txt`** que a skill
  editar-tronco grava na pasta de edição do vídeo (dentro da pasta POMAR). Formato: uma linha
  por trecho, `[m:ss] texto` ou `[h:mm:ss] texto`. Se a pessoa disse só "transcricao.txt",
  procurar na pasta atual e, se não estiver, nas subpastas da pasta POMAR; se achar mais de
  um, perguntar qual.
- **Ou a do YouTube colada** ("...mais" na descrição, "Mostrar transcrição", copiar). Ela vem
  com o tempo numa linha e o texto na outra: converter para o mesmo formato `[m:ss] texto`, sem
  mudar nenhuma palavra, e salvar como `transcricao.txt` na pasta atual.
- **Nunca corrigir a fala:** a transcrição automática erra, mas o trecho citado tem que bater
  com ela. As marcas `[m:ss]` ficam: são o minuto de cada trecho (serve para cortar Reels na
  etapa R).
- Menos de 300 caracteres de texto: pedir o arquivo inteiro.
- **O Documento de Raízes** (opcional): se a pessoa tiver, ler. Ele dá contexto e pode
  fornecer a prova que faltou na fala. O trecho de cada ideia continua vindo da transcrição.
- **O `<tema>`:** o título do vídeo ou do card, em poucas palavras, sem acento e com hífen
  (ex.: `processo-comercial`). Perguntar se não estiver claro.
- Lembrar em uma linha: a mesma transcrição entra no NotebookLM da pessoa (as raízes crescem).

## Etapa 2: Primeiro olhar, o que já saiu quase pronto
Ler a transcrição inteira e achar **de 2 a 3 low hanging fruits**: trechos que já saíram
quase prontos como post. Aqui não tem gancho de origem.

**Cada ideia (desta etapa e da próxima) tem um tipo de átomo**, e o formato sai dele:

| Átomo | O que é | Formato | Alternativa |
|---|---|---|---|
| Frase citável | uma frase de efeito dita de primeira | tweet | LinkedIn (abrindo o post) |
| História | começo, virada e fim, com gente e momento | LinkedIn | carrossel, se tiver passos e prova para a tela |
| Dica tática | um como-fazer com passos | carrossel | fio no X |
| Opinião contra o consenso | o que a pessoa pensa e o mercado não | tweet | LinkedIn, se vier com caso |
| Número ou dado | um número que a pessoa falou e que surpreende | tweet | carrossel, se tiver a prova (print, documento) |
| Bastidor | como é por dentro: o dia, o erro, a decisão | LinkedIn | tweet (história em 3 linhas) |

**No máximo 2 ideias do mesmo átomo** na lista inteira. Passar da coluna "Formato" para a
"Alternativa" só para equilibrar a mistura (a lista precisa ter os três formatos).

## Etapa 3: Filtrar a base de ganchos
Rodar, a partir da pasta desta skill (o Claude Code mostra o caminho dela ao carregar):
```
python scripts/filtrar_ganchos.py "<caminho do transcricao.txt>"
```
(No Mac/Linux pode ser `python3`. Não precisa instalar nada.) Sai uma lista de ~150 ganchos
no formato `id|molde reusável|tipo|gancho original`: os 90 mais parecidos com a fala e mais 6
de cada tipo. É a mesma seleção do Sistema POMAR. Ler só essa lista; a base inteira está em
`references/ganchos.json` (`[exemplo, molde, tipo, tema, plataforma, formato]`).

**Moldes com cara de IA:** antes de usar um molde, conferir contra `../_comum/sinais-de-ia.md`.
Molde com contraste encenado ("Não é sobre [X]. É sobre [Y]"), pergunta que se responde, "sem
X, sem Y" ou trio forçado fica marcado `(cara de IA)` e só entra se a pessoa fala assim na
transcrição.

## Etapa 4: O alfaiate ⛔ GATE
Achar **pelo menos 5 adaptações** em que uma história, opinião ou exemplo REAL da fala casa com
um gancho validado. Usar o **molde** e preencher os colchetes com o conteúdo da pessoa.
Somando com as low hanging, a lista tem de 7 a 9 ideias, com os três formatos.

Cada ideia leva:
- **formato** (carrossel, LinkedIn ou tweet) e **átomo** (pela tabela da Etapa 2);
- **o gancho adaptado:** pronto para ser a primeira frase da peça;
- **o gancho validado de origem e o tipo** (low hanging: "já saiu quase pronto da sua fala");
- **o trecho literal da fala** (até 300 caracteres) **e o minuto** `[m:ss]` em que começa;
- **o que falta**, se faltar: "o gancho pede o resultado do cliente; você não disse o número.
  Tem esse dado?" (A LEI).

**Antes de apresentar, quatro conferências em cada ideia:**
1. **O trecho** existe na transcrição, igual, e o minuto é o da linha em que ele começa.
2. **O teste da promessa:** se o gancho promete "3 erros", "5 passos", "o motivo", o trecho (ou
   a transcrição perto dele) tem os 3 erros, os 5 passos, o motivo. Se não tem, o número do
   gancho muda para o que a fala tem, ou troca o molde.
3. **Todo número** do gancho adaptado está na fala ou nas raízes.
4. **O tamanho do gancho pelo formato de destino**, rodando o conferidor (da pasta desta skill):
   ```
   python ../_comum/conferir.py --texto "<gancho adaptado>" --formato <tweet|linkedin|carrossel> --so-gancho --voz "<transcricao.txt>"
   ```
   Tweet até 280; LinkedIn até ~140 (o que aparece antes do "ver mais"); carrossel até ~125
   (o visível da legenda). O conferidor mostra a contagem e acusa os sinais de IA. Corrigir e
   rodar de novo até zerar.

Salvar o arquivo (Etapa 5) e apresentar a lista no chat, agrupada por formato, com a mesma
numeração do arquivo. **GATE: a pessoa escolhe pelo menos 5 ideias** (pode escolher mais, pedir
para trocar uma, mudar o formato ou "achar de novo"). Se a escolha deixar um formato de fora,
lembrar a meta (misturar carrossel, LinkedIn e X) e deixar a pessoa decidir.

## Etapa 5: O arquivo `ganchos-<tema>.md`
Na pasta em que a pessoa está, em UTF-8. **A numeração é por formato** (o Sistema POMAR pede
"a ideia número 2 de carrossel"): Carrossel 1, 2...; LinkedIn 1, 2...; Tweet 1, 2...
Se o formato de uma ideia mudar no GATE, renumerar e avisar.
```markdown
# Ganchos: <título do vídeo>
Vídeo: <link do YouTube, se a pessoa tiver> · Transcrição: <caminho do transcricao.txt> · <data>

## Carrossel
### Carrossel 1: <gancho adaptado>
- Átomo: dica tática
- Origem: gancho validado "<gancho original da base>" · <tipo>
- Molde: <molde>
- Da sua fala [12:34]: "<trecho literal>"
- Falta: <só se faltar prova>

## LinkedIn
### LinkedIn 1: <gancho adaptado>
- Átomo: história
- Origem: low hanging fruit, já saiu quase pronto da sua fala
- Da sua fala [3:05]: "<trecho literal>"

## Tweet (X)
### Tweet 1: <gancho adaptado>
...

## Escolhidas
<preenchido depois do GATE: "Carrossel 1, Carrossel 2, LinkedIn 1, Tweet 1, Tweet 3">
```
Depois do GATE, preencher "Escolhidas" e acrescentar no `historico` do perfil:
`{"data": "AAAA-MM-DD", "tema": "<tema>", "arquivo": "<caminho do ganchos-<tema>.md>"}`.

## Etapa 6: Próximo passo
Fechar com uma tabela: cada ideia escolhida (pelo número dentro do formato) e a skill que
escreve a peça.

| Formato | Skill |
|---|---|
| carrossel (Instagram e também LinkedIn, como documento) | `/pomar-conteudo:carrossel-tweet` |
| post de LinkedIn | `/pomar-conteudo:linkedin` |
| tweet (X e Threads) | `/pomar-conteudo:tweet` |

Dizer que as três leem o `ganchos-<tema>.md` desta pasta: basta chamar a skill e dizer, por
exemplo, "LinkedIn 1". E lembrar a meta da etapa A: pelo menos 5 peças e a semana agendada.

---

## Armadilhas conhecidas
| Sintoma | Causa | Saída |
|---|---|---|
| Gancho adaptado com número que a pessoa não falou | o molde pedia `[N]` ou `[valor]` | trocar de molde ou perguntar o dado; nunca estimar |
| Gancho promete "5 passos" e a fala tem 3 | o molde veio pronto com o número | teste da promessa: o número segue a fala |
| Trecho "literal" que não está na transcrição | o trecho foi resumido ou corrigido | copiar de novo da transcrição, com os erros dela |
| Minuto errado | contou a linha seguinte | o minuto é o da linha em que o trecho começa |
| Travessão ou "não é X, é Y" no gancho | veio do molde da base | o conferidor acusa; reescrever sem o vício |
| Ideias todas iguais | um átomo dominou | no máximo 2 do mesmo átomo |
| Acento quebrado (Ã©) no Windows | arquivo lido sem UTF-8 | ler e gravar sempre com `encoding="utf-8"` |
| Gancho de notícia (Newsjacking) sem notícia na fala | o molde depende de um fato do dia | só usar se a pessoa comentou o fato no vídeo |
