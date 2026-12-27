"""Module 1, Les briques. Une étape à la fois : on n'écrit jamais plus d'une étape d'avance."""
import os
import sys

from moteur.blocs import a_retenir, etape, exercice, master, methode, qcm, retenir, tableau, video

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _briques import code, ecran, exemple, pas_a_pas, prediction, programme  # noqa: E402

CORPS = {}

# ─────────────────────────────────────────────────────────────────────────────
# 1.7  Boucle for et range
# ─────────────────────────────────────────────────────────────────────────────
FOR = "py-boucle-for"

FOR_ENTREE = qcm("entree", [
    ("Combien de tours fait <code>for i in range(3, 8):</code> ?", ["4", "5", "6", "8"], 1,
     "De 3 à 7 : 8 − 3 = 5 tours. La borne 8 n'est jamais prise."),
    ("Qu'affiche ce programme ?" + code("s = 0\nfor k in range(1, 4):\n    s = s + k * k\nprint(s)"),
     ["1, puis 5, puis 14", "14", "30", "9"], 1,
     "1 + 4 + 9 = 14, affiché une seule fois, car <code>print</code> est après la boucle."),
    ("On veut la somme des entiers de 1 à <code>n</code>, <code>n</code> compris. Quelle ligne convient ?",
     ["<code>for i in range(n):</code>", "<code>for i in range(1, n):</code>",
      "<code>for i in range(1, n + 1):</code>", "<code>for i in range(n + 1, 1):</code>"], 2,
     "La borne de fin n'est jamais prise : pour aller jusqu'à n, il faut écrire n + 1."),
])

