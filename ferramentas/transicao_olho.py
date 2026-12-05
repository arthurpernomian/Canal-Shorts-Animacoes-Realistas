"""Transição "pelo olho" (medida no trecho de referência que o usuário mandou em 05/12/2026).

O que foi medido, quadro a quadro (12 qps):
  1. O plano do presente recua muito rápido, com borrão de movimento: cerca de 0,25 s.
  2. Corte seco para um olho em close extremo, quente e estourado de luz, borrado.
  3. A câmera sai do olho para trás, rápido no começo e devagar no fim, até o rosto
     e o plano aberto da lembrança: cerca de 0,75 s. A luz dourada vai baixando.

Uso:
  python3 ferramentas/transicao_olho.py DE.jpg PARA.jpg X Y SAIDA.mp4 [--antes 1.0] [--depois 1.5]
  X Y = o centro da pupila na imagem PARA, em pixels da imagem original.
Sai em 1080 x 1920, 30 qps, sem som.
"""
import argparse
import subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30


def cobrir(im):
    """Redimensiona e corta para 1080 x 1920 (como o montar.py)."""
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H)), s, x, y


def zoom(im, escala, cx, cy):
    """Recorte de im com zoom 'escala' centrado em (cx, cy), saída W x H.
    Com escala < 1, o resto da tela é preenchido com a própria imagem ampliada e borrada."""
    if escala >= 1:
        w, h = W / escala, H / escala
        x0 = min(max(cx - w / 2, 0), W - w)
        y0 = min(max(cy - h / 2, 0), H - h)
        return im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.BICUBIC)
    fundo = zoom(im, 1.4, cx, cy).filter(ImageFilter.GaussianBlur(30))
    peq = im.resize((round(W * escala), round(H * escala)), Image.BICUBIC)
    fundo.paste(peq, ((W - peq.width) // 2, (H - peq.height) // 2))
    return fundo


def borrao(im, e0, e1, cx, cy, n=6):
    """Borrão de movimento: média de n zooms entre e0 e e1."""
    acc = np.zeros((H, W, 3), np.float32)
    for k in range(n):
        e = e0 + (e1 - e0) * k / max(n - 1, 1)
        acc += np.asarray(zoom(im, e, cx, cy), np.float32)
    return Image.fromarray((acc / n).astype(np.uint8))


def dourado(im, forca):
    """Luz quente estourada (o 'brilho de lembrança'), forca de 0 a 1."""
    if forca <= 0:
        return im
    a = np.asarray(im, np.float32)
    quente = a * np.array([1.25, 1.05, 0.75]) + 40
    brilho = np.asarray(im.filter(ImageFilter.GaussianBlur(25)), np.float32) * 1.4
    mix = a * (1 - forca) + (0.6 * quente + 0.4 * brilho) * forca
    return Image.fromarray(np.clip(mix, 0, 255).astype(np.uint8))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("de"); p.add_argument("para")
    p.add_argument("x", type=float); p.add_argument("y", type=float)
    p.add_argument("saida")
    p.add_argument("--antes", type=float, default=1.0, help="segundos do plano DE antes do recuo")
    p.add_argument("--depois", type=float, default=1.5, help="segundos do plano PARA depois da saída do olho")
    a = p.parse_args()

    de, *_ = cobrir(Image.open(a.de).convert("RGB"))
    para, s, ox, oy = cobrir(Image.open(a.para).convert("RGB"))
    ex, ey = a.x * s - ox, a.y * s - oy  # o olho nas coordenadas 1080 x 1920

    quadros = []
    # 0. O plano do presente, com a aproximação lenta de sempre.
    n0 = round(a.antes * FPS)
    for i in range(n0):
        quadros.append(zoom(de, 1.0 + 0.04 * i / max(n0, 1), W / 2, H / 2))
    # 1. Recuo rápido com borrão (0,25 s).
    n1 = round(0.25 * FPS)
    for i in range(n1):
        e0 = 1.04 - 0.45 * (i / n1) ** 2
        e1 = 1.04 - 0.45 * ((i + 1) / n1) ** 2
        quadros.append(borrao(de, e0, e1, W / 2, H / 2))
    # 2. Saída do olho (0,75 s): de 7x para 1x, curva que desacelera, luz dourada baixando.
    n2 = round(0.75 * FPS)
    for i in range(n2):
        t0, t1 = i / n2, (i + 1) / n2
        f = lambda t: 1 + 6 * (1 - t) ** 3
        cx = ex + (W / 2 - ex) * t1  # o centro vai do olho para o meio da tela
        cy = ey + (H / 2 - ey) * t1
        q = borrao(para, f(t0), f(t1), cx, cy, n=6 if i < n2 * 0.6 else 2)
        quadros.append(dourado(q, 0.8 * (1 - t1) ** 1.5))
    # 3. A lembrança segue (no vídeo de verdade, aqui entra o clipe animado).
    for _ in range(round(a.depois * FPS)):
        quadros.append(para)

    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
           "-pix_fmt", "yuv420p", "-crf", "18", a.saida]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for q in quadros:
        pr.stdin.write(np.asarray(q.convert("RGB"), np.uint8).tobytes())
    pr.stdin.close(); pr.wait()
    print(f"{a.saida}: {len(quadros)} quadros, {len(quadros) / FPS:.2f} s")


if __name__ == "__main__":
    main()
