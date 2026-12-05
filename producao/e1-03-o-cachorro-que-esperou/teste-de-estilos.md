# O cachorro que esperou: teste de 2 estilos de imagem (10,5 s em cada)

> De 05/12/2026. Pedido do usuário: "Vamos fazer a segunda história que eu inventei. Vou testar em 2 estilos de imagens novos. Um é do desenho estilo massinha stop Motion e o outro não sei definir qual é". As referências que ele mandou estão em `referencias/estilos-de-imagem-novos/`.
> Base da história (aprovada em 05/12/2026): `roteiros/03-o-cachorro-que-esperou.md`. O cachorro é um golden retriever ("Quero que o cachorro seja um golden retriver").

## Os dois estilos, em palavras (observado nas referências)

**Estilo A, stop motion de boneco** (`stop-motion-1` a `3`)
- Parece um boneco de verdade fotografado num cenário em miniatura: cabeça esculpida, pele lisa e fosca de resina ou silicone, com blush pintado à mão e pintinhas.
- Rosto alongado, olhos enormes de vidro com íris pintada e cílios finos, nariz e boca pequenos, pescoço fino.
- Cabelo em mechas duras, como peruca de boneco; roupa de tecido de verdade (costura, trama).
- Luz de cinema, quente e com sombra forte; cores um pouco apagadas.
- **Observação:** as referências são de boneco (resina, silicone), e não de massinha. Massinha de verdade tem marca de dedo e superfície de argila. O prompt segue as referências; há uma linha opcional para virar massinha.

**Estilo B, 3D de desenho animado** (`3d-cartoon-1` e `2`)
- É o "3D estilo filme de família" que os geradores de imagem fazem (as duas imagens têm a cara do gerador de imagens do Bing/DALL·E 3: quadradas, fundo branco de estúdio).
- Cabeça grande, olhos muito grandes com íris grandes e brilho forte, cílios grossos, rosto arredondado, bochecha rosada.
- Expressões exageradas de desenho: a sobrancelha e a boca empurram a emoção.
- Pele lisa e macia, cabelo em mechas suaves com brilho, cores limpas, luz clara e suave, sem grão.

**O que não levamos das referências:** o corpo sensual de duas delas (o Theo é criança; nada disso entra) e a semelhança com pessoas reais. Só o jeito de desenhar e de iluminar.

## O teste (versão 2, 05/12/2026)

Pedido do usuário: "vou testar os dois. Não anime os dois vídeos na open art, gere o prompt para a criação de pelo menos 10 segundos de vídeo em cada um dos estilos."

- **O trecho do teste são as cenas 1 a 5 do plano (0 a 10,5 s): a abertura de verdade.** Motivo: tem as duas cores do vídeo (o hospital azul e a sala dourada), o Theo doente e saudável, o Caramelo adulto e filhote, o close do olho e a transição. As imagens do estilo escolhido já servem para o vídeo final.
- **No ChatGPT:** uma conversa nova para cada estilo (o Bloco 1 fixa o estilo da conversa). Em cada uma: o Bloco 1 do estilo, as 2 fichas (mais a versão do hospital do Theo) e as 5 cenas, anexando as fichas. São 8 imagens por estilo. Salve como `A-cena-01.jpg` ... `B-cena-05.jpg` e mande aqui; eu confiro cada uma.
- **No OpenArt (Vivix W1):** os prompts de movimento de cada estilo estão no fim deste arquivo. 5 clipes por estilo, 25 créditos cada: **125 por estilo, 250 nos dois.** Só animo com o seu ok.
- **O resto é nosso, sem crédito:** a transição pelo olho entre as cenas 2 e 3 (`ferramentas/transicao_olho.py`), o título "vou te esperar" na cena 1 e a montagem. A voz do título entra quando o Lucas regravar (uns 30 créditos do ElevenLabs, com o seu ok).

## Bloco 1A: estilo stop motion (colar uma vez, na conversa A)

