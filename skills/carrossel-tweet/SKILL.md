---
name: carrossel-tweet
description: Carrossel de Instagram em FORMATO DE TWEET (1080x1350). Cada slide tem o cabeçalho de perfil (foto redonda, nome, @, selo só se a conta for verificada), texto em parágrafos curtos e, na maioria dos slides, o print da fonte que embasa o que está sendo dito. Fundo preto ou branco. Guarda o PERFIL de cada pessoa (foto, fundo, nome, @) e não pergunta de novo. Lê a ideia escolhida no ganchos-<tema>.md (skill cacar-ganchos) e a transcrição do vídeo, e entrega no fim o TÍTULO e o TEXTO DA LEGENDA para colar no Sistema POMAR. Use quando alguém pedir "carrossel tweet", "post estilo tweet", "carrossel estilo Ramiro", "print de tweet", "fio em carrossel", "escreva o carrossel da ideia N" ou trouxer uma notícia ou tema pra virar carrossel nesse formato. NÃO é o carrossel do toHook/OPEREX da Jo nem o JO NOTES.
---

# /carrossel-tweet: o tweet que vira carrossel, com a fonte no slide

**O que é:** um fio de tweet quebrado em slides. A voz é de quem posta (1ª pessoa, conversa),
e cada afirmação importante vem com a PROVA na tela: o print da notícia, do documento, do post
ou o quadro do próprio vídeo. É o formato do Ramiro (Clube do Valor); referência em
`references/carrossel.md`.

**As 4 regras do formato (não mudam):**
1. **A foto do perfil é pedida à pessoa** (arquivo). Não baixar do Instagram.
2. **Fundo branco ou preto.** Perguntar; os dois temas estão prontos.
3. **Nome e @ do Instagram** vão no cabeçalho de TODOS os slides. Perguntar como você quer
   que o nome apareça (ex.: "Ramiro Gomes Ferreira, CFP®").
4. **É carrossel, não imagem única.** O **slide 1 SEMPRE tem texto + a imagem da fonte** que
   embasa o conteúdo (o motor recusa sem ela). Os outros podem ter ou não, mas **a maioria
   deve ter** (o motor avisa abaixo de 60%).

**Selo de verificado:** só se a conta for verificada de verdade. Perguntar. Selo em conta
não verificada é fingir uma verificação: não fazer.

**⚖️ A LEI:** o texto afirma, a imagem prova. Dado sem fonte não entra. Número na tela
conferido em duas fontes. Se a fonte diz outra coisa, o texto muda, nunca o contrário.

**As etapas são 8.** As com ⛔ GATE terminam em: apresentar, esperar o OK, só então avançar.

---

## Etapa 0: Ambiente (uma vez por máquina)
- Python 3 + `pip install pillow`.
- Chrome ou Edge instalado (é ele que "fotografa" cada slide e os prints de fonte).
- ffmpeg, só se a fonte do slide 1 for um quadro do seu vídeo (`ffmpeg -version`; a skill
  editar-tronco ensina a instalar).
- Pasta da casa: `~/carrossel-tweet/` com `perfis/` e uma pasta por carrossel.

## Etapa 1: Perfil ⛔ GATE só na primeira vez
**Onde:** `~/carrossel-tweet/perfis/<nome-sobrenome>.json` + a foto na mesma pasta.
Modelo: `assets/perfil.modelo.json`.
- **Existe →** confirmar em UMA linha ("mesmo perfil: fundo preto, @fulano, sem selo?") e seguir.
- **Não existe →** antes de perguntar, ler `~/.pomar/perfil.json` (o perfil das skills do
  POMAR), se existir, e reaproveitar `nome`, `nome_exibicao` e `instagram`. Perguntar só o
  que faltar, nesta ordem:
  1. **a foto do perfil** (arquivo quadrado de preferência; se vier retangular, o motor
     recorta o centro, ou gravar `foto_recorte` [x0,y0,x1,y1]);
  2. **fundo branco ou preto**;
  3. **o nome como deve aparecer** e **o @ do Instagram**;
  4. **a conta é verificada?** (selo azul só se sim);
  5. o CTA padrão do último slide, se você tiver um ("Comenta PALAVRA e...").
