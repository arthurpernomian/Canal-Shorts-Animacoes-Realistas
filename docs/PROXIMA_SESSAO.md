# Próxima sessão: o estado do projeto

> Atualizado em 04/12/2026. Leia no início da sessão e atualize antes de encerrar.

## Onde paramos

Dos 4 prompts do documento de trabalho, as duas bases (1A e 2A) têm uma versão 1, que o usuário ainda não leu.

| Etapa | Estado |
|---|---|
| 1A, etapa 1: método do tutorial do Labs | Feita: `referencias/metodo-labs.md` |
| 1A, etapas 2 e 3: decupagem e padrões | Feitas, plano a plano: `referencias/biblioteca-visual.md` |
| 1A, etapa 4: Guia Visual | Versão 1: `guias/guia-visual.md` |
| 1A, etapa 5: teste das 5 cenas | Não feita. Depende das decisões abaixo. |
| 2A, etapa 1: técnicas | Feita, com fontes: `guias/manual-de-roteiro.md` |
| 2A, etapa 2: vídeo bom contra vídeo ruim | **Pela metade.** Só as 5 referências, sem dado de visualização. |
| 2A, etapas 3 e 4: modelo e manual | Versão 1, no mesmo arquivo |
| 2B e 1B: roteiro e plano de edição de cada vídeo | Não começados |

**Dois estilos (decisão de 04/12/2026):** o estilo 1 é o dos guias atuais e vem primeiro. O estilo 2 tem a análise (`referencias/estilo-2/analise.md`) e o passo a passo (`guias/estilo-2-passo-a-passo.md`), versão 1, que o usuário ainda não leu.

**Decisão de 04/12/2026 sobre o estilo 2:** o público é acima de 18 anos, e as personagens adultas têm corpo adulto e sensual, como nas referências. Os limites estão no `CLAUDE.md`.

**Vídeo 1 (estilo 1), "A avó que esqueceu":** a ficha da Lia está pronta (`personagens/lia.png`) e o prompt de imagem funcionou no ChatGPT. O roteiro foi aprovado, com o fim no abraço. O plano de cenas (42 cenas, 87 s, com a ficha da avó e o prompt de cada imagem) está em `producao/01-a-avo-que-esqueceu/plano-de-cenas.md`. A ficha da avó e 3 cenas de teste foram geradas em 04/12/2026: o estilo funcionou; as cenas 1 e 35 precisam ser refeitas (ver a seção 5 do plano). Agora: o usuário refaz as duas e gera as outras 39; falta decidir o gerador de vídeo (com o custo), as vozes e a música.

**04/12/2026, à noite:** o usuário gerou as 42 imagens (em `producao/01-a-avo-que-esqueceu/imagens/`, conferidas) e pediu as duas versões do vídeo. A animação das cenas está rodando no OpenArt; os clipes ficam no scratchpad e não vão para o git. Faltam: as vozes, a música e a legenda definitiva.

## Próximos passos

1. **[Você]** Testar o `guias/prompt-de-imagem.md` no ChatGPT e mandar as imagens, para ajustar o prompt.
1. **[Você]** Ler o Guia Visual e o Manual de Roteiro e dizer o que muda.
3. **[Você]** Dizer de que canais vieram as 5 referências, ou mandar links de Shorts que estouraram.
4. **[Claude]** Comparar os Shorts que estouraram com os que não, canal por canal, e ajustar o manual.
5. **[Claude]** Escrever 3 roteiros de prova e dar a nota pela ficha.
6. **[Juntos]** Fechar as decisões abaixo e fazer o teste das 5 cenas.

## A confirmar

2. **O estilo:** só o 3D de cinema, ou também o fotorrealista da toupeira? A recomendação é um só.
3. **Os personagens:** as referências usam a Morte e o filho dela, que já existem em outros canais. A recomendação é criar os nossos.
4. **Quem anima as imagens:** as imagens vêm do ChatGPT, mas o movimento precisa de um gerador de vídeo, que gasta crédito. Qual, e com que limite por vídeo?
5. **As vozes:** ElevenLabs? A música já está decidida: livre ou trilha própria.
6. **O nome do canal.**
7. **2 vídeos por dia:** são de 70 a 90 imagens e o mesmo número de cenas animadas por dia. Falta saber o custo em crédito do gerador de vídeo, para ver se cabe.

