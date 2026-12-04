#!/usr/bin/env python3
"""Monta um vídeo a partir do plano de cenas.

Uso: python3 ferramentas/montar.py PASTA_DO_VIDEO SAIDA.mp4 [PASTA_DE_CLIPES ...] [--sem-legenda]

- Lê a tabela "## 2. As cenas" de PASTA_DO_VIDEO/plano-de-cenas.md (número, tempo, fala).
- Para cada cena, usa o primeiro clipe cena-NN.mp4 achado nas pastas de clipes, na ordem dada.
  Sem clipe, usa imagens/cena-NN.jpg com aproximação lenta (rascunho).
- Põe a legenda da fala e junta tudo em 1080x1920, 30 fps, sem som.
"""
import re, subprocess, sys, os, tempfile

FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FPS = 30

def cenas(plano):
    t = open(plano, encoding="utf-8").read().split("## 2. As cenas")[1].split("## 3.")[0]
    out = []
    for l in t.splitlines():
        m = re.match(r"\| (\d+) \| ([\d,]+)–([\d,]+) \| (.*?) \| (.*?) \|", l)
        if m:
            n, a, b, _, fala = m.groups()
            fala = "" if fala.startswith("(") else re.sub(r"^[^:]*: ", "", fala)
            out.append((int(n), float(a.replace(",", ".")), float(b.replace(",", ".")), fala.strip()))
    return out

def quebra(txt, largura=22):
    linhas, atual = [], ""
    for p in txt.split():
        if len(atual) + len(p) + 1 > largura and atual:
            linhas.append(atual); atual = p
        else:
            atual = (atual + " " + p).strip()
    return "\n".join(linhas + [atual])

def main():
    args = [a for a in sys.argv[1:] if a != "--sem-legenda"]
    legenda = "--sem-legenda" not in sys.argv
    pasta, saida, clipes = args[0], args[1], args[2:]
    tmp = tempfile.mkdtemp()
    partes = []
    for n, a, b, fala in cenas(os.path.join(pasta, "plano-de-cenas.md")):
        d = round(b - a, 3); q = round(d * FPS)
        clipe = next((os.path.join(c, f"cena-{n:02d}.mp4") for c in clipes
                      if os.path.exists(os.path.join(c, f"cena-{n:02d}.mp4"))), None)
        if clipe:
            # o clipe é mais longo que a cena: acelera até 1,5x para o gesto caber no tempo da cena
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                        "-of", "csv=p=0", clipe], capture_output=True, text=True).stdout)
            vel = max(1.0, min(1.5, dur / d))
            ent = ["-i", clipe]
            vf = f"setpts=PTS/{vel},fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
        else:
            ent = ["-loop", "1", "-i", os.path.join(pasta, "imagens", f"cena-{n:02d}.jpg")]
            vf = (f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,"
                  f"zoompan=z='1+0.06*on/{q}':x='iw/2-(iw/zoom/2)':y='ih*0.4-(ih/zoom*0.4)'"
                  f":d=1:s=1080x1920:fps={FPS}")
        if fala and legenda:
            tf = os.path.join(tmp, f"{n}.txt")
            open(tf, "w", encoding="utf-8").write(quebra(fala))
            vf += (f",drawtext=fontfile={FONTE}:textfile={tf}:fontsize=58:fontcolor=white"
                   f":borderw=5:bordercolor=black@0.85:line_spacing=10:x=(w-text_w)/2:y=h*0.64")
        p = os.path.join(tmp, f"{n:02d}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-t", str(d), "-an", "-vf", vf,
                        "-frames:v", str(q), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", p], check=True)
        partes.append(p)
    lista = os.path.join(tmp, "lista.txt")
    open(lista, "w").write("".join(f"file '{p}'\n" for p in partes))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", saida], check=True)
    print(saida, len(partes), "cenas")

if __name__ == "__main__":
    main()
