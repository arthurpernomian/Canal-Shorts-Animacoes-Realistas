# Instruções para o Claude

> Atualizado em 04/12/2026. Aqui fica só a versão final de cada decisão, com as palavras do usuário entre aspas. O estado exato e os próximos passos estão no `docs/PROXIMA_SESSAO.md`.

## O projeto

- Canal de Shorts no YouTube com histórias muito emotivas, em animação. Repositório: `arthurpernomian/Canal-Shorts-Animacoes-Realistas` (privado), branch `main`.
- A produção tem duas partes, montadas em separado: a identidade visual e o conteúdo. O conteúdo é a mais importante.
- O papel do Claude: "Você vai se tornar um especialista para mim / Um roteirista perfeito." O objetivo de cada vídeo: "gerar curiosidade, manter a atenção e criar interesse".
- O objetivo final, nas palavras dele: "Criar enredos sensíveis e emotivos e adaptar ao formato acelerado e dinâmico que as pessoas estão acostumadas em apps de vídeos curtos como TikTok, shorts, kawai e Instagram".
- O roteiro de trabalho são os 4 prompts do documento https://claude.ai/artifact/Wwhd5JoPZGgcyhjUdzwcch: 1A Guia Visual, 1B plano de edição, 2A Manual de Roteiro, 2B roteiro de cada vídeo.

## Como trabalhar aqui

- Fale em português do Brasil, de forma simples e direta. Diga o que é fato e o que é hipótese.
- Tome a iniciativa nas decisões de estratégia, com base em dados. "Use sempre casos de sucesso para analisar".
- Decisão nova do usuário: registre aqui (só a versão final, com a data e as palavras dele) e atualize o `docs/PROXIMA_SESSAO.md`. Faça commit e push na `main` na mesma hora. Para enviar: `git -c push.negotiate=true push -q origin main`. Nunca force push. Nada de pull request sem ele pedir.
- Material temporário (vídeos baixados, quadros, clipes, renders) fica no scratchpad, que some com a sessão. Vídeo não vai para o git. Áudio pequeno e imagens podem ir.
- O Claude não ouve áudio: confere só duração e volume. Quem julga voz e música é o usuário.

## O que precisa da aprovação do usuário

- O texto de cada roteiro e o tema de cada vídeo.
- As vozes, a música e o título de cada vídeo.
- Gastar crédito de serviço pago (ElevenLabs, OpenArt): mostre o custo e espere o ok. Testes pequenos que ele pediu (uma amostra de voz, uma cena) podem ser feitos direto, dizendo o custo depois.
- Quem publica no YouTube é o usuário.

## Regras do projeto

- Não copiar história, fala nem personagem de outro canal ou de filme. Motivo: direito autoral e risco de conteúdo reutilizado.
- Nenhum risco de aviso de direitos autorais (strike). Avise antes de qualquer risco. Música: só livre ou nossa.
- Não clonar voz de ninguém. Voz nova só por descrição (Voice Design do ElevenLabs) ou da biblioteca. O ElevenLabs bloqueia voz de criança por descrição: não contornar.
- As imagens são geradas pelo usuário no ChatGPT; o Claude escreve os prompts. O Claude gera os vídeos.
- Nunca salvar chave de API no repositório. As chaves ficam no ambiente da nuvem (o proxy injeta) e nos conectores ElevenLabs e OpenArt.

## Decisões em vigor

### O canal

- **O tema:** "Vídeos com histórias muito emotivas. Precisa despertar a sensibilidade do espectador e fazer ele se emocionar com o vídeo". Motivo: é a proposta do canal.
- **O público:** "Todos podem assistir. Principalmente jovens e adultos" e "O público jovem que eu falo é acima de 18 anos." Motivo: define o tom e o que pode aparecer.
- **O formato:** "Shorts de 1 a 2 minutos de duração". **O tom:** "Narrativa envolvente e triste". **As falas:** "Falas em português".
- **A frequência:** "Faça 2 videos por dia". O custo disso ainda não fecha (ver "A confirmar" no `docs/PROXIMA_SESSAO.md`).
- **Cada enredo é único:** "O enredo será desenvolvido individualmente". Motivo: não há série nem personagem fixo obrigatório.
- **O conteúdo se apoia em teoria validada e em casos de sucesso:** "Estude teorias e conhecimentos validados na indústria cinematográfico para criar histórias que emocionem o público". Está em `guias/manual-de-roteiro.md`.
- **O formato vem de vídeos virais:** "O roteiro bem feito não basta. Shorts são dinâmicos. Entenda o formato que vamos usar analisando vídeos virais e entendendo o porque eles viralizaram".
- **O ritmo é um equilíbrio:** "Use o tempo de cena das referências que te mandei. Não troque o objetivo de construir a progressão emocional da história evidenciando as expressões e sentimentos pela dinâmica dos vídeos curtos. É um equilíbrio. Não gere cenas longas, demoradas que perca retenção e interesse no vídeo". Na prática: cenas de 1,5 a 3 s, e no máximo 4 s no clímax.
- **A identidade visual é nossa:** "Vamos criar a identidade visual também". Os 5 vídeos do Drive "são parte da identidade visual" e estão desmontados em `referencias/biblioteca-visual.md`. Antes de planejar a imagem de um vídeo, confira esse arquivo (regra do método do Labs).
- **No conteúdo, as referências são exemplo, e não limite:** "A identidade de conteúdo nao se prenda aos vídeos que te mandei. Use como exemplo, mas vá além."
- **O vídeo do canal Labs** é o tutorial do método: "Sim. Tutorial de método e não referência visual". Está em `referencias/metodo-labs.md`.
- **O estilo de imagem** é o da gravação que o usuário mandou (a menina de gorro de lã com a vela): "A partir do estilo de imagem anexado desenvolva o prompt completo para que o gpt consiga imitar e recriar esse tipo de estilo". O prompt, já testado, está em `guias/prompt-de-imagem.md`.
- **A música:** "Vamos usar música livre ou criar a própria trilha sonora"; "A musica complementa a cena. Ela se adapta e se intensifica de acordo com o momento e com o sentimento que precisa ser expresso"; "A música é muito importante". As regras estão em `guias/guia-de-musica.md`. A trilha de cada vídeo é composta para os tempos do plano de cenas.

