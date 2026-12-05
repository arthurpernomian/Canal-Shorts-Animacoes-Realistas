# O cachorro que esperou: teste de 2 estilos de imagem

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

## Como fazer o teste no ChatGPT

- **Uma conversa nova para cada estilo** (o Bloco 1 fixa o estilo da conversa).
- Em cada conversa: o Bloco 1 do estilo, depois as 2 fichas (Theo e Caramelo) e as 2 cenas de teste, anexando as fichas nas cenas.
- São 4 imagens por estilo, 8 no total. Mande as 8 aqui; eu confiro com o padrão (formato 9:16, rosto, expressão, luz) e comparo os dois.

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

## Cena de teste 1: o ritual feliz

```
Test scene 1. Use the attached character sheets.
WHO AND WHAT: Theo and young adult Caramelo play tug-of-war with the
blue-and-white knotted rope; Theo is falling backwards on the grass, laughing.
EMOTION: pure joy, both laughing.
WHERE: the small backyard of a simple Brazilian house, late afternoon.
LIGHT: bright golden afternoon sun, backlit / soft green and yellow, slightly overexposed
SHOT: two characters in depth, Caramelo near the camera pulling the rope,
Theo a little behind.
OBJECT: the knotted rope, taut between them.
```

## Cena de teste 2: a espera

```
Test scene 2. Use the attached character sheet of Caramelo.
WHO AND WHAT: very old Caramelo lies alone in front of a closed low metal
garden gate, the worn and faded rope toy between his front paws, looking at
the empty street, ears slightly raised as if listening for someone.
EMOTION: tired hope, eyes wet.
WHERE: the same simple Brazilian house, the gate seen from inside the yard,
dry leaves on the ground, at sunset.
LIGHT: low warm sunset light on his face / long cool blue shadows behind
SHOT: medium shot of the dog, low camera at his eye level.
OBJECT: the worn rope toy.
```

## Como vou comparar (o que conferir em cada imagem)

- O formato (9:16, sem borda escura) e as zonas livres.
- Se o Theo e o Caramelo ficam iguais entre a ficha e as cenas.
- Se a emoção se lê nos olhos e nas sobrancelhas (é o que o gerador de vídeo vai animar).
- Se a cor muda com a emoção (cena 1 dourada, cena 2 com sombra azul).
- Se a imagem anima bem no Vivix: testar 1 cena de cada estilo custa 25 créditos do OpenArt cada (50 no total), só com o seu ok.
