"""Les pages propres du parcours : l'accueil, et python.json (les prédictions et le banc d'essai des ateliers).

python.json n'est pas une page mais une donnée, lue par modele/python.js. Il ne contient que les exercices : ils
sont écrits une seule fois, dans contenu/exercices/, pour le site et pour l'application.
"""
import glob
import html
import json
import os

import moteur

ICI = os.path.dirname(os.path.abspath(__file__))
# Le banc d'essai du moteur, le même que dans l'application. Le fil Python du site ne rend que 3000 caractères : on
# coupe ce qui est trop long avant de l'envoyer à la page.
ENVOI = '''
def envoyer(fonction, args):
    r = {"jouer": jouer, "rapport": rapport}[fonction](*args)
    if "ecran" in r and len(r["ecran"]) > 1200:
        r = dict(r, ecran=r["ecran"][:1200], coupe=True)
    for c in r.get("cas", ()):
        c["obtenu"] = c["obtenu"][:160]
    print(json.dumps(r, ensure_ascii=False), end="")
'''


def pages(site):
    return {"index.html": accueil(site), "python.json": donnees()}


def donnees():
    exercices = {}
    for chemin in sorted(glob.glob(os.path.join(ICI, "exercices", "*.json"))):
        with open(chemin, encoding="utf-8") as f:
            exercices[os.path.splitext(os.path.basename(chemin))[0]] = json.load(f)
    with open(os.path.join(os.path.dirname(moteur.__file__), "partages", "banc.py"), encoding="utf-8") as banc:
        return json.dumps({"harnais": banc.read() + ENVOI, "exercices": exercices}, ensure_ascii=False)


def accueil(site):
    p = site.parcours
    publiees = sum(e.publiee for e in p.etapes())
    if publiees == 0:
        etat = "Le parcours est en cours d'écriture : aucune étape n'est encore publiée."
    else:
        etat = "%d étape%s sur %d %s." % (publiees, "s" if publiees > 1 else "", len(p.etapes()),
                                         "sont publiées" if publiees > 1 else "est publiée")
    modules = "".join(
        '<article class="mod-carte" data-module="%d" data-etapes="%s"><h3><a href="%s"><span class="mod-num">%d</span>%s</a></h3>'
        '<p>%s</p><div class="mod-prog"><i></i></div><p class="mod-prog-txt"></p><ol>%s</ol></article>'
        % (m.num, " ".join(e.id for e in m.etapes), m.fichier, m.num, html.escape(m.titre), html.escape(m.resume),
           "".join('<li data-id="%s"%s><span class="n">%s</span><a href="%s#%s">%s</a></li>'
                   % (e.id, ' class="redige"' if site.montre_cours(e) else "", p.numero(e.id), m.fichier, e.id,
                      html.escape(e.titre)) for e in m.etapes))
        for m in p.parties)
    corps = """%s
<main class="accueil">
  <section class="hero">
    <h1>Python, Git et Bash de zéro</h1>
    <p>Un parcours en français pour apprendre à écrire, tester, corriger et enregistrer un programme. Aucun
    prérequis en programmation. À la fin, une petite application scolaire, testée et mise en ligne.</p>
  </section>
  <p class="bandeau">%s</p>
  <h2 class="sec">Comment travailler</h2>
  <div class="howto">
    <div><p class="num">1</p><p><strong>Comprendre.</strong> Un problème concret, puis le programme ligne par ligne.</p></div>
    <div><p class="num">2</p><p><strong>Prédire.</strong> Tu devines ce qui s'affiche avant de lancer.</p></div>
    <div><p class="num">3</p><p><strong>Programmer.</strong> Tu écris le programme, des essais le vérifient.</p></div>
    <div><p class="num">4</p><p><strong>S'exercer.</strong> Trois exercices, puis le test de sortie.</p></div>
  </div>
  <p class="prog-txt" id="prog-globale"></p>
  <h2 class="sec">Les 11 modules</h2>
  <div class="mods">%s</div>
</main>
%s""" % (site.barre("index.html"), etat, modules, site.pied())
    return site.coquille(site.reglages.titre_long, corps)
