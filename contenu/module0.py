"""Module 0, Démarrer. Une étape à la fois : on n'écrit jamais plus d'une étape d'avance."""
import os
import sys

from moteur.blocs import a_retenir, etape, exercice, methode, qcm, retenir, tableau, video_attente

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _briques import code, ecran, prediction  # noqa: E402

CORPS = {}

# ─────────────────────────────────────────────────────────────────────────────
# 0.1  Installer Python, VS Code et Git
# ─────────────────────────────────────────────────────────────────────────────
INSTALLER = "py-installer"

NON_RECONNU = ("'git' n'est pas reconnu en tant que commande interne\nou externe, un programme exécutable ou un fichier "
               "de commandes.")

INSTALLER_ENTREE = qcm("entree", [
    ("Dans un terminal, quelle commande donne la version de Python sans ouvrir Python ?",
     ["<code>python</code>", "<code>python --version</code>", "<code>version python</code>", "<code>open python</code>"], 1,
     "<code>python</code> tout seul ouvre Python et attend du code. Avec <code>--version</code>, il écrit sa version, "
     "puis s'arrête."),
    ("Tu viens d'installer Git. Le terminal, ouvert depuis ce matin, répond que <code>git</code> n'est pas reconnu. "
     "Que fais-tu en premier ?",
     ["Je réinstalle Git", "Je ferme ce terminal et j'en ouvre un nouveau", "Je réinstalle Windows",
      "J'installe VS Code"], 1,
     "Un terminal lit la liste des dossiers à son ouverture. Celui de ce matin ne connaît pas encore Git."),
    ("La ligne commence par <code>&gt;&gt;&gt;</code>. Qui attend ta commande ?",
     ["Le terminal", "Git", "Python", "VS Code"], 2,
     "<code>&gt;&gt;&gt;</code> est le signe de Python : il attend du code Python. <code>exit()</code> ramène au terminal."),
])

