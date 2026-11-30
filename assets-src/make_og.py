"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
import json
L = json.loads((HERE / "logo-paths.json").read_text())
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Jacquard+24&family=Geist:wght@500;700&family=Geist+Mono&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:radial-gradient(45% 70% at 76% 50%,rgba(255,47,179,.25),transparent 70%),#07060a;color:#f1ebe3;font-family:Geist,sans-serif;position:relative}}
.gato{{position:absolute;right:60px;top:40px;width:560px;height:538px}}
.anel{{position:absolute;right:83px;top:62px;width:514px;height:514px;border-radius:50%;border:4px solid #ff2fb3;box-shadow:0 0 16px #ff2fb3,0 0 50px rgba(255,47,179,.6)}}
.tx{{position:absolute;left:64px;top:44px;width:560px}}
.letra{{width:280px;fill:#f1ebe3}}
h1{{font-family:"Jacquard 24";font-weight:400;font-size:72px;line-height:.95;margin:20px 0 14px;color:#ffd1ef;text-shadow:0 0 6px #ff8fd7,0 0 22px #ff2fb3}}
p{{font-size:28px;color:#c9c1b6;line-height:1.3}}
.selos{{display:flex;gap:12px;margin-top:28px}}
.selo{{font-family:"Geist Mono";font-size:21px;border:1.5px solid rgba(47,243,255,.6);color:#d6fdff;border-radius:999px;padding:9px 18px}}
</style></head><body>
<div class="anel"></div>
<svg class="gato" viewBox="{L['gato_vb']}"><path d="{L['gato_preto']}" fill="#07060a"/><path d="{L['gato_branco']}" fill="#f1ebe3"/></svg>
<div class="tx"><svg class="letra" viewBox="{L['letra_vb']}"><path d="{L['letra']}"/></svg>
<h1>Coven of female artists</h1><p>Usher's Quay, Dublin 8. Walk-ins Monday to Saturday.</p>
<div class="selos"><span class="selo">4.8 on Google</span><span class="selo">Tattoo and piercing</span></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
