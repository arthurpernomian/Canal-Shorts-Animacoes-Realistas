# Prompt de imagem para o ChatGPT (versão 1.1, testada)

> De 04/12/2026. Sai da gravação de tela que o usuário mandou: uma menina de gorro de lã segurando uma vela, em 3D estilizado.
> O que foi visto: 5,6 s de gravação, 12 quadros. É um personagem e uma luz só; o resto do estilo (cenários de dia, outros personagens) é dedução.
> Testado em 04/12/2026 com as fichas da Lia e da avó e 3 cenas do vídeo 1: o estilo e os rostos saíram certos. Dois ajustes entraram no Bloco 1: a cena com as duas personagens saiu no formato da ficha (mais largo que 9:16) e com as bordas escurecidas.

## O estilo, em palavras

- **Personagem:** 3D estilizado, com cara de boneco de colecionador. Cabeça grande, olhos enormes e brilhantes com pálpebras pesadas, nariz e boca pequenos, pescoço fino.
- **Pele:** lisa e fosca, que acende por dentro quando a luz bate (bochecha e nariz avermelhados).
- **Cabelo:** mechas grossas e retas, fio por fio, com franja reta.
- **Roupa:** lã e tricô com os fiapos visíveis. A textura do tecido é o que dá o realismo.
- **Luz:** uma fonte quente e pequena perto do rosto (vela, abajur, lanterna) contra um fundo azul-petróleo escuro.
- **Câmera:** close vertical, fundo desfocado.
- **Expressão:** muda dentro da mesma cena: olhar de lado, pálpebra que desce, boca que entreabre.

## Como usar

1. **Uma vez por conversa:** cole o Bloco 1. Ele fixa o estilo.
2. **Uma vez por personagem:** use o Bloco 2 e guarde a ficha que sair.
3. **Em cada cena:** use o Bloco 3, com a ficha do personagem anexada.

Os blocos estão em inglês porque o gerador de imagens segue melhor. As falas do vídeo são em português e não entram na imagem.

## Bloco 1: o estilo (colar uma vez)

```
You are the image artist for an original animated short-film series.
Every image you generate in this conversation must follow this exact style.
Do not change it unless I say so.

STYLE
- Stylized 3D character animation render, like a high-end collectible art toy
  brought to life. Original designs only.
- Proportions: oversized round head (about 1/3 of body height), very large
  glossy eyes set wide apart with heavy, expressive upper eyelids and visible
  lower lids, tiny soft nose, small mouth, thin neck, small hands.
- Skin: smooth, matte, slightly waxy, with strong subsurface scattering so
  cheeks, nose and ears glow warm red-orange where light hits.
- Hair: thick, straight, individually visible strands, slightly coarse like
  doll hair, blunt cut.
- Clothing and props: hyper-detailed tactile materials. Chunky hand-knitted
  wool with visible loose fuzzy fibers, worn leather straps with stitching,
  rough wood, melted wax. Materials look real; characters look stylized.
- Lighting: one small warm practical light source close to the face (candle,
  lamp, lantern, window glow), deep orange on the skin. Background falls into
  dark teal and navy blue. Strong warm/cool contrast, soft shadows, gentle
  rim light on hair and hat fibers.
- Camera: vertical 9:16, 85mm portrait lens look, shallow depth of field,
  soft blurred background with a few dim shapes and small bokeh lights.
- Mood: quiet, intimate, melancholic, tender.
- Finish: clean cinematic render, fine film grain, no outlines, no cel shading.

RULES
- Always vertical 9:16 exactly (for example 1080x1920). Never the taller
  character-sheet format.
- The image fills the whole frame: no vignette, no dark faded borders.
- Keep the main face in the upper two thirds. Leave the bottom 15% and the
  top 10% free of anything important.
- Emotion must be readable in the eyes and eyebrows first.
- No text, letters, logos, watermarks or interface elements in the image.
- Never copy or reference existing films, studios, brands or known characters.
- When I attach a character sheet, keep that character identical: same face,
  hair, colors and clothes.

Reply only "Ready" and wait for my scenes.
```

## Bloco 2: a ficha do personagem (uma vez por personagem)

```
Create a character sheet in our style, on a plain dark teal background.
CHARACTER: [name, age, species], [hair], [eyes], [clothes with materials],
[one mark that tells their story: patch, scar, old toy, worn collar].
Show on one vertical image: front view, three-quarter view, side view, and
four facial expressions: pleading, holding back tears, surprised, relieved
smile with closed eyes. Same lighting on all views. No text.
```

## Bloco 3: uma cena (uma vez por cena)

```
Scene [number]. Use the attached character sheet(s).
WHO AND WHAT: [who is in frame and the single action of this moment]
EMOTION: [emotion at the START of the shot, so it can change during the animation]
WHERE: [place, time of day]
LIGHT: [the warm source and where it is] / [background color]
SHOT: [extreme close-up of eyes | close-up of face | medium, one character |
two characters in depth, one near and one far | detail of hands or object |
wide establishing shot]
OBJECT: [the story object, if it is in this shot]
```

**Um exemplo preenchido:**

```
Scene 4. Use the attached character sheet.
WHO AND WHAT: Lia, 7, holds an old dog collar against her chest.
EMOTION: holding back tears, eyes down.
WHERE: her bedroom at night, an empty dog bed blurred behind her.
LIGHT: a small bedside lamp on her left / dark teal room.
SHOT: close-up of face.
OBJECT: the worn red leather collar with a small brass tag.
```

## A cor muda com a emoção

O Bloco 1 fixa a luz quente contra o fundo azul, que serve para perda, saudade e aconchego. Para os outros momentos, troque só a linha LIGHT:

| Momento | Linha LIGHT |
|---|---|
| Lembrança feliz | `bright golden afternoon sun, backlit / soft green and yellow, slightly overexposed` |
| Céu, reencontro | `soft golden glow from above with light haze / cream and pale lilac` |
| Julgamento, medo | `single cold white spotlight from above / pure black` |

## Do que as imagens precisam para virar vídeo

- **Uma imagem por cena.** Um vídeo de 90 s tem de 35 a 45 cenas.
- **A expressão do começo da cena.** O gerador de vídeo faz a mudança (o olhar que desvia, a pálpebra que desce).
- **Espaço em volta do rosto,** para a aproximação lenta da câmera não cortar a testa.
