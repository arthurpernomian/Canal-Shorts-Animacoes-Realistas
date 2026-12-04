# Instruções para o Claude

> Atualizado em 04/12/2026. Aqui fica a versão final de cada decisão. O estado e os próximos passos estão no `docs/PROXIMA_SESSAO.md`.

## O projeto

Canal de Shorts no YouTube com histórias muito emotivas, em animação. A produção tem duas partes, montadas em separado: a identidade visual e o conteúdo. O conteúdo é a mais importante.

## Como trabalhar aqui

- Fale em português do Brasil, de forma simples e direta. Diga o que é fato e o que é hipótese.
- Tome a iniciativa nas decisões de estratégia, com base em dados. Use sempre casos de sucesso para analisar.
- Decisão nova do usuário: registre aqui, com a data e as palavras dele, e atualize o `docs/PROXIMA_SESSAO.md`. Faça commit e push na `main`.
- Material temporário (vídeos baixados, quadros, áudio) fica no scratchpad. Vídeo não vai para o git.
- Antes de gastar crédito de serviço pago, mostre o custo e espere o ok.
- Não copie história, fala nem personagem de outro canal ou de filme. Avise antes de qualquer risco de direitos autorais ou de conteúdo reutilizado.
- Nunca salve chave de API no repositório.

## Decisões em vigor (04/12/2026, nas palavras do usuário)

- **O tema:** "Vídeos com histórias muito emotivas. Precisa despertar a sensibilidade do espectador e fazer ele se emocionar com o vídeo".
- **O público:** "Todos podem assistir. Principalmente jovens e adultos". Em 04/12/2026 ele precisou: "O público jovem que eu falo é acima de 18 anos."
- **O formato:** "Shorts de 1 a 2 minutos de duração".
- **O tom:** "Narrativa envolvente e triste".
- **Quem faz o quê:** "Você vai gerar os vídeos. As imagens será gerada com o gpt". O Claude escreve os prompts das imagens.
- **O vídeo do canal Labs** é o tutorial do método, e não referência visual.
- **O conteúdo se apoia em teoria validada e em casos de sucesso:** "Estude teorias e conhecimentos validados na indústria cinematográfico para criar histórias que emocionem o público" e "Use sempre casos de sucesso para analisar".
- **O formato Shorts vem de vídeos virais:** "O roteiro bem feito não basta. Shorts são dinâmicos. Entenda o formato que vamos usar analisando vídeos virais e entendendo o porque eles viralizaram".
- **O objetivo final, o mais importante:** "Criar enredos sensíveis e emotivos e adaptar ao formato acelerado e dinâmico que as pessoas estão acostumadas em apps de vídeos curtos como TikTok, shorts, kawai e Instagram".
- **Cada enredo é único:** "O enredo será desenvolvido individualmente".
- **A música:** "Vamos usar música livre ou criar a própria trilha sonora". Em 04/12/2026: "A musica complementa a cena. Ela se adapta e se intensifica de acordo com o momento e com o sentimento que precisa ser expresso" e "A música é muito importante. Encontre ou monte uma música de piano que atenda essa necessidade". As regras estão em `guias/guia-de-musica.md`; a trilha de cada vídeo é composta para os tempos do plano de cenas.
- **A identidade visual é nossa:** "Vamos criar a identidade visual também". Os 5 vídeos do Drive "são parte da identidade visual" e foram desmontados em `referencias/biblioteca-visual.md`.
- **No conteúdo, as referências são exemplo, e não limite:** "A identidade de conteúdo nao se prenda aos vídeos que te mandei. Use como exemplo, mas vá além."
- **Antes de planejar a imagem de um vídeo, conferir a `referencias/biblioteca-visual.md`.** É a regra do método do Labs.
- **O estilo de imagem** é o da gravação que o usuário mandou (a menina de gorro de lã com a vela): "A partir do estilo de imagem anexado desenvolva o prompt completo para que o gpt consiga imitar e recriar esse tipo de estilo". O prompt está em `guias/prompt-de-imagem.md`.
- **O ritmo é um equilíbrio:** "Use o tempo de cena das referências que te mandei. Não troque o objetivo de construir a progressão emocional da história evidenciando as expressões e sentimentos pela dinâmica dos vídeos curtos. É um equilíbrio. Não gere cenas longas, demoradas que perca retenção e interesse no vídeo". Na prática: cenas de 1,5 a 3 s, e no máximo 4 s no clímax.
- **A frequência:** "Faça 2 videos por dia".
- **As falas:** "Falas em português".
- **Dois estilos de vídeo, com o mesmo conteúdo:** "Vamos criar dois estilos de vídeos. Primeiro vamos concluir esse que já está em execução. Os dois estilos vão ter a mesma identidade de conteúdo. O que vai mudar é a identidade visual. Velocidade de cenas, estilo de imagens, velocidade da fala e outros."
  - **Estilo 1:** "baseado no que definimos analisando os vídeos do canal do drive, mudando o estilo de imagem". É o que os guias atuais descrevem, e vem primeiro.
  - **Estilo 2:** os vídeos de https://www.instagram.com/catbabyai e https://www.tiktok.com/@dailysatisfyingai. "Eles são mais acelerados, estilo de imagens diferentes, mais cenas. Use o tutorial do labs para entender as características e criar um passo a passo que consiga replicar esse estilo 2". Está em `guias/estilo-2-passo-a-passo.md`.
  - **No estilo 2, as personagens adultas têm corpo adulto e sensual, como nas referências:** "Quero que inclua o corpo adulto e sexualizado". Limites do Claude: só personagem claramente adulta; sempre vestida, sem nudez e sem cena de sexo; personagem criança nunca tem esse desenho. O canal é marcado como "não é conteúdo para crianças".
  - **Mais referências do estilo 2 vêm pelo Drive:** "Vou adicionar vídeos no Drive como referência."
