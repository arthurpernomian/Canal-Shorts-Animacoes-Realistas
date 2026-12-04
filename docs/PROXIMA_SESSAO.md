# Próxima sessão: o estado do projeto

> Atualizado em 04/12/2026. Leia no início da sessão e atualize antes de encerrar. As decisões e as regras estão no `CLAUDE.md`. Os textos na íntegra (pedido original, descrições de voz, prompts de fala, comandos do ffmpeg, planos e as 5 ideias de tema) estão em `docs/detalhes-tecnicos.md`.

## Próximos passos, em ordem

1. **[Claude] Salvar a voz 4 da avó na biblioteca do ElevenLabs.** `creative_save_designed_voice` com `generated_voice_id` `9eVtHX279pVakuIIFTAI`. Se a prévia tiver expirado, releia com `creative_get_voice_design_previews`; se não existir mais, avise o usuário (ver "A confirmar", item 1).
2. **[Claude] Gravar o teste da avó que ele pediu:** "Una a voz da avó mais jovem 4 com a expressividade colocada na voz avó 7 perguntas A e tire o aspecto soproso". Use a voz 4, o texto e as marcas da tomada A (seção "Vozes", abaixo), sem marcas de sussurro. Custo esperado: cerca de 430 créditos por 2 tomadas. É um teste que ele pediu: pode fazer e dizer o custo.
3. **[Claude] Terminar o título "A dor do alzheimer" dentro da cena 1** (seção "Pela metade"). Mandar um quadro e o trecho do vídeo para ele ver.
4. **[Você] Aprovar a voz da avó e o título, e dar o ok para gravar as 10 falas** (estimativa: de 1.000 a 1.500 créditos do ElevenLabs, com 2 tomadas; medido até aqui: de 214 a 246 créditos por tomada de 4 falas).
5. **[Claude] Gravar as 10 falas,** cortar cada uma, pôr no tempo da cena, mixar com a valsa e entregar o vídeo 1 completo, com 90,5 s (o último quadro congela 3,5 s para a valsa terminar; comando em `docs/detalhes-tecnicos.md`).
6. **[Você] Aprovar o vídeo 1 e publicar.**
7. **[Você] Pôr no Drive as referências novas do estilo 2.** **[Claude]** desmontar e atualizar `referencias/estilo-2/analise.md`.
8. **[Você] Ler o Guia Visual, o Manual de Roteiro e o passo a passo do estilo 2,** e dizer o que muda.
9. **[Claude] Comparar Shorts que estouraram com os que não,** canal por canal, e ajustar o manual (etapa 2 do prompt 2A, pela metade).
10. **[Juntos] Fechar o plano de custo para 2 vídeos por dia** e o tema do vídeo 2.

## O que está pronto

- **Guias, versão 1:** Guia Visual, Manual de Roteiro (com fontes), guia de música, passo a passo do estilo 2. O usuário ainda não disse se leu.
- **Prompt de imagem (v1.1), testado no ChatGPT:** `guias/prompt-de-imagem.md`. O estilo funcionou nas 42 cenas.
- **Vídeo 1:** roteiro aprovado; fichas da Lia e da avó; 42 imagens (941 × 1672, JPEG); 42 clipes no Vivix W1 e 8 no Kling 3.0 (cenas 1, 2, 21, 24, 36, 37, 39 e 40; não serão usados); a valsa aprovada; a montagem só Vivix, sem legendas, com a valsa (87 s; a valsa é cortada no fim, e a versão final deve ter 90,5 s).
- **Enviado ao usuário pelo chat:** o vídeo só Vivix sem legendas, com a valsa e um título 3D de exemplo ("ESQUECIDA", estilo antigo); as amostras de voz; a trilha.

## Pela metade

- **Título dentro da cena** (`ferramentas/titulo_na_cena.py`). Testado uma vez; **não foi enviado ao usuário.**
  - O que o programa faz: lê os 45 quadros da cena 1 (pasta `q/`), a máscara da personagem da frente de cada quadro (pasta `m/`, feita com o `rembg`, modelo `u2net`, `only_mask=True`), desenha o título em branco a 62% de opacidade com rastro azul para baixo, e cola a avó por cima. Assim o título fica atrás da avó e na frente da Lia e do fundo. Entra com fade de 0,3 s. Saída em `c/`.
  - Fonte usada: Unbounded Black (`ferramentas/fontes/Unbounded-Black.ttf`). "A DOR DO" menor em cima, "ALZHEIMER" na largura inteira, em y perto de 250 a 420 (de 1920).
  - **O defeito:** a máscara do `rembg` pegou também a poltrona atrás da avó, que escondeu letras ("A DOR DO" virou "A … O"). Ver `producao/01-a-avo-que-esqueceu/titulo/teste-titulo-na-cena-INCOMPLETO.jpg`.
  - **Como consertar (ideias, não testadas):** limpar a máscara para ficar só a avó (por exemplo, cortar a região da poltrona, que fica acima da cabeça dela e à direita, ou usar um modelo de recorte de pessoa, como `u2net_human_seg` ou `birefnet-portrait`); descer o título para a altura entre a cabeça da avó e a Lia; conferir se "ALZHEIMER" continua legível com a cabeça da avó na frente.
  - Para refazer os quadros: `ffmpeg -i VIDEO_SEM_LEGENDA.mp4 -t 1.5 q/%03d.png`. Instalar: `pip install "rembg[cpu]"` (o modelo vem do github.com, que funcionou).
  - Depois de pronto: trocar o primeiro 1,5 s do vídeo pelos quadros de `c/` (30 fps).
