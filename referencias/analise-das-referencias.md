# Análise das 5 referências do Drive

> Feita em 04/12/2026. Pasta: https://drive.google.com/drive/folders/1nAUzwcaNmpPmGXldBFgIs0hD_GGxvymK
> Os vídeos não ficam no repositório. São de outros criadores e servem só para estudar o estilo.

## Como foi medido

- **Imagem:** um quadro a cada 2 s de cada vídeo, vistos um a um.
- **Cortes:** detector automático do ffmpeg (limiar 0,28). É uma estimativa: ele perde fusões lentas e conta clarões como corte. Os números de ritmo abaixo têm essa margem.
- **Falas:** transcrição automática (Whisper "small", local e grátis). Erra nomes e frases curtas.
- **Não medido:** a música (gênero, andamento) e a voz. Só o volume: os 5 estão entre -13,8 e -14,5 LUFS.
- O tutorial do canal Labs chegou depois, em outra pasta: ver `metodo-labs.md`. A desmontagem plano a plano, feita pelo método dele, está em `biblioteca-visual.md` e corrige os números de ritmo abaixo.
- O arquivo 5 está cortado no fim (download incompleto na origem); os últimos segundos não foram vistos.

## Os 5 vídeos

| # | Duração | História em uma frase | Estilo | Fala |
|---|---|---|---|---|
| 1 | 46 s | Uma menina implora para a Morte não levar o cachorro; o filho da Morte aprende que deixar ir também é cuidar, e deixa um filhote na porta dela. | 3D de cinema de animação | Diálogo em inglês, com legenda |
| 2 | 32 s | Um cachorro dá 12 anos da própria vida ao dono; no céu, espera por ele e os dois se reencontram. | 3D de cinema de animação | Diálogo em inglês, com legenda |
| 3 | 89 s | Uma toupeira que apanha num jogo de feira junta moedas para comprar os óculos do filho. | Fotorrealista, com bichos de roupa | Quase sem fala |
| 4 | 62 s | No céu, os bichos escolhem a próxima vida; o cachorro pede para ser o cachorro da mesma dona, e volta para ela numa caixa. | 3D de cinema de animação | Diálogo em inglês, com legenda |
| 5 | 40 s | O filho da Morte não aceita levar uma mãe; alguém quebra a regra para salvá-la e paga por isso. | 3D de cinema de animação | Diálogo em inglês, com legenda |

**Fato importante:** os 5 estão na horizontal (16:9). Para Shorts, o nosso formato é vertical (9:16), então os enquadramentos precisam ser repensados, e não copiados.

## Ritmo (estimativa)

| # | Cenas | Duração média | Mediana | Mais curta | Cortes por minuto | 1º corte |
|---|---|---|---|---|---|---|
| 1 | 14 ou mais | 3,3 s | 1,5 s | 0,7 s | 17 | 2,4 s |
| 2 | 11 | 2,9 s | 2,7 s | 1,0 s | 19 | 4,3 s |
| 3 | 27 | 3,3 s | 2,8 s | 0,8 s | 18 | 0,8 s |
| 4 | 23 | 2,7 s | 2,7 s | 0,6 s | 21 | 1,3 s |
| 5 | 12 | 3,3 s | 2,0 s | 1,0 s | 17 | 1,4 s |

- **O padrão:** uma cena dura de 2 a 3 s, e há de 17 a 21 cortes por minuto.
- No vídeo 1, o detector perdeu cortes entre 26 e 44 s (os quadros mostram pelo menos 4 trocas ali). O número real de cenas é maior.
- As cenas mais longas (5 a 10 s) são as do clímax: o abraço, o reencontro, a entrega dos óculos.

## Imagem

- **Tipo:** 4 dos 5 são 3D no padrão dos grandes estúdios de animação: olhos grandes, pele lisa, pelo detalhado, luz de cinema. O 3 é fotorrealista.
- **Personagens que se repetem:** a Morte (caveira de capuz preto, olhos acesos) e o filho dela (pequeno, rosto branco de olhos enormes); cachorros; crianças; idosos.
- **Enquadramento:** domina o close de rosto. Alterna com um plano aberto que mostra onde estamos e com detalhes de mãos e objetos (a pata, as moedas, o carimbo).
- **Plano e reação:** quase toda fala é seguida do rosto de quem ouve.
- **Movimento:** câmera quase parada ou em aproximação lenta. O movimento está nos personagens.
- **Transições:** corte seco na maioria. Clarão branco ou dourado para lembrança e para passagem ao céu (vídeos 1, 2 e 4).

