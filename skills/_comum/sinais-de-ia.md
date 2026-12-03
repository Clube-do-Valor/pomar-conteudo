# Sinais de "cara de IA" (vale para as três skills do POMAR)

Texto com estes vícios parece escrito por máquina, e o leitor do empresário percebe na hora.
O `conferir.py` (nesta pasta) acusa a maioria deles. Os marcados com (olho) ele não pega:
quem pega é você, relendo antes de mostrar.

| Sinal | Como aparece | Em vez disso |
|---|---|---|
| Contraste encenado | "Não é sobre vender mais, é sobre vender melhor." · "Não foi sorte. Foi método." · "X, não Y." | dizer direto o que é, com o caso: "Ele dobrou as reuniões quando passou a responder o lead no mesmo dia." |
| Pergunta que se responde sozinha | "O resultado? 3x." · "O segredo? Constância." | pôr o fato na frase: "As reuniões triplicaram em dois meses." (só se a pessoa disse) |
| Ladainha do "sem" | "Sem planilha, sem CRM, sem desculpa." | dizer o que a pessoa usou de fato |
| Trio forçado | "Clareza, foco e execução." · três adjetivos seguidos | um item concreto vale mais que três abstratos |
| Frase de efeito final que só repete (olho) | o post termina repetindo a primeira linha em versão de pôster | terminar no próximo passo, ou no último fato |
| Uma frase por linha no post inteiro | 15 linhas soltas de 4 palavras | parágrafos de 2 a 3 linhas; linha solta só para o que pede respiro |
| Abertura encenada | "A verdade é que", "Vamos lá", "Deixa eu te contar", "Presta atenção", "Spoiler:" | começar no fato ou na cena |
| "Leia de novo" | depois de uma frase "forte" | se precisa reler, a frase está fraca: reescrever |
| "Pensa nisso" / "Fica a reflexão" | fecho de pôster | terminar no próximo passo |
| Pedido de curtir, repostar, salvar, seguir | "Compartilha com quem precisa ler isso" | nada; o próximo passo é a porta de venda |
| Fecho de coach | "Faz sentido pra você?", "Concorda?", "O que você acha?" | nada |
| Travessão (— ou –) | em qualquer lugar | dois-pontos, vírgula ou ponto |

## A regra da voz
Se a pessoa fala daquele jeito na transcrição (ela diz "a verdade é que", ela faz a pergunta e
responde), pode manter, **na mesma frequência em que ela usa**: uma vez no texto, não em toda
frase. Rode o conferidor com `--voz <transcrição>`: o que aparece na fala vira aviso, não erro.

## Ganchos da base com cara de IA
Alguns moldes da base de ganchos usam esses vícios (ex.: "Não é sobre [métrica óbvia]. É sobre
[métrica real]"). O cacar-ganchos marca esses moldes e só usa se a pessoa fala assim.
