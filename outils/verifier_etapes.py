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
import shutil
import subprocess
import sys
import tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENU = os.path.join(RACINE, "contenu")
sys.path.insert(0, CONTENU)
import module1  # noqa: E402
from _briques import executer  # noqa: E402
from _harnais import HARNAIS  # noqa: E402
from moteur.blocs import Qcm, parcourir  # noqa: E402

BANC = {}
exec(HARNAIS, BANC)
CORRIGES = {"for-moyenne": module1.MOYENNE_CORRIGE, "for-somme": module1.SOMME_CORRIGE,
            "for-admis": module1.ADMIS_CORRIGE, "for-reste": module1.RESTE_CORRIGE}


def textes(corps):
    return "".join(n for n in parcourir(corps) if isinstance(n, str))


def predictions():
    dossier, n = os.path.join(CONTENU, "exercices"), 0
    for nom in sorted(os.listdir(dossier)):
        with open(os.path.join(dossier, nom), encoding="utf-8") as f:
            x = json.load(f)
        src = html.unescape(re.search(r"<pre>(.*?)</pre>", x["enonce"], re.S).group(1))
        vu = executer(src).split()
        justes = [c for c in x["reponse"]["choix"] if c.get("juste")]
        assert len(justes) == 1, nom
        assert re.findall(r"<code>(.*?)</code>", justes[0]["texte"]) == vu, (nom, vu)
        for c in x["reponse"]["choix"]:
            if not c.get("juste"):
                assert c.get("retour"), (nom, "un mauvais choix sans explication")
                assert re.findall(r"<code>(.*?)</code>", c["texte"]) != vu, (nom, "deux choix justes")
        n += 1
    return n


def ateliers(corps):
    vus = 0
    for brut in re.findall(r'data-programme="([^"]*)"', textes(corps)):
        d = json.loads(html.unescape(brut))
        essai = lambda src: BANC["rapport"](src, d["cas"], d["exige"], d["interdit"])
        depart, corrige = essai(d["depart"]), essai(CORRIGES[d["id"]])
        assert depart["consigne"] or not all(c["ok"] for c in depart["cas"]), (d["id"], "accepte le code de départ")
        assert not corrige["consigne"] and all(c["ok"] for c in corrige["cas"]), (d["id"], corrige)
        r = BANC["jouer"](CORRIGES[d["id"]], d["entrees"])
        assert r["erreur"] is None and r["reste"] == 0, (d["id"], "valeurs proposées au clavier", r)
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
                         ("for i in range('5'):\n    pass", "'str' object cannot be interpreted as an integer")]:
        assert BANC["jouer"](src, [])["erreur"]["message"] == attendu, attendu


def paquet():
    with tempfile.TemporaryDirectory() as tmp:
        copie = os.path.join(tmp, "parcours")
        shutil.copytree(RACINE, copie, ignore=shutil.ignore_patterns(".git", ".venv", "_*site", "_apercu", "_paquet", "node_modules"))
        registre = os.path.join(copie, "contenu", "registre.py")
        with open(registre, encoding="utf-8") as f:
            s = f.read()
        for cle in module1.CORPS:
            s, n = re.subn(r'(E\("%s".*?)(, statut="\w+")?\),\n' % cle, r'\1, statut="publie"),\n', s, count=1, flags=re.S)
            assert n == 1, cle
        with open(registre, "w", encoding="utf-8") as f:
            f.write(s)
        for commande in (["verifier", "--maj-cles"], ["paquet", "--sortie", os.path.join(tmp, "p.zip")]):
            r = subprocess.run([sys.executable, "-m", "moteur", *commande], cwd=copie, capture_output=True, text=True)
            assert r.returncode == 0, r.stdout + r.stderr
        return os.path.getsize(os.path.join(tmp, "p.zip"))


if __name__ == "__main__":
    print("Prédictions exécutées :", predictions())
    messages()
    print("Messages d'erreur du cours : conformes")
    for cle, corps in module1.CORPS.items():
        print("%s : %d ateliers (départ refusé, corrigé accepté), %d programmes de test exécutés"
              % (cle, ateliers(corps), tests(corps)))
    print("Paquet MathNexus accepté : %d octets" % paquet())