- **O vídeo 1 (estilo 1) é "A avó que esqueceu", com a Lia:** o usuário escolheu entre 5 ideias ("Perfeito. Vamos fazer essa ideia") e fez a ficha da Lia no ChatGPT. O roteiro está em `roteiros/01-a-avo-que-esqueceu.md` e foi aprovado: "Texto aprovado. Fica no abraço". O plano de cenas está em `producao/01-a-avo-que-esqueceu/plano-de-cenas.md`.
- **O teste de animação é no OpenArt:** "Quero fazer o teste com a open art". O usuário gera as imagens das cenas no ChatGPT, com o arquivo `producao/01-a-avo-que-esqueceu/cenas-para-o-chatgpt.md`.
- **O vídeo 1 sai em duas versões para o usuário escolher:** "Gere 2 videos. 1 misturando. 1 só no vivix. Depois decido qual vou usar". A mistura é o Kling 3.0 nas cenas de maior emoção e o Vivix W1 no resto. O usuário passou a conta do OpenArt para o plano Plus (saldo de 12.000 créditos em 04/12/2026).
- **As vozes do vídeo 1:** a Lia é a opção 1, "Graziella - Children's Narrator" (ID `iTvRNZPNPS0EiSgOCQG0`), sem as marcas de sussurro e um tom e meio mais aguda (ajuste feito no ffmpeg): "Lia - sem sopro um pouco mais fina". A avó está a escolher; o último pedido foi "Me dê mais 3 vozes para a avô. Vozes de uma mulher de 40 anos".
- **A trilha tem o estilo da música de piano de "Up - Altas Aventuras":** "Utilize a música do piano de UP altas aventuras. Se tiver direitos ou não puder ser usada procure uma faixa extremamente semelhante". A música do filme ("Married Life", de Michael Giacchino, da Disney) tem direitos e não pode ser usada. Usamos o estilo (valsa lenta e nostálgica de piano) com melodia nossa. Nunca a melodia do filme.
- **O roteiro de trabalho** são os 4 prompts do documento https://claude.ai/artifact/Wwhd5JoPZGgcyhjUdzwcch: 1A Guia Visual, 1B plano de edição, 2A Manual de Roteiro, 2B roteiro de cada vídeo.

