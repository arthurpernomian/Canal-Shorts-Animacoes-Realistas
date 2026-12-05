#!/usr/bin/env python3
"""Trilha de piano de "O cachorro que esperou", composta para os tempos do plano de cenas.

A música é nossa (escrita aqui, nota por nota). O tema começa pelas 3 notas do assobio
do Theo (sol, mi, lá). 60 batidas por minuto: 1 batida = 1 segundo, então os tempos
abaixo são os segundos do vídeo final (90 s).

Uso: python3 trilha.py SAIDA.wav [PIANO.sf2]
Precisa de: pip install mido; apt-get install fluidsynth fluid-soundfont-gm.
Piano usado no vídeo: Salamander Grand Piano (CC BY 3.0), o mesmo do vídeo 1.
"""
import random, subprocess, sys, os, tempfile
import mido

random.seed(11)
TPB = 480
ev = []

def n(t, p, d, v):
    t += random.uniform(-0.008, 0.008); v = max(1, min(127, int(v + random.uniform(-3, 3))))
    ev.append((t, "on", p, v)); ev.append((t + d, "off", p, 0))

def ped(t):
    ev.append((t - 0.03, "cc", 64, 0)); ev.append((t + 0.03, "cc", 64, 127))

def solta(t):
    ev.append((t, "cc", 64, 0))

def acorde(t, notas, d, v):
    for i, p in enumerate(notas): n(t + i * 0.02, p, d, v - (0 if i == 0 else 4))

def mel(t, seq, v):
    for p, d in seq:
        if p: n(t, p, d * 0.95, v)
        t += d
    return t

def arp(t0, t1, notas, passo, v0, v1=None):
    v1 = v0 if v1 is None else v1; k = 0; t = t0; tot = max(1, int((t1 - t0) / passo))
    while t < t1 - 1e-6:
        n(t, notas[k % len(notas)], passo * 2.2, v0 + (v1 - v0) * k / tot); k += 1; t += passo

# O tema (as 3 notas do assobio + a resposta), em dó maior
TEMA = [(79, 0.5), (76, 0.5), (81, 1.0), (79, 0.5), (77, 0.5), (76, 1.0)]
# em lá menor (Aperto)
TEMA_m = [(76, 0.75), (72, 0.75), (77, 1.5), (76, 0.75), (74, 0.75), (72, 1.5)]

# 1. INTRODUÇÃO (0–3,5): hospital. Piano baixo em lá menor, quase nada. (O bipe contínuo é à parte.)
ped(0.0); acorde(0.0, [33, 45], 3.4, 34); acorde(0.8, [57, 60, 64], 2.6, 30); n(2.0, 72, 1.4, 30)
solta(3.45)

# 2. VÍNCULO (3,75–23): o tema alegre em dó maior, arpejos que correm.
ped(3.75)
arp(3.75, 6.5, [48, 55, 60, 64, 67, 64, 60, 55], 0.25, 40, 48)
mel(4.0, TEMA, 54)
ped(6.5); arp(6.5, 8.0, [41, 53, 57, 60, 65, 60, 57, 53], 0.1875, 50, 56)
ped(8.0); arp(8.0, 10.5, [43, 55, 59, 62, 67, 62, 59, 55], 0.25, 50, 46)
mel(8.0, [(83, 0.5), (79, 0.5), (81, 1.0), (79, 0.5)], 56)
# 10,5–12: o Theo assobia baixinho (cena 6): o piano só acompanha, mais suave
ped(10.5); acorde(10.5, [48, 60, 64, 67], 1.5, 38)
# 12–13,5: o assobio das 3 notas no portão (cena 7): o piano respira
ped(12.0); acorde(12.0, [41, 57, 60, 65], 1.5, 34)
# 13,5–16,5: a corrida e o cabo de guerra: rápido e brincalhão
ped(13.5); arp(13.5, 15.0, [48, 60, 64, 67, 72, 67, 64, 60], 0.125, 52, 60)
mel(13.5, [(84, 0.25), (83, 0.25), (84, 0.5), (79, 0.5)], 60)
ped(15.0); arp(15.0, 16.5, [43, 55, 59, 62, 67, 71, 67, 62], 0.125, 58, 50)
mel(15.0, [(86, 0.5), (84, 0.5), (83, 0.5)], 60)
# 16,5–18: o tempo passou; o assobio (cena 11) por cima de um acorde parado
ped(16.5); acorde(16.5, [45, 57, 60, 64], 1.5, 36)
# 18–23: o tema de novo, cheio, e a despedida no portão
ped(18.0); arp(18.0, 19.5, [41, 53, 57, 60, 65, 60, 57, 53], 0.1875, 50, 50)
mel(18.0, [(81, 0.5), (79, 0.5), (77, 0.5)], 54)
ped(19.5); acorde(19.5, [48, 55, 64], 2.0, 34)  # fala do Theo: o piano baixo
ped(21.5); arp(21.5, 23.0, [43, 55, 59, 62, 67, 62], 0.25, 42, 34)
mel(21.5, [(79, 0.5), (76, 0.5), (74, 0.5)], 46)

