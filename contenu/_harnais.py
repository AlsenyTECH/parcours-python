"""Le banc d'essai des ateliers « programme » : il lance le programme de l'élève avec des valeurs tapées au clavier.

L'atelier du moteur sait tester des fonctions, mais les étapes 1.x viennent avant les fonctions : l'élève écrit un
programme entier, avec input et print. Ce texte est exécuté dans le navigateur (par modele/python.js) et par
outils/verifier_etapes.py : les corrigés sont donc contrôlés avec exactement le même code que l'élève.
"""
HARNAIS = r'''
import ast, contextlib, io, json, re, traceback

FICHIER = "<ton programme>"

def expliquer(e):
    lignes = [f.lineno for f in traceback.extract_tb(e.__traceback__) if f.filename == FICHIER]
    if isinstance(e, SyntaxError):
        lignes, texte = [e.lineno], e.msg
    else:
        texte = str(e)
    return {"type": type(e).__name__, "ligne": lignes[-1] if lignes else None, "message": texte[:200]}

class Ecran(io.TextIOBase):
    """Ce que print affiche, gardé deux fois : seul, et avec les valeurs tapées au clavier."""
    def __init__(self):
        self.affiche, self.tout = [], []
    def write(self, s):
        self.affiche.append(s); self.tout.append(s)
        return len(s)

def jouer(code, entrees):
    ecran, reste = Ecran(), [str(v) for v in entrees]
    def saisie(invite=""):
        if not reste:
            ecran.tout.append(str(invite) + "\n")
            raise EOFError("EOF when reading a line")
        v = reste.pop(0)
        ecran.tout.append(str(invite) + v + "\n")
        return v
    erreur = None
    try:
        with contextlib.redirect_stdout(ecran):
            exec(compile(code, FICHIER, "exec"), {"__name__": "__main__", "input": saisie})
    except BaseException as e:
        erreur = expliquer(e)
    return {"erreur": erreur, "affiche": "".join(ecran.affiche), "tout": "".join(ecran.tout), "reste": len(reste)}

def nombres(texte):
    return [float(n.replace(",", ".")) for n in re.findall(r"(?<![\w.])-?\d+(?:[.,]\d+)?", texte)]

def controler_code(code, exige, interdit):
    """Les consignes sur le code lui-même. Renvoie une phrase, ou None si tout va bien."""
    try:
        arbre = ast.parse(code)
    except SyntaxError:
        return None
    if "for" in exige and not any(isinstance(n, ast.For) for n in ast.walk(arbre)):
        return "Le but est de t'entraîner sur « for » : ton programme n'en contient pas encore."
    noms = {n.id for n in ast.walk(arbre) if isinstance(n, ast.Name)}
    for nom in interdit:
        if nom in noms:
            return "N'utilise pas « %s » ici : le but est d'écrire la boucle toi-même." % nom
    return None

def rapport(code, cas, exige=(), interdit=()):
    lignes = []
    for c in cas:
        r = jouer(code, c["entrees"])
        ok = r["erreur"] is None and r["reste"] == 0
        if "nombres" in c:
            vus = nombres(r["affiche"])
            ok = ok and len(vus) == len(c["nombres"]) and all(abs(a - b) < 1e-6 for a, b in zip(vus, c["nombres"]))
        if "contient" in c:
            ok = ok and c["contient"].lower() in r["affiche"].lower()
        lignes.append({"nom": c["nom"], "ok": ok, "attendu": c["attendu"], "affiche": r["affiche"][:160],
                       "erreur": r["erreur"], "reste": r["reste"]})
    return {"consigne": controler_code(code, exige, interdit), "cas": lignes}

def envoyer(r):
    """Le moteur ne garde que 3000 caractères : on coupe un affichage trop long avant de l'envoyer à la page."""
    if "tout" in r:
        r = dict(r, tout=r["tout"][:1200] + ("\n(suite coupée)" if len(r["tout"]) > 1200 else ""), affiche="")
    print(json.dumps(r, ensure_ascii=False), end="")
'''
