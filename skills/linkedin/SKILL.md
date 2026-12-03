---
name: linkedin
description: Escreve um post de LinkedIn em primeira pessoa, na voz de quem gravou o tronco do Sprint POMAR (Clube do Valor Negócios), a partir de uma ideia escolhida no cacar-ganchos (ganchos-<tema>.md) ou de um trecho da transcrição. As duas primeiras linhas fazem o trabalho antes do "ver mais", uma ideia por post, caso real da pessoa e fechamento que leva à porta de venda dela sem soar vendedor. Entrega 2 versões curtas para escolher e depois a final pronta para copiar. Também ensina a postar no LinkedIn o carrossel feito no carrossel-tweet, como documento (PDF). Use quando alguém disser "post de LinkedIn", "escreve pro LinkedIn", "transforma essa ideia em post", "a ideia 3 vai pro LinkedIn", "como posto o carrossel no LinkedIn", "carrossel em PDF pro LinkedIn". Não é tweet (skill tweet) nem carrossel de Instagram (skill carrossel-tweet).
---

# /pomar-conteudo:linkedin: o post que trabalha antes do "ver mais"

**O que é:** um post de LinkedIn na sua voz, tirado do que você falou no tronco. No LinkedIn
quem lê é quem decide a compra (dono, sócio, diretor, cliente de patrimônio). O post mostra
como você pensa, com um caso seu, e termina num próximo passo que leva à sua porta de venda.
Referência de escrita, aberturas e fechamentos: `references/linkedin.md`.

**As regras do formato (não mudam):**
1. **As 2 primeiras linhas fazem o trabalho.** Elas aparecem antes do "ver mais": é ali que a
   pessoa decide se abre. Nada de "Hoje eu quero falar sobre...".
2. **Uma ideia por post.** Se couberem duas, são dois posts.
3. **História ou caso real seu**, com as suas palavras. Opinião sem caso vira conselho genérico.
4. **Parágrafos curtos** (1 a 3 linhas), com linha em branco entre eles.
5. **Fechamento = um próximo passo** que leva à sua porta (reunião, diagnóstico, WhatsApp,
   webinário, página). Convite, não pitch.
6. **No máximo 3 hashtags**, no fim. Zero também vale.

**⚖️ A LEI: só usa o que você falou.** Número, resultado, cliente e caso só entram se estiverem
na transcrição ou nas raízes. Opinião em 1ª pessoa só se você disse. Faltou prova, a skill
pergunta; nunca completa com um dado "razoável". Nome de cliente só com a sua permissão: se a
fala cita um nome, perguntar se pode aparecer ou se vira "um cliente meu".

**Sobre o algoritmo:** a skill não afirma regra de algoritmo como fato (melhor horário, link
derruba alcance, tamanho ideal). Se você perguntar, ela diz o que é prática comum e que não há
regra comprovada.

**Regras de escrita:** português do Brasil; com você, a skill fala por "você"; o post vai na
SUA voz (o "tu" ou o "você" que você usa no vídeo); **nunca travessão** (— ou –): use
dois-pontos, vírgula ou ponto; sem fecho do tipo "faz sentido pra você?" ou "concorda?"; sem
jargão de guru ("destravar", "virada de chave", "sem mais delongas"); emoji só se você usa.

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
- **Uma ideia do `ganchos-<tema>.md`** (da skill cacar-ganchos) na pasta em que você está: ler
  o arquivo, pegar a ideia pelo número (gancho adaptado, gancho validado, trecho da fala) e
  abrir a transcrição citada nele para ter o contexto completo.
- **Um trecho da transcrição** ou a transcrição inteira: aí a skill acha a ideia mais forte
  para LinkedIn (um caso com lição de negócio) e confirma com você em uma linha.
- O Documento de Raízes, se você tiver, entra como contexto e como fonte de prova.

