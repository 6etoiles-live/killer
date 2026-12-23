#!/usr/bin/env python3
"""PDF vendu « Couronnes des rois avec les prénoms » (essai E17, 23/12/2026) : guide + 6 modèles à colorier + 6 en couleur, A4 et US Letter.
Sortie : ../produits/pdf/couronnes-prenoms.pdf et -letter.pdf. Les dessins viennent de couronnes-tilleul/couronnes.js."""
import pathlib, subprocess
D=pathlib.Path(__file__).resolve().parent; T=D/"couronnes-tilleul"; OUT=D.parent/"produits/pdf"; CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
URL="https://6etoiles-live.github.io/killer/couronnes-tilleul/"
def html(fmt):
    return f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Couronnes des rois avec les prénoms</title><style>
@font-face{{font-family:Bagel;src:url(../BagelFatOne-latin.woff2)}}@font-face{{font-family:Andika;src:url(../Andika-400-latin.woff2);font-weight:400}}@font-face{{font-family:Andika;src:url(../Andika-700-latin.woff2);font-weight:700}}
@page{{size:{fmt};margin:11mm 13mm}}*{{box-sizing:border-box}}body{{margin:0;font:12pt/1.45 Andika;color:#1d1d1b;-webkit-print-color-adjust:exact}}
h1{{font:400 33pt/1.02 Bagel;margin:0 0 3mm;color:#e5007e}}h1 span{{color:#0070c0}}h2{{font:400 17pt/1.1 Bagel;margin:6mm 0 1.500mm;color:#0070c0}}p{{margin:0 0 2.500mm}}ol,ul{{margin:0;padding-left:6mm}}li{{margin-bottom:1.500mm}}
.lien{{display:block;border:.7mm solid #e5007e;border-radius:4mm;padding:4mm 5mm;margin:4mm 0;font-size:12pt}}.lien a{{font-weight:700;font-size:13pt;color:#0066b3;overflow-wrap:anywhere}}
.guide,.feuille{{width:182mm;break-after:page}}.feuille:last-child{{break-after:auto}}.mode{{font-size:10.5pt;line-height:1.3;margin:0 0 2mm}}.mode b{{font-size:12pt}}.bande{{margin-bottom:2mm;break-inside:avoid}}.bande svg{{display:block}}.guide .bande svg{{width:150mm;height:auto}}
footer{{font-size:9.5pt;margin-top:5mm}}</style></head><body><section class="guide"><h1>Les couronnes des rois<br><span>avec les prénoms</span></h1>
<p>Une couronne par enfant, son prénom en grandes lettres à colorier. Pour toute la classe, ou pour la tablée du dimanche.</p>
<div class="lien">Pour imprimer les prénoms, ouvrez cette adresse sur un ordinateur ou un téléphone, tapez la liste, imprimez :<br><a href="{URL}">{URL}</a></div><div id="ex"></div>
<h2>Comment faire</h2><ol><li>Tapez un prénom par ligne, 40 au plus. Choisissez un modèle, ou les six à tour de rôle.</li><li>Imprimez à 100 % (« taille réelle »). Une feuille par enfant, sur papier ordinaire ou un peu épais.</li><li>L'enfant colorie. On découpe les quatre bandes et on les colle bout à bout sur les languettes grises.</li><li>On fait le tour de la tête, on coupe ce qui dépasse et on ferme avec de la colle ou du ruban adhésif. Pour une petite tête, trois bandes suffisent souvent.</li></ol>
<h2>Sans Internet</h2><p>Les pages suivantes portent les six modèles sans prénom, à écrire à la main : six feuilles à colorier, puis les six mêmes déjà en couleur. Photocopiez-les autant que vous voulez.</p>
<footer>Les prénoms restent dans votre navigateur, rien ne nous est envoyé. Pour votre famille ou pour votre classe, sans revente ni partage du fichier. Les Fausses Pistes, jeux de fête à imprimer.</footer></section>
<script src="couronnes.js"></script><script>Promise.all([document.fonts.load("20px Bagel"),document.fonts.load("20px Andika")]).then(()=>{{document.getElementById("ex").append(bande(0,1,"Maëlle",true));
for(const c of [false,true])MODELES.forEach((m,i)=>document.body.append(feuille4(i,"",c,"Modèle "+m.nom+".")))}})</script></body></html>'''
for fmt,suf in (("A4",""),("Letter","-letter")):
    s=T/f"_pdf{suf}.html"; s.write_text(html(fmt)); pdf=OUT/f"couronnes-prenoms{suf}.pdf"
    subprocess.run([CH,"--headless=new","--disable-gpu","--no-pdf-header-footer","--allow-file-access-from-files","--virtual-time-budget=6000",f"--print-to-pdf={pdf}",s.as_uri()],stderr=subprocess.DEVNULL,check=True,timeout=60)
    s.unlink(); print(pdf.name,pdf.stat().st_size)
