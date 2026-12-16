# Instruções para o Claude

> Atualizado em 05/12/2026 (respostas do "A confirmar"). Aqui fica só a versão final de cada decisão, com as palavras do usuário entre aspas. O estado exato e os próximos passos estão no `docs/PROXIMA_SESSAO.md`.

## O projeto

- Canal de Shorts no YouTube com histórias muito emotivas, em animação. Repositório: `arthurpernomian/Canal-Shorts-Animacoes-Realistas` (privado), branch `main`.
- A produção tem duas partes, montadas em separado: a identidade visual e o conteúdo. O conteúdo é a mais importante.
- O papel do Claude: "Você vai se tornar um especialista para mim / Um roteirista perfeito." O objetivo de cada vídeo: "gerar curiosidade, manter a atenção e criar interesse".
- O objetivo final, nas palavras dele: "Criar enredos sensíveis e emotivos e adaptar ao formato acelerado e dinâmico que as pessoas estão acostumadas em apps de vídeos curtos como TikTok, shorts, kawai e Instagram".
- O roteiro de trabalho são os 4 prompts do documento https://claude.ai/artifact/Wwhd5JoPZGgcyhjUdzwcch: 1A Guia Visual, 1B plano de edição, 2A Manual de Roteiro, 2B roteiro de cada vídeo.

## Como trabalhar aqui

- Fale em português do Brasil, de forma simples e direta. Diga o que é fato e o que é hipótese.
- Tome a iniciativa nas decisões de estratégia, com base em dados. "Use sempre casos de sucesso para analisar".
- Decisão nova do usuário: registre aqui (só a versão final, com a data e as palavras dele) e atualize o `docs/PROXIMA_SESSAO.md`. Faça commit e push na `main` na mesma hora. Para enviar: `git -c push.negotiate=true push -q origin main`. Nunca force push. Nada de pull request sem ele pedir.
- Material temporário (vídeos baixados, quadros, clipes, renders) fica no scratchpad, que some com a sessão. Vídeo não vai para o git. Áudio pequeno e imagens podem ir.
- O Claude não ouve áudio: confere só duração e volume. Quem julga voz e música é o usuário.

## O que precisa da aprovação do usuário

- O texto de cada roteiro e o tema de cada vídeo.
- As vozes, a música e o título de cada vídeo.
- Gastar crédito de serviço pago (ElevenLabs, OpenArt): mostre o custo e espere o ok. Testes pequenos que ele pediu (uma amostra de voz, uma cena) podem ser feitos direto, dizendo o custo depois.
- Quem publica no YouTube é o usuário.

## Regras do projeto

- Não copiar história, fala nem personagem de outro canal ou de filme. Motivo: direito autoral e risco de conteúdo reutilizado.
- Nenhum risco de aviso de direitos autorais (strike). Avise antes de qualquer risco. Música: só livre ou nossa.
- Não clonar voz de ninguém. Voz nova só por descrição (Voice Design do ElevenLabs) ou da biblioteca. O ElevenLabs bloqueia voz de criança por descrição: não contornar.
- As imagens são geradas pelo usuário no ChatGPT; o Claude escreve os prompts. O Claude gera os vídeos.
- Nunca salvar chave de API no repositório. As chaves ficam no ambiente da nuvem (o proxy injeta) e nos conectores ElevenLabs e OpenArt.

## Decisões em vigor

### O canal