- **Voz da avó:** o pedido novo (voz 4 + expressão + sem sopro) não foi começado.
- **Etapa 2 do prompt 2A** (vídeo bom contra vídeo ruim): só as 5 referências, sem dado de visualização.
- **Estilo 2, vídeo A:** falta fechar a contagem de clipes.

## O que foi testado e o que não foi

- **Testado:** o prompt de imagem (42 cenas); a animação no Vivix W1 e no Kling 3.0; a montagem; a trilha (só duração e curva de volume, porque o Claude não ouve).
- **Não testado:** as vozes dentro do vídeo; a mixagem de voz e música; o título dentro da cena em movimento; o estilo 2 inteiro (nenhuma imagem nem vídeo gerado).

## Vozes (ElevenLabs, modelo `eleven_v4`)

- **Lia (escolhida):** "Graziella - Children's Narrator", ID `iTvRNZPNPS0EiSgOCQG0`, da biblioteca (adulta de timbre jovem).
  - Sem `[softly]` nem `[whispering]`: eram essas marcas que davam o som de sopro. Use marcas como `[clear voice, gentle, sincere]`.
  - Depois, 1,5 semitom mais aguda: `ffmpeg -i lia.mp3 -af "asetrate=SR*1.0905,aresample=SR,atempo=0.9170" saida.mp3` (SR é a taxa do arquivo; 1,0905 = 2^(1,5/12)).
  - Amostra aprovada: `producao/01-a-avo-que-esqueceu/vozes/lia-2-sem-sopro-um-pouco-mais-fina.mp3` (é a `lia-sem-sopro-A.mp3` com o ajuste).
- **Avó (último pedido):** voz da opção 4, prévia `9eVtHX279pVakuIIFTAI` (Voice Design, **não salva**), com a expressão da tomada "avó 7 perguntas A" e sem sopro. Amostras: `vozes/avo-mais-jovem-4.mp3` e `vozes/avo-7-perguntas-A.mp3`.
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

1. **A voz da avó:** vale a voz 4 com a expressão da tomada A, como no último pedido? A voz 7 foi salva na biblioteca antes desse pedido. A prévia da voz 4 nunca foi salva e pode ter expirado: não consegui verificar.
2. **O título:** continua "3D", ou vale só o estilo da foto nova (letras largas, borradas, transparentes)? Na foto as letras são escuras num fundo claro; a nossa cena é escura, então testei letras claras com rastro azul. Serve?
3. **O título fica quanto tempo?** Usei a cena 1 inteira (1,5 s). O pedido anterior dizia "rapidamente".
4. **O ok para gravar as 10 falas** (de 1.000 a 1.500 créditos do ElevenLabs).
5. **Os 562 créditos do OpenArt** que saíram em duas gerações que não foram desta sessão (um vídeo no Kling 3.0, `BomdnYiHnszScOo1WTK4`, e uma edição de imagem, `kj3BnBCqCNQhJzqoANsC`): foram suas?
6. **2 vídeos por dia:** são 2.100 créditos do OpenArt por dia só no Vivix, cerca de 63.000 por mês. O Plus tem 12.000. Qual é o plano: subir de plano, animar só parte das cenas, ou menos vídeos?
7. **Estilo 2:** a medida contraria a impressão: ele tem menos trocas de cena que o estilo 1 (9 contra 21 por minuto), e a velocidade vem da fala contínua e do movimento. Confirma esse caminho? Faltam também: o gerador de vídeo com fala, o tipo de personagem, história fechada ou em partes, e legenda.
8. **Os guias (Guia Visual, Manual de Roteiro, passo a passo do estilo 2):** você leu? O que muda?
9. **O nome do canal.**
10. **De que canais vieram as 5 referências do Drive?** Preciso disso para comparar os Shorts que estouraram com os que não.
11. **Sem legendas vale só para o vídeo 1 ou para o canal inteiro?** O roteiro 1 (linha "Todas vão em legenda"), o `guias/guia-visual.md` e o `guias/estilo-2-passo-a-passo.md` ainda falam em legenda das falas. Não mudei esses arquivos.
12. **As ideias de tema 2 a 5** (em `docs/detalhes-tecnicos.md`): alguma serve para o vídeo 2?
13. **O timbre do piano** é sintetizado. Como a trilha foi aprovada, entendo que serve; se não, dá para trocar por um piano gratuito melhor.
