# Título 3D: letras altas e condensadas, face metálica, profundidade para baixo e para a direita.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
def titulo(texto, fonte, saida, largura=1080, margem=70, prof=22):
    linhas = texto.split("|")
    tam = 600
    while True:
        f = ImageFont.truetype(fonte, tam)
        if max(f.getbbox(l)[2]-f.getbbox(l)[0] for l in linhas) <= largura-2*margem-prof or tam < 60: break
        tam -= 6
    tam = min(tam, 470 if len(linhas)==1 else 330)
    f = ImageFont.truetype(fonte, tam)
    alt = [f.getbbox(l) for l in linhas]
    lh = max(b[3]-b[1] for b in alt); esp = int(lh*0.10)
    H = len(linhas)*lh + (len(linhas)-1)*esp + prof + 80
    img = Image.new("RGBA", (largura, H), (0,0,0,0))
    masc = Image.new("L", (largura, H), 0); d = ImageDraw.Draw(masc)
    y = 30
    for l, b in zip(linhas, alt):
        w = b[2]-b[0]
        d.text(((largura-prof-w)//2 - b[0], y - b[1]), l, font=f, fill=255); y += lh+esp
    # sombra suave
    som = Image.new("RGBA", (largura, H), (0,0,0,0))
    som.paste((0,0,0,170), (prof+10, prof+14), masc.crop((0,0,largura-prof-10,H-prof-14)))
    img = Image.alpha_composite(img, som.filter(ImageFilter.GaussianBlur(14)))
    # profundidade
    for i in range(prof, 0, -1):
        c = int(40 + 70*(1 - i/prof))
        cam = Image.new("RGBA", (largura, H), (0,0,0,0))
        cam.paste((c, c, int(c*1.08), 255), (i, i), masc.crop((0,0,largura-i,H-i)))
        img = Image.alpha_composite(img, cam)
    # face metálica: claro em cima, faixa cinza no meio, claro embaixo
    grad = Image.new("RGBA", (largura, H))
    gp = grad.load()
    pts = [(0,250),(0.30,235),(0.50,150),(0.62,120),(0.80,200),(1,245)]
    for yy in range(H):
        t = min(1,max(0,(yy-30)/(H-prof-110)))
        for (a,va),(b,vb) in zip(pts,pts[1:]):
            if a<=t<=b: v=int(va+(vb-va)*(t-a)/(b-a)); break
        for xx in range(largura): gp[xx,yy]=(v,v,min(255,v+6),255)
    img.paste(grad, (0,0), masc)
    # fio de luz na borda de cima
    borda = masc.filter(ImageFilter.FIND_EDGES)
    img.paste((255,255,255,90), (0,0), borda)
    img.save(saida)
if __name__ == "__main__":
    titulo(sys.argv[1], sys.argv[2], sys.argv[3])
