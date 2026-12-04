# Detalhes técnicos e textos na íntegra

> Atualizado em 04/12/2026. Recuperado do histórico completo da sessão. Complementa o `docs/PROXIMA_SESSAO.md`.

## O pedido original do usuário (04/12/2026, na íntegra)

"A produção do canal é separada em duas partes. Identidade visual e conteúdo / Me ajude a montar separadamente cada uma delas / O visual envolve estilo de imagens, transições, tempo de cenas… Apenas a parte visual / Acesse o link do Drive. Assista e siga passo a passo o vídeo do canal labs. / Em resumo, o que vai estar lá é o seguinte: Desmontar frame a frame o vídeo e recriar. / Vou te mandar no Drive também vídeos com a referência visual ou cenas que vou usar / O conteúdo. Mais importante / Objetivo: gerar curiosidade, manter a atenção e criar interesse / Como? É aqui que eu preciso da sua ajuda. Grandes empresas e produções bem feitas usam técnicas e teorias validadas para atingir seu objetivo. Eu não tenho esse conhecimento. Você vai se tornar um especialista para mim / Um roteirista perfeito. / Entenda a retenção do público, ganchos que chamam a atenção. Porque o vídeo A é considerado bom? Porque o vídeo B é considerado ruim? A cadeia lógica na construção de raciocínio, estrutura de argumentação, separação por blocos…"

Outras frases dele, do mesmo dia:

- "Entenda a retenção e formato dos shorts. O roteiro bem feito não basta. Shorts são dinâmicos. Entenda o formato que vamos usar analisando vídeos virais e entendendo o porque eles viralizaram. Use essas características nos nossos vídeos".
- "A identidade de conteúdo nao se prenda aos vídeos que te mandei. Use como exemplo, mas vá além. Estude teoria e conhecimentos validados na indústria cinematográfica. Entenda o que faz e porque esses vídeos mexem com o emocional das pessoas."
- "Junto com a teoria que você estudou, analise também estudos sobre o impacto da música".
- Sobre o vídeo do Labs: "Sim. Tutorial de método e não referência visual". Sobre onde salvar: "Sim. Vai para esse repositório".

## Os 4 prompts do documento de trabalho

- Texto integral em `docs/claude-doc-4-prompts.txt`.
- O documento se chama "Prompts do canal — visual e roteiro": https://claude.ai/artifact/Wwhd5JoPZGgcyhjUdzwcch. Lê-se com o conector Claude Docs (`read`, projeto `Wwhd5JoPZGgcyhjUdzwcch`), e não com `read_artifact`.

## As 5 ideias de tema com a Lia (a 1 foi a escolhida)

1. **A avó que esqueceu.** Feita: é o vídeo 1.
2. **As cartas para o céu.** A Lia põe uma carta na caixa do correio, endereçada "Para a mamãe, no céu". Meio: o carteiro velho guarda as cartas, sem coragem de devolver; um dia a Lia escreve: "Você não responde porque está brava comigo?". Fim: chega uma resposta; a Lia abraça o papel, e o carteiro olha de longe, com a caneta ainda no bolso. Era a segunda escolha do Claude.
3. **A pulseira do irmão.** A Lia mede o pulso todo dia, para ver se a pulseira já serve. Meio: a pulseira era do irmão mais velho, que prometeu voltar do hospital "quando ela servir em você". Fim: ela entende que ele não volta e dá um segundo nó, para a pulseira servir agora.
4. **A vela na janela.** Toda noite a Lia acende uma vela na janela para o pai, que trabalha longe, achar o caminho de casa. Meio: numa tempestade a vela apaga, e ela sai na chuva para proteger a chama com as mãos. Fim: o pai chega, encontra a filha dormindo no degrau com a vela acesa e cobre os dois com o casaco.
5. **Todas as pulseiras.** A Lia vende pulseiras de fio na rua, e ninguém olha para ela. Meio: ela vende para comprar o remédio da mãe; um senhor compra todas, menos a do pulso dela. Fim: no dia seguinte, o bairro inteiro está de pulseira vermelha.

O usuário não aprovou nenhuma das ideias 2 a 5. O nome "Nena" e o botão vermelho descombinado da avó são criação do Claude; o usuário gerou a ficha assim e não contestou.

## ElevenLabs: descrições do Voice Design e prompts das falas

- Idioma "pt". Texto de amostra das três rodadas da avó: "Quem é você, menina? Que menina bonita. É sua amiga? Eu quero ir pra casa. Ficou grande... mas você cresce. Lia?"
- **Avó 1 a 3:** "A 78-year-old Brazilian grandmother speaking Brazilian Portuguese. Frail, thin, slightly trembling elderly female voice, warm and gentle, a little confused and distant, slow pacing with small pauses. Tender, never harsh. Clean studio audio."
- **Avó 4 a 6:** "A Brazilian grandmother in her mid sixties speaking Brazilian Portuguese. Warm, soft, gentle mature female voice, clear and steady, only a slight age in the timbre, not frail and not trembling. Calm, slow pacing with small pauses, a little confused and distant, tender. Clean studio audio."
- **Avó 7 a 9:** "A 40-year-old Brazilian woman speaking Brazilian Portuguese. Warm, soft, gentle adult female voice, clear and smooth, medium pitch, calm and tender, speaking slowly with small pauses, a little confused and distant. Not elderly, no tremble. Clean studio audio."
- **Lia, sem sopro (a que vale; 2 tomadas, 246 créditos cada):** "[clear voice, gentle, sincere] Sou eu, vó. A Lia. [pause] [clear voice, tender] Não precisa lembrar de mim, vó. Eu lembro por nós duas. [pause] [clear voice, kind] A senhora gostou? Fica pra senhora. [pause] [clear voice, happy, relieved] Oi, vó."
  - A escolhida é a tomada A (flow `yjGxROyrmpXNTzhQcYhw`, sessão `TDs7z5xpjgZ8WejqDV1o`, geração `sHPeh0PICjWaUcF5vXtQ`, 12,8 s), com +1,5 semitom.