Montar, só para você ver, a **lista de prova**: cada fato que o post vai afirmar e o trecho da
fala que o sustenta. Fato sem trecho: perguntar ("você disse que o cliente cresceu, mas não
quanto. Tem o número, ou o post fala sem número?").

## Etapa 2: Duas versões curtas ⛔ GATE
Duas versões, com aberturas e caminhos diferentes, até ~150 palavras cada:
- **A, pela história:** abre no momento do caso ("O cliente faturava X e dependia 100% de
  indicação.") e chega na lição.
- **B, pela opinião:** abre na tese contra o consenso ("Empresa de serviço não tem problema de
  venda. Tem problema de processo.") e usa o caso como prova.
Se a ideia veio de um gancho validado, as duas usam o gancho adaptado (ou uma variação fiel)
nas 2 primeiras linhas. Mostrar, embaixo de cada uma, o fechamento que leva à porta.
**GATE:** você escolhe A ou B (ou pede uma mistura, ou um ajuste).

## Etapa 3: A final, pronta para copiar ⛔ GATE
Escrever a versão escolhida inteira (em geral de 120 a 250 palavras; curto é melhor do que
cheio). Conferir antes de mostrar, com o checklist de `references/linkedin.md`:
2 primeiras linhas fortes, uma ideia só, caso real, nenhum número fora da fala, nenhum
travessão, fechamento com próximo passo, no máximo 3 hashtags.
Entregar num bloco de código (para copiar sem perder as quebras de linha) e salvar em
`linkedin-<tema>.md` na pasta em que você está (se já existir, acrescentar no fim, com a data).
Regra que protege quem é perfeccionista: **olha uma vez, pede no máximo um ajuste, publica ou
agenda.**

## Etapa 4: Memória e próximo passo
- Acrescentar no `historico` do perfil: `{"data", "tema", "formato": "linkedin", "arquivo"}`.
- No `ganchos-<tema>.md`, marcar a ideia como "escrita: LinkedIn".
- Lembrar: anotar a data em que foi ao ar. Na etapa R (dia 14), o post que passar da média do
  seu perfil sobe de formato (carrossel, reels, anúncio).

## Etapa 5 (quando pedirem): o carrossel no LinkedIn
O carrossel do Instagram vai também para o LinkedIn, com o mesmo texto. No LinkedIn ele entra
como **documento (PDF)**: cada slide vira uma página que a pessoa passa para o lado.
1. **Juntar os slides num PDF.** Os PNGs saem da skill carrossel-tweet na pasta `slides/`
   (01.png, 02.png...). A partir da pasta desta skill:
   ```
   python scripts/pngs_para_pdf.py "<pasta do carrossel>/slides" "<pasta do carrossel>/carrossel-linkedin.pdf"
   ```
   (Precisa do Pillow, o mesmo do carrossel-tweet: `pip install pillow`.) O script pega os PNG
   em ordem de nome e ignora a `folha.jpg`.
2. **Postar:** no LinkedIn, "Começar publicação", depois o ícone de mais opções e "Adicionar um
   documento" (o nome do botão muda de tempos em tempos; é a opção de anexar documento, não a
   de foto). Subir o PDF e dar um **título ao documento** (aparece em cima do carrossel: usar o
   gancho do slide 1, curto).
3. **O texto do post** = a legenda do Instagram, revista para o LinkedIn: as 2 primeiras linhas
   do slide 1, uma frase do porquê ler, e o mesmo fechamento com a porta. Se você quiser, a skill
   reescreve a legenda nas regras acima.
4. Conferir no celular, antes de publicar, se as páginas aparecem na ordem certa.

---

## Armadilhas conhecidas
| Sintoma | Causa | Saída |
|---|---|---|
| Post genérico, "de coach" | opinião sem o caso da pessoa | voltar ao trecho da fala e abrir pela história |
| Duas ideias brigando no mesmo post | a fala tinha muita coisa boa | cortar uma e guardar para o próximo post |
| Fechamento com cara de anúncio | pitch no lugar de convite | um próximo passo só, ligado ao assunto do post |
| Número que você não disse | o modelo "completou" a história | apagar e perguntar; A LEI vale mais que o ritmo |
| Quebras de linha somem ao colar | texto copiado fora do bloco de código | copiar do bloco ou do `linkedin-<tema>.md` |
| PDF com página fora de ordem | PNG com nome sem zero à esquerda (1, 10, 2) | manter os nomes 01.png, 02.png do carrossel-tweet |