FOR_COMPRENDRE = r"""
<p class="lead"><strong>Cela me sert à</strong> additionner un nombre connu de valeurs : les notes d'un élève pour sa
moyenne, les douze mensualités d'une année scolaire dans NexusEcole, ou une somme \(\sum\) dans un cours de maths.</p>
""" + video("py-boucle-for.mp4", "La boucle <code>for</code> : dans la boucle, ou après ?", "2 min 32") + r"""
<h3>Le problème</h3>
<p>Awa économise pour son transport : 1 000 F la première semaine, 2 000 F la deuxième, 3 000 F la troisième.
Combien a-t-elle à la fin ? Sans boucle, on écrit une ligne par semaine :</p>
""" + code("total = 0\ntotal = total + 1\ntotal = total + 2\ntotal = total + 3\nprint(total)") + r"""
<p>On compte ici en milliers de francs. Pour 52 semaines, il faudrait 52 lignes presque identiques. Seul un nombre
change d'une ligne à l'autre : c'est le signe qu'il faut une boucle.</p>

<h3>La boucle <code>for</code></h3>
""" + code("total = 0\nfor i in range(1, 4):\n    total = total + i\nprint(total)") + r"""
<p>Lis-la en français : « <strong>pour</strong> <code>i</code> <strong>dans</strong> l'intervalle de 1 à 4, 4 non compris,
ajoute <code>i</code> au total ». Puis, une fois la boucle finie, « affiche le total ».</p>
""" + retenir("Définition", r"""<p><code>for i in range(a, b):</code> exécute le bloc décalé une fois pour chaque entier
\(i\) tel que \(a \le i &lt; b\), dans l'ordre. À chaque tour, <code>i</code> reçoit la valeur suivante, tout seul.</p>
<p>Le <strong>bloc décalé</strong> (4 espaces) est ce qui se répète. La première ligne non décalée est <strong>après</strong>
la boucle.</p>""") + r"""
<h3>Ligne par ligne</h3>
<p>Avant chaque clic, dis à voix haute quelle ligne va s'exécuter et ce qui va changer.</p>
""" + pas_a_pas("total = 0\nfor i in range(1, 4):\n    total = total + i\nprint(total)") + r"""
<p>La ligne <code>for</code> est lue quatre fois pour trois tours : la dernière fois, il n'y a plus de valeur et Python
sort de la boucle.</p>

<h3>Dans la boucle, ou après ?</h3>
<p>Quatre espaces changent tout. Compare :</p>
<p><strong>Après la boucle</strong> : <code>print</code> s'exécute une fois, avec le résultat final.</p>
""" + exemple("total = 0\nfor i in range(1, 4):\n    total = total + i\nprint(total)") + r"""
<p><strong>Dans la boucle</strong> : <code>print</code> s'exécute à chaque tour, avec le résultat du moment.</p>
""" + exemple("total = 0\nfor i in range(1, 4):\n    total = total + i\n    print(total)") + r"""

<h3>Les trois formes de <code>range</code></h3>
""" + tableau(["J'écris", "Valeurs prises", "Nombre de tours"], [
    ["<code>range(5)</code>", "0, 1, 2, 3, 4", "5"],
    ["<code>range(1, 5)</code>", "1, 2, 3, 4", "5 − 1 = 4"],
    ["<code>range(1, 10, 3)</code>", "1, 4, 7", "3"],
    ["<code>range(4, 4)</code>", "aucune", "0"],
]) + r"""
<p>La borne de fin n'est <strong>jamais</strong> prise. C'est l'intervalle \([a\,;b[\) de tes cours de maths, limité aux
entiers. Avantage : le nombre de tours est simplement \(b - a\), et <code>range(n)</code> fait exactement \(n\) tours.</p>
""" + master(r"""<p>Pour \(n \ge 1\), le programme calcule \(\displaystyle\sum_{i=1}^{n} i\) si l'on écrit
<code>range(1, n + 1)</code>. La variable <code>total</code> contient, à la fin du tour \(i\), la somme partielle
\(1 + 2 + \dots + i\). C'est exactement ce qu'on montrerait par récurrence : c'est vrai avant le premier tour (somme vide,
0), et chaque tour ajoute le terme suivant.</p>""", label="Le lien avec les maths") + methode("Calculer un total avec une boucle", [
    "<strong>Avant</strong> la boucle : <code>total = 0</code>.",
    "<strong>Dans</strong> la boucle : <code>total = total + …</code>.",
    "<strong>Après</strong> la boucle : on utilise ou on affiche <code>total</code>.",
]) + r"""
<p>Pour <strong>compter des cas</strong>, c'est la même méthode : on part de 0, et on ajoute 1 seulement quand la condition
est vraie. Ici, on compte les multiples de 3 entre 1 et 10 :</p>
""" + exemple("compte = 0\nfor i in range(1, 11):\n    if i % 3 == 0:\n        compte = compte + 1\nprint(compte)") + r"""

<h3><code>for</code> ou <code>while</code> ?</h3>
<p>Je connais le nombre de tours avant de commencer (12 mois, 5 notes) : <code>for</code>. Je m'arrête quand quelque chose
arrive (la note tapée est enfin valable) : <code>while</code>.</p>

<h3>Les erreurs fréquentes</h3>
""" + tableau(["L'erreur", "Ce qui se passe", "Le remède"], [
    ["Répondre « 1 2 3 4 5 6 » pour une somme affichée après <code>range(1, 5)</code>",
     "On confond les valeurs de <code>i</code> avec ce qui est affiché. C'est une vraie erreur de débutant, vue en écrivant ce cours.",
     "Chercher d'abord où est <code>print</code> : dans la boucle, ou après ?"],
    ["Croire que <code>range(1, 5)</code> va jusqu'à 5", "Il manque la dernière valeur, sans aucun message d'erreur.",
     "Pour aller jusqu'à <code>n</code>, écrire <code>n + 1</code>."],
    ["Écrire <code>total = 0</code> dans la boucle", "Le total repart de zéro à chaque tour.", "Le mettre avant la boucle."],
    ["Oublier les deux-points", "<code>SyntaxError: expected ':'</code> (deux-points attendus)",
     "Une ligne <code>for</code> finit toujours par <code>:</code>."],
    ["Oublier le décalage", "<code>IndentationError: expected an indented block after 'for' statement on line 2</code> "
     "(bloc décalé attendu après le « for » de la ligne 2)", "Décaler le bloc de 4 espaces."],
    ["Donner un texte à <code>range</code>", "<code>TypeError: 'str' object cannot be interpreted as an integer</code> "
     "(un texte ne peut pas servir d'entier)", "Convertir la saisie : <code>int(input(…))</code>."],
])