- **Lia, com sopro (descartada; 222 créditos por tomada):** "[softly, pleading] Sou eu, vó. A Lia. [pause] [tender, quiet] Não precisa lembrar de mim, vó. Eu lembro por nós duas. [pause] [gentle] A senhora gostou? Fica pra senhora. [pause] [whispering, smiling through tears] Oi, vó."
- **Avó 7, perguntas (2 tomadas, 214 créditos cada):** "[confused, wary, voice rising] Quem é você, menina? [pause] [warm, curious, delighted] Que menina bonita! [genuinely asking, voice rising] É sua amiga? [pause] [trembling, hopeful, almost crying, voice rising] Lia?" Flow `YZzhmkNzHqnxruhAf3Yy`; tomada A = sessão `zXq1fhrvJ2XNh6v87u0E`; B = `RL1ErW8Cen80T8WvPvqD`.
- A descrição de voz de criança ("A 6-year-old Brazilian girl...") foi bloqueada pelo filtro do ElevenLabs. Não repetir.
- Os links de áudio do ElevenLabs expiram. Leia os resultados com `creative_get_flow_run_status`.

## OpenArt

- Modelos: `vivix-w1` e `kling-v3`, modo `image2video`.
- **Os prompts de movimento em inglês, cena por cena, com os parâmetros e os IDs:** `producao/01-a-avo-que-esqueceu/prompts-de-movimento-openart.txt`.
- O molde: "[ação e emoção da cena]. Camera: very slow push-in. (ou Camera: static. nas cenas de mãos e objetos) Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake." Nas cenas com fala: "her lips move gently as she speaks a short sentence".
- Kling com 4 s: cenas 37 e 39. Com 3 s: 1, 2, 21, 24, 36 e 40.
- IDs do teste da cena 39: Vivix `FTmyq08gB9aIVSw4MgXd`; Kling `UcxpYBAuzH4UiuZlcDI1`.
- **Planos do OpenArt (números de sites de terceiros, a conferir):** Starter 4.000 créditos, US$ 14; Plus 12.000, US$ 34; Pro 24.000, US$ 56; Wonder 106.000, US$ 240. Os créditos não acumulam.
- **Vídeos por mês no Plus (42 cenas animadas / 15 cenas animadas):** Vivix W1 11 / 32; MiniMax H3 Swift 7 / 20; PixVerse V6 5 / 16; Wan 3.0 2 / 8; Kling 3.0 1 / 4.
- 60 vídeos por mês (2 por dia) só fecham no Pro, com o Vivix e animando perto de 15 cenas por vídeo.
- Higgsfield Plus: cerca de 1.200 créditos por mês por cerca de US$ 59: menos de 1 vídeo nosso por mês.

## ffmpeg

- **Tom da Lia (+1,5 semitom):** `ffmpeg -i lia-sem-sopro-A.mp3 -af "asetrate=SR*1.0905,aresample=SR,atempo=0.9170" -b:a 192k saida.mp3` (SR = taxa de amostragem do arquivo).
- **Vídeo com a trilha inteira (90,5 s):** `ffmpeg -i v.mp4 -i trilha-valsa.wav -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=3.5[v];[1:a]volume=9dB,alimiter=limit=0.95[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -t 90.5 saida.mp4`. O `tpad` congela o último quadro por 3,5 s, para a valsa terminar.
  - A versão sem legenda enviada em 04/12/2026 saiu com 87 s (com `-shortest`, sem o `tpad`): a valsa é cortada no fim. Na montagem final, use o comando acima.
- **Título 3D antigo sobre o vídeo:** `scale=iw:ih*1.7:flags=lanczos` no PNG; depois `-loop 1 -t 2 -i titulo.png` com `[1]format=rgba,fade=t=in:st=0.1:d=0.2:alpha=1,fade=t=out:st=1.5:d=0.3:alpha=1[t];[0][t]overlay=0:70:eof_action=pass[v]`.
- **Fontes:** Unbounded 900: https://cdn.jsdelivr.net/fontsource/fonts/unbounded@latest/latin-900-normal.ttf. League Gothic: https://cdn.jsdelivr.net/fontsource/fonts/league-gothic@latest/latin-400-normal.ttf.
- **Esperar um serviço:** `sleep` em primeiro plano é bloqueado; use o Bash com `run_in_background`.

## Estilo 2: os vídeos medidos

- https://www.tiktok.com/@dailysatisfyingai, 4 vídeos baixados com o `yt-dlp`: IDs 7706866745549606177, 7710185228181966112, 7709462796668292385 e 7715379899522895137. Visualizações medidas: 14,9 milhões, 10,3 milhões, 124 mil e 93 mil (a ordem entre IDs e números não foi conferida).
