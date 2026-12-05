# Próxima sessão: o estado do projeto

> Atualizado em 05/12/2026. Leia no início da sessão e atualize antes de encerrar. As decisões e as regras estão no `CLAUDE.md`. Os textos na íntegra (pedido original, descrições de voz, prompts de fala, comandos do ffmpeg, planos e as 5 ideias de tema) estão em `docs/detalhes-tecnicos.md`.

## Próximos passos, em ordem

1. **[Você] Gerar no ChatGPT o teste dos 2 estilos de imagem novos** (stop motion de boneco e 3D de desenho animado) para o "O cachorro que esperou": `producao/03-o-cachorro-que-esperou/teste-de-estilos.md` (8 imagens: 2 fichas e 2 cenas por estilo) e mandar aqui.
2. **[Você] Escolher a voz do título** ("Eu vou te esperar", voz da Lia): tomada A ou B (`producao/03-o-cachorro-que-esperou/vozes/titulo-?-fina-sem-tosse.mp3`). E gerar também as 5 imagens da abertura (prompts em `producao/03-o-cachorro-que-esperou/abertura.md`) no estilo que ganhar o teste.
3. **[Claude] Conferir as 8 imagens** (formato, rosto igual, expressão, cor) e comparar os estilos. Depois: o roteiro com tempos do "O cachorro que esperou" (`roteiros/03-...`, base aprovada), o plano de cenas e os prompts de todas as cenas no estilo escolhido. O "O cachorro que deu a vida" (`roteiros/02-...`, base aprovada) vem depois.
3. **[Claude] Descrição e comentário fixado em todo vídeo** (pedido de 05/12/2026), para o TikTok e o YouTube Shorts. Fazer também a receita de título e descrição do YouTube Shorts (o SEO feito é só do TikTok) e preparar a descrição do vídeo 1 para o YouTube.
4. **[Claude] Conferir se "Studio_Sunn" e o @ estão livres** no TikTok, YouTube e Instagram. Ajustar o nome/bio do `guias/seo-tiktok.md` para Studio_Sunn.
5. **[Você] Publicar o vídeo 1** (aprovado em 05/12/2026) no TikTok e no YouTube Shorts, com o crédito do piano: "Piano: Salamander Grand Piano, de Alexander Holm (CC BY 3.0)".
6. **[Claude] Tirar a "legenda das falas"** do `roteiros/01-a-avo-que-esqueceu.md`, do `guias/guia-visual.md` e do `guias/estilo-2-passo-a-passo.md` (canal sem legendas). Ainda não foi feito.
7. **[Você] Mandar pelo Drive vídeos dos 3 canais do Instagram** (bysofia_ai, animated.life.stories, catbabyai): "Posso. Depois faço".
8. **[Claude] Estilo 2 e comparação de Shorts que estouraram com os que não** (como antes; depois do vídeo 2).

## O que está pronto

- **Vídeo 1, final (05/12/2026):** 90,5 s, 1080 × 1920, 30 fps, −15,8 LUFS. Só Vivix W1, sem legendas, título "alzheimer" (Pinyon Script branca, 50%, some ao longo da cena 1), as 13 falas no tempo das cenas, a valsa com o piano A, o último quadro congelado 3,5 s. Receita: `producao/01-a-avo-que-esqueceu/mixagem/LEIAME.md` e `mixagem/falas.py` (onde cada fala entra).
- **Vozes finais:** `vozes/avo-4-expressao-A1-sem-tosse.mp3`, `vozes/avo-4-falas2-A-sem-tosse.mp3`, `vozes/lia-falas-A-fina-sem-tosse.mp3`.
- **Título:** `ferramentas/titulo_2d.py` (estilos `bloco`, `bloco-espalhado`, `script-alzheimer` = o aprovado, `script-branco`, `script-vermelho`). Quadros de teste em `producao/01-a-avo-que-esqueceu/titulo/teste-2d-*.jpg`.
  - Como rodar: tire os 45 quadros da cena 1 como o `montar.py` faz (`ffmpeg -i cena-01.mp4 -vf "setpts=PTS/1.5,fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -frames:v 45 q/%03d.png`), entre na pasta que tem `q/` e rode `python3 CAMINHO/ferramentas/titulo_2d.py script-alzheimer c`.
  - `script-alzheimer`: só "alzheimer", largura 800 px, base da palavra em y = 285 (de 1920), centralizada, branca, 50% de opacidade, brilho leve; opacidade 100% → 0% em curva suave nos 45 quadros. Não encosta em nenhuma personagem.
