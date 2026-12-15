#!/usr/bin/env python3
"""Fabrique galette-des-rois/couronne-des-rois-a-colorier.pdf (A4, 1 page) et son aperçu PNG."""
import pathlib, subprocess, math
D=pathlib.Path(__file__).parent/"galette-des-rois"; CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
N="#1d1d1b"
def etoile(x,y,r):
    p=" ".join(f"{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.2f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.2f}" for k in range(10))
    return f'<polygon points="{p}"/>'
def losange(x,y): return f'<path d="M{x} {y-6.5}l6.5 6.5-6.5 6.5-6.5-6.5z"/><path d="M{x} {y-3}l3 3-3 3-3-3z"/>'
def bande(k):
    g="".join([f'<circle cx="28" cy="15" r="4.4"/>',etoile(85,17,6),'<circle cx="142" cy="15" r="4.4"/>'])
    m="".join(etoile(x,38,5.5) if i%2==0 else losange(x,37.5) for i,x in enumerate(range(13,165,24)))
    t='' if k==4 else f'<rect x="170" y="27" width="10" height="27" fill="#ddd"/><text x="175" y="40.5" font-size="3.6" text-anchor="middle" fill="{N}" stroke="none" transform="rotate(90 175 40.5)">coller</text>'
    return f'''<svg viewBox="-1 -1 182 57" width="182mm" height="57mm"><g fill="#fff" stroke="{N}" stroke-width=".9" stroke-linejoin="round">{t}
<polygon points="0,54 0,27 28,5 57,27 85,5 113,27 142,5 170,27 170,54"/><path d="M0 29h170M0 46h170" fill="none"/>{g}{m}</g>
<text x="167" y="51.6" font-size="3.4" text-anchor="end" fill="{N}">bande {k} sur 4</text></svg>'''
H=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Couronne des rois à imprimer et à colorier</title><style>
@font-face{{font-family:Bagel;src:url(../BagelFatOne-latin.woff2)}}@font-face{{font-family:Andika;src:url(../Andika-400-latin.woff2)}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;width:210mm;height:297mm;padding:12mm 14mm;font:10.5pt/1.35 Andika;color:{N}}}
h1{{font:400 21pt/1 Bagel;margin:0 0 2mm}}p{{margin:0 0 4mm}}svg{{display:block;margin:0 0 2.5mm}}footer{{font-size:9pt}}</style></head><body>
<h1>La couronne des rois à colorier</h1><p>Colorie, découpe les quatre bandes et colle-les bout à bout sur les languettes grises. Fais le tour de la tête, coupe ce qui dépasse et ferme avec du ruban adhésif.</p>
{"".join(bande(k) for k in (1,2,3,4))}<footer>Couronne gratuite des Fausses Pistes, jeux de fête à imprimer. Usage privé et en classe.</footer></body></html>'''
src=D/"_source.html"; src.write_text(H)
pdf=D/"couronne-des-rois-a-colorier.pdf"
subprocess.run([CH,"--headless=new","--disable-gpu","--no-pdf-header-footer","--allow-file-access-from-files","--virtual-time-budget=4000",f"--print-to-pdf={pdf}","file://"+str(src.resolve())],stderr=subprocess.DEVNULL,check=True)
subprocess.run([CH,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files","--virtual-time-budget=4000","--window-size=794,1123","--force-device-scale-factor=1.5",f"--screenshot={D/'couronne-des-rois-a-imprimer.png'}","file://"+str(src.resolve())],stderr=subprocess.DEVNULL,check=True)
src.unlink(); print(pdf.stat().st_size, "octets")
