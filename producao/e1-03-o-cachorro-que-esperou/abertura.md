# O cachorro que esperou: a abertura (introdução + transição pelo olho + começo da história)

> De 05/12/2026. Pedido do usuário: "faça uma introdução rápida com a cena mais impactante da história. Desperte a curiosidade do espectador. Use o efeito do Ratatoulle que eu adicionei para fazer a transição da introdução para o início da história. Depois o vídeo começa de verdade. Título que aparece bem grande e transparente na tela. Use o efeito como se ele estivesse dentro do vídeo. Use a cena mais impactante". "Título - eu vou te esperar. Faça a narração do título. Use a voz que definimos da Lia". E o começo: "Visão 1 pessoa abrindo a caixa e o filhote pulando no peito dele. Câmera se afasta pega a visão ampla da sala. O menino no chão e o filhote lambendo o rosto dele. O menino está rindo".
> **Trocado em 05/12/2026:** a introdução agora é a cena do hospital ("Quero a cena do menino morto no hospital e o cachorro chorando com o focinho na mão dele. Eu sei que essa cena não vai existir nesse vídeo, mas é para chamar a atenção"). O título é "vou te esperar", na voz do Lucas. Numeração: I1, I2, 1, 2 e 3 aqui são as cenas 1 a 5 do `plano-de-cenas.md`.
> A gravação de referência do efeito (trecho de filme, só para medir; nada dele entra no vídeo) não vai para o git: tem direitos.

## O efeito, medido (gravação de 6,95 s, 12 quadros por segundo)

| Tempo no trecho | O que acontece |
|---|---|
| 0 a 0,9 s | Close dos olhos do personagem velho, que se arregalam. |
| 0,9 a 1,35 s | Plano médio do mesmo personagem, quase parado. |
| 1,35 a 1,6 s | **Recuo muito rápido**, com borrão de movimento (0,25 s). |
| 1,65 s | **Corte seco para um olho em close extremo:** o olho do mesmo personagem criança, quente, estourado de luz e borrado. |
| 1,65 a 2,4 s | **A câmera sai do olho para trás**, rápida e desacelerando: olho, rosto, corpo, plano aberto (0,75 s). Luz dourada e estourada da lembrança. |

A ideia: o velho olha, e entramos na lembrança pelo olho dele quando era jovem. No nosso vídeo: o olho do Caramelo chorando no hospital → o olho do Caramelo filhote → a sala, no dia em que o Theo ganha o filhote.
Programa: `ferramentas/transicao_olho.py` (recuo de 0,25 s com borrão + saída do olho de 7x para 1x em 0,75 s, com luz dourada baixando). Testado em 05/12/2026 com imagens do vídeo 1, só para ver o movimento.

## A abertura, plano a plano (perto de 10 s)

| # | Tempo | Imagem | O que acontece | Som |
|---|---|---|---|---|
| I1 | 0 a 2,5 s | Hospital, ao amanhecer: o Theo imóvel na cama, de olhos fechados (já sem vida); o Caramelo adulto, com as patas na cama, encosta o focinho na mão aberta dele, chorando | **O título "vou te esperar"** grande, branco e transparente, na parede acima dos dois (sem tapar), sumindo até o fim do plano | A voz do Lucas: "Vou te esperar." O bipe contínuo do monitor (tom nosso) e piano baixo, em menor |
| I2 | 2,5 a 3,5 s | Close extremo do olho do Caramelo, cheio de lágrimas | Ele pisca devagar e uma lágrima escorre | Só o bipe contínuo |
| T | 3,5 a 4,5 s | (transição) | Recuo rápido do I2 → corte para o olho do filhote → a câmera sai do olho | O bipe corta seco; um "vush" e a música muda para maior |
| 1 | 4,5 a 6,5 s | Primeira pessoa (os olhos do Theo): as mãos dele abrem a caixa de presente, o filhote olha para cima de dentro dela | É desta imagem que sai o olho da transição | Música alegre, leve |
| 2 | 6,5 a 8 s | Primeira pessoa: o filhote pula no peito, patas na câmera, a língua para fora | Câmera balança, como quem cai para trás | Risada do Theo (fora da tela) |
| 3 | 8 a 10,5 s | Plano aberto da sala: o Theo deitado no chão, rindo, o filhote lambendo o rosto dele, papel de presente rasgado, a caixa | **A câmera se afasta** (no prompt do Vivix) | Risada |

