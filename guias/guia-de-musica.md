# Guia de música (versão 1, a aprovar)

> De 04/12/2026. Decisão do usuário: "A musica complementa a cena. Ela se adapta e se intensifica de acordo com o momento e com o sentimento que precisa ser expresso" e "A música é muito importante. Encontre ou monte uma música de piano que atenda essa necessidade".
> Marcas: **[E]** estudo publicado; **[P]** prática da indústria; **[H]** hipótese nossa, a testar.

## 1. O que os estudos dizem

| O que se sabe | Fonte | O que fazemos com isso |
|---|---|---|
| **[E]** Pôr música numa cena aumenta a empatia de quem assiste pelos personagens. O efeito vem da emoção que a música desperta em quem assiste, e não de mudar a leitura da cena. | "Music Enhances Empathic Engagement with Characters in Films" | A música entra para fazer sentir, e não para explicar. |
| **[E]** A mesma cena, com músicas diferentes, muda o julgamento sobre o personagem e sobre o que ele pensa. | Boltz (2001); Hoeckner e outros (2011) | A música diz de que lado estamos: sempre do lado da Lia. |
| **[E]** A música leva o olhar para o que combina com ela no tempo e na forma, e ajuda a montar a história na cabeça. | Cohen, modelo de congruência e associação | Os acentos da música caem nos cortes e nos gestos. |
| **[E]** Música e imagem com o mesmo humor são lembradas juntas e melhor. | Boltz (2004) | Nada de música "contra" a cena. |
| **[E]** Lágrimas vêm mais em trechos com apojaturas e sequências melódicas; arrepios, em harmonias novas ou inesperadas. O estudo só olhou trechos que emocionaram, então não prova que a técnica sempre funciona. | Sloboda (1991) | Apojatura (nota que "dói" e resolve) nos golpes; harmonia nova na virada. |
| **[E]** O prazer forte com música tem duas fases: a espera (antecipação) e o pico. Estudo pequeno, com 8 pessoas. | Salimpoor e outros (2011) | Antes da virada, um acorde que pede resolução e demora a resolver. |
| **[E]** A música triste agrada porque comove; o efeito é maior em pessoas de mais empatia. | Vuoskoski e Eerola (2017); Eerola e outros (2016) | Triste e bonita ao mesmo tempo, nunca pesada. |
| **[P]** Um tema curto que volta transformado (menor no sofrimento, maior no reencontro) dá unidade e faz o fim "pagar" o começo. | Prática de trilha de cinema (leitmotiv) | Um tema por vídeo, plantado na lembrança e devolvido no fim. |
| **[P]** O silêncio antes do pico aumenta o impacto. | Prática de cinema | Silêncio nos dois pontos mais duros. |

## 2. As regras da nossa trilha

1. **Piano solo,** composto para os tempos do vídeo. A música é escrita depois do plano de cenas, e não escolhida antes.
2. **Um tema de 7 notas por vídeo.** Aparece em menor, volta em maior na lembrança e fecha em maior no fim.
3. **A intensidade segue os 6 blocos:** quase nada no choque; fina no vínculo; cada vez mais rala no aperto; silêncio no fundo do poço; cresce na escolha; suspensa no clímax; resolve na virada; quente no fim.
4. **Dois silêncios por vídeo, no máximo:** no pior momento e um segundo antes da virada.
5. **A virada resolve um acorde que estava em espera.** Menor que vira maior.
6. **A música fica por baixo da fala.** Quando alguém fala, a melodia espera ou fica no grave.
7. **Nenhuma melodia conhecida.** A trilha é nossa, nota por nota: zero risco de direitos.

## 3. Como fazemos

- A trilha é um programa (`producao/NN-nome/trilha.py`) que escreve as notas nos segundos do plano e gera o áudio com um piano de biblioteca livre (FluidR3_GM, licença MIT).
- **[H]** O timbre desse piano é limpo, mas simples. Se soar artificial, as saídas são um banco de piano melhor (livre) ou gerar a trilha no ElevenLabs Music, que gasta crédito.

## 4. Fontes

- Empatia com música em filme: https://neuroarts.org/pdf/film.pdf
- Hoeckner e outros, a música muda a relação com o personagem: https://apexlab.uchicago.edu/docs/papers/FilmMusic.pdf
- Cohen, a música como fonte de emoção no cinema: https://musicog.discoveryspace.ca/sites/default/files/31-juslin.pdf
- Boltz, trilha e processamento do filme: https://www.researchgate.net/publication/7921961_The_cognitive_processing_of_film_and_musical_soundtracks
- Sloboda (1991), resumo e crítica: https://musicbrainerblogger.blogspot.com/2008/12/music-structure-and-emotional-response.html
- Salimpoor e outros (2011): https://www.zlab.mcgill.ca/publications/docs/salimpoor_2011_nn.pdf
- Eerola, Vuoskoski e Kautiainen (2016): https://pmc.ncbi.nlm.nih.gov/articles/PMC5025521
- Vuoskoski e Eerola (2017): https://pmc.ncbi.nlm.nih.gov/articles/PMC5359245

Os estudos de Boltz, Sloboda e Cohen foram lidos por resumos e por citações em outros artigos, e não no texto original.
