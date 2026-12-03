---
name: cacar-ganchos
description: Etapa A (Adaptar) do Sprint POMAR do Clube do Valor Negócios. Lê a transcrição do tronco (o vídeo longo que a pessoa gravou e publicou no YouTube), acha o que já saiu quase pronto da fala (low hanging fruit) e cruza a fala com os ~950 ganchos validados para sugerir ideias de carrossel, post de LinkedIn e tweet, cada uma presa a um trecho literal do que a pessoa disse. Salva tudo num ganchos-<tema>.md e a pessoa escolhe de 4 a 5 ideias. Use quando alguém disser "caçar ganchos", "achar os ganchos", "o alfaiate de ganchos", "o que dá pra tirar desse vídeo", "transformar meu vídeo em posts", "derivados do tronco", "etapa A do POMAR", ou colar a transcrição de um vídeo do YouTube pedindo ideias de conteúdo. Não escreve a peça final: isso é carrossel-tweet, linkedin ou tweet.
---

# /pomar-conteudo:cacar-ganchos: o alfaiate de ganchos

**O que é:** você gravou o tronco, publicou no YouTube e copiou a transcrição. Esta skill lê a
sua fala com dois olhares, nesta ordem:
1. **O que já saiu quase pronto** (low hanging fruit): frases e histórias que já são um post.
2. **O alfaiate:** pega a estrutura de ganchos que já provaram que funcionam (a base tem ~950,
   de YouTube e Instagram) e veste com uma história, opinião ou exemplo REAL da sua fala.

Você escolhe de 4 a 5 ideias, e cada uma vai para a skill que escreve a peça.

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

**Regras de escrita (valem para tudo que a skill escreve):** português do Brasil; fale com a
pessoa por "você"; **nunca use travessão** (— ou –), nem no gancho adaptado, nem no gancho de
origem copiado da base: troque por dois-pontos, vírgula ou ponto; sem fecho do tipo "faz
sentido pra você?"; sem jargão de guru; emoji só se a pessoa usar.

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
- **A transcrição do tronco** (obrigatória): arquivo `.txt`/`.md` ou texto colado no chat.
  Ela vem do YouTube: abrir o vídeo, "...mais" na descrição, "Mostrar transcrição", copiar.
  - Se veio colada, salvar como `transcricao-<tema>.txt` na pasta em que a pessoa está.
  - Tirar as marcas de tempo (linhas como `0:00`, `12:34`) e juntar as linhas. **Não mudar
    nenhuma palavra:** a transcrição automática erra, mas o trecho citado tem que bater com ela.
  - Menos de 300 caracteres: pedir o texto inteiro.
- **O Documento de Raízes** (opcional): se a pessoa tiver, ler. Ele dá contexto (histórias,
  opiniões, método) e pode fornecer a prova que faltou na fala. O trecho de cada ideia continua
  vindo da transcrição.
- **O `<tema>`:** o título do vídeo ou do card, em poucas palavras, sem acento e com hífen
  (ex.: `processo-comercial`). Perguntar se não estiver claro.
- Lembrar em uma linha: a mesma transcrição entra no NotebookLM da pessoa (as raízes crescem).

## Etapa 2: Primeiro olhar, o que já saiu quase pronto
Ler a transcrição inteira e achar **de 2 a 3 low hanging fruits**: frases ou histórias que já
saíram quase prontas como post. Sinais: uma frase de efeito dita de primeira; uma opinião
contra o consenso; uma história com começo, virada e fim em poucas frases; um número que a
pessoa falou e que surpreende; uma lista que ela enumerou. Aqui não tem gancho de origem.

## Etapa 3: Filtrar a base de ganchos
Rodar, a partir da pasta desta skill (o Claude Code mostra o caminho dela ao carregar):
```
python scripts/filtrar_ganchos.py "<caminho da transcricao>"
```
(No Mac/Linux pode ser `python3`. Não precisa instalar nada.) Sai uma lista de ~150 ganchos
no formato `id|molde reusável|tipo|gancho original`: os 90 mais parecidos com a fala e mais 6
de cada tipo, para não ficar tudo num tipo só. É a mesma seleção do Sistema POMAR. Ler só essa
lista; a base inteira está em `references/ganchos.json`
(`[exemplo, molde, tipo, tema, plataforma, formato]`) e só se abre para buscar um tipo
específico.

