# O arquivo cortes.json

Fica na pasta do projeto, ao lado de `transcricao.json`. Todos os tempos são em **segundos do vídeo cru**
(o tempo que aparece na transcrição). O script converte para o tempo do vídeo editado sozinho.

```json
{
  "partes": [
    {
      "nome": "tronco-editado",
      "inicio": 4.2,
      "fim": null,
      "titulo": "5 formas comprovadas de começar a investir, mesmo sem experiência",
      "descricao": "Neste vídeo eu mostro 5 caminhos para começar a investir, mesmo que você nunca tenha investido R$ 1, e qual é o primeiro passo para dar ainda hoje.",
      "abertura": "Abertura",
      "cta": "Quer que eu olhe a sua carteira? Agende uma análise: https://..."
    }
  ],
  "remover": [
    [312.4, 329.8, "repetição: recomeçou a frase em 329.9"],
    [1180.0, 1194.5, "conversa fora do vídeo"]
  ],
  "capitulos": [
    {"t": 4.2, "titulo": "O que você vai levar daqui"},
    {"t": 95.0, "titulo": "Reserva de emergência antes de tudo"},
    {"t": 380.5, "titulo": "Tesouro Selic, o primeiro degrau"}
  ],
  "pausa_max": 0.6,
  "respiro": 0.22,
  "zoom": 1.12,
  "ritmo": 1.0
}
```

## Os campos
- **partes**: um vídeo por item. Com um card só, uma parte (pode deixar `inicio` 0 e `fim` null).
  Com vários cards em sequência, uma parte por card, com `inicio` no começo do título falado do card
  e `fim` antes do título do próximo. Cada parte pode ter o seu `titulo`, `descricao` e `cta`.
- **remover**: trechos que saem inteiros. O terceiro item é o motivo (só para você conferir).
- **capitulos**: onde começa cada bloco. Viram o título na tela (por 4 segundos) e os capítulos do YouTube.
  Com mais de uma parte, ponha `"parte": "<nome>"` em cada capítulo.
- **pausa_max** (padrão 0.6): pausa maior que isso é encurtada. Menor = mais cortes.
- **respiro** (padrão 0.22): quanto de pausa fica entre uma frase e outra depois do corte.
- **zoom** (padrão 1.12): o zoom leve que alterna a cada plano. 1.0 desliga.
- **ritmo** (padrão 1.0): acelera sem mudar o tom da voz. Até 1.1 ninguém percebe.

## Como achar a repetição na transcrição
A transcrição tem a frase e o tempo. Sinais de que a pessoa errou e repetiu:
- palavras como "errei", "vou repetir", "de novo", "deixa eu falar de novo", "corta";
- a mesma frase (ou o mesmo começo de frase) duas vezes em seguida;
- frase que para no meio ("e aí a gente, a gente vai...") e recomeça logo depois.

Use `transcricao.json` para achar o tempo exato: o início (`s`) da primeira palavra da tentativa ruim
e o fim (`e`) da última palavra antes da tentativa boa.