FOR_PREDIRE = r"""
<p>Écris ta réponse sur une feuille, puis choisis. Si tu te trompes, lis pourquoi avant de passer au suivant.</p>
""" + "".join(prediction(c) for c in (
    "for-somme-apres", "for-somme-dedans", "for-range-seul", "for-pas", "for-remise-a-zero", "for-zero-tour"))

MOYENNE_DEPART = '''n = int(input("Combien de notes ? "))
total = 0

# 1. Écris une boucle qui fait n tours.
#    À chaque tour : demande une note, puis ajoute-la au total.

# 2. Après la boucle : affiche la moyenne,
#    ou « Aucune note » si n vaut 0.
'''

MOYENNE_CORRIGE = '''n = int(input("Combien de notes ? "))
total = 0
for i in range(n):
    note = float(input("Note : "))
    total = total + note
if n == 0:
    print("Aucune note")
else:
    print("Moyenne :", total / n)
'''

FOR_PROGRAMMER = r"""
<h3>Le carnet de notes calcule une moyenne</h3>
<p>C'est le premier vrai travail de ton carnet. Le programme demande combien de notes a l'élève, puis chaque note, et
affiche la moyenne.</p>
<p><strong>À savoir :</strong> <code>input</code> renvoie toujours du texte. Tu connais <code>int(…)</code> pour obtenir un
entier. Pour une note comme 12.5, on utilise <code>float(…)</code>, qui donne un nombre à virgule. En Python, la virgule
s'écrit avec un point.</p>
""" + programme("for-moyenne", FOR, 1, r"""
<p>Complète le programme. Exemple : pour 3 notes, 12 puis 8 puis 16, il affiche 12.0.</p>
<ul><li>La boucle fait exactement <code>n</code> tours.</li>
<li>N'affiche qu'un seul nombre : la moyenne.</li>
<li>Si <code>n</code> vaut 0, affiche <code>Aucune note</code> : on ne divise jamais par zéro.</li></ul>""",
    MOYENNE_DEPART, [
        {"nom": "3 notes : 12, 8, 16", "entrees": [3, 12, 8, 16], "nombres": [12], "attendu": "12.0"},
        {"nom": "1 seule note : 15.5", "entrees": [1, 15.5], "nombres": [15.5], "attendu": "15.5"},
        {"nom": "Que des zéros", "entrees": [2, 0, 0], "nombres": [0], "attendu": "0.0"},
        {"nom": "La dernière note compte : 10, 10, 10, 20", "entrees": [4, 10, 10, 10, 20], "nombres": [12.5],
         "attendu": "12.5"},
        {"nom": "Aucune note", "entrees": [0], "nombres": [], "contient": "aucune note", "attendu": "Aucune note"},
    ], entrees=[3, 12, 8, 16], exige=["for"], interdit=["sum"], corrige=MOYENNE_CORRIGE, valide=True) + r"""
<h3>Dans VS Code, avec ton carnet</h3>
<ol><li>Recopie ton programme dans <code>carnet.py</code> et lance-le.</li>
<li>Essaie-le avec 0 note, puis avec 1 note.</li>
<li>Tape <code>douze</code> à la place d'une note. Lis le message : quel type d'erreur, quelle ligne, quelle cause ? Tu
apprendras à éviter cet arrêt à l'étape 3.3.</li></ol>
"""

SOMME_CORRIGE = '''n = int(input("n ? "))
total = 0
for i in range(1, n + 1):
    total = total + i
print(total)
'''
ADMIS_CORRIGE = '''n = int(input("Combien d'élèves ? "))
admis = 0
for i in range(n):
    moyenne = float(input("Moyenne : "))
    if moyenne >= 10:
        admis = admis + 1
print("Admis :", admis)
'''
RESTE_CORRIGE = '''total = int(input("Total à payer ? "))
mensualite = int(input("Mensualité ? "))
mois = int(input("Combien de mois ? "))
reste = total
for m in range(1, mois + 1):
    reste = reste - mensualite
    print("Mois", m, ": reste", reste)
'''


def _indices(un, deux):
    return "<p>%s</p><details><summary>Un deuxième indice, plus précis</summary><p>%s</p></details>" % (un, deux)