## Arquivos

- `guias/guia-visual.md`: o Guia Visual, versão 1, a aprovar.
- `guias/prompt-de-imagem.md`: os 3 blocos de prompt para o ChatGPT, versão 1, a testar.
- `guias/guia-de-musica.md`: os estudos sobre música e emoção e as regras da trilha, versão 1.
- `guias/manual-de-roteiro.md`: o Manual de Roteiro, versão 1, a aprovar, com as fontes.
- `roteiros/`: um arquivo por vídeo. `personagens/`: as fichas aprovadas (a Lia).
- `referencias/biblioteca-visual.md`: as 5 referências plano a plano (personagens, cenários, expressões, cores, movimentos), com as folhas em `referencias/planos/`.
- `guias/estilo-2-passo-a-passo.md`: o passo a passo do estilo 2, versão 1, a aprovar.
- `referencias/estilo-2/analise.md`: as referências do estilo 2 desmontadas, com as folhas de quadros.
- `referencias/metodo-labs.md`: os passos do tutorial e o que serve para nós.
- `referencias/analise-das-referencias.md`: a primeira leitura dos 5 vídeos e como as histórias funcionam.
- `docs/PROXIMA_SESSAO.md`: o estado e os próximos passos.

## Ferramentas

- **Drive das referências:** https://drive.google.com/drive/folders/1nAUzwcaNmpPmGXldBFgIs0hD_GGxvymK
- **Drive do tutorial do Labs:** https://drive.google.com/drive/folders/1D7QxYUUJIXXsNH1fe2TsE5Mcr_7ITZ_B
  - Listar: `gdown.download_folder(url=..., skip_download=True)`.
  - Baixar: `curl -L -o v.mp4 "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`.
- **Montar um vídeo:** `python3 ferramentas/montar.py producao/NN-nome SAIDA.mp4 [PASTA_DE_CLIPES ...]`. Sem clipes, faz o rascunho com as imagens paradas.
- **Cortes e folhas de quadros:** os comandos de ffmpeg estão em `ferramentas/video/README.md` do repositório `arthurpernomian/Canal-Filosofico01`. Os programas de dados do YouTube estão em `ferramentas/youtube/` de lá.
- **Transcrição grátis:** `faster-whisper`, modelo "small", a partir de um wav de 16 kHz.
- **TikTok:** `yt-dlp --flat-playlist --print "%(id)s|%(view_count)s|%(duration)s|%(title)s" URL_DO_PERFIL` lista os vídeos com as visualizações. O Instagram não funciona.
- **YouTube:** um pedido por vez, com pausas.

### Decisões de 04/12/2026, à noite (vídeo 1)

- **A voz da avó é a opção 7, de 40 anos,** salva na biblioteca do ElevenLabs como "Avó Nena - Shorts animações" (ID `autEuMEb9Oq2IEFOibl0`), com as perguntas mais expressivas: "Avó 40 anos 7. Deixe mais expressiva nas perguntas".
- **A trilha em valsa está aprovada:** "Trilha sonora aprovada".
- **O vídeo não tem legendas:** "Tire as legendas". No `montar.py`, use `--sem-legenda`.
- **O vídeo 1 usa só os clipes do Vivix:** "Use o vídeo com só o vivix".
- **O vídeo abre com um título 3D, que aparece em cima da primeira cena, rapidamente:** "De ideias de título que apareça em cima na primeira cena rapidamente. O título é 3D. O estilo da fonte do título está na imagem que anexei acima". A fonte da imagem é alta, condensada e metálica; usamos a League Gothic (licença OFL, em `ferramentas/fontes/`) com `ferramentas/titulo.py`. O texto do título está a escolher.
