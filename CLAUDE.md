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
- **O público:** "Todos podem assistir. Principalmente jovens e adultos".
- **O formato:** "Shorts de 1 a 2 minutos de duração".
- **O tom:** "Narrativa envolvente e triste".
- **Quem faz o quê:** "Você vai gerar os vídeos. As imagens será gerada com o gpt". O Claude escreve os prompts das imagens.
- **O vídeo do canal Labs** é o tutorial do método, e não referência visual.
- **O conteúdo se apoia em teoria validada e em casos de sucesso:** "Estude teorias e conhecimentos validados na indústria cinematográfico para criar histórias que emocionem o público" e "Use sempre casos de sucesso para analisar".
- **O formato Shorts vem de vídeos virais:** "O roteiro bem feito não basta. Shorts são dinâmicos. Entenda o formato que vamos usar analisando vídeos virais e entendendo o porque eles viralizaram".
- **O roteiro de trabalho** são os 4 prompts do documento https://claude.ai/artifact/Wwhd5JoPZGgcyhjUdzwcch: 1A Guia Visual, 1B plano de edição, 2A Manual de Roteiro, 2B roteiro de cada vídeo.

## Arquivos

- `guias/guia-visual.md`: o Guia Visual, versão 1, a aprovar.
- `guias/manual-de-roteiro.md`: o Manual de Roteiro, versão 1, a aprovar, com as fontes.
- `referencias/analise-das-referencias.md`: os 5 vídeos do Drive, medidos.
- `docs/PROXIMA_SESSAO.md`: o estado e os próximos passos.

## Ferramentas

- **Drive das referências:** https://drive.google.com/drive/folders/1nAUzwcaNmpPmGXldBFgIs0hD_GGxvymK
  - Listar: `gdown.download_folder(url=..., skip_download=True)`.
  - Baixar: `curl -L -o v.mp4 "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`.
- **Cortes e folhas de quadros:** os comandos de ffmpeg estão em `ferramentas/video/README.md` do repositório `arthurpernomian/Canal-Filosofico01`. Os programas de dados do YouTube estão em `ferramentas/youtube/` de lá.
- **Transcrição grátis:** `faster-whisper`, modelo "small", a partir de um wav de 16 kHz.
- **YouTube:** um pedido por vez, com pausas.