FOR_EXERCER = exercice(1, "Application", r"""<p>Écris un programme qui demande un entier <code>n</code> et affiche la somme
\(1 + 2 + \dots + n\). Vérifie-le avec la formule \(\frac{n(n+1)}{2}\), que tu connais.</p>""" + programme(
    "for-somme", FOR, 1, "<p>Affiche un seul nombre. Si <code>n</code> vaut 0, la somme vaut 0.</p>",
    'n = int(input("n ? "))\n# À toi\n', [
        {"nom": "n = 5", "entrees": [5], "nombres": [15], "attendu": "15"},
        {"nom": "n = 1", "entrees": [1], "nombres": [1], "attendu": "1"},
        {"nom": "n = 0", "entrees": [0], "nombres": [0], "attendu": "0"},
        {"nom": "n = 100", "entrees": [100], "nombres": [5050], "attendu": "5050"},
    ], entrees=[5], exige=["for"], interdit=["sum"]),
    _indices("Reprends les trois temps de la méthode : avant, dans, après.",
             "La dernière valeur doit être <code>n</code>. Quelle borne de fin faut-il écrire ?"),
    code(SOMME_CORRIGE) + "<p>La borne de fin est <code>n + 1</code>, car elle n'est jamais prise. Pour n = 0, "
    "<code>range(1, 1)</code> ne donne aucun tour, et le total reste à 0.</p>") + exercice(
    2, "Entraînement", r"""<p>Pour un conseil de classe, on veut le nombre d'admis. Le programme demande le nombre d'élèves,
puis la moyenne de chacun, et affiche combien ont <strong>au moins 10</strong>.</p>""" + programme(
    "for-admis", FOR, 1, "<p>Affiche un seul nombre : le nombre d'admis.</p>",
    'n = int(input("Combien d\'élèves ? "))\n# À toi\n', [
        {"nom": "4 élèves : 12, 9.5, 10, 7", "entrees": [4, 12, 9.5, 10, 7], "nombres": [2], "attendu": "2 (10 est admis)"},
        {"nom": "Tous admis", "entrees": [2, 10, 20], "nombres": [2], "attendu": "2"},
        {"nom": "Aucun admis", "entrees": [3, 9.99, 0, 5], "nombres": [0], "attendu": "0"},
        {"nom": "Classe vide", "entrees": [0], "nombres": [0], "attendu": "0"},
    ], entrees=[4, 12, 9.5, 10, 7], exige=["for"]),
    _indices("Ici on ne fait pas la somme des moyennes : on compte. De combien augmente le compteur, et quand ?",
             "Un <code>if</code> dans la boucle, donc deux décalages : 4 espaces pour le <code>if</code>, 8 pour ce qu'il commande."),
    code(ADMIS_CORRIGE) + "<p>Avec <code>&gt;</code> au lieu de <code>&gt;=</code>, l'élève qui a exactement 10 serait "
    "oublié. C'est le cas limite à toujours tester.</p>") + exercice(
    3, "Défi", r"""<p>Une famille doit <code>total</code> francs de frais scolaires et paie la même mensualité chaque mois.
Affiche, pour chaque mois, son numéro et ce qui reste à payer.</p>
<p>Exemple, pour 60000 F, 15000 F par mois, pendant 3 mois :</p>""" + ecran(
        "Mois 1 : reste 45000\nMois 2 : reste 30000\nMois 3 : reste 15000") + programme(
    "for-reste", FOR, 1, "<p>Le programme demande, dans cet ordre : le total, la mensualité, le nombre de mois.</p>",
    'total = int(input("Total à payer ? "))\nmensualite = int(input("Mensualité ? "))\n'
    'mois = int(input("Combien de mois ? "))\n# À toi\n', [
        {"nom": "60000 F, 15000 F par mois, 3 mois", "entrees": [60000, 15000, 3],
         "nombres": [1, 45000, 2, 30000, 3, 15000], "attendu": "Mois 1 : reste 45000, puis 30000, puis 15000"},
        {"nom": "Tout payé en 2 mois", "entrees": [50000, 25000, 2], "nombres": [1, 25000, 2, 0],
         "attendu": "Mois 1 : reste 25000, puis Mois 2 : reste 0"},
        {"nom": "1 seul mois", "entrees": [20000, 5000, 1], "nombres": [1, 15000], "attendu": "Mois 1 : reste 15000"},
        {"nom": "0 mois : rien à afficher", "entrees": [20000, 5000, 0], "nombres": [], "attendu": "rien"},
    ], entrees=[60000, 15000, 3], exige=["for"]),
    _indices("Cette fois, il faut une ligne à l'écran par mois. Où placer <code>print</code> ?",
             "Le premier mois porte le numéro 1 : choisis bien le départ de <code>range</code>. Et une variable "
             "<code>reste</code> diminue à chaque tour."),
    code(RESTE_CORRIGE) + "<p>Ici, <code>print</code> est <strong>dans</strong> la boucle : on veut un affichage par mois. "
    "On calcule le reste avant de l'afficher.</p>")

