# Próxima sessão: o estado do projeto

> Atualizado em 05/12/2026. Leia no início da sessão e atualize antes de encerrar. As decisões e as regras estão no `CLAUDE.md`. Os textos na íntegra (pedido original, descrições de voz, prompts de fala, comandos do ffmpeg, planos e as 5 ideias de tema) estão em `docs/detalhes-tecnicos.md`.

## Próximos passos, em ordem

1. **[Você] Aprovar o vídeo 1** (entregue em 05/12/2026, `video-01-a-dor-do-alzheimer-final.mp4`, 90,5 s) e publicar. Na descrição, o crédito do piano: "Piano: Salamander Grand Piano, de Alexander Holm (CC BY 3.0)". Ajustes de som ou de tempo: `producao/01-a-avo-que-esqueceu/mixagem/LEIAME.md`.
2. **[Você] Aprovar o SEO do TikTok** (`guias/seo-tiktok.md`): a capa (cena 24 com "A DOR DO ALZHEIMER"), a legenda, as 5 hashtags, a bio e o formato do nome. E dizer se quer testar uma história em 2 partes.
3. **[Você] Escolher o nome do canal** (ideias em "Propostas esperando resposta").
4. **[Claude] Desmontar as referências do estilo 2** pelo passo a passo já definido, com os canais que ele passou (lista no `CLAUDE.md`); depois, o primeiro vídeo do estilo 2, em `producao/e2-01-nome/`.
5. **[Claude] Comparar Shorts que estouraram com os que não,** nos canais das referências, e ajustar o manual (etapa 2 do prompt 2A).
6. **[Você] Ler os guias** e escolher o tema do vídeo 2 (ideias 2 a 5 em `docs/detalhes-tecnicos.md`).

## O que está pronto

- **Guias, versão 1:** Guia Visual, Manual de Roteiro (com fontes), guia de música, passo a passo do estilo 2. O usuário ainda não disse se leu.
- **Prompt de imagem (v1.1), testado no ChatGPT:** `guias/prompt-de-imagem.md`. O estilo funcionou nas 42 cenas.
- **Vídeo 1:** roteiro aprovado; fichas da Lia e da avó; 42 imagens (941 × 1672, JPEG); 42 clipes no Vivix W1 e 8 no Kling 3.0 (cenas 1, 2, 21, 24, 36, 37, 39 e 40; não serão usados); a valsa aprovada; a montagem só Vivix, sem legendas, com a valsa (87 s; a valsa é cortada no fim, e a versão final deve ter 90,5 s).
- **Enviado ao usuário pelo chat:** o vídeo só Vivix sem legendas, com a valsa e um título 3D de exemplo ("ESQUECIDA", estilo antigo); as amostras de voz; a trilha.

## Pela metade

- **Título 2D (`ferramentas/titulo_2d.py`).** Estilos: `bloco`, `bloco-espalhado` (o escolhido, em teste), `script-branco` e `script-vermelho` (Pinyon Script, parecida com a tipografia "Love Me" que ele mandou, em `titulo/referencia-tipografia-script.png`).
  - Posição: acima da cabeça da avó (y de 48 a 380 em 1920), por isso nunca fica tapado; sem máscara do `rembg`. O rastro do "espalhado" desce até a altura do rosto da Lia, bem fraco.
  - Opacidade: 100% no primeiro quadro, 0% no último da cena 1 (45 quadros, curva suave).
  - Como rodar: tire os 45 quadros da cena 1 como o `montar.py` faz (`ffmpeg -i cena-01.mp4 -vf "setpts=PTS/1.5,fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -frames:v 45 q/%03d.png`), entre na pasta que tem `q/` e rode `python3 CAMINHO/ferramentas/titulo_2d.py bloco-espalhado c`. Depois: `ffmpeg -framerate 30 -i c/%03d.png ...` e troque o primeiro 1,5 s do vídeo.
  - O teste antigo, com a máscara do `rembg` e o rastro azul (`titulo_na_cena.py`), foi descartado.