```
You are the image artist for an original animated short-film series.
Every image you generate in this conversation must follow this exact style.
Do not change it unless I say so.

STYLE
- Handcrafted stop-motion puppet film look: real puppets photographed on a
  miniature handmade set. Original designs only.
- Puppet heads: sculpted, smooth matte resin/silicone skin with subtle
  hand-painted blush, faint freckle speckles and tiny surface imperfections.
  Slightly elongated faces, very large glassy eyes with painted irises, a wet
  reflection and fine lashes, small nose, small mouth, thin neck, slender limbs.
- Hair: puppet-wig strands that move in stiff clumps.
- Clothes: real miniature fabric (knitted wool, cotton, felt) with visible
  weave, seams and stitches, folds at puppet scale.
- Animals: puppets covered in real hand-groomed fur fibers, glass eyes.
- Sets: miniature props of wood, cardboard and painted plaster, handmade.
- Lighting: practical cinematic lighting, warm key light with deep soft
  shadows, slightly muted, desaturated colors with warm highlights.
- Camera: vertical 9:16, macro lens on a miniature set, shallow depth of
  field, soft bokeh.
- Finish: photographic and tactile, subtle film grain. It must look like a
  frame from a stop-motion feature, not a smooth CGI render, no cel shading.
[OPTIONAL, for real plasticine: "Characters and props are sculpted from
plasticine clay with visible fingerprints and tool marks."]

RULES
- Always vertical 9:16 exactly (for example 1080x1920).
- The image fills the whole frame: no vignette, no dark faded borders.
- Keep the main face in the upper two thirds. Leave the bottom 15% and the
  top 10% free of anything important.
- Emotion must be readable in the eyes and eyebrows first.
- No text, letters, logos, watermarks or interface elements in the image.
- Never copy or reference existing films, studios, brands, known characters
  or real people.
- Child characters are always dressed in normal, age-appropriate clothes.
- When I attach a character sheet, keep that character identical: same face,
  hair, colors and clothes.

Reply only "Ready" and wait for my scenes.
```

## Bloco 1B: estilo 3D de desenho animado (colar uma vez, na conversa B)

```
You are the image artist for an original animated short-film series.
Every image you generate in this conversation must follow this exact style.
Do not change it unless I say so.

STYLE
- Polished 3D animated family-feature look (high-end CGI). Original designs only.
- Characters: big rounded heads, very large expressive eyes with big irises
  and bright catchlights, thick lashes, small nose, soft rounded features,
  rosy cheeks. Cartoon-exaggerated expressions: eyebrows, eyelids and mouth
  push the emotion clearly.
- Skin: smooth and soft, gentle subsurface scattering.
- Hair: soft stylized clumps with glossy highlights.
- Clothes: simple real fabrics with clean soft folds and light texture.
- Animals: soft stylized fur in clumps, big expressive eyes, very readable
  ears and eyebrows.
- Sets: full, detailed environments (never a plain studio background),
  softly blurred behind the characters.
- Lighting: soft global illumination, clean and bright, gentle rim light.
  The scene's LIGHT line sets the color of each moment.
- Camera: vertical 9:16, shallow depth of field.
- Finish: clean, high-quality render, saturated but soft colors, no film
  grain, no outlines, no cel shading.

RULES
- Always vertical 9:16 exactly (for example 1080x1920).
- The image fills the whole frame: no vignette, no dark faded borders.
- Keep the main face in the upper two thirds. Leave the bottom 15% and the
  top 10% free of anything important.
- Emotion must be readable in the eyes and eyebrows first.
- No text, letters, logos, watermarks or interface elements in the image.
- Never copy or reference existing films, studios, brands, known characters
  or real people.
- Child characters are always dressed in normal, age-appropriate clothes.
- When I attach a character sheet, keep that character identical: same face,
  hair, colors and clothes.

Reply only "Ready" and wait for my scenes.
```

## Ficha 1: o Theo (nas duas conversas)

```
Create a character sheet in our style, on a plain warm beige background.
CHARACTER: Theo, an 8-year-old Brazilian boy, light brown skin, messy dark
brown wavy hair, big warm brown eyes, a small gap between his front teeth.
Clothes: a mustard-yellow hooded sweatshirt with one frayed cuff, navy blue
shorts, worn red sneakers with untied laces.
Story mark: a small band-aid on his left knee.
Show on one vertical image: front view, three-quarter view, side view, and
four facial expressions: whistling with pursed lips, laughing out loud,
pale and tired, relieved smile with closed eyes. Same lighting on all views.
No text.
```