INSTALLER_COMPRENDRE = r"""
<p class="lead"><strong>Cela me sert à</strong> lancer MathNexus et NexusEcole sur mon ordinateur. Ces deux applications
sont écrites en Python, et leurs versions sont gardées avec Git.</p>
""" + video_attente("installer ses outils, et pourquoi un terminal dit « commande non reconnue »") + r"""
<h3>Le problème</h3>
<p>Tu installes Git. L'installation se termine sans erreur. Tu ouvres un terminal, tu tapes une commande, et tu lis :</p>
""" + ecran(NON_RECONNU) + r"""
<p>Git est-il installé, oui ou non ? Ce message ne le dit pas. À la fin de l'étape, tu sauras trouver la réponse en moins
d'une minute.</p>

<h3>Trois outils, trois rôles</h3>
""" + tableau(["Outil", "Son rôle", "Dans une école, ce serait"], [
    ["<strong>Python</strong>", "Lire ton programme et l'exécuter.", "L'élève qui fait ce qui est écrit"],
    ["<strong>VS Code</strong>", "Écrire le programme, avec des couleurs et des aides.", "Le cahier et le stylo"],
    ["<strong>Git</strong>", "Garder chaque version enregistrée du programme.", "L'armoire où l'on range toutes les copies, datées"],
]) + r"""
<p>Ils sont indépendants. VS Code sans Python permet d'écrire un programme, mais pas de le lancer.</p>

<h3>Le terminal</h3>
<p>Le <strong>terminal</strong> est une fenêtre où l'on donne des ordres en les écrivant. Un ordre s'appelle une
<strong>commande</strong>. Sous Windows : touche Windows, tape <code>terminal</code>, puis Entrée. Si rien n'apparaît,
cherche <code>powershell</code>.</p>
<p>Voici une première commande. Tape-la, puis appuie sur Entrée :</p>
""" + code("python --version") + ecran("Python 3.15.3") + r"""
<p>Elle a deux morceaux : <code>python</code> est le programme à lancer ; <code>--version</code> est une
<strong>option</strong>, qui précise ce qu'on lui demande. Ton numéro peut être différent : à partir de 3.11, il convient
pour ce parcours.</p>

<h3>Installé ou trouvé ? L'idée de l'étape</h3>
<p>Quand tu tapes <code>git</code>, le terminal ne fouille pas tout l'ordinateur. Il regarde seulement dans une liste de
dossiers, qui s'appelle le <code>PATH</code> (« chemin »).</p>
""" + retenir("Définition", r"""<p>Le <strong><code>PATH</code></strong> est la liste des dossiers où le terminal cherche les
programmes. Une commande est <strong>reconnue</strong> si son programme se trouve dans l'un de ces dossiers.</p>
<p>« Commande non reconnue » veut dire <strong>« je ne l'ai pas trouvée dans ma liste »</strong>, et non « elle n'est pas
installée ».</p>""") + r"""
<p>En maths : soit \(L\) la réunion des dossiers de la liste. La commande marche si et seulement si son programme
appartient à \(L\). Être sur l'ordinateur ne suffit pas.</p>
<p>Le terminal lit cette liste <strong>quand il s'ouvre</strong>. Si tu installes Git pendant qu'un terminal est ouvert,
il garde l'ancienne liste. Il faut le fermer et en ouvrir un nouveau.</p>
""" + methode("Ma commande n'est pas reconnue", [
    "Je relis ce que j'ai tapé, lettre par lettre.",
    "Je ferme le terminal et j'en ouvre un nouveau. Si c'est celui de VS Code, je ferme VS Code en entier.",
    "Je cherche le programme dans le menu Démarrer : est-il vraiment installé ?",
    "S'il est installé mais introuvable, je relance son installateur et je garde l'option qui parle de <code>PATH</code>.",
]) + r"""
<h3>Terminal ou Python ?</h3>
<p>Si tu tapes <code>python</code> tout seul, Python s'ouvre <strong>dans</strong> le terminal et attend du code Python. Le
début de la ligne te dit à qui tu parles :</p>
""" + tableau(["Début de la ligne", "Qui attend", "Ce qu'on y écrit"], [
    ["<code>PS C:\\Users\\Awa&gt;</code> ou <code>C:\\Users\\Awa&gt;</code>", "Le terminal", "Des commandes : <code>git --version</code>"],
    ["<code>&gt;&gt;&gt;</code>", "Python", "Du code Python : <code>2 + 3</code>"],
]) + r"""
<p>Pour quitter Python et revenir au terminal : <code>exit()</code>, puis Entrée.</p>

<h3>Les erreurs fréquentes</h3>
""" + tableau(["L'erreur", "Ce qui se passe", "Le remède"], [
    ["Réinstaller dès qu'une commande n'est pas reconnue", "On perd du temps : souvent, le terminal est seulement trop ancien.",
     "Ouvrir d'abord un nouveau terminal."],
    ["Taper <code>python--version</code> sans espace", "Le terminal cherche un programme nommé « python--version ».",
     "Une espace entre le programme et son option."],
    ["Taper une commande après <code>&gt;&gt;&gt;</code>", "<code>NameError: name 'git' is not defined</code> (le nom « git » "
     "n'est pas défini) : Python croit que <code>git</code> est une variable.", "<code>exit()</code>, puis retaper la commande."],
    ["<code>python</code> ouvre le Microsoft Store", "Windows propose d'installer Python : il ne l'a pas trouvé.",
     "L'installer. S'il l'est déjà : menu Démarrer, « Gérer les alias d'exécution d'application », et activer Python."],
])

INSTALLER_PREDIRE = r"""
<p>Écris ta réponse sur une feuille, puis choisis. Pour les deux premières, tu peux vérifier ensuite dans ton terminal.</p>
""" + "".join(prediction(c) for c in (
    "outils-version", "outils-dans-python", "outils-faute-frappe", "outils-vieux-terminal", "outils-sans-python"))