- **Capa do TikTok:** cena 24 (a Lia em pé chorando com a foto) em 1080 × 1920, com "A DOR DO / ALZHEIMER" (Unbounded Black, branco, sombra) entre y 1430 e 1640, dentro do recorte 3:4 da grade. Arquivos: `producao/01-a-avo-que-esqueceu/capa/` (com e sem texto). A aprovar.
- **SEO do TikTok (v1, a aprovar):** `guias/seo-tiktok.md`. Dados brutos: `referencias/seo-tiktok/` (60 vídeos do @trendunova, 60 do @dailysatisfyingai, 40 do @umahistoriatododia e as sugestões de busca).
- **Pianos:** `producao/01-a-avo-que-esqueceu/pianos-opcoes/` (A Salamander = o escolhido, B Upright, C YDP). `trilha.py` aceita `SAIDA.wav [PIANO.sf2]`.
- **Guias, versão 1:** Guia Visual, Manual de Roteiro (com fontes), guia de música, passo a passo do estilo 2, SEO do TikTok. O usuário ainda não leu.
- **Prompt de imagem (v1.1), testado no ChatGPT:** `guias/prompt-de-imagem.md`. Funcionou nas 42 cenas.
- **Vídeo 1, base:** roteiro aprovado; fichas da Lia e da avó; 42 imagens (941 × 1672, JPEG); 42 clipes no Vivix W1 e 8 no Kling 3.0 (cenas 1, 2, 21, 24, 36, 37, 39 e 40; não usados); a valsa aprovada.
- **Enviado ao usuário pelo chat em 05/12/2026:** os testes do título, as vozes, os 4 pianos, o vídeo final e a capa.

## Pela metade

- **Tirar a legenda das falas dos guias e do roteiro 1** (passo 4 acima): não começado.
- **Etapa 2 do prompt 2A** (vídeo bom contra vídeo ruim): os canais agora são conhecidos; dados do TikTok em `referencias/seo-tiktok/`. Os 3 canais do Instagram (bysofia_ai, animated.life.stories, catbabyai) não abrem daqui.
- **Estilo 2, vídeo A:** falta fechar a contagem de clipes.

## Propostas esperando resposta

- **Nome do canal (ideias do Claude, nenhuma conferida).** Primeira leva: "Nó na Garganta", "Fio Vermelho", "Lembra de Mim?", "Até a Última Lágrima", "Pequenos Adeuses", "Coração Apertado", "Histórias que Abraçam", "Saudade Animada". Segunda leva, ligada a animação e sentimento (pedido de 05/12/2026: "Me dê mais nomes para o canal. Relacionado a animação e sentimento"): "Traços de Saudade", "Lágrimas Animadas", "Sentir em Quadros", "Desenhos que Choram", "Emoção em Movimento", "Coração Animado", "Quadro a Quadro, Coração", "Animar e Sentir", "Contos em Traço", "Cada Quadro, uma Lágrima". Preferência do Claude: "Traços de Saudade" e "Lágrimas Animadas". Conferir se o nome e o @ estão livres no YouTube, TikTok e Instagram.
- **SEO do TikTok:** tudo em `guias/seo-tiktok.md` (legenda, hashtags, bio, nome, capa, história em 2 partes, palavra-chave nos primeiros segundos).
- **Pianos (escolhido o A em 05/12/2026):** (A) Salamander Grand Piano, Yamaha C5 gravado, CC BY 3.0; (B) Upright Piano KW, CC0; (C) YDP Grand Piano, Yamaha Disklavier Pro, CC BY 3.0 ("YDP Grand Piano, FreePats/Zenph Studios"); (D) o antigo (FluidR3). Os .sf2: https://freepats.zenvoid.org/Piano/ (`SalamanderGrandPiano/SalamanderGrandPiano-SF2-V3+20200602.tar.xz`, `UprightPianoKW/UprightPianoKW-SF2-20220221.7z`, `YDP-GrandPiano/YDP-GrandPiano-SF2-20160804.tar.bz2`; o Salamander tem 1,2 GB). Ganho depois do `trilha.py` para igualar o volume médio a −24,6 dB: A +11 dB, B +2,5 dB, C +4,5 dB.