Depois, na mesma conversa, a versão do hospital:

```
Same character sheet of Theo, now sick: no hair, a grey wool beanie, pale and thin, light-blue pajamas. Same face.
```

## Ficha 2: o Caramelo, nas três idades (nas duas conversas)

```
Create a character sheet in our style, on a plain warm beige background.
CHARACTER: Caramelo, a golden retriever, shown at three ages side by side:
a 10-week-old puppy, a young adult, and a very old dog (white-grey muzzle and
eyebrows, slightly cloudy eyes, thinner body, tired posture).
Always the same dog: golden fur, the same dark-green collar with a small round
brass tag, the same kind eyes.
Story object: a blue-and-white knotted rope tug toy, in his mouth in one view.
Also show four expressions of the young adult: excited with tongue out,
ears up listening to a sound, sad waiting with chin on his paws,
running happily. Same lighting on all views. No text.
```

## As 5 cenas do teste (iguais nos dois estilos)

Cole uma por vez, anexando as fichas citadas. Na cena 1, se o ChatGPT recusar, tire a linha do monitor.

### Cena 1: o hospital

```
Scene 1. Use the attached character sheets of Theo (sick version) and Caramelo (young adult).
WHO AND WHAT: Theo lies completely still in a hospital bed, eyes closed, pale and peaceful as if asleep, grey wool beanie, light-blue pajamas; one small hand lies open at the edge of the bed. Young adult Caramelo stands beside the bed with his front paws on the mattress and presses his nose into Theo's open palm, eyes full of tears, ears down.
EMOTION: Caramelo heartbroken, pleading for a caress that does not come.
WHERE: the simple hospital room, a soft blanket, a heart monitor beside the bed showing only a flat line (no numbers, no text).
LIGHT: cold pale blue dawn light from the window, the faint green glow of the monitor / pale blue and grey
SHOT: medium shot from the side at bed height; Theo and the dog in the LOWER HALF of the frame, the upper half the plain empty hospital wall and window (space for a title added later).
OBJECT: Theo's open hand and the dog's nose.
```

### Cena 2: o olho chorando

```
Scene 2. Use the attached character sheet of Caramelo (young adult).
WHO AND WHAT: extreme close-up of ONE eye of young adult Caramelo, full of tears, one tear running down the golden fur.
EMOTION: deep grief.
WHERE: the hospital room, blurred.
LIGHT: cold pale blue dawn light from the window, the faint green glow of the monitor / pale blue and grey
SHOT: extreme close-up of the eye, the pupil exactly in the center of the frame.
```

### Cena 3: a caixa (primeira pessoa)

```
Scene 3. Use the attached character sheet(s) of Theo and Caramelo.
WHO AND WHAT: first-person view looking down from Theo's eyes: his small hands hold open the lid of a big gift box; inside, the 10-week-old golden retriever puppy looks straight up at the camera.
EMOTION: puppy curious and excited, eyes big and shiny.
WHERE: living room of the simple house, daytime.
LIGHT: bright warm morning light from a window / soft yellow and cream
SHOT: first-person point of view from above; the puppy's face fills the middle of the frame, its RIGHT eye exactly in the center of the image, sharp.
OBJECT: torn colorful gift paper and a red ribbon on the box.
```

### Cena 4: o pulo no peito

```
Scene 4. Use the attached character sheet(s) of Theo and Caramelo.
WHO AND WHAT: first-person view from Theo's eyes as he falls backwards on the floor: the puppy jumps onto his chest, front paws reaching toward the camera, tongue out, ears flying.
EMOTION: pure joy.
WHERE: living room, daytime.
LIGHT: bright warm morning light from a window / soft yellow and cream
SHOT: first-person point of view, slightly tilted, the puppy very close.
```

### Cena 5: a sala

