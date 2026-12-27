# -*- coding: utf-8 -*-
"""Étape 1.7 : la boucle for, dans la boucle ou après ? Le texte est celui de scripts/py-boucle-for.md."""
from tuto import (Tuto, affiche, colonne, console, demarque, ecrire, editeur, efface, fleche, hl, indente, marque, tape,
                  trait, variables, vaut, vide)

T = TUTO = Tuto("py-boucle-for", "La boucle for : dedans, ou après ?", lent=True)

T.section("Le problème")
T.dit("Awa économise pour son transport. Mille francs la première semaine, deux mille la deuxième, trois mille la troisième. "
      "Combien a-t-elle à la fin ?",
      colonne("s1", 260, 520, 170, 100, "1 000 F", "semaine 1", a=0.26),
      colonne("s2", 540, 520, 170, 200, "2 000 F", "semaine 2", a=0.45),
      colonne("s3", 820, 520, 170, 300, "3 000 F", "semaine 3", a=0.6),
      ecrire("q", 400, 590, "Combien à la fin ?", "rouge", 46, gras=True, a=0.82))
T.dit("On peut écrire une ligne par semaine. Mais regarde : ces lignes se ressemblent toutes, seul un nombre change. "
      "Et pour une année entière, il en faudrait cinquante-deux.",
      efface(), editeur("P", 60, 110, 620, 5, "sans boucle", a=0.0),
      tape("P", 1, "total = 0", a=0.03, d=0.5), tape("P", 2, "total = total + 1", a=0.1, d=0.6),
      tape("P", 3, "total = total + 2", a=0.17, d=0.6), tape("P", 4, "total = total + 3", a=0.24, d=0.6),
      tape("P", 5, "print(total)", a=0.31, d=0.5),
      *[marque("P", n, 16, 17, "rouge", a=0.55) for n in (2, 3, 4)],
      ecrire("u", 720, 250, "en milliers de francs", "bleu", 32, a=0.4),
      ecrire("c", 60, 530, "Pour un an : 52 lignes presque pareilles.", "rouge", 42, gras=True, a=0.72))

T.section("La boucle for")
T.dit("Quand seul un nombre change, on utilise une boucle. Pour i dans l'intervalle de un à quatre, quatre non compris : "
      "ajoute i au total.",
      efface(), editeur("P", 40, 100, 660, 4, a=0.0), tape("P", 1, "total = 0", a=0.1, d=0.7),
      tape("P", 2, "for i in range(1, 4):", a=0.35, d=2.2), tape("P", 3, "    total = total + i", a=0.72, d=1.6),
      tape("P", 4, "print(total)", a=0.93, d=0.9), apres=1.6)
T.dit("Ces quatre espaces sont importants. Ils disent à Python : cette ligne fait partie de la boucle. "
      "La ligne print, elle, n'est pas décalée. Elle est après la boucle.",
      marque("P", 3, 0, 4, "espaces", a=0.02),
      fleche("f1", 770, 309, 712, 309, "vert", a=0.3), ecrire("e1", 785, 283, "se répète", "vert", 40, gras=True, a=0.36),
      fleche("f2", 770, 371, 712, 371, "rouge", a=0.6), ecrire("e2", 785, 345, "après : une seule fois", "rouge", 40, gras=True, a=0.8))

T.section("Ligne par ligne")
T.dit("Exécutons ligne par ligne. Au départ, total vaut zéro.",
      efface(["f1", "f2", "e1", "e2"]), demarque("P"), variables("V", 740, 100, 500, ["i", "total"], a=0.05),
      console("C", 740, 300, 500, 170, a=0.1), hl("P", 1, a=0.5), vaut("V", "total", 0, a=0.75))
for tour, i, mots in ((1, 1, "Premier tour : i vaut un. Total devient zéro plus un : un."),
                      (2, 2, "Deuxième tour : i vaut deux. Total devient un plus deux : trois."),
                      (3, 3, "Troisième tour : i vaut trois. Total devient trois plus trois : six.")):
    avant = i * (i - 1) // 2
    T.dit(mots, *([efface(["calc"], d=0.2)] if tour > 1 else []), hl("P", 2, a=0.0), vaut("V", "i", i, a=0.25), hl("P", 3, a=0.48),
          ecrire("calc", 60, 450, "tour %d :  %d + %d = %d" % (tour, avant, i, avant + i), "bleu", 46, gras=True, a=0.6),
          vaut("V", "total", avant + i, a=0.88))
T.dit("Python revient à la ligne for. Il n'y a plus de valeur, car quatre n'est jamais pris. La boucle est finie.",
      efface(["calc"], d=0.2), hl("P", 2, a=0.05), marque("P", 2, 18, 19, "barre", a=0.45),
      ecrire("fin", 60, 450, "4 n'est jamais pris : on sort.", "rouge", 44, gras=True, a=0.55))
T.dit("Seulement maintenant, on arrive à print. À toi : que va-t-il afficher ? Mets la vidéo en pause.",
      efface(["fin"]), demarque("P"), hl("P", 4, a=0.2))
T.pause("Que va-t-il afficher ? Écris ta réponse sur une feuille.", 7)
T.dit("Six. Une seule fois. Si tu as répondu un, deux, trois, tu as donné les valeurs de i. Mais le programme n'affiche jamais i.",
      affiche("C", 6, a=0.0), ecrire("r", 60, 450, "Une seule fois : `print` est après la boucle.", "vert", 38, gras=True, a=0.1))

T.section("Et si on décale print ?")
T.dit("Changeons une seule chose : décalons print de quatre espaces. À toi : que va-t-il afficher, maintenant ?",
      efface(["r"]), hl("P", None), vide("C"), vaut("V", "i", "", d=0), vaut("V", "total", "", d=0),
      indente("P", 4, 4, a=0.4), marque("P", 4, 0, 4, "espaces", a=0.62))
T.pause("Et maintenant, que va-t-il afficher ?", 7)
T.dit("Un, puis trois, puis six.", demarque("P"), hl("P", 4),
      vaut("V", "i", 1, a=0.0), vaut("V", "total", 1, a=0.0), affiche("C", 1, a=0.04),
      vaut("V", "i", 2, a=0.32), vaut("V", "total", 3, a=0.32), affiche("C", 3, a=0.4),
      vaut("V", "i", 3, a=0.68), vaut("V", "total", 6, a=0.68), affiche("C", 6, a=0.76))
T.dit("Print est dans la boucle, donc il s'exécute à chaque tour. On voit le total grandir.",
      ecrire("r", 60, 450, "Dans la boucle : à chaque tour.", "vert", 44, gras=True, a=0.1))

T.section("À retenir")
T.dit("Retiens ceci. Avant la boucle, on met le total à zéro. Dans la boucle, on ajoute. Après la boucle, on affiche.",
      efface(), ecrire("a1", 150, 170, "Avant :  `total = 0`", "bleu", 54, gras=True, a=0.15),
      ecrire("a2", 150, 280, "Dans :  j'ajoute", "vert", 54, gras=True, a=0.47),
      ecrire("a3", 150, 390, "Après :  j'affiche", "rouge", 54, gras=True, a=0.74))
T.dit("Et devant une boucle, la première question à te poser est toujours la même : cette ligne est-elle dedans, ou après ?",
      efface(), ecrire("z", 170, 300, "Cette ligne est-elle dedans, ou après ?", "rouge", 62, gras=True, a=0.55), apres=2)