FOR_SORTIE = qcm("sortie", [
    ("Combien de fois le mot s'affiche-t-il ?" + code('for k in range(2, 7):\n    print("Bonjour")'),
     ["4", "5", "6", "7"], 1, "7 − 2 = 5 tours : <code>k</code> vaut 2, 3, 4, 5, 6."),
    ("Qu'affiche ce programme ?" + code("p = 1\nfor i in range(1, 5):\n    p = p * i\nprint(p)"),
     ["1, puis 2, puis 6, puis 24", "10", "24", "120"], 2,
     "1 × 1 × 2 × 3 × 4 = 24, affiché une seule fois. 120 demanderait <code>range(1, 6)</code>."),
    ("Ce programme doit afficher la somme de 1 à 10. Que faut-il corriger ?"
     + code("s = 0\nfor i in range(1, 10):\n    s = s + i\nprint(s)"),
     ["<code>s = 0</code> doit être dans la boucle", "<code>range(1, 10)</code> doit devenir <code>range(1, 11)</code>",
      "<code>print(s)</code> doit être décalé", "Rien, il est juste"], 1,
     "Il s'arrête à 9 et affiche 45 au lieu de 55. Aucun message d'erreur : c'est pour cela qu'on teste ses programmes."),
    ("Qu'affiche ce programme ?" + code("c = 0\nfor i in range(1, 8):\n    if i % 2 == 0:\n        c = c + 1\nprint(c)"),
     ["3", "4", "12", "7"], 0, "Les nombres pairs de 1 à 7 sont 2, 4, 6. On les compte : 3. Leur somme serait 12."),
    ("Python affiche <code>IndentationError: expected an indented block after 'for' statement on line 2</code>. "
     "Que faut-il faire ?",
     ["Ajouter les deux-points à la ligne 2", "Décaler le bloc qui suit la ligne 2", "Supprimer la ligne 2",
      "Convertir une valeur avec <code>int</code>"], 1,
     "« Expected an indented block » : un bloc décalé était attendu après le <code>for</code> de la ligne 2."),
])

FOR_RETENIR = a_retenir([
    "<code>for i in range(a, b):</code> fait b − a tours. La borne b n'est jamais prise.",
    "Ce qui est décalé se répète ; la première ligne non décalée est après la boucle.",
    "Un total : 0 avant, on ajoute dedans, on affiche après.",
    "Une boucle peut faire zéro tour : toujours tester ce cas.",
    "<strong>Les mots anglais :</strong> <em>for</em> = pour ; <em>in</em> = dans ; <em>range</em> = intervalle ; "
    "<em>loop</em> = boucle ; <em>expected</em> = attendu ; <em>indented</em> = décalé.",
    "<strong>Pour aller plus loin, en français :</strong> le "
    '<a href="https://docs.python.org/fr/3/tutorial/controlflow.html">tutoriel officiel de Python, chapitre 4</a>, '
    "sections 4.2 (<code>for</code>) et 4.3 (<code>range</code>).",
])

CORPS[FOR] = etape(FOR_ENTREE, FOR_COMPRENDRE, FOR_PREDIRE, FOR_PROGRAMMER, FOR_EXERCER, FOR_SORTIE, FOR_RETENIR)