## O que foi testado e o que não foi

- **Testado em 05/12/2026:** a transição pelo olho (`ferramentas/transicao_olho.py`) com as imagens 31 e 32 do vídeo 1, só para ver o movimento (3,2 s; o olho sai nítido do centro da pupila). Gasto no ElevenLabs nesta sessão: 60 créditos (o título na voz da Lia, 2 tomadas) + 256 (o título com 8 narradores da biblioteca) = 316. Saldo usado no plano: 121.185 de 241.000 antes do gasto.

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
- **Avó 7 (antiga), a tomada A que deu a expressão** (214 créditos por tomada): `[confused, wary, voice rising] Quem é você, menina? [pause] [warm, curious, delighted] Que menina bonita! [genuinely asking, voice rising] É sua amiga? [pause] [trembling, hopeful, almost crying, voice rising] Lia?`
- **Para tirar o sopro:** não usar marcas de sussurro nem "breathy"; pedir voz clara (`[clear voice]`).
- **A tossidinha:** o ElevenLabs pôs um "ahem" (0,5 a 0,7 s) no começo de 3 das tomadas desta sessão. Meça o volume a cada 20 ms no primeiro 1,5 s e corte antes da primeira fala (0,8 s ou 1,0 s até aqui). Confira por transcrição que a fala ficou inteira.
- **A avó diz "Lia?" duas vezes** na tomada A1 (6,7 s e 8,9 s, no arquivo sem tosse): no vídeo vale só a segunda.
- **ElevenLabs pela API, sem o conector** (em 05/12/2026 as ferramentas do conector não carregaram de início): o proxy põe a chave. Voz: `POST https://api.elevenlabs.io/v1/text-to-speech/VOICE_ID?output_format=mp3_44100_192` com `{"text", "model_id": "eleven_v4", "language_code": "pt"}` e o cabeçalho `xi-api-key: proxy-injected`; o custo vem no cabeçalho `character-cost`. Salvar prévia do Voice Design: `POST /v1/text-to-voice` com `{voice_name, voice_description, generated_voice_id}`. Saldo: `GET /v1/user/subscription`. Plano Creator: limite 241.000; usados 120.108 no começo de 05/12/2026; gastos nesta sessão: 234 (avó teste) + 286 (Lia) + 318 (avó, 4 falas) = 838.
- **Transcrever para conferir:** o `faster-whisper` dá erro ao abrir mp3 direto (versão do `av`); converta para wav de 16 kHz com o ffmpeg e passe o áudio como array do numpy.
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
- **Os IDs dos 50 clipes** estão em `producao/01-a-avo-que-esqueceu/clipes-openart.txt`. Na cena 39, o vídeo final usa o teste do Vivix (`FTmyq08gB9aIVSw4MgXd`). Baixar de novo: `openart_creation_get` com o ID devolve a URL (`resources[0].url`); `curl -o cena-NN.mp4 URL`. Não gasta crédito. Os arquivos ficam no scratchpad e somem com a sessão.
- **Nesta sessão (05/12/2026) não houve gasto no OpenArt.** Os 562 créditos das gerações `BomdnYiHnszScOo1WTK4` e `kj3BnBCqCNQhJzqoANsC` foram do usuário.
- **Outros preços consultados (5 s):** MiniMax H3 Swift 40; PixVerse V6 50; Wan 3.0 100; Kling 3.0 175; Kling 4.0 375.
- **Teste da cena 39:** o Vivix é fiel à imagem, com atuação discreta; o Kling atua mais, e escurece um pouco a cor dos olhos.

## Montagem

