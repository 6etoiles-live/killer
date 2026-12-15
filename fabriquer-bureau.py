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
GUIDE="""<!--guide-->
<h2>Organiser un Killer au bureau</h2>
<p>Une personne entre les prénoms des collègues et envoie à chacun son lien, par messagerie interne ou par SMS. Chaque lien ouvre une seule cible et une seule mission. La partie se joue entre deux dossiers, à la pause ou à la machine à café.</p>
<h2>Sur une journée ou sur une semaine ?</h2>
<p>Pour un pot de fin d'année, distribue les missions une heure avant : elles se jouent pendant le pot. Pour une équipe qui se voit tous les jours, lance la partie le lundi et annonce le gagnant le vendredi. De 4 à 12 joueurs ici ; au-delà, faites une partie par service.</p>
<h2>Des missions qui passent entre collègues</h2>
<ul><li>Lui faire dire « on se fait un point ».</li><li>Lui faire te prêter son stylo.</li><li>Lui faire avouer combien de mails non lus l'attendent.</li><li>Lui faire écrire son prénom sur un post-it.</li></ul>
<p>Aucune ne demande d'alcool, de contact physique ni de question gênante.</p>
<h2>Trois règles à poser avant</h2>
<ul><li>On joue seulement avec les volontaires : on demande avant d'ajouter un prénom.</li><li>Pas de mission pendant un rendez-vous client ou un entretien.</li><li>Qui veut arrêter le dit à voix haute : celui qui le visait se signale, reçoit son lien (bouton « Donner ma mission ») et la partie continue.</li></ul>
<h2>Et les collègues à distance ?</h2>
<p>Les missions qui font dire quelque chose marchent aussi en visioconférence. Celles qui demandent un objet se jouent les jours de présence.</p>
<!--/guide-->"""
i,j=s.index("<!--guide-->"),s.index("<!--/guide-->")+len("<!--/guide-->"); s=s[:i]+GUIDE+s[j:]
for a,b in R:
    assert a in s,a[:50]; s=s.replace(a,b)
(d/"bureau").mkdir(exist_ok=True); (d/"bureau/index.html").write_text(s); print("bureau/index.html régénéré")
