# Mixagem do vídeo 1 (05/12/2026)

Como o vídeo final foi montado. Os vídeos ficam fora do git; refaça com estes passos.

1. **Imagem:** `python3 ferramentas/montar.py producao/01-a-avo-que-esqueceu video-sem-som.mp4 PASTA_DOS_CLIPES --sem-legenda` (87 s; clipes `cena-NN.mp4`, a 39 é o teste do Vivix `FTmyq08gB9aIVSw4MgXd`).
2. **Título:** quadros da cena 1 com `ferramentas/titulo_2d.py script-alzheimer c` (ver `docs/PROXIMA_SESSAO.md`), e
   `ffmpeg -framerate 30 -i c/%03d.png -i video-sem-som.mp4 -filter_complex "[0:v]format=yuv420p[t];[1:v]trim=start=1.5,setpts=PTS-STARTPTS[r];[t][r]concat=n=2:v=1:a=0,tpad=stop_mode=clone:stop_duration=3.5[v]" -map "[v]" -c:v libx264 -crf 18 -pix_fmt yuv420p video-titulo.mp4` (90,5 s; o último quadro congela 3,5 s).
3. **Vozes:** `falas.py` lista cada trecho (arquivo, início e fim no arquivo, início no vídeo). Cada trecho é igualado a −19 dB (RMS das partes com voz), com fade de 0,04 s na entrada e 0,12 s na saída, e posto no tempo com `adelay`.
   - Arquivos: `vozes/avo-4-expressao-A1-sem-tosse.mp3`, `vozes/lia-falas-A-fina-sem-tosse.mp3`, `vozes/avo-4-falas2-A-sem-tosse.mp3`.
   - A avó diz "Lia?" duas vezes na A1; vale só a segunda (8,86–9,80 s).
4. **Música:** `pianos-opcoes/piano-A-salamander.mp3` (o piano escolhido), com volume automático: +3 dB nas pausas e −10 dB (13 dB a menos) durante cada fala, com rampas de 0,3 s (de 0,35 s antes até 0,45 s depois da fala). Fade de saída em 89,3 s.
   - Medido: a voz fica de 5 a 27 dB acima da música durante as falas; o mais perto é o "Lia?" (78,6 s), onde a valsa resolve.
   - Não use `sidechaincompress` com estes níveis: ele abaixou pouco e a música ficou mais alta que a voz.
5. **Volume final:** `loudnorm=I=-16:TP=-1.5:LRA=11` (medido: −15,8 LUFS) e corte em 90,5 s.
6. **Crédito obrigatório na descrição** (piano A, CC BY 3.0): "Piano: Salamander Grand Piano, de Alexander Holm (CC BY 3.0)".