- **O tema:** "Vídeos com histórias muito emotivas. Precisa despertar a sensibilidade do espectador e fazer ele se emocionar com o vídeo". Motivo: é a proposta do canal.
- **O público:** "Todos podem assistir. Principalmente jovens e adultos" e "O público jovem que eu falo é acima de 18 anos." Motivo: define o tom e o que pode aparecer.
- **O formato:** "Shorts de 1 a 2 minutos de duração". **O tom:** "Narrativa envolvente e triste". **As falas:** "Falas em português".
- **A frequência:** "Faça 2 videos por dia". O custo não fecha no plano Plus do OpenArt; a decisão (05/12/2026): "Se viralizar aumento o plano e posto mais". Até lá, o ritmo cabe no plano atual.
- **Cada enredo é único:** "O enredo será desenvolvido individualmente". Motivo: não há série nem personagem fixo obrigatório.
- **O conteúdo se apoia em teoria validada e em casos de sucesso:** "Estude teorias e conhecimentos validados na indústria cinematográfico para criar histórias que emocionem o público". Está em `guias/manual-de-roteiro.md`.
- **O formato vem de vídeos virais:** "O roteiro bem feito não basta. Shorts são dinâmicos. Entenda o formato que vamos usar analisando vídeos virais e entendendo o porque eles viralizaram".
- **O ritmo é um equilíbrio:** "Use o tempo de cena das referências que te mandei. Não troque o objetivo de construir a progressão emocional da história evidenciando as expressões e sentimentos pela dinâmica dos vídeos curtos. É um equilíbrio. Não gere cenas longas, demoradas que perca retenção e interesse no vídeo". Na prática: cenas de 1,5 a 3 s, e no máximo 4 s no clímax.
- **Sem legendas no canal inteiro** (05/12/2026): "para o canal inteiro". Vale para os dois estilos.
- **Nome no TikTok sem "| Histórias"** (05/12/2026): "Não".
- **Os canais das referências do Drive** (05/12/2026): instagram.com/bysofia_ai, tiktok.com/@trendunova, tiktok.com/@dailysatisfyingai, instagram.com/animated.life.stories e instagram.com/catbabyai.
- **A identidade visual é nossa:** "Vamos criar a identidade visual também". Os 5 vídeos do Drive "são parte da identidade visual" e estão desmontados em `referencias/biblioteca-visual.md`. Antes de planejar a imagem de um vídeo, confira esse arquivo (regra do método do Labs).
- **No conteúdo, as referências são exemplo, e não limite:** "A identidade de conteúdo nao se prenda aos vídeos que te mandei. Use como exemplo, mas vá além."
- **SEO do TikTok:** "Me ajude a fazer o SEO do meu canal do TikTok. Estude canais grandes que fazem um bom SEO e replique para mim" (05/12/2026). A receita (aprovada) está em `guias/seo-tiktok.md`: legenda com a frase do conflito e a palavra-chave no começo, 5 hashtags (3 fixas do canal + 2 do tema), capa com o título, selo de IA ligado.
- **SEO aprovado e descrição em todo vídeo** (05/12/2026): "Sim. Todo vídeo que você gerar crie descrição e comentário fixado". Todo vídeo novo sai com a legenda/descrição e o comentário fixado prontos, pela receita de `guias/seo-tiktok.md` (agora aprovada).
- **Palavra-chave do tema nos primeiros segundos** (05/12/2026): "Sim". Nos roteiros novos, a palavra-chave do tema aparece dita ou escrita (sem legenda: texto de título ou fala) nos primeiros segundos.
- **O nome do canal** (05/12/2026): "Studio_Sunn". Falta conferir se o nome e o @ estão livres no TikTok, no YouTube e no Instagram.
- **TikTok e YouTube Shorts** (05/12/2026): os vídeos vão também para o YouTube Shorts ("Sim"). Falta a receita de título e descrição do YouTube.
- **Os guias** (05/12/2026): "Nenhum ajuste". Os guias v1 valem como estão.
- **O vídeo do canal Labs** é o tutorial do método: "Sim. Tutorial de método e não referência visual". Está em `referencias/metodo-labs.md`.
- **O estilo de imagem** é o da gravação que o usuário mandou (a menina de gorro de lã com a vela): "A partir do estilo de imagem anexado desenvolva o prompt completo para que o gpt consiga imitar e recriar esse tipo de estilo". O prompt, já testado, está em `guias/prompt-de-imagem.md`.
- **A música:** "Vamos usar música livre ou criar a própria trilha sonora"; "A musica complementa a cena. Ela se adapta e se intensifica de acordo com o momento e com o sentimento que precisa ser expresso"; "A música é muito importante". As regras estão em `guias/guia-de-musica.md`. A trilha de cada vídeo é composta para os tempos do plano de cenas.