### Dois estilos de vídeo

- "Vamos criar dois estilos de vídeos. Primeiro vamos concluir esse que já está em execução. Os dois estilos vão ter a mesma identidade de conteúdo. O que vai mudar é a identidade visual. Velocidade de cenas, estilo de imagens, velocidade da fala e outros."
- **Estilo 1:** "baseado no que definimos analisando os vídeos do canal do drive, mudando o estilo de imagem". É o dos guias atuais e vem primeiro.
- **Estilo 2:** os vídeos de https://www.instagram.com/catbabyai e https://www.tiktok.com/@dailysatisfyingai. "Eles são mais acelerados, estilo de imagens diferentes, mais cenas. Use o tutorial do labs para entender as características e criar um passo a passo que consiga replicar esse estilo 2". Está em `guias/estilo-2-passo-a-passo.md`.
  - "Quero que inclua o corpo adulto e sexualizado". Limites do Claude: só personagem claramente adulta; sempre vestida, sem nudez e sem cena de sexo; personagem criança nunca tem esse desenho. O canal é marcado como "não é conteúdo para crianças".
  - "Vou adicionar vídeos no Drive como referência." Ainda não chegaram.

### Vídeo 1 (estilo 1): "A avó que esqueceu"

- **O tema e o texto estão aprovados:** "Perfeito. Vamos fazer essa ideia" e "Texto aprovado. Fica no abraço". Roteiro: `roteiros/01-a-avo-que-esqueceu.md`. Plano de 42 cenas, 87 s: `producao/01-a-avo-que-esqueceu/plano-de-cenas.md`.
- **As personagens:** a Lia (`personagens/lia.png`) e a avó Nena (`personagens/avo-nena.png`). As 42 imagens estão em `producao/01-a-avo-que-esqueceu/imagens/`.
- **A animação é no OpenArt, só com o Vivix W1:** "Quero fazer o teste com a open art" e "Use o vídeo com só o vivix". Motivo: ele viu as duas versões (só Vivix e misturada com o Kling 3.0) e escolheu essa. Custo: 25 créditos por cena, 1.050 por vídeo.
- **O vídeo não tem legendas:** "Tire as legendas". No `montar.py`, use `--sem-legenda`. Se vale para o canal inteiro, está a confirmar.
- **A trilha é a valsa de piano, aprovada:** "Trilha sonora aprovada". Veio do pedido "Utilize a música do piano de UP altas aventuras. Se tiver direitos ou não puder ser usada procure uma faixa extremamente semelhante". A música do filme ("Married Life", de Michael Giacchino, da Disney) tem direitos e não pode ser usada: usamos o estilo (valsa lenta e nostálgica) com melodia nossa, nunca a do filme. Programa: `producao/01-a-avo-que-esqueceu/trilha.py`. Cópia pronta: `trilha-valsa-aprovada.mp3`, na mesma pasta.
- **A voz da Lia:** "Lia - sem sopro um pouco mais fina". É a "Graziella - Children's Narrator" (ID `iTvRNZPNPS0EiSgOCQG0`), no eleven_v4, sem marcas de sussurro, e 1,5 semitom mais aguda pelo ffmpeg.
- **A voz da avó (último pedido, ainda não feito):** "Una a voz da avó mais jovem 4 com a expressividade colocada na voz avó 7 perguntas A e tire o aspecto soproso". Ou seja: a voz da opção 4 (prévia `9eVtHX279pVakuIIFTAI`, ainda não salva na biblioteca), com as marcas de expressão da tomada "avó 7 perguntas A", e sem sopro. Antes disso ele tinha escolhido a opção 7 ("Avó 40 anos 7. Deixe mais expressiva nas perguntas"), que está salva na biblioteca como "Avó Nena - Shorts animações" (`autEuMEb9Oq2IEFOibl0`).
- **O título é "A dor do alzheimer", dentro da cena:** "Faça o título como se ele estivesse dentro da cena. Entre a avó e a neta. Faça ele transparente. O estilo é o mesmo da foto anexada. O título é: A dor do alzheimer". A foto é `producao/01-a-avo-que-esqueceu/titulo/referencia-estilo-do-titulo.png` (letras largas, pesadas, borradas, com rastro azul para baixo, atrás do personagem). O pedido anterior era um título 3D que aparece rapidamente em cima da primeira cena ("De ideias de título que apareça em cima na primeira cena rapidamente. O título é 3D"); o "rapidamente" continua valendo, e o "3D" está a confirmar.