## Etapa 4: O alfaiate ⛔ GATE
Achar **de 4 a 5 adaptações** em que uma história, opinião ou exemplo REAL da fala casa com
um gancho validado. Usar o **molde** e preencher os colchetes com o conteúdo da pessoa.
Preferir variedade de tipos (não 5 "Número/Lista").

Cada ideia (as low hanging e as adaptações) leva:
- **formato sugerido:** `carrossel` (história ou método com vários passos, que pede prova na
  tela), `LinkedIn` (caso ou opinião com lição de negócio para quem decide a compra, ótimo para
  B2B e wealth) ou `tweet` (uma ideia afiada só: o teste barato);
- **o gancho adaptado:** pronto para ser a primeira frase da peça;
- **o gancho validado de origem e o tipo** (low hanging: "já saiu quase pronto da sua fala");
- **o trecho literal da fala** que sustenta a ideia (até 300 caracteres);
- **o que falta**, se faltar: "o gancho pede o resultado do cliente; você não disse o número.
  Tem esse dado?" (A LEI).

Antes de apresentar, conferir cada ideia: o trecho existe na transcrição, igual? Todo número
do gancho adaptado está no trecho ou nas raízes? Tem travessão em algum lugar? Corrigir antes.

Salvar o arquivo (Etapa 5) e apresentar a lista numerada no chat. **GATE: a pessoa escolhe de
4 a 5 ideias** (pode pedir para trocar uma, mudar o formato ou "achar de novo").

## Etapa 5: O arquivo `ganchos-<tema>.md`
Na pasta em que a pessoa está, em UTF-8:
```markdown
# Ganchos: <título do vídeo>
Vídeo: <link do YouTube, se a pessoa tiver> · Transcrição: transcricao-<tema>.txt · <data>

## O que já saiu quase pronto
### 1. <gancho adaptado>
- Formato sugerido: tweet
- Origem: low hanging fruit, já saiu quase pronto da sua fala
- Da sua fala: "<trecho literal>"

## Ganchos validados, adaptados à sua fala
### 3. <gancho adaptado>
- Formato sugerido: carrossel
- Gancho validado: "<gancho original da base>" · <tipo>
- Molde: <molde>
- Da sua fala: "<trecho literal>"
- Falta: <só se faltar prova>

## Escolhidas
<preenchido depois do GATE: os números escolhidos e o formato final de cada um>
```
Depois do GATE, preencher "Escolhidas" e acrescentar no `historico` do perfil:
`{"data": "AAAA-MM-DD", "tema": "<tema>", "arquivo": "<caminho do ganchos-<tema>.md>"}`.

## Etapa 6: Próximo passo
Fechar com uma tabela: cada ideia escolhida, o formato e a skill que escreve a peça.
| Formato | Skill |
|---|---|
| carrossel (Instagram e também LinkedIn, como documento) | `/pomar-conteudo:carrossel-tweet` |
| post de LinkedIn | `/pomar-conteudo:linkedin` |
| tweet (X e Threads) | `/pomar-conteudo:tweet` |

Dizer que as três leem o `ganchos-<tema>.md` desta pasta: basta chamar a skill e dizer o
número da ideia. E lembrar a meta da etapa A: sair com a semana agendada.

---

## Armadilhas conhecidas
| Sintoma | Causa | Saída |
|---|---|---|
| Gancho adaptado com número que a pessoa não falou | o molde pedia `[N]` ou `[valor]` | trocar de molde ou perguntar o dado; nunca estimar |
| Trecho "literal" que não está na transcrição | o trecho foi resumido ou corrigido | copiar de novo da transcrição, com os erros dela |
| Travessão no texto | veio do gancho original da base | trocar por dois-pontos ao copiar |
| Ideias todas iguais | um tipo de gancho domina a lista | variar o tipo; o filtro já traz 6 de cada |
| Acento quebrado (Ã©) no Windows | arquivo lido sem UTF-8 | ler e gravar sempre com `encoding="utf-8"` |
| Gancho de notícia (Newsjacking) sem notícia na fala | o molde depende de um fato do dia | só usar se a pessoa comentou o fato no vídeo |