- **Etapa 2 do prompt 2A** (vídeo bom contra vídeo ruim): os canais agora são conhecidos.
- **Estilo 2, vídeo A:** falta fechar a contagem de clipes.

## Propostas esperando resposta

- **Nome do canal (ideias do Claude, nenhuma conferida no YouTube).** Primeira leva: "Nó na Garganta", "Fio Vermelho", "Lembra de Mim?", "Até a Última Lágrima", "Pequenos Adeuses", "Coração Apertado", "Histórias que Abraçam", "Saudade Animada". Segunda leva, ligada a animação e sentimento (pedido de 05/12/2026: "Me dê mais nomes para o canal. Relacionado a animação e sentimento"): "Traços de Saudade", "Lágrimas Animadas", "Sentir em Quadros", "Desenhos que Choram", "Emoção em Movimento", "Coração Animado", "Quadro a Quadro, Coração", "Animar e Sentir", "Contos em Traço", "Cada Quadro, uma Lágrima". Preferência do Claude: "Traços de Saudade" e "Lágrimas Animadas". Antes de decidir, conferir se o nome e o @ estão livres no YouTube, TikTok e Instagram.
- **Piano da trilha (enviados em 05/12/2026; mesma valsa, mesmo volume médio, −24,6 dB):** (A) Salamander Grand Piano, Yamaha C5 gravado, CC BY 3.0 (pede crédito: "Salamander Grand Piano, de Alexander Holm, CC BY 3.0"); (B) Upright Piano KW, piano de armário, CC0 (sem crédito); (C) YDP Grand Piano, Yamaha Disklavier Pro, CC BY 3.0 (crédito: "YDP Grand Piano, FreePats/Zenph Studios, CC BY 3.0"); (D) o atual (FluidR3). O "Splendid Grand", da proposta anterior, não estava no FreePats; troquei pelo YDP. Os .sf2 vêm de https://freepats.zenvoid.org/Piano/ (o Salamander tem 1,2 GB descompactado). Ganho aplicado depois do `trilha.py` para igualar o volume: A +11 dB, B +2,5 dB, C +4,5 dB.

## O que foi testado e o que não foi

- **Testado:** o vídeo 1 completo, com todas as falas e a música (níveis medidos; quem julga o som é ele); o prompt de imagem (42 cenas); a animação no Vivix W1 e no Kling 3.0; a montagem; a trilha (só duração e curva de volume, porque o Claude não ouve); as vozes da avó (voz 4) e da Lia num trecho de 7,5 s, com a valsa; o título 2D em movimento na cena 1.
- **Não testado:** o estilo 2 inteiro (nenhuma imagem nem vídeo gerado).

## Vozes (ElevenLabs, modelo `eleven_v4`)

- **Lia (escolhida):** "Graziella - Children's Narrator", ID `iTvRNZPNPS0EiSgOCQG0`, da biblioteca (adulta de timbre jovem).
  - Sem `[softly]` nem `[whispering]`: eram essas marcas que davam o som de sopro. Use marcas como `[clear voice, gentle, sincere]`.
  - Depois, 1,5 semitom mais aguda: `ffmpeg -i lia.mp3 -af "asetrate=SR*1.0905,aresample=SR,atempo=0.9170" saida.mp3` (SR é a taxa do arquivo; 1,0905 = 2^(1,5/12)).
  - Amostra aprovada: `producao/01-a-avo-que-esqueceu/vozes/lia-2-sem-sopro-um-pouco-mais-fina.mp3` (é a `lia-sem-sopro-A.mp3` com o ajuste).
