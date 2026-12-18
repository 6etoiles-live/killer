#!/usr/bin/env python3
"""Fabrique dans bingo-nouvel-an/ : le PDF de 4 grilles gratuites (A4, 2 pages), l'image de la feuille et l'aperçu de partage.
Les 16 scènes et le style viennent de index.html : le relancer si elles changent."""
import pathlib, subprocess, json, re, random
D=pathlib.Path(__file__).resolve().parent/"bingo-nouvel-an"; CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
P=(D/"index.html").read_text()
S=json.loads(re.search(r"const S=(\[.*?\]);",P).group(1)); REGLE=re.search(r'const REGLE="(.*?)"',P).group(1)
assert len(S)==16
R=random.Random(2027); G=[R.sample(S,16) for _ in range(4)]
POLICES='@font-face{font-family:Bagel;src:url(../BagelFatOne-latin.woff2)}@font-face{font-family:Andika;src:url(../Andika-400-latin.woff2)}'
def grille(o): return f'<div class="pg"><p class="tete"><b>Le bingo du réveillon</b><span>Prénom : ............................</span></p><div class="g">{"".join(f"<div>{s}</div>" for s in o)}</div><p>{REGLE}<br>Grille gratuite des Fausses Pistes, jeux de fête à imprimer.</p></div>'
CSS=POLICES+'''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Andika;color:#1d1d1b;background:#fff}
.feuille{width:210mm;height:296.5mm;padding:12mm;display:flex;flex-direction:column;gap:8mm;break-after:page}.feuille:last-child{break-after:auto}
.pg{flex:1;display:flex;flex-direction:column}.tete{display:flex;align-items:baseline;justify-content:space-between;margin:0 0 2mm;font-size:11pt}.tete b{font:400 21pt/1.1 Bagel;color:#e5007e}
.g{flex:1;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(4,1fr);border:2px solid #0066b3}.g div{border:1px solid #0066b3;display:flex;align-items:center;justify-content:center;text-align:center;padding:1.5mm;font-size:10.5pt;line-height:1.2;text-wrap:balance}
.pg p:last-child{font-size:8.5pt;text-wrap:balance;line-height:1.35;margin:2mm 0 0}.coupe{border-top:1px dashed #888}'''
def page(css,corps): return f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Le bingo du réveillon, 4 grilles gratuites à imprimer</title><style>{css}</style></head><body>{corps}</body></html>'
f=lambda a,b:f'<div class="feuille">{grille(a)}<div class="coupe"></div>{grille(b)}</div>'
ap=page(POLICES+'''*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;background:#1b1446;color:#fff;font-family:Andika;display:grid;grid-template-columns:490px 1fr;gap:44px;padding:48px;align-items:center}
h1{font:400 92px/.95 Bagel;margin:0}h1 b{font-weight:400;color:#ffd83d}p{font-size:33px;line-height:1.3;margin:26px 0 0}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;height:534px;grid-template-rows:repeat(4,1fr)}.g div{background:#fff;color:#1d1d1b;border-radius:12px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:15.5px;line-height:1.15;padding:7px;text-wrap:balance}.g .x{background:#ffd83d}''',
 '<div><h1>Le bingo du <b>réveillon</b></h1><p>Une grille gratuite par invité, sur téléphone ou à imprimer</p></div><div class="g">'+"".join(f'<div{" class=x" if i in (0,5,10,15) else ""}>{s}</div>' for i,s in enumerate(G[0]))+'</div>')
travaux=[("_pdf.html",page(CSS,f(G[0],G[1])+f(G[2],G[3])),[f"--print-to-pdf={D/'bingo-nouvel-an-a-imprimer.pdf'}","--no-pdf-header-footer"]),
 ("_feuille.html",page(CSS,f(G[0],G[1])),["--window-size=794,1123","--force-device-scale-factor=1.5",f"--screenshot={D/'bingo-nouvel-an-a-imprimer.png'}"]),
 ("_apercu.html",ap,["--window-size=1200,630",f"--screenshot={D/'apercu-bingo.png'}"])]
import tempfile
pr=[]
for n,h,a in travaux:
    (D/n).write_text(h)
    pr.append(subprocess.Popen([CH,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files","--virtual-time-budget=4000",f"--user-data-dir={tempfile.mkdtemp()}",*a,(D/n).as_uri()],stderr=subprocess.DEVNULL))
for p in pr:
    try: p.wait(40)
    except subprocess.TimeoutExpired: p.kill()
for n,_,_ in travaux: (D/n).unlink()
for x in ("bingo-nouvel-an-a-imprimer.pdf","bingo-nouvel-an-a-imprimer.png","apercu-bingo.png"): print(x,(D/x).stat().st_size)
