# Título dentro da cena: fica atrás da personagem da frente (máscara do rembg) e na frente do fundo.
import glob, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage
FONTE = sys.argv[1]; W, H = 1080, 1920
def camada():
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    f2 = ImageFont.truetype(FONTE, 100)
    while f2.getbbox("ALZHEIMER")[2] - f2.getbbox("ALZHEIMER")[0] < W + 30: f2 = ImageFont.truetype(FONTE, f2.size + 2)
    f1 = ImageFont.truetype(FONTE, int(f2.size * 0.52))
    b1 = f1.getbbox("A DOR DO"); b2 = f2.getbbox("ALZHEIMER")
    y1 = 250; y2 = y1 + (b1[3] - b1[1]) + 34
    d.text((40 - b1[0], y1 - b1[1]), "A DOR DO", font=f1, fill=255)
    d.text(((W - (b2[2] - b2[0])) // 2 - b2[0], y2 - b2[1]), "ALZHEIMER", font=f2, fill=255)
    a = np.asarray(m, dtype=np.float32) / 255
    # rastro azul para baixo, como na referência
    k = np.zeros(521); k[:260] = np.linspace(0.2, 1, 260); k /= k.sum()
    rastro = ndimage.convolve1d(a, k, axis=0, mode="constant")
    rastro = ndimage.gaussian_filter(rastro, (0, 10)) * 2.2
    brilho = ndimage.gaussian_filter(a, 16)
    letra = ndimage.gaussian_filter(a, 2.2)
    return letra, np.clip(rastro + brilho * 0.8, 0, 1)
letra, azul = camada()
arqs = sorted(glob.glob("q/*.png")); os.makedirs("c", exist_ok=True)
for i, fq in enumerate(arqs):
    t = i / 30
    op = min(1, t / 0.3)
    q = np.asarray(Image.open(fq).convert("RGB"), dtype=np.float32)
    mk = np.asarray(Image.open("m/" + os.path.basename(fq)).convert("L"), dtype=np.float32) / 255
    rot, n = ndimage.label(mk > 0.5)
    if n:
        maior = 1 + np.argmax(ndimage.sum(mk > 0.5, rot, range(1, n + 1)))
        mk = ndimage.gaussian_filter(mk * (rot == maior), 1.2)
    fundo = q.copy()
    aa = (azul * 0.55 * op)[..., None]
    fundo = fundo * (1 - aa) + np.array([70, 110, 255.0]) * aa
    al = (letra * 0.62 * op)[..., None]
    fundo = fundo * (1 - al) + np.array([240, 244, 255.0]) * al
    out = fundo * (1 - mk[..., None]) + q * mk[..., None]
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(f"c/{i+1:03d}.png")
