"""Gera ../index.html, sphynx.svg (sprite do logo), favicon.svg, robots.txt e sitemap.xml.
Uso: python3 assets-src/build.py   (rodar dentro de site/)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://sphynxtattoodublin.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia
FERBZ_URL = "https://ferbztattoo.vercel.app/"  # site da Ferbz (residente), linkado na carta dela

# Logo oficial redesenhado em vetor (logo_trace.py, a partir do PNG do sphynxtattoo.com)
L = json.loads((HERE / "logo-paths.json").read_text())
SPRITE = (f'<svg xmlns="http://www.w3.org/2000/svg">'
  f'<symbol id="gato" viewBox="{L["gato_vb"]}"><path d="{L["gato_preto"]}" style="fill:var(--gp,#000)"/><path d="{L["gato_branco"]}" style="fill:var(--gb,#fff)"/></symbol>'
  f'<symbol id="gato-b" viewBox="{L["gato_vb"]}"><path d="{L["gato_branco"]}"/></symbol>'
  f'<symbol id="letra" viewBox="{L["letra_vb"]}"><path d="{L["letra"]}"/></symbol>'
  f'</svg>')
(SITE_DIR / "sphynx.svg").write_text(SPRITE, encoding="utf-8")
lw, lh = L["letra_vb"].split()[2:]
LETRA = f'<svg class="letra" viewBox="{L["letra_vb"]}" role="img" aria-label="Sphynx Tattoo"><use href="sphynx.svg#letra"/></svg>'
# favicon: o gato em branco sobre o círculo preto
FAV = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{L["gato_vb"]}"><circle cx="500" cy="560" r="400" fill="#000"/>'
       f'<path d="{L["gato_branco"]}" fill="#fff"/></svg>')
I = {
 "LETRA": LETRA,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
 "GATO_VB": L["gato_vb"],
 "FERBZ_URL": FERBZ_URL,
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(FAV, encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB | sphynx.svg", (SITE_DIR / "sphynx.svg").stat().st_size // 1024, "KB")
