#!/usr/bin/env python3
"""Mixagem de "O cachorro que esperou": trilha + sons + título + falas do Theo, em cima do vídeo sem som.

Uso: python3 mixar.py VIDEO_SEM_SOM.mp4 TRILHA.wav PASTA_DOS_SONS SAIDA.mp4
(TRILHA.wav: saída de trilha.py com o Salamander; PASTA_DOS_SONS: saída de sons.py)

Receita (a mesma ideia do vídeo 1, producao/01-a-avo-que-esqueceu/mixagem/LEIAME.md):
- cada voz igualada a -19 dB (RMS das partes com voz), fade 0,04 s na entrada e 0,12 s na saída;
- música com volume automático por tempo: ganho por bloco (as partes tristes foram tocadas
  bem baixinho e sobem aqui) e -12 dB durante cada fala, com rampas de 0,3 s;
- volume final loudnorm I=-16, TP=-1,5 (2 passadas, linear), corte em 90 s.
"""
import os, subprocess, sys
import numpy as np
from scipy.io import wavfile

SR = 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(AQUI, "vozes")
DUR = 90.0

# (arquivo, início no arquivo, início no vídeo)
FALAS = [
    (f"{V}/narradores/titulo-05-lucas.mp3", 0.23, 0.35),     # título: "Vou te esperar." (cortado o "Eu" da tomada)
    (f"{V}/theo/fala-13-te-vejo-no-portao.mp3", 0.0, 19.70), # cena 13
    (f"{V}/theo/fala-20-me-espera-eu-volto.mp3", 0.0, 32.15),# cena 20
    (f"{V}/theo/fala-42-desculpa-a-demora.mp3", 0.0, 75.70), # cena 42
]
# (arquivo em PASTA_DOS_SONS, início no vídeo, ganho dB, eco)
SONS = [
    ("bipe.wav", 0.0, -5, False),
    ("vush.wav", 3.42, 0, False),
    ("assobio.wav", 10.75, -11, False),       # cena 6: baixinho, para o filhote dormindo
    ("assobio.wav", 12.25, -4, False),        # cena 7: no portão
    ("assobio.wav", 16.65, -5, False),       # cena 11
    ("assobio-fraco.wav", 30.30, -3, False),  # cena 19: fraquinho, no hospital
    ("assobio-longe.wav", 69.80, -5, True),  # cena 39: no silêncio, de longe
]
# ganho da música por trecho (tempo, dB), interpolado
GANHO = [(0, 12), (3.4, 12), (3.6, 0), (22.5, 0), (24.0, 10), (40.5, 12), (41.5, 18), (57.5, 18),
         (58.5, 15), (69.5, 15), (71.0, 2), (77.0, 2), (78.0, 0), (90, 0)]


def le(arq):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).astype(np.float64)


def rms_voz(x):
    q = x[: len(x) // 441 * 441].reshape(-1, 441)
    r = np.sqrt((q ** 2).mean(1)); r = r[r > r.max() * 0.1]
    return np.sqrt((r ** 2).mean())


def eco(x):
    n = int(1.6 * SR); t = np.arange(n) / SR
    ir = np.random.default_rng(5).normal(0, 1, n) * np.exp(-t / 0.45); ir[0] = 6
    y = np.convolve(x, ir)[: len(x) + n]
    return y / np.abs(y).max() * np.abs(x).max()


def main():
    video, trilha, sons, saida = sys.argv[1:5]
    N = int(DUR * SR); t = np.arange(N) / SR
    vozes = np.zeros(N); efeitos = np.zeros(N)
    intervalos = []
    for arq, ini, pos in FALAS:
        x = le(arq)[int(ini * SR):]
        x = x / rms_voz(x) * 10 ** (-19 / 20)
        fi, fo = int(0.04 * SR), int(0.12 * SR)
        x[:fi] *= np.linspace(0, 1, fi); x[-fo:] *= np.linspace(1, 0, fo)
        p = int(pos * SR); vozes[p:p + len(x)] += x[: N - p]
        intervalos.append((pos, pos + len(x) / SR))
    for arq, pos, g, com_eco in SONS:
        x = le(os.path.join(sons, arq)) * 10 ** (g / 20)
        if com_eco: x = eco(x)
        p = int(pos * SR); efeitos[p:p + len(x)] += x[: N - p]
    m = le(trilha)[:N]; m = np.pad(m, (0, N - len(m)))
    g = np.interp(t, *zip(*GANHO))
    for a, b in intervalos:  # -12 dB nas falas, rampas de 0,3 s (de 0,35 s antes até 0,45 s depois)
        g -= 12 * np.clip(np.minimum((t - (a - 0.35)) / 0.3, ((b + 0.45) - t) / 0.3), 0, 1)
    m = m * 10 ** (g / 20)
    # música em -27 dB no trecho alegre (mesmo nível de referência do vídeo 1, ajustado ao tema mais cheio)
    ref = m[int(4 * SR):int(19 * SR)]; m *= 10 ** (-27 / 20) / np.sqrt((ref ** 2).mean())
    m[-int(3.0 * SR):] *= np.linspace(1, 0, int(3.0 * SR)) ** 1.5  # fade de saída no quadro congelado
    mix = vozes + efeitos + m
    tmp = saida + ".wav"
    wavfile.write(tmp, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    for nome, x in (("voz", vozes), ("musica", m)):
        print(nome, "RMS por fala:", [round(20 * np.log10(np.sqrt((x[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-12), 1)
                                     for a, b in intervalos])
    # loudnorm em 2 passadas (medir e depois aplicar linear), para chegar de fato a -16 LUFS
    import json
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "loudnorm=I=-16:TP=-1.5:LRA=20:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=20:measured_I={j['input_i']}:measured_TP={j['input_tp']}"
          f":measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", tmp, "-map", "0:v", "-map", "1:a",
                    "-af", ln + ",aresample=44100", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-t", str(DUR), saida], check=True)
    os.remove(tmp)
    print(saida)


if __name__ == "__main__":
    main()
