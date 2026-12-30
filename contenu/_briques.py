"""Les briques propres à ce parcours. Elles renvoient du HTML simple, que le site et l'application affichent.

    pas_a_pas(code)      un programme qu'on fait avancer ligne par ligne, avec ses variables et son écran
    prediction(cle)      « que va-t-il afficher ? » : l'exercice contenu/exercices/<cle>.json (format 4)
    programme(cle)       un atelier où l'on écrit du Python : contenu/exercices/<cle>.json, réponse « programme » (format 5)

Sur le site, modele/python.js les rend interactives. Dans l'application, pas_a_pas est un tableau ; prediction et
programme sont des exercices suivis, et le programme s'exécute dans la leçon.
"""
import contextlib
import html
import io
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))


def _json(donnees):
    return html.escape(json.dumps(donnees, ensure_ascii=False), quote=True)


def code(src):
    """Un petit programme affiché, sans bouton."""
    return '<pre class="py">%s</pre>' % html.escape(src.strip("\n"))


def ecran(texte):
    """Ce que le terminal affiche."""
    return '<pre class="ecran">%s</pre>' % html.escape(texte.strip("\n"))


def executer(src):
    """Exécute un exemple du cours et renvoie ce qu'il affiche : l'écran montré n'est jamais recopié à la main."""
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(compile(src, "<exemple>", "exec"), {"__name__": "__main__"})
    return sortie.getvalue()


def exemple(src):
    return code(src) + ecran(executer(src))


def tracer(src):
    """Exécute `src` et note, après chaque ligne : la ligne, les variables, l'écran, et ce qui vient de se passer."""
    src = src.strip("\n")
    lignes, ns, sortie, brut = src.split("\n"), {"__name__": "__main__"}, io.StringIO(), []

    def photo():
        return ({k: repr(v) for k, v in ns.items() if not k.startswith("__")}, sortie.getvalue())

    def suivre(cadre, evenement, _):
        if cadre.f_code.co_filename != "<pas a pas>":
            return None
        if evenement == "line":
            brut.append((cadre.f_lineno, photo()))
        return suivre

    programme_ = compile(src, "<pas a pas>", "exec")
    ancien = sys.gettrace()
    with contextlib.redirect_stdout(sortie):
        sys.settrace(suivre)
        try:
            exec(programme_, ns)
        finally:
            sys.settrace(ancien)
    brut.append((None, photo()))

    etapes = []
    for (no, (avant, ecran_avant)), (suivante, (apres, ecran_apres)) in zip(brut, brut[1:]):
        texte = lignes[no - 1].strip()
        if texte.startswith("for "):
            var = texte.split()[1]
            retrait = len(lignes[no - 1]) - len(lignes[no - 1].lstrip())
            dedans = suivante is not None and suivante > no and (
                len(lignes[suivante - 1]) - len(lignes[suivante - 1].lstrip()) > retrait)
            dit = "%s prend la valeur %s." % (var, apres[var]) if dedans else "Il n'y a plus de valeur : la boucle est finie."
        elif ecran_apres != ecran_avant:
            dit = "L'écran affiche %s." % ecran_apres[len(ecran_avant):].strip()
        else:
            change = [k for k in apres if apres[k] != avant.get(k)]
            dit = " ".join("%s vaut maintenant %s." % (k, apres[k]) for k in change) or "Rien ne change."
        etapes.append({"ligne": no, "variables": apres, "ecran": ecran_apres, "dit": dit})
    return etapes


def pas_a_pas(src):
    src = src.strip("\n")
    etapes = tracer(src)
    lignes = "".join("<tr><td>%d</td><td><code>%s</code></td><td>%s</td></tr>"
                     % (e["ligne"], html.escape(src.split("\n")[e["ligne"] - 1].strip()), html.escape(e["dit"]))
                     for e in etapes)
    return ('<div class="pas" data-pas="%s">%s<div class="table-wrap"><table><thead><tr><th>Ligne</th><th>Code</th>'
            '<th>Ce qui se passe</th></tr></thead><tbody>%s</tbody></table></div></div>'
            % (_json({"code": src, "etapes": etapes}), code(src), lignes))


def lire_exercice(cle):
    with open(os.path.join(ICI, "exercices", cle + ".json"), encoding="utf-8") as f:
        return json.load(f)


def _place(cle, sorte):
    # Une clé mal écrite, ou du mauvais type, arrête la construction ici.
    assert lire_exercice(cle)["reponse"]["type"] == sorte, (cle, sorte)
    return '<div data-composant="exercice" data-cle="%s"></div>' % cle


def prediction(cle):
    return _place(cle, "choix")


def programme(cle, valide=False):
    """valide : sur le site, l'étape n'est validée qu'avec cet atelier réussi."""
    place = _place(cle, "programme")
    return '<div class="compte">%s</div>' % place if valide else place