- **Lia, as falas do vídeo (05/12/2026; 143 créditos por tomada, 2 tomadas):** `[clear voice, gentle, sincere] Sou eu, vó. A Lia. [pause] [humming a gentle, sweet lullaby melody] Hmm, hm-hm-hmm, hm-hm, hmmm. [pause] [clear voice, tender] Não precisa lembrar de mim, vó. Eu lembro por nós duas. [pause] [clear voice, kind] A senhora gostou? Fica pra senhora. [pause] [clear voice, happy, relieved] Oi, vó.` Já com +1,5 semitom: `vozes/lia-falas-A-fina.mp3` (16,5 s, **a escolhida**; sem a tossidinha: `lia-falas-A-fina-sem-tosse.mp3`, com os tempos abaixo menos 0,8 s) e `B-fina.mp3` (15,2 s). Cortes (pausas medidas no arquivo sem o ajuste de tom; com o ajuste os tempos crescem cerca de 9%): tomada A: fala 1 0–2,76 s; cantarolar 3,29–8,07; fala 28 8,59–12,19; fala 32 12,71–14,77; "Oi, vó" 15,23–fim. Tomada B: 0–2,12; 2,59–6,98; 7,47–11,15; 11,70–13,81; 14,27–fim. O volume médio é baixo (−27 dB): suba cerca de 9 dB na mixagem.
- **Avó, as outras 4 falas (05/12/2026; 159 créditos por tomada, 2 tomadas; vale a A):** `[clear voice, warm, playful, loving, smiling] Ficou grande. [short pause] Mas você cresce. [long pause] [clear voice, lost, sad, pleading, like a child] Eu quero ir pra casa. [long pause] [clear voice, slowly, surprised, tender, as if remembering something] Ficou grande... [long pause] [clear voice, tender, emotional, smiling through tears] ...mas você cresce.` A tomada A também veio com tossidinha ("Ahem", 0–0,7 s): cortado 1,0 s em `vozes/avo-4-falas2-A-sem-tosse.mp3`. A tomada B repetiu "Ficou grande" e foi descartada.
- **Avó, voz 4 (escolhida: tomada A1; sem a tossidinha: `vozes/avo-4-expressao-A1-sem-tosse.mp3`, cortados os primeiros 0,8 s):** salva em 05/12/2026 como "Avó Nena 4 - Shorts animações", ID `9eVtHX279pVakuIIFTAI`. Teste com a expressão da tomada A e `[clear voice]` em cada trecho (117 créditos por tomada): `vozes/avo-4-expressao-A1.mp3` (10,6 s) e `A2.mp3` (11,3 s). Texto: `[clear voice, confused, wary, voice rising] Quem é você, menina? [pause] [clear voice, warm, curious, delighted] Que menina bonita! [clear voice, genuinely asking, voice rising] É sua amiga? [pause] [clear voice, trembling, hopeful, almost crying, voice rising] Lia?` Amostras antigas: `vozes/avo-mais-jovem-4.mp3` e `vozes/avo-7-perguntas-A.mp3`.
- **ElevenLabs pela API, sem o conector** (em 05/12/2026 as ferramentas do conector não carregaram): o proxy põe a chave. Voz: `POST https://api.elevenlabs.io/v1/text-to-speech/VOICE_ID?output_format=mp3_44100_192` com `{"text", "model_id": "eleven_v4", "language_code": "pt"}` e o cabeçalho `xi-api-key: proxy-injected`; o custo vem no cabeçalho `character-cost`. Salvar prévia do Voice Design: `POST /v1/text-to-voice` com `{voice_name, voice_description, generated_voice_id}`. Saldo: `GET /v1/user/subscription` (em 05/12/2026: cerca de 120.000 créditos livres, plano Creator).
  - Texto e marcas da tomada A (voz 7, 214 créditos por tomada):
    `[confused, wary, voice rising] Quem é você, menina? [pause] [warm, curious, delighted] Que menina bonita! [genuinely asking, voice rising] É sua amiga? [pause] [trembling, hopeful, almost crying, voice rising] Lia?`
  - Para tirar o sopro: não usar marcas de sussurro nem "breathy"; pedir voz clara (`[clear voice]`).
