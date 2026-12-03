---
name: linkedin
description: Escreve um post de LinkedIn em primeira pessoa, na voz de quem gravou o tronco do Sprint POMAR (Clube do Valor Negócios), a partir de uma ideia escolhida no cacar-ganchos (ganchos-<tema>.md, "LinkedIn 1", "a ideia número 2 de LinkedIn") ou de um trecho da transcrição. As duas primeiras linhas fazem o trabalho antes do "ver mais", uma ideia por post, caso real da pessoa e fechamento que leva à porta de venda dela sem soar vendedor. Entrega 2 ou 3 versões curtas para escolher, depois a final com a contagem de caracteres e, no fim, o TÍTULO e o TEXTO DO POST separados para colar no Sistema POMAR. Também ensina a postar no LinkedIn o carrossel feito no carrossel-tweet, como documento (PDF). Use quando alguém disser "post de LinkedIn", "escreve pro LinkedIn", "escreva o post de LinkedIn da ideia número N", "transforma essa ideia em post", "como posto o carrossel no LinkedIn", "carrossel em PDF pro LinkedIn". Não é tweet (skill tweet) nem carrossel de Instagram (skill carrossel-tweet).
---

# /pomar-conteudo:linkedin: o post que trabalha antes do "ver mais"

**O que é:** um post de LinkedIn na sua voz, tirado do que você falou no tronco. No LinkedIn
quem lê é quem decide a compra (dono, sócio, diretor, cliente de patrimônio). O post mostra
como você pensa, com um caso seu, e termina num próximo passo que leva à sua porta de venda.
Referência de escrita, aberturas e fechamentos: `references/linkedin.md`. Sinais de "cara de
IA" a evitar: `../_comum/sinais-de-ia.md` (a pasta `_comum` fica ao lado da pasta desta skill).

**As regras do formato (não mudam):**
1. **As 2 primeiras linhas fazem o trabalho.** Elas aparecem antes do "ver mais" (cerca de 140
   caracteres): é ali que a pessoa decide se abre. Nada de "Hoje eu quero falar sobre...".
2. **Uma ideia por post.** Se couberem duas, são dois posts.
3. **História ou caso real seu**, com as suas palavras. Opinião sem caso vira conselho genérico.
4. **Parágrafos curtos** (1 a 3 linhas), com linha em branco entre eles. Não é uma frase por
   linha no post inteiro: isso é cara de IA.
5. **Fechamento = um próximo passo** que leva à sua porta (reunião, diagnóstico, WhatsApp,
   webinário, página). Convite, não pitch. Não fechar com pergunta.
6. **No máximo 3 hashtags**, no fim. Zero também vale.
7. **Até 3.000 caracteres** (o limite do LinkedIn). Curto é melhor do que cheio; não existe
   "tamanho ideal" comprovado.

**⚖️ A LEI: só usa o que você falou.** Número, resultado, cliente e caso só entram se estiverem
na transcrição ou nas raízes. Opinião em 1ª pessoa só se você disse. Faltou prova, a skill
pergunta; nunca completa com um dado "razoável". Nome de cliente só com a sua permissão: se a
fala cita um nome, perguntar se pode aparecer ou se vira "um cliente meu".

**Sobre o algoritmo:** a skill não afirma regra de algoritmo como fato (melhor horário, link
derruba alcance, tamanho ideal) nem promete alcance. Se você perguntar, ela diz o que é
prática comum e que não há regra comprovada.

**Regras de escrita:** português do Brasil; com você, a skill fala por "você"; o post vai na
SUA voz (o "tu" ou o "você" que você usa no vídeo); **nunca travessão** (— ou –): use
dois-pontos, vírgula ou ponto; sem fecho do tipo "faz sentido pra você?" ou "concorda?"; sem
os sinais de `../_comum/sinais-de-ia.md`, salvo se você fala assim na transcrição (na mesma
frequência em que você fala).

**As etapas são 5.** As com ⛔ GATE terminam em: apresentar, esperar o OK, só então avançar.

---