INSTALLER_PROGRAMMER = r"""
<p>Cette étape se passe sur ton ordinateur : aucun test automatique ne peut la vérifier à ta place. Commence par les trois
contrôles. <strong>N'installe que ce qui manque.</strong></p>

<h3>1. Les trois contrôles</h3>
<p>Ouvre un nouveau terminal et tape ces commandes, une par une :</p>
""" + code("python --version\ngit --version\ncode --version") + r"""
<p>Pour chacune, note sur ta feuille : reconnue ou non, et le numéro de version.</p>

<h3>2. Installer ce qui manque</h3>
""" + tableau(["Outil", "Où le prendre", "Attention"], [
    ['<strong>Python</strong>', '<a href="https://www.python.org/downloads/">python.org/downloads</a>, bouton pour Windows',
     "Si l'installateur propose d'ajouter Python au <code>PATH</code>, accepte. Ouvre ensuite un nouveau terminal et tape "
     "<code>python</code>."],
    ['<strong>Git</strong>', '<a href="https://git-scm.com/install/windows">git-scm.com/install/windows</a>',
     "Garde les choix proposés. Le programme « Git Bash », installé avec, servira à l'étape 2.9."],
    ['<strong>VS Code</strong>', '<a href="https://code.visualstudio.com/docs/setup/windows">code.visualstudio.com</a>, version « User »',
     "Garde la case qui ajoute VS Code au <code>PATH</code>."],
]) + r"""
<p>Télécharge seulement depuis ces sites officiels : un faux installateur est un moyen courant de piéger un ordinateur.
Après chaque installation, ouvre un <strong>nouveau</strong> terminal et refais le contrôle.</p>

<h3>3. Préparer VS Code</h3>
<ol><li>Ouvre VS Code. À gauche, clique sur l'icône des extensions (quatre petits carrés).</li>
<li>Cherche <code>Python</code> et installe l'extension publiée par <strong>Microsoft</strong>.</li>
<li>Pour avoir les menus en français, cherche <code>French Language Pack</code>, publié par Microsoft, et installe-le.</li>
<li>Ouvre le terminal de VS Code : menu Terminal, puis Nouveau terminal. Tape <code>python --version</code>. Tu dois lire la
même version qu'au premier contrôle.</li></ol>

<h3>4. Entrer dans Python, et en sortir</h3>
<ol><li>Tape <code>python</code>, puis Entrée. Vérifie que la ligne commence par <code>&gt;&gt;&gt;</code>.</li>
<li>Tape <code>7 * 8</code>, puis Entrée.</li>
<li>Tape <code>exit()</code>. Vérifie que tu es revenu au terminal.</li></ol>

<h3>Ma liste de vérification</h3>
<ul><li><code>python --version</code> affiche un numéro, 3.11 ou plus.</li>
<li><code>git --version</code> affiche un numéro.</li>
<li>Le terminal de VS Code donne la même version de Python.</li>
<li>Je sais entrer dans Python et en sortir sans fermer la fenêtre.</li>
<li>Je sais dire, sans relire le cours, ce que veut dire « commande non reconnue ».</li></ul>
"""


def _indices(un, deux):
    return "<p>%s</p><details><summary>Un deuxième indice, plus précis</summary><p>%s</p></details>" % (un, deux)


INSTALLER_EXERCER = exercice(1, "Application", r"""<p>Moussa a tapé trois commandes dans un terminal neuf. Pour chaque outil,
dis s'il est prêt, ou ce que Moussa doit vérifier.</p>""" + ecran(
    "PS C:\\Users\\Moussa> python --version\nPython 3.14.2\nPS C:\\Users\\Moussa> git --version\ngit version 2.56.1.windows.2\n"
    "PS C:\\Users\\Moussa> cod --version\ncod : Le terme «cod» n'est pas reconnu…"),
    _indices("Un numéro de version prouve que le programme a été trouvé et lancé.",
             "Relis la troisième commande, lettre par lettre."),
    "<p>Python et Git sont prêts. Pour VS Code, on ne peut rien conclure : Moussa a tapé <code>cod</code> au lieu de "
    "<code>code</code>. Il doit retaper la commande avant de penser à une panne.</p>") + exercice(
    2, "Entraînement", r"""<p>Fatou installe Git pendant que VS Code est ouvert. Dans le terminal de VS Code,
<code>git --version</code> n'est pas reconnue. Dans un terminal qu'elle vient d'ouvrir à côté, la même commande affiche un
numéro. Explique pourquoi en deux phrases, puis dis ce qu'elle doit faire.</p>""",
    _indices("Git est-il installé ? Lequel des deux terminaux le prouve ?",
             "À quel moment chaque terminal a-t-il lu la liste des dossiers ?"),
    "<p>Git est installé, puisque le terminal neuf le trouve. Le terminal de VS Code utilise la liste lue avant "
    "l'installation. Fatou ferme VS Code en entier, puis le rouvre. Rien n'est à réinstaller.</p>") + exercice(
    3, "Défi", r"""<p>Un ordinateur peut contenir plusieurs Python. Dans ton terminal, tape :</p>""" + code("where.exe python")
    + r"""<p>Cette commande affiche tous les programmes <code>python</code> trouvés dans la liste, dans l'ordre des dossiers.
Combien en as-tu ? Lequel se lance quand tu tapes <code>python</code> ? Comment vérifier sa version ?</p>""",
    _indices("Le terminal parcourt la liste dans l'ordre. Que fait-il dès qu'il a trouvé ?",
             "Il s'arrête au premier dossier qui convient. Quelle ligne de la réponse est-ce ?"),
    "<p>C'est en général la <strong>première</strong> ligne qui se lance : le terminal s'arrête au premier dossier où il "
    "trouve le programme. <code>python --version</code> donne sa version. Si une ligne contient <code>WindowsApps</code>, c'est "
    "le raccourci fourni par Windows ou par le gestionnaire de Python. Avoir plusieurs Python n'est pas une panne, mais cela "
    "explique pourquoi deux terminaux peuvent donner deux versions.</p>")

