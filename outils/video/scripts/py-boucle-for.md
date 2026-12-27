# Script vidéo : la boucle for, dans la boucle ou après ?

- **Étape** : 1.7, `py-boucle-for`. **Durée visée** : environ 4 minutes. **Une seule idée** : ce qui est décalé se répète,
  ce qui n'est pas décalé s'exécute une fois, après.
- **Statut** : à valider par Alseny. La vidéo n'est pas produite avant son accord.
- **Voix** : voix gratuite (`--edge`). Aucun crédit ElevenLabs.
- **Écran** : le code à gauche, un tableau « variables » à droite, l'écran du terminal en bas à droite.

| N° | La voix dit | On voit |
| --- | --- | --- |
| 1 | Awa économise pour son transport. Mille francs la première semaine, deux mille la deuxième, trois mille la troisième. Combien a-t-elle à la fin ? | Trois pièces de plus en plus hautes : 1, 2, 3 (en milliers de francs). |
| 2 | On peut écrire une ligne par semaine. Mais regarde : ces lignes se ressemblent toutes, seul un nombre change. Et pour une année entière, il en faudrait cinquante-deux. | Le code sans boucle s'écrit. Les nombres 1, 2, 3 sont entourés en rouge. |
| 3 | Quand seul un nombre change, on utilise une boucle. Pour i dans l'intervalle de un à quatre, quatre non compris : ajoute i au total. | `total = 0`, puis `for i in range(1, 4):`, puis `    total = total + i`, puis `print(total)`. |
| 4 | Ces quatre espaces sont importants. Ils disent à Python : cette ligne fait partie de la boucle. La ligne print, elle, n'est pas décalée. Elle est après la boucle. | Les quatre espaces sont surlignés. Une accolade « se répète » à côté de la ligne 3, une étiquette « après » à côté de la ligne 4. |
| 5 | Exécutons ligne par ligne. Au départ, total vaut zéro. | Ligne 1 surlignée. `total : 0`. |
| 6 | Premier tour : i vaut un. Total devient zéro plus un : un. | Lignes 2 puis 3. `i : 1`, `total : 1`. L'écran reste vide. |
| 7 | Deuxième tour : i vaut deux. Total devient un plus deux : trois. | `i : 2`, `total : 3`. |
| 8 | Troisième tour : i vaut trois. Total devient trois plus trois : six. | `i : 3`, `total : 6`. |
| 9 | Python revient à la ligne for. Il n'y a plus de valeur, car quatre n'est jamais pris. La boucle est finie. | Ligne 2 surlignée. Le 4 de `range(1, 4)` est barré. |
| 10 | Seulement maintenant, on arrive à print. À toi : que va-t-il afficher ? Mets la vidéo en pause. | Ligne 4 surlignée. « Que va-t-il afficher ? » Pause de 7 secondes. |
| 11 | Six. Une seule fois. Si tu as répondu un, deux, trois, tu as donné les valeurs de i. Mais le programme n'affiche jamais i. | L'écran affiche `6`. |
| 12 | Changeons une seule chose : décalons print de quatre espaces. À toi : que va-t-il afficher, maintenant ? | `print(total)` glisse vers la droite. Pause de 7 secondes. |
| 13 | Un, puis trois, puis six. Print est dans la boucle, donc il s'exécute à chaque tour. On voit le total grandir. | L'écran affiche `1`, `3`, `6`, une ligne à la fois. |
| 14 | Retiens ceci. Avant la boucle, on met le total à zéro. Dans la boucle, on ajoute. Après la boucle, on affiche. | Trois lignes : « Avant : total = 0 », « Dans : j'ajoute », « Après : j'affiche ». |
| 15 | Et devant une boucle, la première question à te poser est toujours la même : cette ligne est-elle dedans, ou après ? | La question reste seule à l'écran. |

Valeurs affichées : ce sont celles du programme pas à pas de l'étape, calculées en exécutant le code.