- **Outras vozes da avó (Voice Design):** 1 `hvPciBjalR8bvY68xtQp`, 2 `2iPOz89IJCXULW4mfOAs`, 3 `AGMNWrMxxMARiTrjKHfv` (idosas); 4 `9eVtHX279pVakuIIFTAI`, 5 `Tv5sFzdBwAdEhCBxCBii`, 6 `AaVHTeF5kjmHjcTEHTlk` (mais jovens, cerca de 65 anos); 7 `autEuMEb9Oq2IEFOibl0` (salva como "Avó Nena - Shorts animações"), 8 `fR5QzkC9rNu76zGWp8Kg`, 9 `TSArFslTIBcEWEMPTddz` (40 anos; a 8 e a 9 foram descartadas ao salvar a 7).
- **Outras vozes da Lia testadas e não escolhidas:** Thais `5EtawPduB139avoMLQgH`, Michelle `OB6x7EbXYlhG4DDTB1XU`.
- **As 10 falas e as cenas** (do `plano-de-cenas.md`):

| Cena | Tempo (s) | Quem | Fala |
|---|---|---|---|
| 1 | 0–1,5 | Avó | Quem é você, menina? |
| 4 | 5–7,5 | Lia | Sou eu, vó. A Lia. |
| 9 e 10 | 13–15,5 | Avó (lembrança) | Ficou grande. Mas você cresce. |
| 12 | 17,5–20 | Lia | (cantarola) |
| 17 | 28,5–31,5 | Avó | Que menina bonita. É sua amiga? |
| 21 | 37,5–40 | Avó | Eu quero ir pra casa. |
| 28 | 51,5–55 | Lia | Não precisa lembrar de mim, vó. Eu lembro por nós duas. |
| 32 | 60–62 | Lia | A senhora gostou? Fica pra senhora. |
| 35 | 67–70 | Avó | Ficou grande... |
| 37 | 72,5–76 | Avó | ...mas você cresce. |
| 39 | 78–80 | Avó | Lia? |
| 40 | 80–82 | Lia | Oi, vó. |

## Animação (OpenArt, conector MCP)

- **Conta:** plano Plus. Saldo em 04/12/2026: 9.863 créditos. Projeto: "Personal Project" (ID `5fX13BKYCdG042yKdjSf`), sem pasta.
- **Enviar a imagem:** `openart_upload_sign` (mediaType image, contentType image/jpeg, purpose create-video, tamanho exato em bytes); depois `curl -X PUT -H "Content-Type: image/jpeg" --data-binary @arquivo URL_ASSINADA`; use o `visualReference` devolvido em `params.startFrame`.
- **Vivix W1, imagem para vídeo:** `{prompt, duration 5, resolution "720p", aspectRatio "9:16", startFrame}` = 25 créditos. Sai em 720 × 1264, com áudio, que é descartado.
- **Kling 3.0 (`kling-v3`):** `{duration 3 ou 4, resolution "std", generateSound false, multiShot false}` = 75 (3 s) ou 100 (4 s).
- **Em lote:** `openart_generate_video_batch`, 4 por chamada (o Plus roda 4 ao mesmo tempo). Acompanhe com `openart_creation_get`. Nunca reenvie uma geração aceita: cobra de novo.
- **O prompt de movimento de cada cena**, em inglês, com os parâmetros: `producao/01-a-avo-que-esqueceu/prompts-de-movimento-openart.txt`. A coluna "Movimento" do `plano-de-cenas.md` é a versão em português.
- **Os IDs dos 50 clipes** estão em `producao/01-a-avo-que-esqueceu/clipes-openart.txt`. Os arquivos ficaram no scratchpad e somem com a sessão.
- **Outros preços consultados (5 s):** MiniMax H3 Swift 40; PixVerse V6 50; Wan 3.0 100; Kling 3.0 175; Kling 4.0 375.
- **Teste da cena 39:** o Vivix é fiel à imagem, com atuação discreta; o Kling atua mais, e escurece um pouco a cor dos olhos.

## Montagem

