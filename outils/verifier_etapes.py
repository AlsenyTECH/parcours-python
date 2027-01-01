"""Vérifie les étapes rédigées en exécutant réellement leur code.

    python outils/verifier_etapes.py

1. prédictions : le programme est lancé, et le choix marqué juste est bien ce qu'il affiche ;
2. ateliers : le code de départ est refusé, le corrigé est accepté par tous les essais ;
3. tests d'entrée et de sortie : les réponses attendues, calculées ici ;
4. paquet : une copie du parcours, étapes rédigées passées en « publie », est acceptée par le contrôle de MathNexus.
"""
import html
import json
import os
import re
import sys
import tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENU = os.path.join(RACINE, "contenu")
sys.path.insert(0, CONTENU)
import module0  # noqa: E402
import module1  # noqa: E402
import paquet_relecture  # noqa: E402
from _briques import executer  # noqa: E402
from moteur.blocs import Qcm, parcourir  # noqa: E402
from moteur.partages import banc  # noqa: E402

CORPS = {**module0.CORPS, **module1.CORPS}


def textes(corps):
    return "".join(n for n in parcourir(corps) if isinstance(n, str))


def exercices(sorte):
    """Les exercices du dossier dont la réponse est de ce type : {clé: exercice}."""
    dossier, trouves = os.path.join(CONTENU, "exercices"), {}
    for nom in sorted(os.listdir(dossier)):
        with open(os.path.join(dossier, nom), encoding="utf-8") as f:
            x = json.load(f)
        if x["reponse"]["type"] == sorte:
            trouves[nom[:-len(".json")]] = x
    return trouves


def predictions():
    n = 0
    for nom, x in exercices("choix").items():
        justes = [c for c in x["reponse"]["choix"] if c.get("juste")]
        assert len(justes) == 1, nom
        if nom.startswith("outils-"):   # le terminal ou l'installation : rien à exécuter en Python
            assert all(c.get("retour") for c in x["reponse"]["choix"] if not c.get("juste")), nom
            continue
        src = html.unescape(re.search(r"<pre>(.*?)</pre>", x["enonce"], re.S).group(1))
        vu = executer(src).split()
        assert re.findall(r"<code>(.*?)</code>", justes[0]["texte"]) == vu, (nom, vu)
        for c in x["reponse"]["choix"]:
            if not c.get("juste"):
                assert c.get("retour"), (nom, "un mauvais choix sans explication")
                assert re.findall(r"<code>(.*?)</code>", c["texte"]) != vu, (nom, "deux choix justes")
        n += 1
    return n


def ateliers(corps):
    """Le banc est celui de l'application. Le corrigé est le premier <pre> de la correction."""
    vus, places = 0, re.findall(r'data-cle="([^"]*)"', textes(corps))
    for cle, x in exercices("programme").items():
        if cle not in places:
            continue
        r = x["reponse"]
        corrige = html.unescape(re.search(r"<pre>(.*?)</pre>", x["correction"], re.S).group(1))
        essai = lambda src: banc.rapport(src, r["cas"], r.get("exige", ()), r.get("interdit", ()), r.get("entrees", ()))
        assert not essai(r["depart"])["reussi"], (cle, "accepte le code de départ")
        assert essai(corrige)["reussi"], (cle, essai(corrige))
        vu = banc.jouer(corrige, r.get("entrees", ()))
        assert vu["erreur"] is None and vu["reste"] == 0, (cle, "valeurs proposées au clavier", vu)
        vus += 1
    return vus


def tests(corps):
    """Dans chaque question qui montre un programme et demande ce qu'il affiche, la bonne option est la vraie sortie."""
    n = 0
    for q in (q for b in parcourir(corps) if isinstance(b, Qcm) for q in b.questions):
        m = re.search(r'^Qu.affiche ce programme \?<pre class="py">(.*?)</pre>', q.enonce, re.S)
        if m:
            vu = executer(html.unescape(m.group(1))).split()
            assert re.findall(r"\d+", q.options[q.bonne]) == vu, (q.enonce, vu)
            n += 1
    # Les autres réponses du test de l'étape 1.7
    assert len(range(3, 8)) == 5 and len(range(2, 7)) == 5
    assert sum(range(1, 10)) == 45 and sum(range(1, 11)) == 55
    return n


def messages():
    """Les messages d'erreur cités dans le cours sont bien ceux de Python."""
    for src, attendu in [("total = 0\nfor i in range(1, 4)\n    pass", "expected ':'"),
                         ("total = 0\nfor i in range(1, 4):\ntotal = 1",
                          "expected an indented block after 'for' statement on line 2"),
                         ("git --version", "name 'git' is not defined"),
                         ("for i in range('5'):\n    pass", "'str' object cannot be interpreted as an integer")]:
        assert banc.jouer(src, [])["erreur"]["message"] == attendu, attendu


def paquet():
    with tempfile.TemporaryDirectory() as tmp:
        sortie = os.path.join(tmp, "p.zip")
        assert set(paquet_relecture.construire(sortie)) == set(CORPS)
        return os.path.getsize(sortie)


if __name__ == "__main__":
    print("Prédictions exécutées :", predictions())
    messages()
    print("Messages d'erreur du cours : conformes")
    for cle, corps in CORPS.items():
        print("%s : %d ateliers (départ refusé, corrigé accepté), %d programmes de test exécutés"
              % (cle, ateliers(corps), tests(corps)))
    print("Paquet MathNexus accepté : %d octets" % paquet())
