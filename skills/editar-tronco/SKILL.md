---
name: editar-tronco
description: Edita o TRONCO do Sprint POMAR (o vídeo longo, gravado cru, de 20 a 30 minutos, sem roteiro) e entrega pronto para o YouTube. Transcreve no próprio computador, tira os erros e as repetições ("errei, vou repetir"), encurta os silêncios, alterna um zoom leve para o corte não pular, trata cor e som, põe o título de cada parte na tela e escreve o título, a descrição e os capítulos do YouTube. Se o vídeo tiver mais de um card gravado em sequência, separa em um vídeo por card. Use quando alguém disser "edita meu tronco", "editar o vídeo cru", "deixa o vídeo pronto para o YouTube", "corta os silêncios", "etapa A do POMAR" ou trouxer o arquivo do vídeo gravado na etapa M.
---

# /editar-tronco: do vídeo cru ao vídeo pronto para o YouTube

**O que é:** na etapa M você gravou o tronco: um vídeo longo, falando com as suas palavras em cima
de um card. Esta skill transforma esse arquivo cru num vídeo pronto para subir no YouTube.
Você só aprova; a máquina faz o resto.

**A régua:** o seu tempo, não o da máquina. Você gasta uns 10 minutos (escolher o arquivo, aprovar
os cortes, conferir a amostra). A máquina leva de 30 a 60 minutos num vídeo de 25 minutos, e roda
sozinha enquanto você faz outra coisa.

**⚖️ A LEI:** a edição tira, nunca muda o que você disse. Nada de cortar no meio de uma frase,
juntar duas frases que mudam o sentido ou tirar uma ressalva importante. Na dúvida, mantém.

**As etapas são 6.** As com ⛔ GATE terminam em: apresentar, esperar o OK, só então avançar.

Fale com a pessoa por "você", em português do Brasil, frases curtas. Nunca use travessão (— ou –)
em nada que você escrever para ela (título, descrição, capítulos): use dois-pontos, vírgula ou ponto.

---

## Etapa 0: Ambiente (uma vez por computador)
Confira, nesta ordem, e só instale o que faltar (explique antes o que vai instalar e por quê):
1. **Python 3.10+**: `python --version`.
2. **ffmpeg** no PATH: `ffmpeg -version`. Se faltar:
   - Windows: `winget install Gyan.FFmpeg` (depois fechar e abrir o terminal de novo).
   - Mac: `brew install ffmpeg` (se não tiver o Homebrew, instale antes pelo site brew.sh).
3. Bibliotecas: `python -m pip install faster-whisper pillow numpy`.
4. Na primeira transcrição, o faster-whisper baixa o modelo de fala (uns 500 MB). Avise.

Os scripts ficam na pasta desta skill: `scripts/transcrever.py` e `scripts/editar.py`.
Ache o caminho da pasta da skill antes de rodar (é a pasta deste SKILL.md).

## Etapa 1: O arquivo ⛔ GATE
1. Pergunte onde está o vídeo cru. Peça para a pessoa **copiar o arquivo do celular para o computador**
   (cabo, AirDrop, Google Drive, WhatsApp Web "como documento" para não perder qualidade).
2. Crie uma pasta de projeto ao lado do vídeo: `<nome-do-video>-edicao/`.
3. `ffprobe` no arquivo: duração, resolução, se está em pé ou deitado.
   - Em pé: avise que no YouTube ficam faixas pretas dos lados e que o ideal da próxima vez é gravar deitado. Siga mesmo assim.
   - Resolução baixa (vídeo que passou pelo WhatsApp): avise e peça o original, se tiver.
4. Pergunte (uma vez, numa mensagem só):
   - **Qual card ela gravou** (título e pergunta do card; ou peça para colar o card baixado da etapa O).
   - **Se gravou mais de um card em sequência** (aí tem um vídeo por card).
   - **O link da porta de venda** (agendar reunião, diagnóstico, WhatsApp) para o fim da descrição.
   Se existir `~/.pomar/perfil.json`, use o que já estiver lá e só confirme em uma linha.

## Etapa 2: Transcrever
Se a pasta do projeto já tem `transcricao.json`, o script usa a que está pronta (para refazer: `--refazer`).
`python <skill>/scripts/transcrever.py "<video>" "<pasta-do-projeto>"`
Gera `transcricao.json` (tempo de cada palavra) e `transcricao.txt` (texto com o tempo).
Usa o modelo `base` por padrão: leva de 6 a 15 minutos num vídeo de 25 e acerta o suficiente
para o corte. Rode em segundo plano e avise a pessoa. Se ela tiver tempo e quiser uma transcrição
mais fiel (para os ganchos), use `small` como terceiro argumento: leva umas 3 vezes mais.

## Etapa 3: Achar os cortes ⛔ GATE
Leia a transcrição inteira (`transcricao.txt`) e monte o `cortes.json` (formato em `references/cortes.md`):
1. **Erros e repetições:** quando a pessoa diz "errei", "vou repetir", "de novo", "corta isso", ou
   começa a mesma frase duas vezes, tire a tentativa ruim e fique com a última. O corte vai do início
   da frase errada até o fim do "errei, vou repetir".
2. **Começo e fim:** tire o que vem antes de ela começar de verdade (ajeitar o celular, "tá gravando?")
   e o que vem depois do fechamento.
3. **Conversa fora do vídeo:** alguém chamando, "pera aí", pergunta para quem está fora da câmera.
4. **Partes (mais de um card):** a pessoa faz uma pausa de 3 segundos e fala o título do próximo card.
   Cada card vira uma parte, com o seu nome de arquivo e o seu título.
