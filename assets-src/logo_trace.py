"""Redesenha o logo da Sphynx em vetor a partir do PNG oficial (sphynxtattoo.com, 2048 px).
Gera logo-paths.json com: preto do gato, branco do gato, letreiro 'Sphynx tattoo' e o olho (para animar)."""
import json, pathlib, numpy as np, potrace
from PIL import Image, ImageFilter
HERE = pathlib.Path(__file__).resolve().parent
im = Image.open(HERE / "src/logo-sphynx.png").convert("RGBA")
a = np.array(im).astype(int)
alpha = a[..., 3] > 128
alpha = alpha | ((a[..., 3] > 30) & ((a[..., 0] - np.maximum(a[..., 1], a[..., 2])) > 50))
lum = (a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11)
vermelho = (a[..., 0] - np.maximum(a[..., 1], a[..., 2])) > 50   # sombra rosada da orelha conta como branco
preto = alpha & (lum < 110) & ~vermelho
branco = alpha & ((lum >= 110) | vermelho)
H, W = preto.shape
# gato = pedaço conectado que contém o centro da cabeça; letreiro = o resto
from PIL import ImageDraw
m = Image.fromarray((alpha * 255).astype("uint8")).filter(ImageFilter.MaxFilter(3))
ImageDraw.floodfill(m, (W // 2, int(H * .72)), 128)
GATO = np.array(m) == 128

def trace(mask, ox=0, oy=0, k=1.0, turd=8):
    bm = potrace.Bitmap(~mask)
    path = bm.trace(turdsize=turd, alphamax=1.0, opticurve=True, opttolerance=0.6)
    f = lambda v: ("%.1f" % v).rstrip("0").rstrip(".")
    out = []
    for c in path:
        st = c.start_point; s = f"M{f((st.x-ox)*k)} {f((st.y-oy)*k)}"
        for seg in c.segments:
            if seg.is_corner:
                s += f"L{f((seg.c.x-ox)*k)} {f((seg.c.y-oy)*k)}L{f((seg.end_point.x-ox)*k)} {f((seg.end_point.y-oy)*k)}"
            else:
                s += f"C{f((seg.c1.x-ox)*k)} {f((seg.c1.y-oy)*k)} {f((seg.c2.x-ox)*k)} {f((seg.c2.y-oy)*k)} {f((seg.end_point.x-ox)*k)} {f((seg.end_point.y-oy)*k)}"
        out.append(s + "Z")
    return "".join(out)

def bbox(m):
    ys, xs = np.where(m); return xs.min(), ys.min(), xs.max(), ys.max()

gato_p = preto & GATO
gato_b = branco & GATO
letra = alpha & ~GATO
# o preto do gato um pouco engordado, para não ficar fresta entre preto e branco
gp = np.array(Image.fromarray((gato_p * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5))) > 128
x0, y0, x1, y1 = bbox(gato_p | gato_b)
k = 1000 / (x1 - x0)  # gato com 1000 de largura no viewBox
res = {
 "gato_vb": f"0 0 1000 {round((y1-y0)*k)}",
 "gato_preto": trace(gp, x0, y0, k), "gato_branco": trace(gato_b, x0, y0, k),
}
lx0, ly0, lx1, ly1 = bbox(letra)
kl = 1000 / (lx1 - lx0)
res["letra_vb"] = f"0 0 1000 {round((ly1-ly0)*kl)}"
res["letra"] = trace(letra, lx0, ly0, kl, turd=4)
# conjunto completo (letreiro + gato) num viewBox só
fx0, fy0, fx1, fy1 = bbox(alpha)
kf = 1000 / (fx1 - fx0)
gpf = gp.copy(); 
res["full_vb"] = f"0 0 1000 {round((fy1-fy0)*kf)}"
res["full_preto"] = trace(gpf | letra, fx0, fy0, kf); res["full_branco"] = trace(gato_b, fx0, fy0, kf)
(HERE / "logo-paths.json").write_text(json.dumps(res))
print({k: len(v) for k, v in res.items()})
prev = f'''<body style="margin:0;display:flex;gap:30px;padding:30px;background:#c22">
<svg viewBox="{res['full_vb']}" width="420"><path d="{res['full_preto']}" fill="#000"/><path d="{res['full_branco']}" fill="#fff"/></svg>
<svg viewBox="{res['gato_vb']}" width="420" style="background:#111"><path d="{res['gato_preto']}" fill="#000"/><path d="{res['gato_branco']}" fill="#fff"/></svg>
<img src="src/logo-sphynx.png" width="420"></body>'''
(HERE / "logo-preview.html").write_text(prev)
