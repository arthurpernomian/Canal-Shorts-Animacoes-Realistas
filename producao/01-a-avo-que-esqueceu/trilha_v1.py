#!/usr/bin/env python3
"""Trilha de piano do vídeo 1, composta para os tempos do plano de cenas.

Uso: python3 producao/01-a-avo-que-esqueceu/trilha.py SAIDA.wav
Precisa de: pip install mido; apt-get install fluidsynth fluid-soundfont-gm.
A música é nossa (escrita aqui, nota por nota). O timbre é o FluidR3_GM (licença MIT).
60 batidas por minuto: 1 batida = 1 segundo, então os tempos abaixo são os segundos do vídeo.
"""
import random, subprocess, sys, os, tempfile
import mido

random.seed(7)
TPB = 480
ev = []  # (tempo_s, tipo, a, b)

def n(t, p, d, v):
    t += random.uniform(-0.008, 0.008); v = max(1, min(127, int(v + random.uniform(-3, 3))))
    ev.append((t, "on", p, v)); ev.append((t + d, "off", p, 0))

def ped(t):  # troca de pedal: solta e pisa de novo
    ev.append((t - 0.03, "cc", 64, 0)); ev.append((t + 0.03, "cc", 64, 127))

def acorde(t, notas, d, v):
    for i, p in enumerate(notas): n(t + i * 0.02, p, d, v - (0 if i == 0 else 4))

def arp(t0, t1, notas, passo, v0, v1=None):
    v1 = v0 if v1 is None else v1; k = 0; t = t0
    total = max(1, int((t1 - t0) / passo))
    while t < t1 - 1e-6:
        n(t, notas[k % len(notas)], passo * 1.8, v0 + (v1 - v0) * k / total); k += 1; t += passo

def mel(t, seq, v):  # seq: (nota, duração)
    for p, d in seq:
        n(t, p, d * 0.95, v); t += d

Am = [45, 52, 57, 60, 64]; F = [41, 48, 53, 57, 60]; C = [36, 43, 48, 52, 55, 60]
G = [43, 50, 55, 59, 62]; Dm = [38, 45, 50, 53, 57]; E = [40, 47, 52, 56, 59]

# 1. CHOQUE (0–3): quase nada. Um grave e um suspiro.
ped(0.0); acorde(0.0, [33, 45], 3.0, 40); n(1.0, 76, 1.0, 40); mel(1.6, [(72, 0.6), (71, 0.9)], 42)

# 2. VÍNCULO (3–11): o tema em menor, devagar e sozinho.
ped(3.0); arp(3.0, 7.5, [45, 52, 57, 60], 0.5, 40)
mel(5.0, [(76, 0.5), (72, 0.5), (74, 0.5), (76, 1.0)], 50)
ped(7.5); arp(7.5, 9.5, [41, 48, 53, 57], 0.5, 40); mel(8.0, [(81, 0.5), (79, 0.5), (76, 1.5)], 50)
ped(9.5); acorde(9.5, [38, 50, 53], 1.0, 40); acorde(10.5, [40, 52, 57], 0.5, 42)

# LEMBRANÇA (11–15,5): o mesmo tema em maior, mais agudo e mais rápido. Calor.
ped(11.0); arp(11.0, 11.5, [48, 55, 60, 64, 67, 72, 76, 79], 0.0625, 55, 70)
arp(11.5, 12.25, [48, 55, 64, 67], 0.25, 58); ped(12.25); arp(12.25, 13.5, [41, 53, 57, 65], 0.25, 58)
ped(13.5); arp(13.5, 14.5, [43, 55, 64, 67], 0.25, 60); ped(14.5); arp(14.5, 15.5, [43, 55, 59, 62], 0.25, 56, 46)
mel(11.5, [(79, 0.5), (76, 0.5), (77, 0.5), (79, 0.5), (84, 0.5), (83, 0.5), (79, 1.0)], 70)

# 3. APERTO (15,5–40): volta o menor. Cada tentativa sai mais fina; o baixo desce.
ped(15.5); acorde(15.5, [45, 52, 57], 4.0, 40)
mel(17.5, [(64, 0.5), (60, 0.5), (62, 0.5), (64, 0.5)], 46)            # a Lia cantarola o tema
ped(19.5); acorde(19.5, [41, 48, 53], 3.0, 38); mel(19.5, [(69, 0.5), (67, 0.5), (64, 1.2)], 44)
ped(22.5); acorde(22.5, [38, 45, 50], 2.0, 36)                          # a canção morre
for t, ch in [(24.5, [45, 52, 57, 60]), (26.75, [43, 52, 57, 60]), (29.0, [41, 52, 57, 60]), (31.25, [40, 52, 56, 59])]:
    ped(t); arp(t, t + 2.25, ch, 0.5, 44 + (t - 24.5) * 1.2)            # baixo em lamento: lá, sol, fá, mi
mel(28.5, [(81, 0.75), (79, 0.75), (76, 1.2)], 50)
mel(31.5, [(77, 0.9), (76, 1.1)], 54)                                   # apojatura: fá que cai no mi
ped(33.5); arp(33.5, 35.5, [38, 50, 53, 57], 0.5, 46); ped(35.5); arp(35.5, 37.5, [36, 52, 57, 60], 0.5, 48, 40)
ped(37.5); acorde(37.5, [26, 38, 45], 2.3, 34); mel(38.5, [(77, 0.75), (76, 1.0)], 38)  # "Eu quero ir pra casa"
ev.append((39.9, "cc", 64, 0))                                          # silêncio