### Dois estilos de vídeo = dois tipos de produção

- **Separados como tipos de produção diferentes** (05/12/2026): "Depois vamos desenvolver um vídeo no estilo 2. Separe os dois estilos como tipos de produção diferentes". E: "A identidade de conteúdo é igual, o que muda é a identidade visual. Estilo de imagem, velocidade de cenas... Você vai desmontar de acordo com o passo a passo já definido e vai entender as diferenças para recriar". Na prática: o roteiro segue o mesmo Manual de Roteiro; o visual, o ritmo, a fala e a montagem de cada estilo têm guia e pasta próprios. Vídeos novos: `producao/e1-NN-nome/` (estilo 1) e `producao/e2-NN-nome/` (estilo 2). O vídeo 1 fica onde está (`producao/01-a-avo-que-esqueceu/`, estilo 1). O "O cachorro que esperou" foi renomeado para `producao/e1-03-o-cachorro-que-esperou/` ("renomeie", 05/12/2026).

- "Vamos criar dois estilos de vídeos. Primeiro vamos concluir esse que já está em execução. Os dois estilos vão ter a mesma identidade de conteúdo. O que vai mudar é a identidade visual. Velocidade de cenas, estilo de imagens, velocidade da fala e outros."
- **Estilo 1:** "baseado no que definimos analisando os vídeos do canal do drive, mudando o estilo de imagem". É o dos guias atuais e vem primeiro.
- **Estilo 2:** os vídeos de https://www.instagram.com/catbabyai e https://www.tiktok.com/@dailysatisfyingai. "Eles são mais acelerados, estilo de imagens diferentes, mais cenas. Use o tutorial do labs para entender as características e criar um passo a passo que consiga replicar esse estilo 2". Está em `guias/estilo-2-passo-a-passo.md`.
  - "Quero que inclua o corpo adulto e sexualizado". Limites do Claude: só personagem claramente adulta; sempre vestida, sem nudez e sem cena de sexo; personagem criança nunca tem esse desenho. O canal é marcado como "não é conteúdo para crianças".
  - "Vou adicionar vídeos no Drive como referência." Ainda não chegaram.

- **Estilo novo, "o livro" (05/12/2026, ainda não desenvolvido):** "Vamos montar um segundo estilo de vídeo. Foco. Compensar as imagens estáticas com movimentos de câmera e ângulos. Esse vai ter narrador. Vai narrar a história de forma dinâmica e expressiva. Estilo leitura para criança. Sempre será um homem abrindo o livro e contando a história. Nas páginas do livro vão ficar as cenas que desenvolvem o roteiro. Coloque um vídeo do exemplo. O que muda. Identidade visual. Identidade de conteúdo continua igual". O exemplo que ele mandou é uma gravação de tela de um trecho de filme (o livro de aventuras de "Up", da Pixar): serve só para medir o jeito (close das páginas com fotos coladas, a mão virando a página, corte para o homem lendo na poltrona). Nada do filme entra (personagem, livro, desenho, som), e a gravação não vai para o git. Este é um estilo diferente do "estilo 2" (o dos canais catbabyai e dailysatisfyingai). **Respondido em 05/12/2026: "É um terceiro estilo." e "Ainda não crie"**: é o estilo 3, um tipo de produção separado; não criar guia, amostra nem gastar crédito com ele até o usuário pedir.
- **"Me dê o vídeo completo do cachorro" (05/12/2026):** montar "O cachorro que esperou" inteiro (os 44 clipes, título, falas do Theo, trilha, sons, transição pelo olho, mixagem) e entregar.

### Vídeos 2 e 3: o menino com câncer e o cachorro (05/12/2026)

