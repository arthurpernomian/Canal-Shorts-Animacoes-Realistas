# (arquivo, início no arquivo, fim no arquivo, início no vídeo)
import os
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vozes") + "/"
A1, L, F = V+"avo-4-expressao-A1-sem-tosse.mp3", V+"lia-falas-A-fina-sem-tosse.mp3", V+"avo-4-falas2-A-sem-tosse.mp3"
FALAS = [
 (A1, 0.00, 1.70, 0.05),   # 1  avó: Quem é você, menina?
 (L,  0.00, 2.00, 5.20),   # 4  Lia: Sou eu, vó. A Lia.
 (F,  0.00, 1.75, 12.70),  # 9  avó: Ficou grande.
 (F,  2.28, 3.82, 14.40),  # 10 avó: Mas você cresce.
 (L,  2.42, 7.30, 16.40),  # 11-12 Lia cantarola
 (A1, 2.98, 6.52, 28.50),  # 17 avó: Que menina bonita! É sua amiga?
 (F,  6.84, 8.98, 37.70),  # 21 avó: Eu quero ir pra casa.
 (L,  7.73, 11.42, 51.50), # 28 Lia: Não precisa lembrar de mim, vó. Eu lembro por nós duas.
 (L,  11.85, 14.00, 60.00),# 32 Lia: A senhora gostou? Fica pra senhora.
 (F,  10.28, 12.12, 67.80),# 35 avó: Ficou grande...
 (F,  13.70, 15.60, 73.20),# 37 avó: ...mas você cresce.
 (A1, 8.86, 9.80, 78.60),  # 39 avó: Lia?
 (L,  14.38, 15.70, 80.30),# 40 Lia: Oi, vó.
]