# 4. ESCOLHA (40–62): corredor, notas soltas. Depois o tema volta mais cheio: ela decide.
mel(41.5, [(69, 1.0), (72, 1.0), (71, 1.5)], 38); ev.append((41.45, "cc", 64, 127))
ped(45.0); n(45.0, 45, 3.0, 34); mel(45.0, [(69, 1.0), (76, 1.8)], 40)
ped(48.0); acorde(48.0, [40, 52, 57, 59], 1.0, 42); ped(49.0); acorde(49.0, [40, 52, 56, 59], 0.5, 46)
for t0, t1, ch in [(49.5, 51.5, Am), (51.5, 53.5, F), (53.5, 55.5, C[1:]), (55.5, 57.5, G), (57.5, 59.5, Am), (59.5, 62.0, F)]:
    ped(t0); arp(t0, t1, ch[:4] + [ch[2]], 0.25, 46 + (t0 - 49.5) * 0.9)
mel(51.5, [(76, 0.5), (72, 0.5), (74, 0.5), (76, 0.5), (81, 1.0), (79, 0.5), (76, 1.5)], 60)
mel(57.5, [(72, 0.5), (74, 0.5), (76, 0.5), (79, 1.0), (77, 0.5), (76, 0.5), (74, 1.0)], 62)

# 5. CLÍMAX (62–80): suspensão. Um sol que bate como coração e não resolve.
ped(62.0)
for i in range(10): n(62.0 + i * 0.5, 43, 0.45, 42 + i * 1.5)          # 62–67
acorde(62.0, [55, 60, 62], 2.4, 44); ped(64.5); acorde(64.5, [53, 57, 60, 64], 2.4, 48)
ped(67.0); n(67.0, 43, 3.0, 40)
mel(67.0, [(67, 0.75), (64, 0.75), (65, 0.75), (67, 0.75)], 50)         # as mãos lembram: o tema em maior, hesitante
ev.append((70.0, "cc", 64, 0)); n(71.0, 91, 1.2, 30)                    # os olhos param: silêncio
ev.append((72.45, "cc", 64, 127))
arp(72.5, 76.0, [43, 50, 53, 59, 62, 59, 53, 50], 0.25, 50, 76)         # dominante que cresce
mel(72.5, [(79, 0.75), (76, 0.75), (77, 0.75), (79, 1.25)], 72)
ped(76.0); arp(76.0, 78.0, [67, 74, 67, 72], 0.25, 62, 48); n(76.0, 43, 2.0, 50)  # a Lia prende a respiração
ped(78.0); acorde(78.0, [36, 43, 48, 52, 55, 60, 64], 2.0, 88); n(78.0, 84, 2.0, 86)  # "Lia?": resolve em dó maior
arp(78.25, 80.0, [60, 64, 67, 72, 76, 79, 84], 0.25, 70, 60)

# 6. CALOR (80–87): o tema da lembrança, inteiro. Um acorde menor de passagem no fim: ela vai esquecer de novo.
ped(80.0); arp(80.0, 82.0, [48, 55, 60, 64], 0.25, 58); ped(82.0); arp(82.0, 84.0, [41, 53, 57, 60], 0.25, 56)
mel(80.5, [(79, 0.5), (76, 0.5), (77, 0.5), (79, 0.5), (84, 1.0), (83, 0.5), (79, 0.5)], 74)
ped(84.0); acorde(84.0, [41, 53, 57, 60, 65], 1.0, 52); n(84.0, 81, 1.0, 58)
ped(85.0); acorde(85.0, [41, 53, 56, 60, 65], 1.0, 44); n(85.0, 80, 1.0, 50)
ped(86.0); acorde(86.0, [36, 48, 55, 60, 64], 5.0, 46); n(86.5, 88, 4.0, 38)
ev.append((91.5, "cc", 64, 0))

def main():
    saida = sys.argv[1]
    mid = mido.MidiFile(ticks_per_beat=TPB); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=1000000)); tr.append(mido.Message("program_change", program=0))
    ordem = {"off": 0, "cc": 1, "on": 2}; ult = 0
    for t, tipo, a, b in sorted(ev, key=lambda e: (max(e[0], 0), ordem[e[1]])):
        tk = int(max(t, 0) * TPB); d = tk - ult; ult = tk
        if tipo == "cc": tr.append(mido.Message("control_change", control=a, value=b, time=d))
        else: tr.append(mido.Message("note_on" if tipo == "on" else "note_off", note=a, velocity=b, time=d))
    tmp = tempfile.mkdtemp(); m = os.path.join(tmp, "t.mid"); w = os.path.join(tmp, "t.wav"); mid.save(m)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "1.0", "-r", "48000", "-o", "synth.reverb.room-size=0.8",
                    "-o", "synth.reverb.level=0.9", "-F", w, "/usr/share/sounds/sf2/FluidR3_GM.sf2", m], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af",
                    "highpass=f=30,aecho=0.8:0.6:90|180:0.18|0.10,afade=t=out:st=88.5:d=3,volume=6dB,alimiter=limit=0.9",
                    "-t", "91.5", saida], check=True)
    print(saida)

if __name__ == "__main__":
    main()