- **Tema do usuário:** "A morte vai pegar a vida de um menino com câncer e o cachorro da a vida por ele." Virou **2 histórias separadas**, com bases aprovadas ("Aprovo as bases"):
  - **"O cachorro que esperou"** (`roteiros/03-o-cachorro-que-esperou.md`), **o que está em produção agora** ("Vamos fazer a segunda história que eu inventei"): "A segunda começa feliz. Um menino ganha um cachorrinho. O menino morre de câncer e o cachorro fica esperando [...] até ficar velho [...] A cena final são eles se encontrando no céu." E: "Quero passar a ideia de que ele e o cachorro eram muito apegados, faziam uma ação juntos, e agora o cachorro espera todos os dias contando com a volta do menino". Personagens: Theo e Caramelo; a ação dos dois: o assobio de 3 notas e o cabo de guerra com a corda de nó azul e branca.
  - **"O cachorro que deu a vida"** (`roteiros/02-o-cachorro-que-deu-a-vida.md`), depois: "Na primeira o começo já é triste com o menino morto. O final também é sentimental quando o menino já homem vê o quadro para lembrar do cachorro". Cena 1: "Menino numa cama de hospital, os batimentos cardíacos dele são 0, ele está sem vida, o está cachorro muito triste e mexendo na mão do menino com o focinho pedindo carinho". A Morte: capa e capuz escuros, rosto na sombra, lanterna azul, calma ("sim").
- **Personagens diferentes nos dois** ("Sim"). **O cachorro do "O cachorro que esperou" é golden retriever** ("Quero que o cachorro seja um golden retriver").
- **Sem narrador** ("Sem narrador"; confirmado em 05/12/2026: "não tem narrador"); a única voz fora dos personagens é a do título (abaixo).
- **Ordem:** primeiro "O cachorro que esperou"; o outro sai alguns dias depois ("Sim"). Motivo: não parecer vídeo em molde.
- **Recursos técnicos sempre:** "Use sempre os recursos técnicos estudados ao longo desse projeto. Impacto é efeito das cores, música, expressão...". Todo roteiro diz como usa cor, música, expressão e ritmo dos guias.
- **A abertura do "O cachorro que esperou":** "faça uma introdução rápida com a cena mais impactante da história. Desperte a curiosidade do espectador. Use o efeito do Ratatoulle que eu adicionei para fazer a transição da introdução para o início da história. Depois o vídeo começa de verdade. Título que aparece bem grande e transparente na tela. Use o efeito como se ele estivesse dentro do vídeo." O começo: "Visão 1 pessoa abrindo a caixa e o filhote pulando no peito dele. Câmera se afasta pega a visão ampla da sala. O menino no chão e o filhote lambendo o rosto dele. O menino está rindo". Plano: `producao/e1-03-o-cachorro-que-esperou/abertura.md`. Transição: `ferramentas/transicao_olho.py` (do filme, só o jeito de cortar; nenhuma imagem nem som dele).
- **O título é "vou te esperar"** ("Título - vou te esperar", a última versão; antes era "eu vou te esperar"), grande, branco e transparente, dentro da cena, sumindo.
- **A voz do título é a do Lucas** ("Lucas - 05"): "Lucas - Deep & Profound Narrator", ID `GIuLCSVfgJaUuh7hYOY8`, da biblioteca do ElevenLabs. Ele pediu antes a voz da Lia e depois "outras vozes. Vozes de narrador/a que fazem introdução"; escolheu a 5 das 8. A gravação que existe diz "Eu vou te esperar": falta regravar "Vou te esperar."
- **Imagens no ChatGPT, animação no OpenArt:** "Eu vou gerar as imagens no chat gpt. Só a animação fica pela open art". Prompts de todas as cenas: `producao/e1-03-o-cachorro-que-esperou/cenas-para-o-chatgpt.md`.
- **Dois estilos de imagem novos em teste:** "Vou testar em 2 estilos de imagens novos. Um é do desenho estilo massinha stop Motion e o outro não sei definir qual é". A (stop motion de boneco) e B (3D de desenho animado). Referências: `referencias/estilos-de-imagem-novos/`. Das referências entra só o jeito de desenhar e iluminar (nada do corpo sensual de duas delas, nada de semelhança com pessoas reais).
- **Padrão de criação:** "Todas as informações que forem decididas ou já decididas armazene. Crie um padrão de criação que automatize o desenvolvimento das nossas criações". Ainda não feito (ver `docs/PROXIMA_SESSAO.md`).
- **Palavras do tema:** "Doença terminal e cãopanheiro fiel". "Doença terminal" vai no "O cachorro que deu a vida"; "cãopanheiro fiel" vai no "O cachorro que esperou", na descrição e nas hashtags ("sim", 05/12/2026).
- **Os nomes ficam** ("sim", 05/12/2026): Theo e Caramelo ("O cachorro que esperou"); Davi e Pipoca ("O cachorro que deu a vida").
- **O estilo de imagem do "O cachorro que esperou" é o A, stop motion de boneco** (05/12/2026): "Gostei mais do estilo de bonecos em stop Motion" e "Uso o estilo stop Motion". O B não foi gerado. Imagens do teste: `producao/e1-03-o-cachorro-que-esperou/imagens-teste-estilo-A/`.
- **Animar o vídeo inteiro** (05/12/2026): "vídeo inteiro" (1.100 créditos), numa pasta nova do OpenArt ("Crie uma pasta": "O cachorro que esperou").
- **O Theo é o da ficha inicial do estilo A** (05/12/2026): "Use o modelo inicial do menino" (`imagens-teste-estilo-A/A-personagem-Theo.jpg` e a do hospital). A versão mais fofa (`theo-v2-ficha.md`), pedida antes, foi descartada.
- **O plano de 44 cenas e as 3 falas do Theo estão aprovados** ("sim", 05/12/2026): "Te vejo no portão, hein!", "Me espera no portão. Eu volto." e "Desculpa a demora."
- **Os dois estilos de imagem serão testados, sem animar os dois vídeos; o teste será animado** (05/12/2026; animar o teste: "sim", 250 créditos): "vou testar os dois. Não anime os dois vídeos na open art, gere o prompt para a criação de pelo menos 10 segundos de vídeo em cada um dos estilos." Na prática: um trecho de teste de 10 s ou mais em cada estilo (A e B); o vídeo inteiro só depois da escolha.
- **A cena da introdução é a do hospital** (05/12/2026): "Quero a cena do menino morto no hospital e o cachorro chorando com o focinho na mão dele. Eu sei que essa cena não vai existir nesse vídeo, mas é para chamar a atenção." Substitui o Caramelo velho no portão, na garoa.
- **A voz do Theo é a voz 5, Leo, com sotaque de Portugal** (05/12/2026; aprovada: "ficou bom"): "Voz 5" e, depois de ouvir a tomada com sotaque brasileiro: "A gravação atual saiu brasileira e eu quero de portugual". É a "Leo - Cute Energetic Young Kid" (`1tDEBGOo8EqEPApM49eJ`), no `eleven_v4` com `[European Portuguese accent from Lisbon, clear voice, ...]` em cada trecho. Falas: `producao/e1-03-o-cachorro-que-esperou/vozes/theo/`.

