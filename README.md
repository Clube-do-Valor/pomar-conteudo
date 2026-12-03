# POMAR · Conteúdo

As skills da etapa **Adaptar** do Sprint POMAR, do Clube do Valor Negócios: do tronco gravado às peças no ar.

| Skill | O que faz |
|---|---|
| `/pomar-conteudo:editar-tronco` | Edita o vídeo cru do tronco para o YouTube: tira erros e silêncios, trata som e cor, põe os capítulos na tela e escreve título, descrição e capítulos. |
| `/pomar-conteudo:cacar-ganchos` | Lê a transcrição e acha na sua fala os ganchos que já foram validados. |
| `/pomar-conteudo:carrossel-tweet` | Carrossel em formato de tweet, com a fonte no slide. |
| `/pomar-conteudo:linkedin` | Post de LinkedIn na sua voz, e como postar o carrossel no LinkedIn. |
| `/pomar-conteudo:tweet` | De 5 a 8 tweets (X e Threads) tirados da sua fala. |

## Instalar (uma vez)

Precisa do **Claude Code** instalado. Abra o Claude Code e cole, um de cada vez:

```
/plugin marketplace add Clube-do-Valor/pomar-conteudo
```

```
/plugin install pomar-conteudo@pomar
```

Depois feche e abra o Claude Code. Para conferir, digite `/pomar` e veja as skills aparecerem.

## Usar

Abra o Claude Code **na pasta onde está o vídeo** e digite `/pomar-conteudo:editar-tronco`.
Na primeira vez, a skill confere e instala o que falta no computador (Python, ffmpeg e o transcritor).

## Atualizar

```
/plugin marketplace update pomar
```