Depois, o ritual (o assobio de 3 notas e o cabo de guerra), como na base aprovada (`roteiros/03-o-cachorro-que-esperou.md`).

- **Por que essa cena na introdução:** foi o pedido do usuário. É a imagem mais forte possível (perda e amor juntos no primeiro quadro) e faz a pergunta "o que aconteceu com eles?" (curiosidade). Na história, o Caramelo não está no hospital quando o Theo morre: é um gancho, como ele mesmo disse ("essa cena não vai existir nesse vídeo").
- **Ligação:** "Vou te esperar" é a resposta do cachorro ao "Me espera no portão. Eu volto." do Theo no hospital. Depois da transição, o público vê o primeiro dia dos dois e já sabe como termina: cada cena feliz dói mais.
- **O bipe:** tom contínuo nosso (onda simples, sintetizada), sem direitos. Fica baixo, debaixo da voz do título.
- **O "vush":** som nosso (ruído filtrado), sem direitos.

## A voz do título (gravada em 05/12/2026; não usada: vale o Lucas)

- Voz da Lia: "Graziella - Children's Narrator" (`iTvRNZPNPS0EiSgOCQG0`), `eleven_v4`, depois +1,5 semitom. Custo: 29 + 31 = 60 créditos.
- **A:** `[clear voice, tender, sincere, a soft promise] Eu vou te esperar.` → `vozes/titulo-A-fina-sem-tosse.mp3` (1,49 s).
- **B:** `[clear voice, emotional, holding back tears, gentle] Eu vou te esperar.` → `vozes/titulo-B-fina-sem-tosse.mp3` (1,46 s).
- As duas tinham um som antes da fala (até 0,3 s na A, até 0,4 s na B): cortados 0,95 s e 1,22 s. Transcrição confere: "Eu vou te esperar." Os arquivos originais estão na mesma pasta (`titulo-A.mp3`, `titulo-B.mp3`).

## Outras vozes para o título: narradores da biblioteca (05/12/2026)

Pedido do usuário: "Me de outras vozes. Vozes de narrador/a que fazem introdução". 8 vozes brasileiras da biblioteca do ElevenLabs (as mais usadas, de narração), `eleven_v4`, uma tomada cada, texto `[clear voice, warm, tender, emotional, a soft promise] Eu vou te esperar.` Custo: 8 × 32 = 256 créditos. Todas vieram com um som antes da fala (0 a 0,45 s): cortado 0,1 s antes da fala; volume igualado (−19 LUFS). Arquivos em `vozes/narradores/`.

| # | Voz | ID | Como a biblioteca descreve |
|---|---|---|---|
| 1 | Carla - Children's Story Narrator | `oJebhZNaPllxk6W0LSBA` | Feminina, aveludada, tom grave, encantadora |
| 2 | Yasmin Alves - Light, Clear and Musical | `lWq4KDY8znfkV0DrK8Vb` | Feminina, leve, suave e acolhedora |
| 3 | Amanda Kelly - Sweet, Warm and Clear | `oi8rgjIfLgJRsQ6rbZh3` | Feminina, doce, jovem, calorosa |
| 4 | Ana Dias - Engaging, Smooth and Forceful | `MZxV5lN3cv7hi1376O0m` | Feminina, um pouco grave, envolvente |
| 5 | Lucas - Deep & Profound Narrator | `GIuLCSVfgJaUuh7hYOY8` | Masculina, grave, serena, de documentário |
| 6 | Will - Dramatic, Expressive and Resonant | `luS7emxs7T0hCBde2NTQ` | Masculina, média-grave, dramática |
| 7 | Elvis - Resonating, Deep and Engaging | `zNEsdgTUa3ndwKry8Xcq` | Masculina, grave, feita para Shorts e Reels |
| 8 | Carlos - Resonant & Majestic Storyteller | `NFmEzNOony1UsEJGXLth` | Masculina, rica, épica |

