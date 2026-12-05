#!/usr/bin/env python3
"""Trilha de piano do vídeo 1, versão 2: valsa lenta (3 por 4), composta para os tempos do plano de cenas.

O estilo é o de uma valsa nostálgica de piano, pedido pelo usuário. A melodia é nossa.

Uso: python3 producao/01-a-avo-que-esqueceu/trilha.py SAIDA.wav
Precisa de: pip install mido; apt-get install fluidsynth fluid-soundfont-gm.
Uso: python3 trilha.py SAIDA.wav [PIANO.sf2]  (sem o .sf2, usa o piano FluidR3, o da versão aprovada).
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


def valsa(t0, t1, baixo, ac, tempo, v0, v1=None, cheio=True):
    """Compassos de valsa: baixo no 1, acorde no 2 e no 3. cheio=False toca o acorde só no 2."""
    v1 = v0 if v1 is None else v1; t = t0; nb = max(1, round((t1 - t0) / (3 * tempo))); k = 0
    while t < t1 - 1e-6:
        v = v0 + (v1 - v0) * k / nb
        ped(t); n(t, baixo, tempo * 2.6, v + 4)
        acorde(t + tempo, ac, tempo * 0.9, v - 6)
        if cheio: acorde(t + 2 * tempo, ac, tempo * 0.9, v - 9)
        t += 3 * tempo; k += 1

# 1. CHOQUE (0–3): quase nada. Um grave e um suspiro.
ped(0.0); acorde(0.0, [33, 45], 3.0, 40); n(1.0, 76, 1.0, 40); mel(1.6, [(72, 0.6), (71, 0.9)], 42)

# 2. VÍNCULO (3–11): valsa lenta em menor. O tema aparece sozinho.
valsa(3.0, 5.0, 45, [57, 60, 64], 0.667, 40); valsa(5.0, 7.0, 41, [57, 60, 65], 0.667, 40)
valsa(7.0, 9.0, 38, [57, 62, 65], 0.667, 40); valsa(9.0, 11.0, 40, [56, 59, 64], 0.667, 42, cheio=False)
mel(5.0, [(76, 0.667), (72, 0.667), (74, 0.667), (76, 1.3)], 52); mel(8.0, [(81, 0.667), (79, 0.667), (76, 1.4)], 50)

# LEMBRANÇA (11–15,5): a mesma valsa em maior, viva e aguda. Calor.
arp(10.75, 11.0, [60, 64, 67, 72], 0.0625, 52, 64)
valsa(11.0, 12.5, 48, [64, 67, 72], 0.5, 60); valsa(12.5, 14.0, 41, [60, 65, 69], 0.5, 60); valsa(14.0, 15.5, 43, [59, 62, 67], 0.5, 58, 48)
mel(11.0, [(79, 0.75), (76, 0.25), (77, 0.5), (79, 0.5), (84, 1.0), (83, 0.5), (79, 1.0)], 72)

# 3. APERTO (15,5–40): a valsa perde as pernas. Só baixo e um acorde; o baixo desce.
valsa(15.5, 17.75, 45, [57, 60, 64], 0.75, 40, cheio=False)
valsa(17.75, 20.0, 45, [57, 60, 64], 0.75, 38, cheio=False)
mel(17.5, [(64, 0.5), (60, 0.5), (62, 0.5), (64, 0.5), (69, 0.5), (67, 0.5), (64, 1.2)], 46)   # a Lia cantarola o tema
valsa(20.0, 22.25, 41, [57, 60], 0.75, 36, cheio=False); valsa(22.25, 24.5, 38, [53, 57], 0.75, 34, cheio=False)
for i, (b, ch) in enumerate([(45, [57, 60, 64]), (43, [57, 60, 64]), (41, [57, 60, 64]), (40, [56, 59, 64])]):
    valsa(24.5 + i * 2.25, 26.75 + i * 2.25, b, ch, 0.75, 44 + i * 3)      # lamento: lá, sol, fá, mi
mel(28.5, [(81, 0.75), (79, 0.75), (76, 1.2)], 52)
mel(31.5, [(77, 0.9), (76, 1.1)], 56)                                      # apojatura: fá que cai no mi
valsa(33.5, 35.5, 38, [57, 62, 65], 0.667, 46); valsa(35.5, 37.5, 36, [57, 60, 64], 0.667, 46, 38)
ped(37.5); acorde(37.5, [26, 38, 45], 2.3, 34); mel(38.5, [(77, 0.75), (76, 1.0)], 38)  # "Eu quero ir pra casa"
ev.append((39.9, "cc", 64, 0))                                             # silêncio

# 4. ESCOLHA (40–62): corredor, notas soltas. Depois a valsa volta inteira: ela decide.
mel(41.5, [(69, 1.0), (72, 1.0), (71, 1.5)], 38); ev.append((41.45, "cc", 64, 127))
ped(45.0); n(45.0, 45, 3.0, 34); mel(45.0, [(69, 1.0), (76, 1.8)], 40)
ped(48.0); acorde(48.0, [40, 52, 57, 59], 1.0, 42); ped(49.0); acorde(49.0, [40, 52, 56, 59], 0.5, 46)
prog = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62]),
        (45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 60, 62])]
for i, (b, ch) in enumerate(prog):
    valsa(49.5 + i * 1.5, 51.0 + i * 1.5, b, ch, 0.5, 46 + i * 2)
ped(61.5); acorde(61.5, [43, 55, 59, 62], 0.5, 56)
mel(51.0, [(76, 0.5), (72, 0.5), (74, 0.5), (76, 0.5), (81, 1.0), (79, 0.5), (76, 1.5)], 62)
mel(57.0, [(72, 0.5), (74, 0.5), (76, 0.5), (79, 1.0), (77, 0.5), (76, 0.5), (74, 1.0)], 64)

# 5. CLÍMAX (62–80): a valsa para. Um sol que bate como coração e não resolve.
ped(62.0)
for i in range(10): n(62.0 + i * 0.5, 43, 0.45, 42 + i * 1.5)
acorde(62.0, [55, 60, 62], 2.4, 44); ped(64.5); acorde(64.5, [53, 57, 60, 64], 2.4, 48)
ped(67.0); n(67.0, 43, 3.0, 40)
mel(67.0, [(67, 0.75), (64, 0.75), (65, 0.75), (67, 0.75)], 50)            # as mãos lembram: o tema em maior, hesitante
ev.append((70.0, "cc", 64, 0)); n(71.0, 91, 1.2, 30)                       # os olhos param: silêncio
ev.append((72.45, "cc", 64, 127))
arp(72.5, 76.0, [43, 50, 53, 59, 62, 59, 53, 50], 0.25, 50, 76)            # dominante que cresce
mel(72.5, [(79, 0.75), (76, 0.75), (77, 0.75), (79, 1.25)], 72)
ped(76.0); arp(76.0, 78.0, [67, 74, 67, 72], 0.25, 62, 48); n(76.0, 43, 2.0, 50)
ped(78.0); acorde(78.0, [36, 43, 48, 52, 55, 60, 64], 2.0, 88); n(78.0, 84, 2.0, 86)  # "Lia?": resolve em dó maior
arp(78.25, 80.0, [60, 64, 67, 72, 76, 79, 84], 0.25, 70, 60)

# 6. CALOR (80–87): a valsa da lembrança, inteira. Um acorde menor de passagem no fim.
valsa(80.0, 81.5, 48, [64, 67, 72], 0.5, 62); valsa(81.5, 83.0, 41, [60, 65, 69], 0.5, 60); valsa(83.0, 84.0, 40, [60, 64, 67], 0.333, 56)
mel(80.0, [(79, 0.75), (76, 0.25), (77, 0.5), (79, 0.5), (84, 1.0), (83, 0.5), (79, 0.5)], 76)
ped(84.0); acorde(84.0, [41, 53, 57, 60, 65], 1.0, 52); n(84.0, 81, 1.0, 58)
ped(85.0); acorde(85.0, [41, 53, 56, 60, 65], 1.0, 44); n(85.0, 80, 1.0, 50)
ped(86.0); acorde(86.0, [36, 48, 55, 60, 64], 5.0, 46); n(86.5, 88, 4.0, 38)
ev.append((91.5, "cc", 64, 0))

def main():
    saida = sys.argv[1]
    banco = sys.argv[2] if len(sys.argv) > 2 else "/usr/share/sounds/sf2/FluidR3_GM.sf2"  # outro piano: caminho de um .sf2
    mid = mido.MidiFile(ticks_per_beat=TPB); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=1000000)); tr.append(mido.Message("program_change", program=0))
    ordem = {"off": 0, "cc": 1, "on": 2}; ult = 0
    for t, tipo, a, b in sorted(ev, key=lambda e: (max(e[0], 0), ordem[e[1]])):
        tk = int(max(t, 0) * TPB); d = tk - ult; ult = tk
        if tipo == "cc": tr.append(mido.Message("control_change", control=a, value=b, time=d))
        else: tr.append(mido.Message("note_on" if tipo == "on" else "note_off", note=a, velocity=b, time=d))
    tmp = tempfile.mkdtemp(); m = os.path.join(tmp, "t.mid"); w = os.path.join(tmp, "t.wav"); mid.save(m)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "1.0", "-r", "48000", "-o", "synth.reverb.room-size=0.8",
                    "-o", "synth.reverb.level=0.9", "-F", w, banco, m], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af",
                    "highpass=f=30,aecho=0.8:0.6:90|180:0.18|0.10,afade=t=out:st=88.5:d=3,volume=6dB,alimiter=limit=0.9",
                    "-t", "91.5", saida], check=True)
    print(saida)

if __name__ == "__main__":
    main()