- `ferramentas/montar.py`: lê a tabela de cenas; usa o `cena-NN.mp4` de cada cena, acelerado em até 1,5x para caber no tempo; sai em 1080 × 1920, 30 fps, sem som. Com `--sem-legenda`, não escreve as falas.
- Juntar com a trilha: `ffmpeg -i video.mp4 -i trilha.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest saida.mp4`.
- Versão misturada (descartada): `python3 ferramentas/montar.py PASTA saida.mp4 clipes/kling clipes/vivix` (a primeira pasta tem prioridade).
- A trilha tem 91,5 s; o vídeo montado, 87 s; o final, 90,5 s (último quadro congelado 3,5 s). A valsa tem silêncios em 39,9–41,5 s e em 70–72,5 s, e resolve em dó maior aos 78 s ("Lia?").
- A mixagem final (falas, música, volume): `producao/01-a-avo-que-esqueceu/mixagem/LEIAME.md`.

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
- **Título com a máscara do `rembg` (`titulo_na_cena.py`):** a máscara pegou a poltrona e escondeu letras. Trocado pelo título acima das cabeças, sem máscara.
- **Título azulado, título em bloco, bloco espalhado e cursiva vermelha:** testados em 05/12/2026; ele escolheu só "alzheimer" em cursiva branca e transparente. O rastro do "espalhado" saiu para cima no primeiro teste (o núcleo da convolução estava invertido); ele pediu "Inverte".
- **Voz da Lia, tomada B; voz da avó, tomadas A2 e "falas2" B:** não escolhidas (a B das falas repetiu "Ficou grande").
- **`sidechaincompress` para baixar a música nas falas:** abaixou pouco, e a música ficou mais alta que a voz. Trocado por volume automático por tempo. Cuidado: medir a música subtraindo a voz do áudio final dá número errado (o encoder AAC desloca o áudio); meça a trilha de música sozinha.
- **"Splendid Grand Piano":** não está no FreePats; trocado pelo YDP.
- **Busca de vídeos e páginas de hashtag do TikTok:** o `yt-dlp` falha nas páginas de hashtag ("No working app info"), e o endpoint de busca de vídeos foi bloqueado pela permissão do ambiente. A sugestão de busca funciona.

## A confirmar

1. **A voz do título:** Lia A ou B, ou uma das 8 narradoras/narradores da biblioteca (`producao/03-o-cachorro-que-esperou/vozes/narradores/`, lista em `abertura.md`)?
2. **A cena da introdução:** o Caramelo velho no portão, na garoa (minha escolha da "cena mais impactante"). Serve?
3. **"Doença terminal e cãopanheiro fiel":** entendi "doença terminal" no título do "O cachorro que deu a vida" e "cãopanheiro fiel" no "O cachorro que esperou". É isso, ou as duas juntas nos dois?
4. **Os nomes:** Theo e Caramelo (golden) no que esperou; Davi e Pipoca no que deu a vida. Ficam?
5. **O estilo de imagem:** depois do teste.

Respondido em 05/12/2026 (terceira leva, registrado no `CLAUDE.md`): bases aprovadas; personagens diferentes, o cachorro é golden retriever; a Morte como proposta; sem narrador; nome do TikTok sem "| Histórias"; publicar um, e o outro alguns dias depois; fazer primeiro o "O cachorro que esperou"; testar 2 estilos de imagem novos.

Respondido em 05/12/2026 (segunda leva, registrado no `CLAUDE.md`): vídeo 1 aprovado; SEO aprovado, com descrição e comentário fixado em todo vídeo; palavra-chave do tema nos primeiros segundos: sim; nome do canal: Studio_Sunn; vídeos do Instagram: ele manda depois; guias: nenhum ajuste; o vídeo 2 é o do menino com câncer e o cachorro, em 2 histórias; vai também para o YouTube Shorts.

Respondido em 05/12/2026 (primeira leva): voz da avó = voz 4, tomada A1; Lia = tomada A; cortar a tossidinha; título "alzheimer" aprovado ("O título serve"); piano A; gravar as falas da avó e entregar o vídeo pronto; a capa é a cena 24; os 562 créditos do OpenArt foram dele; 2 por dia só se viralizar; estilos como tipos de produção separados; sem legendas no canal inteiro; os canais das referências.