## Os prompts das 6 imagens da abertura (Bloco 3, depois do Bloco 1 do estilo escolhido)

```
Scene I1. Use the attached character sheets of Theo (sick version) and Caramelo (young adult).
WHO AND WHAT: Theo lies completely still in a hospital bed, eyes closed, pale and peaceful as if asleep, grey wool beanie, light-blue pajamas; one small hand lies open at the edge of the bed. Young adult Caramelo stands beside the bed with his front paws on the mattress and presses his nose into Theo's open palm, eyes full of tears, ears down.
EMOTION: Caramelo heartbroken, pleading for a caress that does not come.
WHERE: the simple hospital room, a soft blanket, a heart monitor beside the bed showing only a flat line (no numbers, no text).
LIGHT: cold pale blue dawn light from the window, the faint green glow of the monitor / pale blue and grey
SHOT: medium shot from the side at bed height; Theo and the dog in the LOWER HALF of the frame, the upper half the plain empty hospital wall and window (space for a title added later).
OBJECT: Theo's open hand and the dog's nose.
```

```
Scene I2. Use the attached character sheet of Caramelo (young adult).
WHO AND WHAT: extreme close-up of ONE eye of young adult Caramelo, full of tears, one tear running down the golden fur.
EMOTION: deep grief.
WHERE: the hospital room, blurred.
LIGHT: cold pale blue dawn light from the window, the faint green glow of the monitor / pale blue and grey
SHOT: extreme close-up of the eye, the pupil exactly in the center of the frame.
```

```
Scene 1. Use the attached character sheets.
WHO AND WHAT: first-person view, looking down from Theo's eyes: his small
hands hold open the lid of a big gift box; inside, the 10-week-old golden
retriever puppy looks straight up at the camera.
EMOTION: puppy curious and excited, eyes big and shiny.
WHERE: living room of a simple Brazilian house, daytime.
LIGHT: bright warm morning light from a window / soft yellow and cream
SHOT: first-person point of view from above; the puppy's face fills the
middle of the frame, its eyes large and sharp, the RIGHT eye exactly in the
center of the image.
OBJECT: torn colorful gift paper and a red ribbon on the box.
```

```
Scene 2. Use the attached character sheets.
WHO AND WHAT: first-person view from Theo's eyes as he falls backwards on the
floor: the golden retriever puppy jumps onto his chest, front paws reaching
toward the camera, tongue out, ears flying.
EMOTION: pure joy.
WHERE: living room, daytime.
LIGHT: bright warm morning light / soft yellow and cream
SHOT: first-person point of view, slightly tilted, the puppy very close.
```

```
Scene 3. Use the attached character sheets.
WHO AND WHAT: Theo lies on his back on the living room floor laughing out
loud, eyes squeezed shut, while the golden retriever puppy stands on his chest
licking his face.
EMOTION: pure joy, laughter.
WHERE: living room of a simple Brazilian house, torn gift paper, the open box
and a sofa around them.
LIGHT: bright warm morning light from a window / soft yellow and cream, slightly overexposed
SHOT: wide shot from above at an angle, the two in the upper two thirds.
```

## O movimento no Vivix (prompts em inglês, 5 s, 720p, 9:16; 25 créditos cada)

As versões completas, por estilo (com o final "Keep characters..."), estão em `teste-de-estilos.md`.

- **I1:** `The dog gently nudges the boy's open hand with his nose, again and again, whimpering, ears down, a tear sliding down his fur; the boy lies completely still and does not move at all. Camera: very slow push-in. Keep the upper part of the frame empty.`
- **I2:** `The dog's tear-filled eye blinks slowly and a tear rolls down the fur; the eye stays in the center. Camera: static.`
- **1:** `The puppy wiggles in the box and looks up excitedly, tail wagging. First-person view, slight handheld movement.`
- **2:** `The puppy jumps onto the camera, paws reaching forward, tongue out; the camera falls backwards, playful handheld motion.`
- **3:** `The camera pulls back and rises slowly to reveal the whole living room; the boy laughs, the puppy licks his face, tail wagging fast.`

Na transição, o olho do filhote sai do primeiro quadro da cena 1 (imagem parada); o clipe da cena 1 entra logo depois.
