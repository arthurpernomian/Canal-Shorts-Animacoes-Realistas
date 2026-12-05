#!/usr/bin/env python3
"""Sons nossos de "O cachorro que esperou", sintetizados aqui (sem gravação de ninguém).

- assobio: as 3 notas do Theo (sol, mi, lá, uma oitava acima do tema do piano), com vibrato e sopro.
- bipe: o bipe contínuo do monitor (linha reta), 0 a 3,5 s, cortado seco na transição.
- vush: ruído filtrado que desce, para a transição pelo olho (3,45 a 4,5 s).

Uso: python3 sons.py PASTA_SAIDA   (gera assobio.wav, assobio-fraco.wav, assobio-longe.wav, bipe.wav, vush.wav)
"""
import os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(3)

def env(n, a, r):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na) ** 2; e[n - nr:] = np.linspace(1, 0, nr) ** 2
    return e

def assobio(notas, vel=1.0, trem=0.0):
    """notas: (frequência, duração). Assobio = seno quase puro + um pouco de sopro na mesma faixa."""
    partes = []
    f_ant = notas[0][0] * 0.94
    for f, d in notas:
        d /= vel; n = int(d * SR); t = np.arange(n) / SR
        gl = np.minimum(t / 0.05, 1)  # escorrega para a nota em 50 ms
        fr = (f_ant + (f - f_ant) * gl) * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(t / 0.15, 1))
        fr *= 1 + trem * np.sin(2 * np.pi * 3.1 * t + 1.0)  # fraco: a nota oscila um pouco
        fase = 2 * np.pi * np.cumsum(fr) / SR
        som = np.sin(fase) + 0.04 * np.sin(2 * fase)
        sopro = sosfilt(butter(2, [f * 0.8, f * 1.25], "bandpass", fs=SR, output="sos"), rng.normal(0, 1, n))
        som = som + 0.25 * sopro / (np.abs(sopro).max() + 1e-9)
        partes.append(som * env(n, 0.04, 0.08)); partes.append(np.zeros(int(0.05 * SR / vel))); f_ant = f
    x = np.concatenate(partes)
    return x / np.abs(x).max()

def salva(nome, x, ganho_db):
    x = x / (np.abs(x).max() + 1e-9) * 10 ** (ganho_db / 20)
    wavfile.write(nome, SR, (x * 32767).astype(np.int16))

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    TRES = [(1568.0, 0.26), (1318.5, 0.26), (1760.0, 0.55)]
    salva(f"{out}/assobio.wav", assobio(TRES), -6)
    salva(f"{out}/assobio-fraco.wav", assobio(TRES, vel=0.8, trem=0.006), -14)
    salva(f"{out}/assobio-longe.wav", assobio(TRES, vel=0.9), -8)  # o eco vai na mixagem

    # bipe contínuo do monitor: 3,5 s, entra suave em 0,3 s e corta seco (5 ms)
    n = int(3.5 * SR); t = np.arange(n) / SR
    b = np.sin(2 * np.pi * 960 * t) + 0.15 * np.sin(2 * np.pi * 1920 * t)
    b *= np.minimum(t / 0.3, 1) * np.minimum((3.5 - t) / 0.005, 1)
    salva(f"{out}/bipe.wav", b, -20)

    # vush: ruído rosado filtrado, o filtro desce de 4 kHz para 300 Hz em 1 s; sobe e some
    n = int(1.05 * SR); t = np.arange(n) / SR
    ruido = np.cumsum(rng.normal(0, 1, n)); ruido -= np.convolve(ruido, np.ones(200) / 200, "same")
    v = np.zeros(n); bloco = 1024
    for i in range(0, n, bloco):
        fc = 4000 * (300 / 4000) ** (i / n)
        sos = butter(2, [fc * 0.6, fc * 1.6], "bandpass", fs=SR, output="sos")
        v[i:i + bloco] = sosfilt(sos, ruido[max(0, i - 4096):i + bloco])[-len(v[i:i + bloco]):]
    e = np.interp(t, [0, 0.2, 0.35, 1.05], [0, 1, 0.8, 0]) ** 1.5
    salva(f"{out}/vush.wav", v * e, -10)
    print("ok:", sorted(os.listdir(out)))

if __name__ == "__main__":
    main()