# 3. APERTO (23–41): o tema em menor, cada vez mais ralo
ped(23.0); n(23.0, 45, 3.0, 44); acorde(23.0, [57, 60, 64], 2.8, 36)
mel(23.0, [(76, 0.75), (72, 0.75)], 50)
ped(26.0); n(26.0, 41, 4.0, 38); acorde(26.5, [57, 60, 65], 3.4, 30)
mel(26.5, [(77, 1.5), (76, 1.5)], 42)
ped(30.0); acorde(30.0, [45, 57, 64], 2.0, 26)  # o assobio fraquinho (cena 19)
ped(32.0); n(32.0, 38, 2.5, 30); acorde(32.0, [53, 57, 62], 2.4, 24)  # fala do Theo
ped(34.5); mel(34.5, [(74, 0.75), (72, 0.75)], 34); acorde(34.5, [45, 52, 60], 1.5, 26)
ped(36.0); n(36.0, 40, 2.0, 30); acorde(36.0, [56, 59, 64], 2.0, 26)  # o carro chega
ped(38.0); n(38.0, 45, 1.5, 28); mel(38.0, [(72, 0.75), (71, 0.75)], 30)
solta(39.45)  # cena 24: primeiro silêncio (39,5–41)

# 4. ESPERA (41–58): uma nota repetida, como relógio; o tema aparece quebrado
t = 41.0
while t < 57.9:
    n(t, 76, 0.5, 26 if int(t) % 2 else 30); t += 1.0
for t0 in (41.0, 45.0, 49.0, 53.0):
    ped(t0); n(t0, 33 if t0 != 49.0 else 29, 4.0, 30)
for t0, a in ((43.0, [57, 60]), (47.0, [53, 57]), (51.0, [52, 56]), (55.0, [45, 57])):
    acorde(t0, a, 2.0, 24)
mel(44.0, [(79, 0.5), (76, 0.5)], 30)         # o tema, quebrado: só 2 notas
mel(50.0, [(79, 0.5), (76, 0.5)], 27)
mel(56.0, [(79, 0.75)], 24)                    # 1 nota

# 5. CLÍMAX (58–69,5): suspenso; silêncio total na 37 (64–67,5)
ped(58.0); n(58.0, 41, 6.0, 34); acorde(58.2, [60, 65, 67], 5.6, 30)  # sus
mel(59.0, [(79, 1.0), (77, 1.5)], 34)
ped(61.0); acorde(61.0, [53, 60, 62, 67], 2.9, 26)
solta(63.9)
ped(67.5); n(67.5, 43, 2.0, 22); acorde(67.6, [62, 65, 67], 1.9, 20)  # a corda escorrega
solta(69.45)

# 6. CALOR (69,5–90): o assobio abre (no silêncio, 69,8); depois o tema resolve em maior
ped(71.5); arp(71.5, 73.5, [48, 55, 60, 64, 67, 72, 76, 72], 0.125, 34, 50)
ped(73.5); arp(73.5, 75.5, [41, 53, 57, 60, 65, 69, 65, 60], 0.25, 46, 50)
mel(73.5, [(79, 0.5), (76, 0.5), (81, 1.0)], 56)
ped(75.5); acorde(75.5, [45, 57, 60, 64], 2.5, 32)  # "Desculpa a demora": o piano baixo
ped(78.0); arp(78.0, 80.0, [43, 55, 59, 62, 67, 71, 74, 71], 0.125, 52, 60)
mel(78.0, [(83, 0.5), (79, 0.5), (86, 1.0)], 64)
ped(80.0); arp(80.0, 83.0, [48, 55, 60, 64, 67, 72, 67, 64], 0.1875, 58, 54)
mel(80.0, TEMA, 64)
ped(83.0); arp(83.0, 85.0, [41, 53, 57, 60, 65, 69], 0.25, 52, 44)
mel(83.0, [(81, 0.5), (79, 0.5), (77, 1.0)], 54)
ped(85.0); acorde(85.0, [36, 48, 55, 60, 64, 67, 72], 5.0, 46)   # o acorde final, em dó maior
mel(85.6, [(79, 0.5), (76, 0.5), (84, 3.4)], 44)                 # as 3 notas, abertas para cima

def main():
    saida = sys.argv[1]
    sf2 = sys.argv[2] if len(sys.argv) > 2 else "/usr/share/sounds/sf2/FluidR3_GM.sf2"
    mid = mido.MidiFile(ticks_per_beat=TPB); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=1_000_000))
    tr.append(mido.Message("program_change", program=0, time=0))
    ant = 0
    for t, tipo, a, b in sorted(ev, key=lambda e: (e[0], e[1] != "off")):
        tk = max(0, round(t * TPB)); dt = max(0, tk - ant); ant = max(ant, tk)
        if tipo == "on": tr.append(mido.Message("note_on", note=a, velocity=b, time=dt))
        elif tipo == "off": tr.append(mido.Message("note_off", note=a, velocity=0, time=dt))
        else: tr.append(mido.Message("control_change", control=a, value=b, time=dt))
    tmp = tempfile.mkdtemp(); mf = os.path.join(tmp, "trilha.mid"); mid.save(mf)
    subprocess.run(["fluidsynth", "-ni", "-g", "0.8", "-r", "44100", "-F", saida, sf2, mf], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(saida)

if __name__ == "__main__":
    main()