## Cor e luz

A cor conta a história. Nos 5, a regra é a mesma:

| Momento | Cor | Onde aparece |
|---|---|---|
| Perda, ameaça, noite | Azul escuro e roxo, com sombra forte | Abertura dos vídeos 1, 2 e 5 |
| Lembrança feliz | Amarelo e verde estourados de sol | Vídeo 1 (10 a 15 s), vídeo 4 (32 a 38 s) |
| Céu, reencontro | Dourado, creme e lilás, com névoa | Vídeo 2 (18 a 32 s), vídeo 4 |
| Aconchego de casa | Laranja de abajur | Vídeo 3, fim dos vídeos 1 e 4 |

- O par mais usado é azul frio contra laranja quente no mesmo quadro: o azul no fundo e a luz quente no personagem que sofre.
- Brilho dourado em volta do corpo marca a alma saindo (vídeo 1, 22 a 24 s).

## Texto na tela

- Legenda das falas em 4 dos 5: letra branca pequena, com cara de escrita à mão, no terço de baixo, de uma linha, entrando palavra por palavra.
- Uma placa de cenário abre o vídeo 4 ("A Second Chance").
- Nenhum título, nenhum texto de gancho por cima, nenhuma narração.

## Como as histórias funcionam

O que os 5 têm em comum:

1. **Começam no meio do problema.** A primeira fala já é o conflito: "Please get better", "Don't touch him!", "But she has a family". Não há apresentação.
2. **Um desejo simples e um obstáculo enorme.** Salvar o cachorro, salvar o dono, comprar os óculos, voltar para a dona, poupar a mãe. Do outro lado estão a morte, a pobreza ou a regra.
3. **Um sacrifício.** Alguém dá algo caro por amor: 12 anos de vida, as pancadas na cabeça, a chance de virar humano, o castigo.
4. **A virada vem de um objeto ou de uma frase curta.** "Twelve years." "I want to be her dog again." Os óculos. A caixa na porta.
5. **O fim é agridoce.** Há perda, mas o amor continua: o filhote, o reencontro no céu, o abraço do filho.
6. **Uma frase-tese perto do fim** nos vídeos 1 e 2: "to them, we are their whole life", "I was waiting for you".
7. **Pouca fala.** De 30 a 110 palavras por vídeo. O vídeo 3 conta tudo quase sem palavras.

### A posição de cada virada

| # | Conflito claro | Sacrifício ou escolha | Clímax | Imagem final |
|---|---|---|---|---|
| 1 | 0 s | 11 s (a lição do pai) | 20 a 24 s (a alma sai) | Mão da Morte na cabeça do filho |
| 2 | 0 s | 6 s ("Twelve years") | 26 a 30 s (o reencontro) | O abraço, "I was waiting for you" |
| 3 | 2 s (a toupeira machucada) | 40 s (volta a apanhar) | 62 s (entrega dos óculos) | O abraço do filho |
| 4 | 0 s (a pergunta) | 17 s ("her dog again") | 56 s (o filhote na caixa) | O abraço |
| 5 | 0 s | 10 s (empurra a mãe) | 24 a 30 s (a punição) | O filho no colo do pai |

- **Fato:** nos 5, o conflito aparece nos 2 primeiros segundos e o vídeo termina num abraço ou num toque.
- **Hipótese:** o sacrifício cedo (até 20% do vídeo nos curtos) segura quem assiste, porque cria a pergunta "vai valer a pena?".

## O que não dá para copiar

- **Os personagens.** A Morte e o filho dela repetem o desenho de um universo que já existe em outros canais. O nosso canal precisa de personagens próprios.
- **O visual dos grandes estúdios.** Imagem que parece tirada de um filme conhecido aumenta o risco de o YouTube tratar o canal como conteúdo reutilizado, e pode ferir marca registrada. Usamos a linguagem (olhos grandes, luz de cinema), nunca um personagem ou cenário reconhecível.
- **O alcance.** Não sabemos quantas visualizações esses 5 vídeos tiveram nem de que canais são. Vieram do Instagram, sem o nome do autor.