- **A porta de venda** (para o CTA e a legenda): `porta_tipo` e `porta_link` do
  `~/.pomar/perfil.json`. Sem esse arquivo, usar o `cta_padrao` do perfil do carrossel; sem
  os dois, perguntar uma vez e gravar em `cta_padrao`.
- Ao fim de cada carrossel (Etapa 7): acrescentar em `historico` (data, tema, pasta) e em
  `fontes_confiaveis` o que funcionou. O histórico evita repetir tema e gancho.

## Etapa 2: Entrada e checagem ⛔ GATE
Uma destas, nesta ordem de preferência:
- **Uma ideia do `ganchos-<tema>.md`** (da skill cacar-ganchos) na pasta em que você está.
  É o caso do pedido "escreva o carrossel da ideia número N de carrossel": ler o arquivo
  inteiro em UTF-8, contar só as ideias com **Formato sugerido: carrossel** (ou as marcadas
  como carrossel em "Escolhidas") e pegar a N-ésima. Dela saem: o **gancho adaptado** (a
  base do slide 1), o **gancho validado de origem** (o molde), o **trecho literal da fala**,
  o **minuto** e o **"Falta"**, se houver. Depois abrir a transcrição: a que o arquivo cita
  ou o `transcricao.txt` da pasta de edição (procurar `transcricao*.txt` na pasta e nas
  vizinhas). Ler o entorno do trecho, uns 2 minutos antes e depois, para ter o caso inteiro
  com as suas palavras. Se o N não bater (há menos ideias de carrossel do que N), mostrar a
  lista e perguntar qual é.
- **Um tema, notícia, link ou caso** que você trouxe.

Pasta do carrossel: `~/carrossel-tweet/<pessoa>/<AAAA-MM-DD>-<tema>/`.
Tabela: afirmação que o carrossel vai fazer · fonte (link, documento ou "sua fala, min 12:40")
· veredito. Fonte primária sempre que existir; imprensa como apoio. Começar pelas
`fontes_confiaveis` do perfil. O que a ideia marcou como "Falta" vira pergunta para você,
nunca estimativa. Salvar como `checagem.md`.

**Quando a ideia vem só da fala** (sem notícia nem documento por trás): a fonte é o próprio
vídeo, e isso cumpre a regra do slide 1. Duas saídas válidas para a imagem:
- **Quadro do vídeo bruto** no minuto do trecho:
  `ffmpeg -ss <mm:ss> -i "<video>" -frames:v 1 -q:v 2 fonte-slide1.png`. Tirar 3 ou 4
  quadros perto do minuto e escolher um com rosto no quadro e olho aberto.
- **Print do vídeo publicado no YouTube** (`python scripts/capturar.py <link> <saida.png>`),
  com título e canal visíveis. Se tiver os dois, o print do YouTube prova mais (é público).
A `legenda` da imagem diz de onde veio: "Do meu vídeo no YouTube, min 12:40".

## Etapa 3: Esqueleto e roteiro ⛔ GATE
**Primeiro o esqueleto, com UMA pergunta só: "é um caso, uma lista ou uma opinião?"**
Decidir pelo trecho e pelo gancho; perguntar só se os dois deixarem dúvida.
- **Caso** (algo aconteceu, com você, com um cliente, com uma empresa): o esqueleto abaixo.
- **Lista** ("3 erros que...", "5 sinais de..."): slide 1 promete a contagem; um item por
  slide, cada um com sua prova; a lição; o CTA. **A contagem prometida no slide 1 é entregue
  exatamente**: prometeu 5, são 5 slides de item. Não inflar com slide de enchimento para
  chegar a um número; se o conteúdo só tem 4, o gancho diz 4.
- **Opinião** (você defende uma posição): a tese; o porquê, com prova; a objeção mais forte;
  **um slide dizendo o que NÃO está sendo criticado** (para quem concorda em parte não se
  sentir atacado); a lição; o CTA.

