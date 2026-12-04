# Guia Visual do canal (versão 1, a aprovar)

> De 04/12/2026. Sai das medidas em `referencias/analise-das-referencias.md`.
> Antes de planejar qualquer vídeo, confira a `referencias/biblioteca-visual.md`, que tem as referências plano a plano.
> Ainda falta o teste das 5 cenas.
> O que está marcado como **escolha** é proposta do Claude, não medida.

## 1. O estilo em 3 frases

Animação 3D com cara de cinema: personagens de olhos grandes e expressivos, pelo e tecido detalhados, luz dramática. A cor muda com a emoção: azul frio na perda, dourado quente no amor e na lembrança. A câmera fica perto do rosto e quase não se mexe; quem conta a história são os olhos e as mãos.

**A assinatura** (sem isso, o estilo some):

1. Close de rosto com olhos grandes e úmidos.
2. Azul frio contra luz quente no mesmo quadro.
3. Fala seguida do rosto de quem ouve.
4. Clarão dourado para lembrança e para o céu.
5. Um abraço ou um toque como última imagem.

## 2. Formato e ritmo

- **Formato:** vertical, 9:16, 1080 × 1920. As referências são horizontais; o enquadramento é refeito (seção 3). **Escolha.**
- **Duração:** de 60 a 120 s.
- **Cena:** de 2 a 3 s na maior parte do vídeo, perto de 21 cortes por minuto. Lembrança e ação aceleram para 1 s por cena; nunca um vídeo inteiro nesse passo.
- **Abertura:** o conflito na tela no primeiro segundo, e o primeiro corte até 2,5 s.
- **Clímax:** as cenas chegam a 4 s, no máximo. Nas referências elas vão a 8 s, mas o usuário decidiu não ter cena longa. A emoção vem da troca de expressão dentro da cena, e não da duração.
- **Num vídeo de 90 s:** de 35 a 45 cenas.

## 3. Enquadramento no vertical

- **Close de rosto:** os olhos no terço de cima da tela. É o plano mais usado, perto de metade das cenas.
- **Dois personagens:** um acima do outro ou em profundidade (um perto, um longe), porque lado a lado não cabe.
- **Plano aberto:** um por mudança de lugar, de 1,5 a 2,5 s, só para dizer onde estamos.
- **Detalhe:** mãos, patas e o objeto da história (a moeda, a coleira, a carta). Todo vídeo tem um objeto que volta no fim.
- **Zona livre:** nada importante nos 15% de baixo e nos 10% de cima, onde ficam os botões e o título do Shorts.

## 4. Cor, luz e acabamento

| Momento da história | Paleta | HEX aproximado |
|---|---|---|
| Perda, ameaça, noite | Azul escuro, roxo, preto | `#0B1A3A`, `#2A1F5C`, `#05070F` |
| Lembrança feliz | Amarelo sol, verde claro | `#FFD84A`, `#8FCB5A` |
| Céu, reencontro | Dourado, creme, lilás | `#F2C879`, `#FFF1D6`, `#B9A3D6` |
| Casa, aconchego | Laranja de abajur, marrom | `#E8893A`, `#5A3A22` |

- Os valores HEX foram lidos no olho, a partir dos quadros. São ponto de partida.
- Luz principal quente no rosto e contraluz fria atrás, sempre que a cena for de dor.
- Fundo desfocado nos closes. Névoa leve no céu. Sem grão pesado e sem vinheta forte.

## 5. Movimento e transições

| O quê | Quando | Duração |
|---|---|---|
| Corte seco | Padrão, perto de 85% das trocas | — |
| Clarão branco ou dourado | Entrar numa lembrança ou no céu | 0,3 a 0,5 s |
| Fusão lenta | Passagem de tempo, no máximo 2 por vídeo | 0,5 a 0,8 s |
| Aproximação lenta | Closes de emoção | 3 a 8% ao longo da cena |
| Câmera parada | Planos abertos e detalhes | — |

Nada de zoom rápido, tremor, tela dividida ou efeito de transição de aplicativo.

## 6. Texto na tela

- **Legenda das falas:** em português, branca com contorno fino escuro, de uma linha e no máximo 5 palavras por vez, entrando no tempo da fala.
- **Posição:** entre 60% e 70% da altura da tela, acima da zona dos botões. **Escolha:** nas referências ela fica mais embaixo, mas lá o vídeo é horizontal.
- **Fonte:** uma letra com cara de escrita à mão, legível no celular. A definir no teste.
- Sem título por cima, sem emoji, sem palavra colorida piscando.

## 7. Prompt-base das imagens (para o ChatGPT)

**Substituído em 04/12/2026 pelo `guias/prompt-de-imagem.md`,** que segue o estilo de imagem escolhido pelo usuário. O texto abaixo fica só como registro da primeira versão.

O texto fixo, em inglês, com um espaço para a cena:

```
Vertical 9:16 still frame from an original 3D animated feature film.
[SCENE: who, where, what they are doing, what they feel]
Stylized 3D characters with large expressive glossy eyes, soft rounded shapes,
detailed fur and fabric, subsurface skin scattering. Cinematic lighting:
[warm key light on the face, cool blue rim light / golden heavenly glow / warm lamp light].
Shallow depth of field, soft background bokeh, volumetric light.
Color palette: [palette of this moment].
Camera: [close-up, eyes in the upper third / wide establishing shot / detail of hands].
Original character designs. No text, no logos, no watermark.
```

**O que evitar no prompt:** nome de estúdio, de filme ou de personagem conhecido; "in the style of" seguido de uma marca; texto dentro da imagem.

**Para o personagem não mudar entre as cenas:** primeiro gerar uma ficha do personagem (frente, perfil, três expressões) e mandar essa ficha junto em toda cena.

## 8. Faça e não faça

**Faça**

1. Mostre o rosto de quem sofre no primeiro segundo.
2. Depois de cada fala, mostre quem ouviu.
3. Troque a paleta quando a emoção trocar.
4. Dê ao vídeo um objeto que volta no fim.
5. No clímax, chegue a 4 s por cena e deixe a expressão mudar dentro dela.
6. Termine num abraço ou num toque.

**Não faça**

1. Personagem, cenário ou logo que lembre um filme conhecido.
2. Cena de mais de 3 s fora do clímax, ou de mais de 4 s em qualquer ponto.
3. Dois personagens lado a lado em plano aberto, pequenos na tela.
4. Texto ou legenda na zona dos botões.
5. Mais de 2 fusões por vídeo.
6. Rosto que muda de uma cena para a outra.

## 9. O que falta decidir

- Se o canal fica só no 3D de cinema ou também usa o fotorrealista do vídeo 3 (a toupeira). Misturar os dois enfraquece a identidade. **Recomendação:** um estilo só, o 3D.
- Qual ferramenta anima as imagens. As imagens vêm do ChatGPT; o movimento precisa de um gerador de vídeo, que gasta crédito.