## Arquivos importantes

- `docs/PROXIMA_SESSAO.md`: o estado exato, os próximos passos, as ferramentas com IDs e o que falta confirmar.
- `docs/detalhes-tecnicos.md`: o pedido original, as descrições de voz, os prompts de fala, os comandos do ffmpeg, os planos e as 5 ideias de tema. `docs/claude-doc-4-prompts.txt`: os 4 prompts na íntegra.
- `guias/`: `guia-visual.md` (v1, a aprovar), `prompt-de-imagem.md` (v1.1, testado), `manual-de-roteiro.md` (v1, a aprovar), `guia-de-musica.md` (v1), `estilo-2-passo-a-passo.md` (v1, a aprovar).
- `referencias/`: `biblioteca-visual.md` e `planos/` (as 5 referências plano a plano), `analise-das-referencias.md`, `metodo-labs.md`, `estilo-2/analise.md`.
- `roteiros/`: um arquivo por vídeo. `personagens/`: as fichas aprovadas.
- `producao/01-a-avo-que-esqueceu/`: tudo do vídeo 1.
  - `plano-de-cenas.md` (tempos, falas, movimento e prompt de cada imagem) e `cenas-para-o-chatgpt.md` (o arquivo único para colar no ChatGPT).
  - `imagens/` (as 42 cenas), `clipes-openart.txt` (o ID de cada clipe no OpenArt, para baixar de novo), `prompts-de-movimento-openart.txt` (o prompt de vídeo de cada cena).
  - `trilha.py` (a valsa), `trilha_v1.py` (a primeira versão, descartada), `trilha-valsa-aprovada.mp3`.
  - `vozes/` (as amostras que valem) e `titulo/` (as referências e os testes do título).
- `ferramentas/`: `montar.py` (monta o vídeo), `titulo.py` (título 3D antigo), `titulo_na_cena.py` (título dentro da cena, pela metade), `fontes/` (League Gothic e Unbounded, licença OFL).

## Como executar

- **Montar o vídeo sem som:** `python3 ferramentas/montar.py producao/01-a-avo-que-esqueceu SAIDA.mp4 PASTA_DOS_CLIPES --sem-legenda`. Os clipes se chamam `cena-NN.mp4`. Sem clipes, usa as imagens paradas.
- **Gerar a trilha:** `pip install mido`, `apt-get update && apt-get install -y fluidsynth fluid-soundfont-gm` e `python3 producao/01-a-avo-que-esqueceu/trilha.py SAIDA.wav`.
- **Baixar os clipes de novo:** `openart_creation_get` com cada ID do `clipes-openart.txt`, e `curl` na URL do vídeo.
- **Baixar do Google Drive:** `curl -L -o v.mp4 "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`. Listar uma pasta: `gdown.download_folder(url=..., skip_download=True)`.
- **Drive das referências:** https://drive.google.com/drive/folders/1nAUzwcaNmpPmGXldBFgIs0hD_GGxvymK. **Drive do tutorial do Labs:** https://drive.google.com/drive/folders/1D7QxYUUJIXXsNH1fe2TsE5Mcr_7ITZ_B.
- **TikTok:** `yt-dlp --flat-playlist --print "%(id)s|%(view_count)s|%(duration)s|%(title)s" URL_DO_PERFIL`. O Instagram não abre daqui. YouTube: um pedido por vez, com pausas.
- **Transcrição grátis:** `faster-whisper`, modelo "small", a partir de um wav de 16 kHz.
- **Sessão nova:** o repositório é o `Canal-Shorts-Animacoes-Realistas`. Se a sessão abrir no `Canal-Filosofico01`, adicione este com `add_repo` e clone.

## Onde paramos

- O vídeo 1 está montado só com o Vivix, sem legendas e com a valsa aprovada (87 s), mas **sem voz** e **sem o título final**.
- O título "A dor do alzheimer" dentro da cena está pela metade: o primeiro teste escondeu letras atrás da poltrona e não foi enviado.
- Próximo passo: fazer a voz da avó como ele pediu (voz 4 + expressão da tomada A + sem sopro), terminar o título e, com o ok do custo, gravar as 10 falas e entregar o vídeo 1 completo.
- Detalhes em docs/PROXIMA_SESSAO.md: leia no início da sessão e atualize antes de encerrar.
