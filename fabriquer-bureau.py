#!/usr/bin/env python3
"""Régénère bureau/index.html depuis index.html. À relancer après CHAQUE modification de index.html."""
import pathlib
d=pathlib.Path(__file__).parent; s=(d/"index.html").read_text()
R=[('<html lang="fr">','<html lang="fr" data-lieu="bureau">'),
 ('<title>Le Killer : le jeu des missions secrètes, gratuit sur téléphone</title>','<title>Killer de bureau gratuit : le jeu des missions secrètes entre collègues</title>'),
 ('content="Entre les prénoms, envoie à chacun sa mission secrète, et la partie commence. Jeu du Killer gratuit pour Noël, le réveillon ou un anniversaire, sans application à installer."','content="Le jeu du Killer pour le pot de fin d\'année ou la semaine avant les fêtes : entre les prénoms des collègues, chacun reçoit sa mission secrète sur son téléphone. Gratuit, sans application."'),
 ('<link rel="canonical" href="https://6etoiles-live.github.io/killer/">','<link rel="canonical" href="https://6etoiles-live.github.io/killer/bureau/">'),
 ('<meta property="og:url" content="https://6etoiles-live.github.io/killer/">','<meta property="og:url" content="https://6etoiles-live.github.io/killer/bureau/">'),
 ('src:url(','src:url(../'),('href="marque.svg"','href="../marque.svg"')]
for a,b in R:
    assert a in s,a[:50]; s=s.replace(a,b)
(d/"bureau").mkdir(exist_ok=True); (d/"bureau/index.html").write_text(s); print("bureau/index.html régénéré")