### Vídeo 1 (estilo 1): "A avó que esqueceu"

- **Aprovado** (05/12/2026): "está aprovado". Quem publica é o usuário, com o crédito do piano.
- **O tema e o texto estão aprovados:** "Perfeito. Vamos fazer essa ideia" e "Texto aprovado. Fica no abraço". Roteiro: `roteiros/01-a-avo-que-esqueceu.md`. Plano de 42 cenas, 87 s: `producao/01-a-avo-que-esqueceu/plano-de-cenas.md`.
- **As personagens:** a Lia (`personagens/lia.png`) e a avó Nena (`personagens/avo-nena.png`). As 42 imagens estão em `producao/01-a-avo-que-esqueceu/imagens/`.
- **A animação é no OpenArt, só com o Vivix W1:** "Quero fazer o teste com a open art" e "Use o vídeo com só o vivix". Motivo: ele viu as duas versões (só Vivix e misturada com o Kling 3.0) e escolheu essa. Custo: 25 créditos por cena, 1.050 por vídeo.
- **O vídeo não tem legendas:** "Tire as legendas". No `montar.py`, use `--sem-legenda`. Vale para o canal inteiro (ver "O canal").
- **O piano da trilha é o A, Salamander Grand Piano** (05/12/2026): "Piano A". Arquivo: `producao/01-a-avo-que-esqueceu/pianos-opcoes/piano-A-salamander.mp3`. Licença CC BY 3.0: a descrição do vídeo precisa do crédito "Piano: Salamander Grand Piano, de Alexander Holm (CC BY 3.0)". O `trilha.py` aceita o .sf2 como segundo argumento (o .sf2 vem de https://freepats.zenvoid.org/Piano/ e não vai para o git: 1,2 GB).
- **A trilha é a valsa de piano, aprovada:** "Trilha sonora aprovada". Veio do pedido "Utilize a música do piano de UP altas aventuras. Se tiver direitos ou não puder ser usada procure uma faixa extremamente semelhante". A música do filme ("Married Life", de Michael Giacchino, da Disney) tem direitos e não pode ser usada: usamos o estilo (valsa lenta e nostálgica) com melodia nossa, nunca a do filme. Programa: `producao/01-a-avo-que-esqueceu/trilha.py`. Cópia pronta: `trilha-valsa-aprovada.mp3`, na mesma pasta.
- **A voz da Lia:** "Lia - sem sopro um pouco mais fina". É a "Graziella - Children's Narrator" (ID `iTvRNZPNPS0EiSgOCQG0`), no eleven_v4, sem marcas de sussurro, e 1,5 semitom mais aguda pelo ffmpeg.
- **A voz da avó é a voz 4, tomada A1** (05/12/2026): "Voz avó expressão A1". É a "Avó Nena 4 - Shorts animações" (`9eVtHX279pVakuIIFTAI`), com as marcas da tomada A e `[clear voice]`. Arquivo: `vozes/avo-4-expressao-A1-sem-tosse.mp3`. Antes ele tinha dito "Voz 4 com a expressão da tomada A" e "A da avó ainda estou decidindo".
- **Sem a tossidinha do começo:** "Tire a tossidinha no começo dos dois áudios. Da vó e da neta" (05/12/2026). O ElevenLabs pôs um som curto (cerca de 0,5 s) antes da primeira fala; corte os primeiros 0,8 s. Confira o começo de toda tomada nova.
- **A voz da Lia no vídeo é a tomada A** (05/12/2026): "Lia falas A fina". Arquivo: `vozes/lia-falas-A-fina-sem-tosse.mp3` (com o cantarolar da cena 12). Veio de "Pode gravar a voz da menina".
- **A miniatura (capa) é a cena 24:** "A miniatura desse vídeo é a imagem da menina em pé chorando que já temos" (05/12/2026). Capa com "A DOR DO ALZHEIMER" em `producao/01-a-avo-que-esqueceu/capa/` (aprovada com o SEO, 05/12/2026).
- **O título (05/12/2026): 2D, branco e transparente, sem tapar ninguém.** "mantenha 2D. Deixe ele transparente/branco. Não azulado como está. O título está encoberto pela cadeira, ele precisa ser visto inteiro na tela." Testes em ordem: bloco com o "A" maior; "Use o título da primeira mas com o efeito espalhado do modelo de exemplo" e "Inverte" (rastro para baixo); e o último pedido: "Faça o teste do título escrevendo apenas alzheimer no fundo da tela com a legenda do teste título script branco. Não tampe nenhum personagem. Aumente a transparência." Aprovado: "O título serve" (05/12/2026). Versão final: `ferramentas/titulo_2d.py script-alzheimer` (só "alzheimer", Pinyon Script branca, 50% de opacidade, na parede acima das duas). Entendi "no fundo da tela" como "no fundo da cena, atrás"; se ele quis dizer "embaixo", a parte de baixo da tela é toda da avó.
- **O título fica a cena 1 inteira e some:** "A cena inteira, mas ele vai desaparecendo. No final da cena ele tem que ter desaparecido por completo" (05/12/2026). Na prática: opacidade de 100% a 0% ao longo de 1,5 s.
- **O pedido anterior do título:** "A dor do alzheimer", dentro da cena: "Faça o título como se ele estivesse dentro da cena. Entre a avó e a neta. Faça ele transparente. O estilo é o mesmo da foto anexada. O título é: A dor do alzheimer". A foto é `producao/01-a-avo-que-esqueceu/titulo/referencia-estilo-do-titulo.png` (letras largas, pesadas, borradas, com rastro azul para baixo, atrás do personagem). O pedido anterior era um título 3D que aparece rapidamente em cima da primeira cena ("De ideias de título que apareça em cima na primeira cena rapidamente. O título é 3D"); o "rapidamente" continua valendo; o "3D" caiu ("mantenha 2D").

## Arquivos importantes

- `docs/PROXIMA_SESSAO.md`: o estado exato, os próximos passos, as ferramentas com IDs e o que falta confirmar.
- `docs/detalhes-tecnicos.md`: o pedido original, as descrições de voz, os prompts de fala, os comandos do ffmpeg, os planos e as 5 ideias de tema. `docs/claude-doc-4-prompts.txt`: os 4 prompts na íntegra.
- `guias/` (lidos pelo usuário, "Nenhum ajuste", 05/12/2026): `guia-visual.md`, `prompt-de-imagem.md` (v1.1, o estilo do vídeo 1), `manual-de-roteiro.md`, `guia-de-musica.md`, `estilo-2-passo-a-passo.md`, `seo-tiktok.md` (aprovado).
- `referencias/`: `biblioteca-visual.md` e `planos/` (as 5 referências plano a plano), `analise-das-referencias.md`, `metodo-labs.md`, `estilo-2/analise.md`.
- `roteiros/`: um arquivo por vídeo. `personagens/`: as fichas aprovadas.
- `producao/e1-03-o-cachorro-que-esperou/`: o vídeo em produção. `plano-de-cenas.md` (44 cenas, 87 s + 3 s parado), `cenas-para-o-chatgpt-estilo-A.md` (o que vale: estilo A, ficha da mãe e as cenas 6 a 44), `cenas-para-o-chatgpt.md` (registro, estilos A e B), `prompts-de-movimento-openart.txt` (as 44 cenas, Vivix W1), `imagens-teste-estilo-A/` (fichas e cenas 1 a 5), `abertura.md` (introdução, transição, vozes do título), `teste-de-estilos.md` (o teste de 10,5 s nos estilos A e B), `vozes/` (título: Lia A/B, `narradores/` com as 8 vozes e `theo-opcoes/`).
- `ferramentas/transicao_olho.py`: a transição pelo olho (`python3 ferramentas/transicao_olho.py DE.jpg PARA.jpg X Y SAIDA.mp4 [--antes 1.0] [--depois 1.5]`; X Y = centro da pupila na imagem PARA).
- `roteiros/02-o-cachorro-que-deu-a-vida.md` e `roteiros/03-o-cachorro-que-esperou.md`: as bases aprovadas.
- `producao/01-a-avo-que-esqueceu/`: tudo do vídeo 1.
  - `plano-de-cenas.md` (tempos, falas, movimento e prompt de cada imagem) e `cenas-para-o-chatgpt.md` (o arquivo único para colar no ChatGPT).
  - `imagens/` (as 42 cenas), `clipes-openart.txt` (o ID de cada clipe no OpenArt, para baixar de novo), `prompts-de-movimento-openart.txt` (o prompt de vídeo de cada cena).
  - `trilha.py` (a valsa), `trilha_v1.py` (a primeira versão, descartada), `trilha-valsa-aprovada.mp3`.
  - `vozes/` (as tomadas; as do vídeo final terminam em `-sem-tosse.mp3`), `titulo/` (referências e testes do título), `capa/` (a capa do TikTok), `pianos-opcoes/` (a valsa com 3 pianos; vale o A) e `mixagem/` (`LEIAME.md` e `falas.py`: como o vídeo final foi mixado).
- `ferramentas/`: `montar.py` (monta o vídeo), `titulo.py` (título 3D antigo), `titulo_na_cena.py` (título com máscara do rembg, descartado), `titulo_2d.py` (o título 2D que vale: estilo `script-alzheimer`), `fontes/` (League Gothic, Unbounded e Pinyon Script, licença OFL).

## Como executar

- **Montar o vídeo sem som:** `python3 ferramentas/montar.py producao/01-a-avo-que-esqueceu SAIDA.mp4 PASTA_DOS_CLIPES --sem-legenda`. Os clipes se chamam `cena-NN.mp4`. Sem clipes, usa as imagens paradas.
- **Gerar a trilha:** `pip install mido`, `apt-get update && apt-get install -y fluidsynth fluid-soundfont-gm` e `python3 producao/01-a-avo-que-esqueceu/trilha.py SAIDA.wav`.
- **Baixar os clipes de novo:** `openart_creation_get` com cada ID do `clipes-openart.txt`, e `curl` na URL do vídeo.
- **Baixar do Google Drive:** `curl -L -o v.mp4 "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`. Listar uma pasta: `gdown.download_folder(url=..., skip_download=True)`.
- **Drive das referências:** https://drive.google.com/drive/folders/1UjBeIEhM5rQiVzdIPyAH6umFz0DVziiK. **Drive do tutorial do Labs:** https://drive.google.com/drive/folders/1cMfANGIZmyAF0M8oBYlABE0yzHbHh1S1.
- **TikTok:** `yt-dlp --flat-playlist --print "%(id)s|%(view_count)s|%(duration)s|%(title)s" URL_DO_PERFIL`. O Instagram não abre daqui. YouTube: um pedido por vez, com pausas.
- **Transcrição grátis:** `faster-whisper`, modelo "small", a partir de um wav de 16 kHz.
- **Vozes sem o conector:** se as ferramentas do ElevenLabs não carregarem, use a API direto (o proxy põe a chave); comandos em `docs/PROXIMA_SESSAO.md`, seção "Vozes".
- **Mixar um vídeo:** a receita do vídeo 1 está em `producao/01-a-avo-que-esqueceu/mixagem/LEIAME.md` (falas igualadas a −19 dB, música que baixa 13 dB nas falas, `loudnorm` a −16 LUFS).
- **SEO do TikTok:** sugestões reais da busca: `https://www.tiktok.com/api/search/general/sug/?keyword=TERMO&aid=1988&region=BR` (o campo `sug_list`). Perfis: `yt-dlp --flat-playlist --print "%(view_count)s|%(description)s" https://www.tiktok.com/@PERFIL`.
- **Sessão nova:** o repositório é o `Canal-Shorts-Animacoes-Realistas`, branch `main`. Se a sessão abrir em outro repositório (já abriu no `Canal-Filosofico01` e no `Canal-Historias-Roblox`), adicione este com `add_repo`, clone e trabalhe na `main`.

## Onde paramos

- Vídeo 1 ("A avó que esqueceu") aprovado e entregue; quem publica é o usuário. SEO aprovado; o nome do canal é Studio_Sunn.
- Em produção: "O cachorro que esperou". Prontos: a base aprovada, a abertura, a transição pelo olho, o plano de 44 cenas e os prompts do ChatGPT (`producao/e1-03-o-cachorro-que-esperou/`). O usuário vai gerar as imagens.
- Feito (05/12/2026): estilo A escolhido; as cenas 1 a 5 prontas (as imagens do teste); as falas do Theo gravadas (voz 5, sotaque de Portugal); todos os prompts: `cenas-para-o-chatgpt-estilo-A.md` (cenas 6 a 44) e `prompts-de-movimento-openart.txt` (44 cenas). Esperando: as imagens 6 a 44; animar (aprovado o teste; o vídeo inteiro, 1.100 créditos, pedir o ok).
- Próximo passo: regravar o título "Vou te esperar." com a voz do Lucas (pedir o ok do custo, uns 30 créditos), escrever os prompts de movimento do OpenArt e o padrão de criação.
- Detalhes em docs/PROXIMA_SESSAO.md: leia no início da sessão e atualize antes de encerrar.

## Duas sessões, um projeto

Desde 16/12/2026 o projeto roda em duas sessões que conversam pelo repositório: **REALISTAS · PC** e **REALISTAS · NUVEM** ("Criar a sessão em ambiente local e na nuvem que conversem entre si" [usuário]). Ler o `COLABORACAO.md` no começo de toda sessão, logo depois deste arquivo.
