# Montagem de "O cachorro que esperou" (05/12/2026)

Os vídeos ficam fora do git. Refaça com estes passos (PASTA = uma pasta de trabalho; CLIPES = os 44 `cena-NN.mp4`, baixados com `clipes-openart.txt`).

1. **Imagem:** `python3 ferramentas/montar.py producao/e1-03-o-cachorro-que-esperou PASTA/video-sem-som.mp4 CLIPES --sem-legenda` (85 s: a cena 44 tem 7 s no plano e o clipe só 5 s).
2. **Final esticado e quadro parado:** a cena 44 (de 80 s em diante) fica 1,3865x mais lenta (7 s) e o último quadro congela 3 s: `ffmpeg -i video-sem-som.mp4 -filter_complex "[0:v]split[x][y];[x]trim=0:80,setpts=PTS-STARTPTS[a];[y]trim=start=80,setpts=(PTS-STARTPTS)*1.3865,fps=30,tpad=stop_mode=clone:stop_duration=3[b];[a][b]concat=n=2:v=1:a=0[v]" -map "[v]" -c:v libx264 -crf 18 -pix_fmt yuv420p base.mp4` (90 s).
3. **Transição pelo olho (cenas 2 → 3):** quadros de `base.mp4` em 3,5 s (DE) e 4,5 s (PARA); o olho do filhote no PARA fica em x 456, y 864. `python3 ferramentas/transicao_olho.py de.png para.png 456 864 trans.mp4 --antes 0 --depois 0` (1 s) e troca de 3,5 a 4,5 s de `base.mp4` por ela.
4. **Título:** os 75 quadros da cena 1 (0 a 2,5 s) em `q/`, `python3 ferramentas/titulo_2d.py script-esperar c` ("vou te esperar", Pinyon Script branca, 60%, some ao longo da cena), e junta `c/%03d.png` com o resto do vídeo a partir de 2,5 s.
5. **Trilha:** `python3 producao/e1-03-o-cachorro-que-esperou/trilha.py trilha.wav SalamanderGrandPiano-V3+20200602.sf2` (música nossa; o tema começa pelas 3 notas do assobio).
6. **Sons nossos:** `python3 producao/e1-03-o-cachorro-que-esperou/sons.py sons` (assobio, bipe contínuo do monitor, vush).
7. **Mixagem:** `python3 producao/e1-03-o-cachorro-que-esperou/mixar.py video-final-sem-som.mp4 trilha.wav sons o-cachorro-que-esperou.mp4`. Onde entra cada fala e cada som, e os ganhos: no começo do `mixar.py`.
   - O título usa a tomada do Lucas que já existia (`vozes/narradores/titulo-05-lucas.mp3`, "Eu vou te esperar"), cortada em 0,23 s para tirar o "Eu". A transcrição do corte dá "Vou te esperar." Sem gasto de crédito.
   - Medido: voz de 20 a 30 dB acima da música durante as falas; final −16,1 LUFS, pico −1,5 dBFS, 90 s, 1080 × 1920, 30 fps.
8. **Crédito obrigatório na descrição:** "Piano: Salamander Grand Piano, de Alexander Holm (CC BY 3.0)".