- `ferramentas/montar.py`: lê a tabela de cenas; usa o `cena-NN.mp4` de cada cena, acelerado em até 1,5x para caber no tempo; sai em 1080 × 1920, 30 fps, sem som. Com `--sem-legenda`, não escreve as falas.
- Juntar com a trilha: `ffmpeg -i video.mp4 -i trilha.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest saida.mp4`.
- Versão misturada (descartada): `python3 ferramentas/montar.py PASTA saida.mp4 clipes/kling clipes/vivix` (a primeira pasta tem prioridade).
- A trilha tem 91,5 s; o vídeo, 87 s. A valsa tem silêncios em 39,9–41,5 s e em 70–72,5 s, e resolve em dó maior aos 78 s ("Lia?").

## O que foi tentado e descartado

- **A versão misturada (Kling 3.0 nas cenas de emoção):** o usuário preferiu só o Vivix.
- **As legendas das falas:** "Tire as legendas".
- **A trilha v1, em arpejos (`trilha_v1.py`):** trocada pela valsa.
- **A música de "Up" ("Married Life"):** tem direitos. Faixas livres parecidas achadas, mas não usadas e sem conferência de Content ID: "Memory's Waltz" (freevibevault.com, CC BY 4.0), "Sweet Nostalgic Waltz" e "Piano Nostalgic Waltz" (Pixabay), "Phantom Waltz", de Purrple Cat (CC BY-SA 3.0).
- **O título 3D alto e metálico, em cima da cena** (`ferramentas/titulo.py`, League Gothic; opções ESQUECIDA, QUEM É VOCÊ?, LEMBRA DE MIM?, EU LEMBRO, FICOU GRANDE, O FIO VERMELHO): trocado pelo título "A dor do alzheimer" dentro da cena.
- **Voz de criança por descrição no ElevenLabs:** bloqueada pela regra de segurança deles.
- **As vozes da avó de 1 a 3** (idosas demais), **a voz da Lia com `[softly]` e `[whispering]`** (som de sopro).
- **Animar com ChatGPT, Higgsfield ou Antigravity:** o ChatGPT não anima mais (a conta da OpenAI só tem modelos de imagem); o Antigravity é um editor de código; o Higgsfield Plus tem poucos créditos (cerca de 1.200).
- **Achar os Shorts do nicho pela busca do YouTube:** devolveu curtas longos. A aba de Shorts de um canal funciona (`yt-dlp --flat-playlist URL_DO_CANAL/shorts`), mas é preciso saber o canal.
- **O detector de cortes** perde fusões lentas. No estilo 2, usei `blackdetect` e folhas de 1 quadro por segundo.
- **Montar folha de quadros com imagens de tamanhos diferentes:** o ffmpeg perde quadros (a cena 4 tinha 940 px de largura).
- **O Instagram @catbabyai** não abriu daqui. **O arquivo 5 do Drive** está cortado nos últimos segundos.

## A confirmar

1. **O vídeo 1 está aprovado?** Pontos para ele ouvir: o volume do cantarolar (16,4–21,2 s, igualado às falas); o "Lia?" (78,6 s), que fica só 5 dB acima da música; a música baixa durante as falas e volta nas pausas.
2. **O SEO do TikTok** (`guias/seo-tiktok.md`): capa, legenda, hashtags, bio. Testar história em 2 partes? Pôr a palavra-chave do tema na fala ou no texto dos primeiros segundos dos próximos roteiros?
3. **O nome do canal** (ideias em "Propostas"). O nome no TikTok pode levar "| Histórias" para ser achado na busca.
4. **Os guias:** ainda não leu (05/12/2026).
5. **O tema do vídeo 2** (ideias 2 a 5 em `docs/detalhes-tecnicos.md`).

Respondido em 05/12/2026 (registrado no `CLAUDE.md`): voz da avó = voz 4, tomada A1; Lia = tomada A; cortar a tossidinha; título "alzheimer" aprovado ("O título serve"); piano A; gravar as falas da avó e entregar o vídeo pronto; os 562 créditos do OpenArt foram dele; 2 por dia só se viralizar; estilos como tipos de produção separados; sem legendas no canal inteiro; os canais das referências.