INSTALLER_SORTIE = qcm("sortie", [
    ("« Commande non reconnue » veut dire exactement :",
     ["Le programme n'est pas installé", "Le programme n'a pas été trouvé dans la liste des dossiers du terminal",
      "Le programme contient une erreur", "L'ordinateur n'a pas Internet"], 1,
     "Il peut être installé ailleurs, ou la commande peut être mal écrite."),
    ("Tu lis ceci. À qui parles-tu, et comment reviens-tu au terminal ?" + ecran(">>> "),
     ["À Git ; avec <code>git exit</code>", "Au terminal ; il n'y a rien à faire", "À Python ; avec <code>exit()</code>",
      "À VS Code ; en fermant le fichier"], 2, "<code>&gt;&gt;&gt;</code> est le signe de Python."),
    ("Quel outil exécute ton programme ?", ["VS Code", "Git", "Le <code>PATH</code>", "Python"], 3,
     "VS Code sert à l'écrire, Git à garder ses versions."),
    ("Git marche dans un terminal neuf, mais pas dans celui de VS Code, ouvert avant l'installation. Que faire ?",
     ["Fermer VS Code en entier, puis le rouvrir", "Réinstaller Git", "Réinstaller Python", "Attendre le lendemain"], 0,
     "Le terminal neuf prouve que Git est bien installé : seule l'ancienne liste pose problème."),
    ("Dans <code>git --version</code>, que représente <code>--version</code> ?",
     ["Le nom du programme", "Une option, qui précise ce qu'on demande au programme", "Un fichier", "Une variable"], 1,
     "Le premier mot est le programme ; la suite précise la demande."),
])

INSTALLER_RETENIR = a_retenir([
    "Python exécute, VS Code sert à écrire, Git garde les versions.",
    "<code>python --version</code> et <code>git --version</code> prouvent que l'outil est trouvé.",
    "« Non reconnue » = pas trouvée dans le <code>PATH</code>. D'abord relire, puis ouvrir un nouveau terminal.",
    "<code>&gt;&gt;&gt;</code> : c'est Python qui attend. <code>exit()</code> pour sortir.",
    "<strong>Les mots anglais :</strong> <em>path</em> = chemin ; <em>install</em> = installer ; <em>download</em> = "
    "télécharger ; <em>exit</em> = sortir ; <em>name … is not defined</em> = le nom … n'est pas défini.",
    "<strong>Pour aller plus loin, en français :</strong> "
    '<a href="https://git-scm.com/book/fr/v2/D%C3%A9marrage-rapide-Installation-de-Git">Pro Git, installation de Git</a> ; '
    '<a href="https://www.it-connect.fr/python-installer-vs-code-sous-windows/">IT-Connect, Python et VS Code sous Windows</a>.',
])

CORPS[INSTALLER] = etape(INSTALLER_ENTREE, INSTALLER_COMPRENDRE, INSTALLER_PREDIRE, INSTALLER_PROGRAMMER,
                         INSTALLER_EXERCER, INSTALLER_SORTIE, INSTALLER_RETENIR)
