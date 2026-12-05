# Título 2D dentro da cena 1: transparente, some ao longo da cena (opacidade 1 -> 0 em 1,5 s).
# Uso: rode na pasta que tem q/001.png... (os 45 quadros da cena 1, 1080x1920, 30 fps):
#   python3 ferramentas/titulo_2d.py bloco|bloco-espalhado|script-alzheimer|script-esperar|script-branco|script-vermelho PASTA_SAIDA
# O título fica acima da cabeça da avó (y de 48 a 380), na frente do fundo e da Lia, e nunca é tapado.
import glob, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
W, H = 1080, 1920
FONTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontes")
estilo, saida = sys.argv[1], sys.argv[2]
def bloco(m, d, partes):
    for txt, f, x, y in partes:
        b = f.getbbox(txt); d.text((x - b[0], y - b[1]), txt, font=f, fill=255)
m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
if estilo.startswith("bloco"):
    fz = ImageFont.truetype(os.path.join(FONTES, "Unbounded-Black.ttf"), 100)
    larg = 1080 - 60 - 250 - 30
    while fz.getbbox("ALZHEIMER")[2] - fz.getbbox("ALZHEIMER")[0] < larg: fz = ImageFont.truetype(os.path.join(FONTES, "Unbounded-Black.ttf"), fz.size + 1)
    fd = ImageFont.truetype(os.path.join(FONTES, "Unbounded-Black.ttf"), int(fz.size * 0.85))
    hz = fz.getbbox("ALZHEIMER")[3] - fz.getbbox("ALZHEIMER")[1]
    hd = fd.getbbox("DOR DO")[3] - fd.getbbox("DOR DO")[1]
    y0 = 90; alt = hd + 26 + hz
    fa = ImageFont.truetype(os.path.join(FONTES, "Unbounded-Black.ttf"), 100)
    while fa.getbbox("A")[3] - fa.getbbox("A")[1] < alt: fa = ImageFont.truetype(os.path.join(FONTES, "Unbounded-Black.ttf"), fa.size + 2)
    la = fa.getbbox("A")[2] - fa.getbbox("A")[0]
    x1 = 30 + la + 30
    bloco(m, d, [("A", fa, 30, y0), ("DOR DO", fd, x1, y0), ("ALZHEIMER", fz, x1, y0 + hd + 26)])
    cor = np.array([255, 255, 255.0]); opa = 0.78
elif estilo == "script-alzheimer":
    # só "alzheimer", cursiva branca, no fundo: na parede acima das cabeças (y até 290), sem tocar nas personagens
    F = os.path.join(FONTES, "PinyonScript-Regular.ttf")
    fz = ImageFont.truetype(F, 100)
    while fz.getbbox("alzheimer")[2] - fz.getbbox("alzheimer")[0] < 800: fz = ImageFont.truetype(F, fz.size + 2)
    b = fz.getbbox("alzheimer")
    bloco(m, d, [("alzheimer", fz, (W - (b[2] - b[0])) // 2, 285 - (b[3] - b[1]))])
    cor = np.array([255, 255, 255.0]); opa = 0.5
elif estilo == "script-esperar":
    # vídeo 3 ("O cachorro que esperou"): "vou te esperar", mesma cursiva branca, na parede do hospital
    F = os.path.join(FONTES, "PinyonScript-Regular.ttf"); txt = "vou te esperar"
    fz = ImageFont.truetype(F, 100)
    while fz.getbbox(txt)[2] - fz.getbbox(txt)[0] < 860: fz = ImageFont.truetype(F, fz.size + 2)
    b = fz.getbbox(txt)
    bloco(m, d, [(txt, fz, (W - (b[2] - b[0])) // 2, 330 - (b[3] - b[1]))])
    cor = np.array([255, 255, 255.0]); opa = 0.6
else:  # script, como o "Love Me"
    F = os.path.join(FONTES, "PinyonScript-Regular.ttf")
    fz = ImageFont.truetype(F, 100)
    while fz.getbbox("alzheimer")[2] - fz.getbbox("alzheimer")[0] < 590: fz = ImageFont.truetype(F, fz.size + 2)
    fa = ImageFont.truetype(F, int(fz.size * 2.2))
    ba = fa.getbbox("A")
    x1 = 40 + (ba[2] - ba[0]) - 30
    bloco(m, d, [("A", fa, 40, 50), ("dor do", fz, x1 + 40, 70), ("alzheimer", fz, x1, 70 + int(fz.size * 0.6))])
    cor = np.array([255, 255, 255.0]) if estilo == "script-branco" else np.array([232, 48, 36.0])
    opa = 0.85 if estilo == "script-branco" else 0.95
a = np.asarray(m, dtype=np.float32) / 255
if estilo.startswith("script"):
    a = np.clip(ndimage.grey_dilation(a, size=(5, 5)), 0, 1)  # traço mais grosso, como a referência
ys, xs = np.nonzero(a > 0.1); print(estilo, "caixa x", xs.min(), xs.max(), "y", ys.min(), ys.max())
if estilo == "bloco-espalhado":
    # efeito espalhado da referência: letra borrada + rastro escorrendo para baixo, em branco
    nucleo = ndimage.gaussian_filter(a, 2.5)
    borrao = ndimage.gaussian_filter(a, (5, 9))
    k = np.zeros(2 * 300 + 1); k[301:] = np.linspace(1, 0.05, 300) ** 2; k /= k.sum()
    rastro = ndimage.convolve1d(a, k, axis=0, mode="constant")
    rastro = ndimage.gaussian_filter(rastro, (4, 2.5)) * 2.6
    letra = np.clip(nucleo * 0.75 + borrao * 0.5, 0, 1)
    brilho = np.clip(rastro, 0, 1)
else:
    letra = ndimage.gaussian_filter(a, 1.6)
    brilho = ndimage.gaussian_filter(a, 14)
arqs = sorted(glob.glob("q/*.png")); os.makedirs(saida, exist_ok=True); n = len(arqs)
for i, fq in enumerate(arqs):
    s = 1 - i / (n - 1); op = s * s * (3 - 2 * s)  # some suave até zero no último quadro
    q = np.asarray(Image.open(fq).convert("RGB"), dtype=np.float32)
    g = (brilho * (0.6 if estilo == "bloco-espalhado" else 0.35) * op)[..., None]
    out = q * (1 - g) + cor * g
    al = (letra * opa * op)[..., None]
    out = out * (1 - al) + cor * al
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(f"{saida}/{i+1:03d}.png")