8. **Estilo 2, a medida contraria a impressão:** ele tem menos trocas de cena que o estilo 1 (9 contra 21 por minuto). A velocidade vem da fala contínua e do movimento. O usuário precisa saber e confirmar o caminho.
9. **Estilo 2:** o gerador de vídeo com fala, o tipo de personagem, história fechada ou em partes, e legenda.
10. **Mais referências do estilo 2:** o usuário vai pôr vídeos no Drive. Quando chegarem, desmontar e atualizar a análise. O Instagram @catbabyai não abriu daqui.
11. **Estilo 2, vídeo A:** falta ver as folhas e fechar a contagem de clipes.

## Custo de animar no OpenArt (consulta de 04/12/2026, sem gastar)

- Saldo: 562 créditos.
- Imagem para vídeo, 5 s por cena, na configuração padrão de cada modelo: Vivix W1 25 créditos (720p); MiniMax H3 Swift 40 (480p); PixVerse V6 50 (540p); Wan 3.0 100 (480p); Kling 3.0 175; Kling 4.0 375.
- O vídeo 1 tem 42 cenas: 1.050 créditos no mais barato, 7.350 no Kling 3.0. O saldo não cobre um vídeo inteiro.
- Os preços mudam com a resolução e a duração. O ElevenLabs não foi consultado.

## Teste de animação da cena 39 (04/12/2026, 125 créditos; saldo perto de 437)

| Gerador | Custo | O que saiu |
|---|---|---|
| Vivix W1, 5 s, 720p | 25 | Rosto fiel à imagem. Pisca, o sorriso abre aos poucos, aproximação lenta. Atuação discreta. Sai em 720 × 1264 e com áudio, que é descartado. |
| Kling 3.0, 4 s, std, sem som | 100 | Atuação maior: fecha os olhos, abre, arregala e sorri de boca aberta. A cor dos olhos escurece um pouco em relação à ficha. Sai em 720 × 1280. |

- Avaliação do Claude, pelos quadros de meio em meio segundo; o usuário recebeu os dois vídeos e ainda não respondeu.
- A imagem enviada ao OpenArt foi por `openart_upload_sign` + PUT. Projeto: Personal Project, sem pasta.

## Vozes (04/12/2026, amostras enviadas; o usuário ainda não escolheu)

- **Avó, criadas por descrição (Voice Design, ainda não salvas na biblioteca):** opção 1 `hvPciBjalR8bvY68xtQp`, opção 2 `2iPOz89IJCXULW4mfOAs`, opção 3 `AGMNWrMxxMARiTrjKHfv`. Para salvar a escolhida: `creative_save_designed_voice`. As prévias expiram; reler com `creative_get_voice_design_previews`.
- **Lia, vozes da biblioteca (adultas de timbre jovem), no eleven_v4:** opção 1 Graziella `iTvRNZPNPS0EiSgOCQG0`; opção 2 Thais `5EtawPduB139avoMLQgH`; opção 3 Michelle `OB6x7EbXYlhG4DDTB1XU`.
- **O ElevenLabs bloqueou a criação de uma voz de criança por descrição** (regra de segurança deles). Não contornar.
- Custo: 222 créditos do ElevenLabs por amostra da Lia (666 no total). O custo do Voice Design não foi informado.

## Vozes e música, segunda rodada (04/12/2026)

