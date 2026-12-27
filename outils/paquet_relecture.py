"""Le paquet à relire dans MathNexus : toutes les étapes écrites, brouillons compris.

    python outils/paquet_relecture.py [--sortie _paquet/python-de-zero.zip]

« moteur paquet » ne prend que les étapes en « publie ». Alseny relit dans l'application avant de décider : on travaille
donc sur une copie, où les étapes écrites passent en « publie ». Le registre du dépôt ne change pas, le site public non plus.
Dans l'application, le paquet arrive en brouillon : c'est Alseny qui le publie. Les vidéos et les ateliers sont lus dans
l'aperçu du site (/apercu/), seul endroit où les brouillons sont en ligne.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

from moteur.chargement import charger

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IGNORES = shutil.ignore_patterns(".git", ".venv", "_*site", "_apercu", "_paquet", "node_modules", "*.mp4")


def remplacer(chemin, motif, par):
    with open(chemin, encoding="utf-8") as f:
        texte, n = re.subn(motif, par, f.read(), count=1, flags=re.S)
    assert n == 1, (chemin, motif)
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte)


def construire(sortie):
    """Écrit le paquet et renvoie les clés des étapes qu'il contient."""
    ecrites = [e for e in charger(RACINE).parcours.etapes() if e.redigee]
    brouillons = [e.id for e in ecrites if not e.publiee]
    sortie = os.path.abspath(sortie)
    os.makedirs(os.path.dirname(sortie), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        copie = os.path.join(tmp, "parcours")
        shutil.copytree(RACINE, copie, ignore=IGNORES)
        videos = os.path.join(RACINE, "videos")   # le contrôle veut voir les fichiers ; inutile de les copier
        for nom in os.listdir(videos) if os.path.isdir(videos) else []:
            if nom.endswith(".mp4"):
                open(os.path.join(copie, "videos", nom), "w").close()
        for cle in brouillons:
            remplacer(os.path.join(copie, "contenu", "registre.py"),
                      r'(E\("%s".*?)(, statut="\w+")?\),\n' % re.escape(cle), r'\1, statut="publie"),\n')
        if brouillons:
            remplacer(os.path.join(copie, "parcours.toml"), r'(\nurl = "[^"]*/)"', r'\1apercu/"')
        for commande in (["verifier", "--maj-cles"], ["paquet", "--sortie", sortie]):
            r = subprocess.run([sys.executable, "-m", "moteur", *commande], cwd=copie, capture_output=True, text=True)
            if r.returncode:
                raise SystemExit(r.stdout + r.stderr)
    return [e.id for e in ecrites]


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("--sortie", default=os.path.join(RACINE, "_paquet", "python-de-zero.zip"))
    a = a.parse_args()
    print("Étapes du paquet :", ", ".join(construire(a.sortie)))