## Etapa 0: Perfil ⛔ GATE só na primeira vez
**Onde:** `~/.pomar/perfil.json`, o mesmo das três skills do POMAR:
```json
{"nome": "", "nome_exibicao": "", "empresa": "", "oque_vende": "", "nicho": "",
 "programa": "", "porta_tipo": "", "porta_link": "",
 "instagram": "", "linkedin": "", "x": "", "historico": []}
```
- **Existe →** confirmar em UMA linha ("sigo com Fulana, porta: diagnóstico, link da bio X?").
- **Não existe →** procurar antes `~/carrossel-tweet/perfis/*.json` e reaproveitar `nome`,
  `nome_exibicao` e `instagram`. Perguntar só o que faltar, numa mensagem: nome e empresa; o que
  vende e para quem; nicho; programa (CAN ou WSC); a porta de venda ("Agendar reunião ou
  diagnóstico", "WhatsApp com mensagem pronta", "Webinário", "Landing page" ou "Ainda não
  tenho") e o link; o link do perfil no LinkedIn. Gravar em UTF-8 e não perguntar de novo.
- Se o `porta_link` estiver vazio, o fechamento chama para conversa por mensagem no LinkedIn.

## Etapa 1: Entrada
Uma destas, nesta ordem de preferência:
- **Uma ideia do `ganchos-<tema>.md`** (da skill cacar-ganchos) na pasta em que você está. O
  número é **dentro do formato**: "a ideia número 2 de LinkedIn" é a `### LinkedIn 2`. Se o
  pedido disser outro formato ("o carrossel 1 vira post"), pegar a ideia daquele formato.
  Ler gancho adaptado, gancho validado, átomo, trecho e minuto, e abrir a transcrição citada no
  arquivo (em geral o `transcricao.txt`) para ter o contexto completo. Se houver mais de um
  `ganchos-*.md` na pasta, perguntar qual.
- **Um trecho da transcrição** ou a transcrição inteira: aí a skill acha a ideia mais forte
  para LinkedIn (um caso com lição de negócio) e confirma com você em uma linha.
- O Documento de Raízes, se você tiver, entra como contexto e como fonte de prova.

Montar, só para você ver, a **lista de prova**: cada fato que o post vai afirmar e o trecho da
fala que o sustenta. Fato sem trecho: perguntar ("você disse que o cliente cresceu, mas não
quanto. Tem o número, ou o post fala sem número?").

## Etapa 2: Versões curtas ⛔ GATE
Duas versões (três, quando houver lições), com aberturas e caminhos diferentes, até ~150
palavras cada:
- **A, pela história:** abre no momento do caso ("Um cliente meu quase fechou as portas no ano
  em que mais faturou.") e chega na lição.
- **B, pela opinião:** abre na tese, dita direto, e usa o caso como prova ("Toda empresa de
  serviço que eu vejo parar de crescer tem o mesmo ponto em comum: ninguém sabe de onde vem o
  próximo cliente.").
- **C, pelas lições** (só se você enumerou na fala): uma abertura com o que as lições têm em
  comum e cada lição com 2 a 4 linhas, na ordem e com as palavras da fala. O número de lições
  é o que você falou.
Se a ideia veio de um gancho validado, todas usam o gancho adaptado (ou uma variação fiel)
nas 2 primeiras linhas. Mostrar, embaixo de cada uma, o fechamento que leva à porta.
**GATE:** você escolhe uma (ou pede uma mistura, ou um ajuste).

## Etapa 3: A final, pronta para copiar ⛔ GATE
Escrever a versão escolhida inteira. Antes de mostrar:
1. **O teste do sócio:** um dono de empresa salvaria este post, ou mandaria para o sócio? Se
   não, falta o caso, o número da fala ou o como-fazer. Ajustar antes de mostrar.
2. **O checklist** de `references/linkedin.md`.
3. **O conferidor**, a partir da pasta desta skill, com o post salvo em `linkedin-<tema>.md`
   (dentro de um bloco de código):
   ```
   python ../_comum/conferir.py "<caminho do linkedin-<tema>.md>" --formato linkedin --voz "<transcricao.txt>"
   ```
   Ele mostra a contagem total, quantos caracteres vêm antes da primeira quebra (o que aparece
   antes do "ver mais") e os sinais de IA. **Rodar, corrigir e rodar de novo até zerar.**
Mostrar a final num bloco de código (para copiar sem perder as quebras de linha) com a
contagem ao lado ("1.240 de 3.000 caracteres; abertura com 118"). Se `linkedin-<tema>.md` já
existir, acrescentar no fim, com a data. Regra que protege quem é perfeccionista: **olha uma
vez, pede no máximo um ajuste, publica ou agenda.**

## Etapa 4: Entrega para o Sistema POMAR, memória e próximo passo
**Terminar SEMPRE com o bloco separado**, para colar no Sistema POMAR:
```
TÍTULO
<o gancho do post, em uma linha, até ~90 caracteres>

TEXTO DO POST
<o post inteiro, igual ao aprovado>
```
- Acrescentar no `historico` do perfil: `{"data", "tema", "formato": "linkedin", "arquivo"}`.
- No `ganchos-<tema>.md`, marcar a ideia como "escrita: LinkedIn".
- Lembrar: anotar a data em que foi ao ar. Na etapa R (dia 14), o post que passar da média do
  seu perfil sobe de formato (carrossel, reels, anúncio).

## Etapa 5 (quando pedirem): o carrossel no LinkedIn
O carrossel do Instagram vai também para o LinkedIn. No LinkedIn ele entra como **documento
(PDF)**: cada slide vira uma página que a pessoa passa para o lado.
1. **Juntar os slides num PDF.** Os PNGs saem da skill carrossel-tweet na pasta `slides/`
   (01.png, 02.png...). A partir da pasta desta skill:
   ```
   python scripts/pngs_para_pdf.py "<pasta do carrossel>/slides" "<pasta do carrossel>/carrossel-linkedin.pdf"
   ```
   (Precisa do Pillow, o mesmo do carrossel-tweet: `pip install pillow`.) O script pega os PNG
   em ordem de nome e ignora a `folha.jpg`.
2. **Postar:** no LinkedIn, "Começar publicação", depois o ícone de mais opções e "Adicionar um
   documento" (o nome do botão muda de tempos em tempos; é a opção de anexar documento, não a
   de foto). Subir o PDF e dar um **título ao documento** (aparece em cima do carrossel: o
   gancho do slide 1, curto).
3. **O texto acima do PDF é um segundo gancho**, nunca "segue em anexo" ou "confira o
   carrossel". Ele abre por outro lado do mesmo assunto (o caso, o número da fala, a cena) e
   faz querer passar as páginas; depois, uma ou duas frases e o mesmo fechamento com a porta.
   Rodar o conferidor com `--formato linkedin` e entregar no mesmo bloco **TÍTULO + TEXTO DO
   POST** da Etapa 4.
4. Conferir no celular, antes de publicar, se as páginas aparecem na ordem certa.

---

## Armadilhas conhecidas
| Sintoma | Causa | Saída |
|---|---|---|
| Post genérico, "de coach" | opinião sem o caso da pessoa | voltar ao trecho da fala e abrir pela história |
| Duas ideias brigando no mesmo post | a fala tinha muita coisa boa | cortar uma e guardar para o próximo post |
| Fechamento com cara de anúncio | pitch no lugar de convite | um próximo passo só, ligado ao assunto do post |
| Número que você não disse | o modelo "completou" a história | apagar e perguntar; A LEI vale mais que o ritmo |
| "Não é X, é Y", "O resultado? ..." | vício de texto de IA | o conferidor acusa; dizer direto, com o fato |
| Uma frase por linha do começo ao fim | vício de texto de IA | juntar em parágrafos de 2 a 3 linhas |
| Quebras de linha somem ao colar | texto copiado fora do bloco de código | copiar do bloco ou do `linkedin-<tema>.md` |
| PDF com página fora de ordem | PNG com nome sem zero à esquerda (1, 10, 2) | manter os nomes 01.png, 02.png do carrossel-tweet |