```
Scene 5. Use the attached character sheet(s) of Theo and Caramelo.
WHO AND WHAT: Theo lies on his back on the living room floor laughing out loud, eyes squeezed shut, while the puppy stands on his chest licking his face.
EMOTION: pure joy, laughter.
WHERE: living room: torn gift paper, the open box, a simple sofa.
LIGHT: bright warm morning light from a window / soft yellow and cream
SHOT: wide shot from above at an angle, the two in the upper two thirds.
```

## Os prompts de movimento do OpenArt (Vivix W1, em inglês)

Parâmetros: `{"duration": 5, "resolution": "720p", "aspectRatio": "9:16"}`, 25 créditos cada. A primeira frase muda com o estilo; o resto é igual. Formato: cena | prompt.

### Estilo A (stop motion de boneco)

```
A-01 | Handcrafted stop-motion puppet animation: slightly stepped, frame-by-frame movement; fur and fabric stay tactile. The dog gently nudges the boy's open hand with his nose, again and again, whimpering, ears down, a tear sliding down his fur; the boy lies completely still and does not move at all. Camera: very slow push-in. Keep the upper part of the frame empty. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
A-02 | Handcrafted stop-motion puppet animation: slightly stepped, frame-by-frame movement; fur and fabric stay tactile. The dog's tear-filled eye blinks slowly and a tear rolls down the fur; the eye stays in the center of the frame. Camera: static. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
A-03 | Handcrafted stop-motion puppet animation: slightly stepped, frame-by-frame movement; fur and fabric stay tactile. The puppy wiggles in the gift box and looks up excitedly, tail wagging, its eyes staying in the center. Camera: first-person view, slight gentle handheld movement. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
A-04 | Handcrafted stop-motion puppet animation: slightly stepped, frame-by-frame movement; fur and fabric stay tactile. The puppy jumps up toward the camera, front paws reaching forward, tongue out, ears flying. Camera: first-person view falling backwards, playful handheld motion. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
A-05 | Handcrafted stop-motion puppet animation: slightly stepped, frame-by-frame movement; fur and fabric stay tactile. The boy laughs out loud with his eyes squeezed shut while the puppy licks his face, tail wagging fast. Camera: pulls back and rises slowly to reveal the whole living room. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
```

### Estilo B (3D de desenho animado)

```
B-01 | Smooth 3D animated feature-film motion, soft and expressive. The dog gently nudges the boy's open hand with his nose, again and again, whimpering, ears down, a tear sliding down his fur; the boy lies completely still and does not move at all. Camera: very slow push-in. Keep the upper part of the frame empty. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
B-02 | Smooth 3D animated feature-film motion, soft and expressive. The dog's tear-filled eye blinks slowly and a tear rolls down the fur; the eye stays in the center of the frame. Camera: static. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
B-03 | Smooth 3D animated feature-film motion, soft and expressive. The puppy wiggles in the gift box and looks up excitedly, tail wagging, its eyes staying in the center. Camera: first-person view, slight gentle handheld movement. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
B-04 | Smooth 3D animated feature-film motion, soft and expressive. The puppy jumps up toward the camera, front paws reaching forward, tongue out, ears flying. Camera: first-person view falling backwards, playful handheld motion. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
B-05 | Smooth 3D animated feature-film motion, soft and expressive. The boy laughs out loud with his eyes squeezed shut while the puppy licks his face, tail wagging fast. Camera: pulls back and rises slowly to reveal the whole living room. Keep characters, clothes, room and light exactly as in the image. No new objects, no text, no camera shake.
```

## Como vou comparar (o que conferir)

- O formato (9:16, sem borda escura) e as zonas livres (a metade de cima vazia na cena 1, para o título).
- Se o Theo e o Caramelo ficam iguais entre a ficha e as cenas, e o Caramelo tem a idade certa (adulto nas cenas 1 e 2, filhote nas 3 a 5).
- Se a emoção se lê nos olhos e nas sobrancelhas (é o que o gerador de vídeo vai animar), principalmente o choro do Caramelo na cena 1.
- Se a cor muda com a emoção (hospital azul-pálido; sala dourada).
- O olho no centro das cenas 2 e 3 (para a transição).
- Depois de animar: se o Theo fica parado na cena 1 (o Vivix tende a mexer todo mundo) e se o estilo A parece stop motion de verdade ou só um 3D.
