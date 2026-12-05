# Voz do Theo: opções da biblioteca do ElevenLabs (05/12/2026)

> Pedido do usuário: "traga opções. Tire sempre o sopro da voz". Voz de criança por descrição é bloqueada pelo ElevenLabs; só da biblioteca.
> Os arquivos desta pasta são as **prévias da própria biblioteca** (de graça, cada uma com o texto que o dono da voz escolheu, não as falas do Theo).

**Fato:** busquei na biblioteca (português, por "criança", "child", "kid", "boy", "menino", "garoto", "infantil" e as vozes masculinas jovens do Brasil). **Não existe voz de menino brasileiro de verdade.** As vozes "kids" são de narradores adultos para criança, ou de crianças de outras línguas.
**Por isso, 3 caminhos:** (1) voz feminina jovem fazendo o menino, como na dublagem brasileira; (2) voz masculina jovem e de desenho, que pode subir de tom no ffmpeg (como fizemos com a Lia); (3) voz de criança de outra língua falando português (risco de sotaque).

| # | Arquivo | Voz | ID | Caminho | Como a biblioteca descreve |
|---|---|---|---|---|---|
| 1 | `1-nandinha.mp3` | Nandinha - Sweet Brazilian Youth | `2X9Z76WMMBAwEqPIZQjd` | 1 | Jovem, doce, para animação e desenho |
| 2 | `2-carla-playful.mp3` | Carla - Playful, Spirited and Fun | `y9CNRBALdlEecGD3RnmT` | 1 | Jovem, cheia de energia, para conteúdo infantil |
| 3 | `3-jonas-empathetic.mp3` | Jonas - Empathetic and Calm | `IGmfzACCDHYu8YfQJuVi` | 2 | Masculina jovem, "de desenho e animada", humor e emoção |
| 4 | `4-zel-anime.mp3` | Zel - Anime Character | `O4zHchxaTYyyLhoM3tNt` | 2 | Dublagem de anime, personagens jovens, emoção |
| 5 | `5-leo-kid-es.mp3` | Leo - Cute Energetic Young Kid | `1tDEBGOo8EqEPApM49eJ` | 3 | Voz de criança espanhola; a prévia é a de português |
| 6 | `6-yasmin.mp3` | Yasmin Alves - Light, Clear and Musical | `lWq4KDY8znfkV0DrK8Vb` | 1 | Leve, clara, acolhedora |

- Fora da lista: a Graziella (já é a Lia), vozes descritas como "soft"/"serene" (risco de sopro) e as vozes de criança indianas (sotaque).
- **Próximo passo (custa crédito, pedir o ok):** gravar as 3 falas do Theo nas vozes que ele escolher, sem sopro:
  `[clear voice, happy, playful] Te vejo no portão, hein! [pause] [clear voice, weak, tender, brave] Me espera no portão. Eu volto. [pause] [clear voice, tender, emotional, smiling through tears] Desculpa a demora.`
  Estimativa pela conta das tomadas anteriores (cerca de 0,5 crédito por caractere): perto de 90 créditos por voz.

## Escolha (05/12/2026)

"Voz 5. Tire o sotaque de português de Portugal". Gravado em `../theo/` (1 tomada, 131 créditos): voz Leo `1tDEBGOo8EqEPApM49eJ`, `eleven_v4`, `language_code` "pt", com `[Brazilian Portuguese accent, clear voice, ...]` em cada trecho. Texto: `[Brazilian Portuguese accent, clear voice, happy, playful] Te vejo no portão, hein! [pause] [Brazilian Portuguese accent, clear voice, weak, tender, brave] Me espera no portão. Eu volto. [pause] [Brazilian Portuguese accent, clear voice, tender, emotional, smiling through tears] Desculpa a demora.`