Depois o texto slide a slide, com a imagem planejada de cada um. Esqueleto de **caso**
(8 a 10 slides):
1. **Gancho:** o fato concreto e forte ("80 VOOS cancelados e milhares de passageiros
   FURIOSOS") + a tensão ("quem ajudou? as MAIORES concorrentes") + o laço aberto
   ("e o motivo disso é algo que eu acredito profundamente..."; **esse fecho só vale se for a
   voz real da pessoa**: se você não fala assim no vídeo, abrir o laço com as suas palavras).
   **Com a imagem da fonte.** Vindo do `ganchos-<tema>.md`, partir do gancho adaptado.
2. a 4. **O caso:** o que aconteceu, em ordem, um fato por slide, cada um com sua prova.
5. e 6. **A virada:** a lógica que pouca gente enxerga.
7. e 8. **A prova pessoal:** "eu já vivi isso", a história de quem posta (foto real, se houver).
9. **A lição**, curta.
10. **CTA** (o do perfil, ou perguntar).

Regras de texto:
- 1ª pessoa, frase de conversa, português do Brasil. Parágrafos de 1 a 3 linhas.
- Vindo de um vídeo, usar as palavras da transcrição sempre que der: o carrossel soa como você.
- Ênfase: CAIXA ALTA em 1 ou 2 palavras por slide OU `**negrito**`. Pouco, senão nada se destaca.
- Limite: ~65 palavras com imagem, ~95 sem (o motor avisa). Passou: dividir o slide.
- Sem hashtag, sem emoji, sem numeração de slide.
- **Nunca use travessão** (o traço longo nem o médio). Trocar por dois-pontos, vírgula ou ponto.
- Sem fecho de coach ("faz sentido pra você?", "bora?", "pensa nisso").
- **Não inventar a opinião de quem posta.** Conselho, recomendação ou opinião em 1ª pessoa
  ("o que eu recomendo...") só entra se a pessoa disse (no vídeo, no texto que mandou) ou
  aprovou. Se não, o slide vai marcado como SUGESTÃO no roteiro, pra você validar no gate.
- **Sinais de "cara de IA"** (cortar antes de mostrar o roteiro):
  - o contraste "não é X, é Y";
  - a pergunta que o próprio texto responde na linha seguinte;
  - o trio forçado (três adjetivos ou três itens só pelo ritmo);
  - a frase de efeito no fim do slide que só repete o que já foi dito;
  - aberturas encenadas: "A verdade é que", "Vou te contar um segredo", "E aqui está o ponto".
  **Exceção:** se você fala assim no vídeo, pode manter, na mesma frequência em que aparece
  na transcrição. Fora isso, cortar.

## Etapa 4: Imagens das fontes
- Print: `python scripts/capturar.py <url> <saida.png>` (Chrome em perfil temporário).
  No carrossel, `recorte` pega só a manchete (e a data e o veículo); `marcas` passa
  marca-texto no trecho que o texto do slide cita. Conferir as coordenadas numa grade antes.
- Página branca ou preta = site bloqueia robô → outra fonte.
- Post de rede social (LinkedIn, X): print do post, recortado no texto relevante.
- Quadro do seu vídeo: ver a Etapa 2 (ffmpeg no minuto do trecho ou print do YouTube).
- Foto (sua, de evento, de produto): com crédito ou licença na `legenda` se não for sua.
- Nunca editar o conteúdo de um print.

## Etapa 5: Slide 1 sozinho ⛔ GATE
Montar o `carrossel.json` completo (formato em `references/carrossel.md`), mas renderizar
**só o slide 1**: `python scripts/montar_tweet.py carrossel.json 1` → `slides/01.png`.
Mostrar e perguntar: **ele para o dedo sozinho, no feed e na grade do perfil?** Conferir:
- o gancho lido em 2 segundos, sem precisar do slide 2;
- a imagem da fonte legível no tamanho do celular (a manchete se lê sem zoom);
- reduzido a um quadradinho da grade do perfil, ainda dá para saber do que se trata.
Só com o OK no slide 1 o resto é montado. Mudou o gancho: mudar também a legenda (Etapa 7).

## Etapa 6: Montar o resto ⛔ GATE
`python scripts/montar_tweet.py carrossel.json` → `slides/01.png…` + `slides/folha.jpg`.
Mostrar a folha. Avisos do motor: slide 1 sem imagem (recusa), poucas imagens, texto
longo demais, conteúdo encostando na borda. Ajuste de um slide só:
`python scripts/montar_tweet.py carrossel.json 3`.

**Checklist de produção** (conferir antes de mostrar a folha):
- [ ] **Um CTA só, no último slide.** Nenhum "salva este post" ou "me segue" no meio.
- [ ] **No máximo 20 slides** (o limite do Instagram). O normal é de 8 a 10.
- [ ] **Número da capa = número entregue**: "5 erros" no slide 1, 5 slides de erro.
- [ ] **Texto legível no celular:** nenhum aviso de palavras nem de borda sem resolver;
      a fonte não encolheu a ponto de forçar a vista (abrir um PNG em tamanho de celular).
- [ ] A maioria dos slides com imagem de fonte; o slide 1 com certeza.
- [ ] Zero travessão e nenhum sinal de "cara de IA" que você não use na fala.

## Etapa 7: Legenda, entrega e memória
**A legenda do post** (o texto que vai abaixo do carrossel no Instagram):
- **Abre repetindo o gancho com contexto**, sem copiar o slide 1 palavra por palavra: quem
  leu a capa ganha uma camada a mais (quem, quando, por que importa).
- O Instagram aceita até **2.200 caracteres** e mostra só as **primeiras ~125** antes do
  "mais": o que importa cabe nelas.
- Corpo curto, em parágrafos de 1 ou 2 linhas, na mesma voz dos slides (você, português do
  Brasil, sem travessão, sem fecho de coach).
- **Um CTA só**, levando à sua porta de venda (`porta_tipo` e `porta_link` do
  `~/.pomar/perfil.json`; sem ele, o `cta_padrao`). Link não clica na legenda do Instagram:
  apontar para "o link na bio" ou para a palavra do comentário.
- **No máximo 5 hashtags, ou nenhuma.** Se usar, específicas do nicho, no fim.

**Entrega:** PNGs na pasta do carrossel, na ordem (01, 02...), mais `legenda.txt` em UTF-8.
No fim da resposta, separado do resto, o bloco pronto para colar no Sistema POMAR:

```
TÍTULO
<o gancho do slide 1, em uma linha>

TEXTO DA LEGENDA
<a legenda completa>
```

Atualizar o perfil (`historico`, `fontes_confiaveis`). Se a ideia veio do
`ganchos-<tema>.md`, anotar ao lado dela em "Escolhidas": "carrossel feito, <pasta>".
Regra que protege quem é perfeccionista: **olha uma vez, pede no máximo um ajuste, publica.**

---

## Armadilhas conhecidas
| Sintoma | Causa | Saída |
|---|---|---|
| Letra diferente ou maior que o esperado | fonte não carregou | a Inter vai embutida em `assets/fonts`; não mover a pasta da skill |
| Slide denso, letra pequena | texto demais (o motor encolhe até 40px pra caber) | respeitar o aviso de palavras; dividir |
| Print cortado no lugar errado | coordenada estimada | grade de coordenadas sobre o print antes |
| Marca-texto pegando a palavra vizinha | posição calculada pela contagem de letras (manchete centralizada engana) | medir SEMPRE na grade, nunca estimar; conferir o slide renderizado |
| Foto do perfil cortando a testa | recorte central automático | `foto_recorte` no perfil |
| Ideia N errada | contou todas as ideias, não só as de carrossel | contar só as de formato carrossel; na dúvida, mostrar a lista |
| Quadro do vídeo com olho fechado ou borrado | um quadro só, no segundo exato | tirar 3 ou 4 quadros perto do minuto e escolher |
| Capa promete 7, carrossel entrega 6 | o gancho foi escrito antes do esqueleto | esqueleto primeiro; ajustar o número do gancho ao que existe |
| Acento quebrado (Ã©) no Windows | arquivo lido sem UTF-8 | ler e gravar sempre com `encoding="utf-8"` |