- **Lia:** escolhida a Graziella. O sopro vinha das marcas `[softly]` e `[whispering]`; a nova rodada usa `[clear voice, ...]`. Duas tomadas enviadas (A e B), a confirmar.
- **Avó, mais jovem (Voice Design, não salvas):** opção 4 `9eVtHX279pVakuIIFTAI`, opção 5 `Tv5sFzdBwAdEhCBxCBii`, opção 6 `AaVHTeF5kjmHjcTEHTlk`. A escolher.
- **Trilha do vídeo 1:** composta por programa (`producao/01-a-avo-que-esqueceu/trilha.py`), 91,5 s, enviada ao usuário. Precisa de `pip install mido` e `apt-get update && apt-get install -y fluidsynth fluid-soundfont-gm`. O Claude não ouve o áudio: conferiu só a curva de volume.

## Estado em 04/12/2026, fim do dia

- **Clipes animados:** as 42 cenas no Vivix W1 e 8 no Kling 3.0 (1, 2, 21, 24, 36, 37, 39, 40), todos concluídos. Ficam no scratchpad e somem com a sessão; os IDs de cada geração no OpenArt estão em `producao/01-a-avo-que-esqueceu/clipes-openart.txt`, para baixar de novo.
- **Duas versões montadas e enviadas** (só Vivix e misturada), 90,5 s, com legenda e a trilha em valsa, **sem voz**. O usuário ainda não escolheu.
- **Lia:** Graziella, tomada sem sopro, +1,5 semitom (`asetrate` + `atempo`).
- **Avó, 40 anos (Voice Design, não salvas):** opção 7 `autEuMEb9Oq2IEFOibl0`, opção 8 `fR5QzkC9rNu76zGWp8Kg`, opção 9 `TSArFslTIBcEWEMPTddz`. A escolher entre as 9.
- **Trilha:** `trilha.py` é a versão 2, em valsa; `trilha_v1.py` é a primeira. O timbre é o ponto fraco, a confirmar com o usuário.
- **OpenArt:** saldo de 9.863 créditos. As nossas gerações somam 1.600 pelas cotações; outros 562 saíram em duas gerações que não foram desta sessão (um vídeo no Kling 3.0 e uma edição de imagem), provavelmente do próprio usuário. A confirmar.
- **Falta:** gravar as 10 falas, mixar voz e música, e a legenda definitiva (fonte e tamanho).

## Estado em 04/12/2026, à noite

- **Decidido pelo usuário:** avó = voz 7 (`autEuMEb9Oq2IEFOibl0`, salva na biblioteca), com perguntas mais expressivas; trilha em valsa aprovada; sem legendas; só Vivix; título 3D rápido em cima da primeira cena.
- **Enviado:** o vídeo só Vivix sem legendas, com a trilha e o título de exemplo "ESQUECIDA" (de 0,1 a 1,8 s); a folha com 6 opções de título (ESQUECIDA, QUEM É VOCÊ?, LEMBRA DE MIM?, EU LEMBRO, FICOU GRANDE, O FIO VERMELHO); 2 tomadas da avó com as perguntas (marcas usadas: `[confused, wary, voice rising]`, `[genuinely asking, voice rising]`, `[trembling, hopeful, almost crying, voice rising]`).
- **Título:** `python3 ferramentas/titulo.py "TEXTO" ferramentas/fontes/LeagueGothic-Regular.ttf saida.png`; depois o PNG é esticado 1,7x na altura e sobreposto em y=70 com fade.
- **A confirmar:** o texto do título; se a avó ficou boa nas perguntas; o ok para gravar as 10 falas (cerca de 110 créditos por tomada curta; estimativa de 1.000 a 1.500 créditos no total, com 2 tomadas por fala).

## O que foi tentado e não deu

- **Achar os Shorts do nicho pela busca do YouTube:** a busca devolveu curtas de animação de vários minutos e canais de quadrinhos dublados. A aba de Shorts de um canal funciona bem (`yt-dlp --flat-playlist URL_DO_CANAL/shorts`), mas é preciso saber o canal.
- **O detector de cortes** perde fusões lentas: no vídeo 1, deixou passar pelo menos 4 trocas no fim.
- **O arquivo 5 do Drive** está cortado nos últimos segundos.