5. **Capítulos:** marque onde começa cada bloco do vídeo: a abertura (promessa, prova e plano) e cada
   bullet do card. Título curto, de 2 a 6 palavras, com as palavras da pessoa. São eles que aparecem
   na tela e viram os capítulos do YouTube (o YouTube só mostra capítulos com 3 ou mais).
6. **Título e descrição do YouTube:** o título é o do card. A descrição tem de 2 a 4 linhas, na
   primeira pessoa, dizendo o que a pessoa leva do vídeo (a Promessa do card), e o `cta` leva à porta de venda.

**Regras de corte (não negociáveis):**
- Nunca cortar dentro de uma palavra: o corte cai no silêncio entre palavras (use os tempos `s` e `e` do `transcricao.json`).
- Deixar uma margem de 0,1 a 0,2 s antes e depois da fala; o script já faz isso nos silêncios.
- **Muletas ("é...", "hã", "tipo"):** o transcritor costuma limpar essas palavras, então elas não aparecem no texto e só saem do vídeo se forem silêncio. Avise a pessoa: a edição não promete tirar todas.
- **Olhe com atenção os últimos 3 minutos:** é comum a pessoa refazer o fechamento. Procure também apresentação duplicada no começo e desvio abandonado ("deixa pra lá", "isso eu falo depois").
- **Nomes próprios:** o transcritor erra a grafia. Antes de pôr um nome no título, na descrição ou num capítulo, confirme com a pessoa.

**Limites do YouTube (o script confere e avisa):** título até 100 caracteres (só uns 70 aparecem: a promessa vai no começo); a promessa nos primeiros 150 caracteres da descrição; capítulos: o primeiro em 0:00, pelo menos 3, cada um com 10 segundos ou mais.

Apresente em tabela: cada corte (tempo, o que é dito, por quê) e cada capítulo (tempo e título).
Mostre também quanto o vídeo vai ter depois. Espere o OK. A pessoa pode pedir para manter um trecho.

## Etapa 4: Amostra ⛔ GATE
`python <skill>/scripts/editar.py "<video>" "<pasta-do-projeto>" --amostra 90`
Renderiza só o primeiro minuto e meio, rápido, para conferir: o corte das pausas está natural?
O zoom incomoda? O som está bom? O título do capítulo aparece direito?
Ajustes possíveis no `cortes.json` (explicados em `references/cortes.md`):
- Corte apressado demais: aumentar `respiro` (0.22 para 0.3) ou `pausa_max` (0.6 para 0.8).
- Zoom incomoda: `"zoom": 1.0` desliga; `1.08` fica mais leve.
- Fala arrastada: `"ritmo": 1.05` ou `1.1` acelera sem mudar o tom da voz.
Espere o OK.

## Etapa 5: Render final e conferência das emendas
`python <skill>/scripts/editar.py "<video>" "<pasta-do-projeto>"`
Rode em segundo plano. Leva de 1 a 1,5 vez o tempo do vídeo (um vídeo de 25 minutos, de 25 a 40 minutos), conforme o computador. Ao terminar, confira:
- `ffprobe`: a duração bate com a prevista, tem vídeo e áudio.
- Tire 4 quadros (`ffmpeg -ss <t> -frames:v 1`) em pontos diferentes e olhe: rosto no quadro, título legível.
- **Confira cada emenda:** `python <skill>/scripts/conferir_emendas.py "<pasta-do-projeto>"`. Ele transcreve uns segundos em volta de cada corte, mais o começo e o fim. Leia: a frase emenda sem palavra pela metade? Se não, ajuste o corte no `cortes.json` e renderize de novo. Mostre à pessoa "X de X emendas conferidas".
- O script mede o volume final (meta: -14 LUFS). Diga o número e deixe claro que a máquina mede, não escuta: peça para a pessoa ouvir um trecho com fone.
- **Pedido de ajuste depois do vídeo pronto:** mexa só no `cortes.json` e renderize de novo. Não transcreva de novo.

## Etapa 6: Entrega
Entregue, para cada parte:
- `<nome>.mp4`: o vídeo pronto.
- `<nome>-youtube.txt`: título, descrição e capítulos para colar no YouTube.
- `transcricao.txt`: a transcrição que a skill usou para achar os cortes (a skill cacar-ganchos lê daqui).

E o próximo passo, em 4 linhas:
1. No YouTube: Criar, Enviar vídeo, escolher o `.mp4`. Colar título e descrição do `-youtube.txt`. Thumb: a ideia do card.
2. Publicar agora (o passo seguinte precisa do vídeo no ar). Colar o link na etapa A do Sistema POMAR.
3. Com o vídeo publicado, copiar a transcrição pelo YouTube Summary e colar no NotebookLM (o seu cérebro) como Texto copiado.
4. Só depois, achar os ganchos: `/pomar-conteudo:cacar-ganchos`.

Guarde em `~/.pomar/perfil.json` o que a pessoa preferiu (`zoom`, `ritmo`, `respiro`, link da porta de venda)
para a próxima edição já sair no jeito dela.

---

## Quando algo dá errado
- **"ffmpeg não é reconhecido":** o terminal foi aberto antes da instalação. Feche e abra de novo.
- **Memória estourou na transcrição:** use o modelo `tiny` (terceiro argumento).
- **Vídeo sem som ou com som de um lado só:** o celular gravou com o microfone errado; avise e siga.
- **Vídeo maior que 2 horas:** transcreva e edite por partes (o `cortes.json` aceita `partes`).
- **Mac com chip M:** tudo funciona igual; só é mais rápido.
