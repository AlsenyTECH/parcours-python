# -*- coding: utf-8 -*-
"""Tutos vidéo « au tableau » du parcours Python : la fabrique de mathnexus-terminale, avec du code, des variables et une console.

Un tuto s'écrit en Python (tutos/<nom>.py) : une phrase dite par la voix, et les gestes faits au tableau pendant qu'elle est dite.

    python outils/video/tuto.py outils/video/tutos/<nom>.py --brouillon images   # une image par phrase, sans voix
    python outils/video/tuto.py outils/video/tutos/<nom>.py                      # la vidéo, voix Henri (gratuite)

Voix edge-tts → minutage → capture de tableau.html (Playwright, 1920 × 1080) → ffmpeg → sous-titres. Sorties : videos/<nom>.mp4 et .vtt.
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
IPS = 20


def _g(type_, a=0.0, d=0.6, **k):
    k.update(type=type_, a=a, d=d)
    return k


def ecrire(id, x, y, texte, couleur="bleu", taille=34, a=0.0, d=None, gras=False, cadre=False):
    """Texte manuscrit ; le code s'écrit entre `…`."""
    return _g("ecrire", a, d if d is not None else max(0.6, 0.04 * len(texte)), id=id, x=x, y=y, texte=texte,
              couleur=couleur, taille=taille, gras=gras, cadre=cadre)


# ── Le code ─────────────────────────────────────────────────────────────────
def editeur(id, x, y, w, lignes, nom="programme.py", taille=36, pas=62, a=0.0, d=0.5):
    return _g("editeur", a, d, id=id, x=x, y=y, w=w, lignes=lignes, nom=nom, taille=taille, pas=pas)


def tape(id, n, texte, a=0.0, d=None):
    """Écrit la ligne n, caractère par caractère."""
    return _g("tape", a, d if d is not None else 0.07 * len(texte), id=id, n=n, texte=texte)


def indente(id, n, espaces, a=0.0, d=0.9):
    return _g("indente", a, d, id=id, n=n, espaces=espaces)


def hl(id, n, a=0.0):
    """Surligne la ligne n (None : aucune)."""
    return _g("hl", a, 0, id=id, n=n)


def marque(id, n, de, a_, style, a=0.0):
    """Marque les caractères [de, a_[ de la ligne n. style : espaces, rouge ou barre."""
    return _g("marque", a, 0, id=id, n=n, de=de, a_=a_, style=style)


def demarque(id, a=0.0):
    return _g("demarque", a, 0, id=id)


def variables(id, x, y, w, noms, a=0.0, d=0.5):
    return _g("variables", a, d, id=id, x=x, y=y, w=w, noms=list(noms))


def vaut(id, nom, valeur, a=0.0, d=1.4):
    return _g("vaut", a, d, id=id, nom=nom, valeur=str(valeur))


def console(id, x, y, w, h, a=0.0, d=0.5):
    return _g("console", a, d, id=id, x=x, y=y, w=w, h=h)


def affiche(id, texte, a=0.0):
    return _g("affiche", a, 0, id=id, texte=str(texte))


def vide(id, a=0.0):
    return _g("vide", a, 0, id=id)


def colonne(id, x, y, w, h, haut, bas, a=0.0, d=0.8):
    """Une colonne qui monte depuis la ligne y."""
    return _g("colonne", a, d, id=id, x=x, y=y, w=w, h=h, haut=haut, bas=bas)


def fleche(id, x1, y1, x2, y2, couleur="rouge", a=0.0, d=0.7, epaisseur=3.5):
    return _g("fleche", a, d, id=id, x1=x1, y1=y1, x2=x2, y2=y2, couleur=couleur, epaisseur=epaisseur)


def trait(id, x1, y1, x2, y2, couleur="rouge", a=0.0, d=0.5, epaisseur=3.5):
    return _g("trait", a, d, id=id, x1=x1, y1=y1, x2=x2, y2=y2, couleur=couleur, epaisseur=epaisseur)


def efface(ids="tout", garder=(), a=0.0, d=0.5):
    return _g("efface", a, d, id=None, ids=ids if ids == "tout" else list(ids), garder=list(garder))


class Tuto:
    def __init__(self, nom, titre, lent=False):
        """lent=True : rythme « très simple » (voix plus lente, vrais temps de pause entre les répliques)."""
        self.nom, self.titre = nom, titre
        self.lent = lent
        self.repliques = []
        self._section = ""
        self._note = ""

    def section(self, titre, note=None):
        self._section = titre
        if note is not None:
            self._note = note

    def note(self, texte):
        """Le bandeau vert du bas : l'idée à retenir du moment."""
        self._note = texte

    def dit(self, texte, *gestes, apres=None):
        if apres is None:
            apres = 0.9 if self.lent else 0.35
        morceaux = [texte]
        if self.lent and len(texte) > 170:
            # rythme simple : une phrase (ou deux courtes) à la fois, avec un vrai temps de pause entre elles ;
            # chaque geste suit le morceau où il tombe (« a » reste une fraction du texte entier).
            phrases = re.split(r"(?<=[.!?])\s+", texte)
            morceaux, cur = [], ""
            for ph in phrases:
                if cur and len(cur) + len(ph) > 150:
                    morceaux.append(cur)
                    cur = ph
                else:
                    cur = (cur + " " + ph).strip()
            if cur:
                morceaux.append(cur)
        total, debut = sum(map(len, morceaux)), 0
        for k, m in enumerate(morceaux):
            i0, i1, siens = debut / total, (debut + len(m)) / total, []
            for g in gestes:
                if i0 <= g["a"] < i1 or (k == len(morceaux) - 1 and g["a"] >= i1):
                    siens.append(dict(g, a=(g["a"] - i0) / (i1 - i0)))
            debut += len(m)
            self.repliques.append({"type": "voix", "texte": m, "gestes": siens,
                                   "section": self._section, "note": self._note, "apres": apres})

    def fait(self, *gestes, duree=1.0):
        self.repliques.append({"type": "silence", "texte": "", "gestes": list(gestes),
                               "section": self._section, "note": self._note, "duree": duree, "apres": 0})

    def pause(self, texte, secondes=6, titre="À toi !"):
        self.repliques.append({"type": "pause", "texte": texte, "titre": titre, "gestes": [],
                               "section": self._section, "note": self._note, "duree": secondes, "apres": 0.2})


def parle(texte):
    """Corrections de prononciation pour la voix de synthèse (le texte écrit reste dans les sous-titres)."""
    r = texte
    for a, b in [("P de", "P de"), ("×", " fois "), ("−", " moins "), ("≤", " inférieur ou égal à "), ("≥", " supérieur ou égal à "),
                 ("Ω", "oméga"), ("cœur", "cœur")]:
        r = r.replace(a, b)
    return re.sub(r"\s+", " ", r).strip()
def horodatage(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return "%02d:%02d:%06.3f" % (h, m, s)


def decouper(texte, maxi=90):
    """Sous-titres lisibles : on coupe d'abord aux fins de phrase, puis aux virgules, puis entre les mots ;
    un bout trop court est recollé au précédent."""
    phrases = re.findall(r"[^.!?;:]+[.!?;:»]*\s*", texte) or [texte]
    res = []
    for ph in (p.strip() for p in phrases):
        if not ph:
            continue
        while len(ph) > maxi:
            k = ph.rfind(", ", 0, maxi)
            if k < maxi // 3:
                k = ph.rfind(" ", 0, maxi)
            res.append(ph[:k + 1].strip())
            ph = ph[k + 1:].strip()
        res.append(ph)
    fus = []
    for r in res:
        if fus and (len(r) < 22 or len(fus[-1]) < 22) and len(fus[-1]) + len(r) + 1 <= maxi + 20:
            fus[-1] += " " + r
        else:
            fus.append(r)
    return fus


def ecrire_vtt(chemin, cues):
    lignes, n = ["WEBVTT", ""], 1
    for debut, duree, texte in cues:
        parts = decouper(texte)
        tot = sum(len(p) for p in parts)
        x = debut
        for p in parts:
            dd = duree * len(p) / tot
            lignes += [str(n), "%s --> %s" % (horodatage(x), horodatage(x + dd)), p, ""]
            x += dd
            n += 1
    open(chemin, "w", encoding="utf-8").write("\n".join(lignes))


def lire_audio(chemin, hz=24000):
    """Un fichier audio quelconque (mp3…) en tableau mono float32 à hz."""
    import numpy as np
    brut = subprocess.run(["ffmpeg", "-v", "error", "-i", chemin, "-f", "f32le", "-ac", "1", "-ar", str(hz), "-"],
                          check=True, capture_output=True).stdout
    return np.frombuffer(brut, dtype=np.float32).copy()


def voix_edge(nom="fr-FR-HenriNeural", hz=24000, rate="-4%"):
    """Voix neuronale Microsoft (edge-tts, gratuite, sans clé). Chaque réplique est mise en cache
    (outils/video/.cache-voix), si bien qu'une vidéo refaite garde exactement la même voix."""
    import asyncio
    import hashlib
    import numpy as np
    import edge_tts
    if os.path.exists("/root/.ccr/ca-bundle.crt"):
        os.environ.setdefault("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
    cache = os.path.join(ICI, ".cache-voix")
    os.makedirs(cache, exist_ok=True)
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")

    def dire(texte):
        cle = hashlib.sha1((nom + "|" + texte + ("" if rate == "-4%" else "|" + rate)).encode()).hexdigest()[:16]
        mp3 = os.path.join(cache, cle + ".mp3")
        if not os.path.exists(mp3) or os.path.getsize(mp3) == 0:
            for essai in range(4):
                try:
                    asyncio.run(edge_tts.Communicate(texte, nom, rate=rate, proxy=proxy).save(mp3 + ".tmp"))
                    os.replace(mp3 + ".tmp", mp3)
                    break
                except Exception as e:
                    print("  edge-tts, nouvel essai :", e, flush=True)
            else:
                raise RuntimeError("edge-tts indisponible")
        son = lire_audio(mp3, hz)
        # on retire les silences de début et de fin : les pauses sont gérées par le minutage.
        fort = np.where(np.abs(son) > 0.01)[0]
        if len(fort):
            son = son[max(0, fort[0] - int(0.03 * hz)): fort[-1] + int(0.08 * hz)]
        return son
    return dire


def produire(tuto, edge):
    import numpy as np
    import soundfile as sf
    hz = 24000
    dire = voix_edge(edge, hz, rate="-12%" if tuto.lent else "-4%")
    synth = lambda texte: dire(parle(texte))
    morceaux, actions, beats, cues = [], [], [], []
    t = 0.6
    morceaux.append(np.zeros(int(0.6 * hz), dtype=np.float32))
    for r in tuto.repliques:
        if r["type"] == "voix":
            son = np.asarray(synth(r["texte"]), dtype=np.float32)
            duree = len(son) / hz
            morceaux.append(son)
            cues.append((t, duree, r["texte"]))
        else:
            duree = r["duree"]
            morceaux.append(np.zeros(int(duree * hz), dtype=np.float32))
        beats.append({"debut": t, "fin": t + duree, "section": r["section"], "note": r.get("note", "")})
        for g in r["gestes"]:
            g = dict(g)
            g["debut"] = round(t + g.pop("a") * duree, 3)
            g["duree"] = g.pop("d")
            actions.append(g)
        if r["type"] == "pause":
            actions.append({"type": "pause", "debut": t, "duree": duree, "texte": r["texte"], "titre": r["titre"], "id": None})
        pause_apres = r.get("apres", 0)
        morceaux.append(np.zeros(int(pause_apres * hz), dtype=np.float32))
        t += duree + pause_apres
    total = t + 1.5
    morceaux.append(np.zeros(int(1.5 * hz), dtype=np.float32))
    actions.sort(key=lambda g: g["debut"])

    # dossier stable : une capture interrompue (machine redémarrée) reprend au dernier morceau fini
    tmp = os.path.join(os.path.expanduser("~"), ".rendu-tuto", tuto.nom)
    os.makedirs(tmp, exist_ok=True)
    wav = os.path.join(tmp, "voix.wav")
    sf.write(wav, np.concatenate(morceaux), hz)
    plan = os.path.join(tmp, "plan.json")
    contenu = json.dumps({"titre": tuto.titre, "beats": beats, "actions": actions, "total": total, "ips": IPS})
    if not os.path.exists(plan) or open(plan).read() != contenu:
        for f in os.listdir(tmp):
            if f.startswith("morceau-"):
                os.remove(os.path.join(tmp, f))
        open(plan, "w").write(contenu)
    muet = os.path.join(tmp, "muet.mp4")
    print("voix : %d min %02d ; capture des images…" % (int(total) // 60, int(total) % 60), flush=True)
    subprocess.run(["node", os.path.join(ICI, "capturer.js"), plan, muet], check=True)
    dossier = os.path.join(RACINE, "videos")
    os.makedirs(dossier, exist_ok=True)
    sortie = os.path.join(dossier, tuto.nom + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", muet, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "64k",
                    "-ac", "1", "-shortest", "-movflags", "+faststart", sortie], check=True)
    ecrire_vtt(sortie[:-4] + ".vtt", cues)
    print("%s : %d min %02d, %.1f Mo, %d répliques" % (os.path.basename(sortie), int(total) // 60, int(total) % 60,
                                                    os.path.getsize(sortie) / 1e6, len(tuto.repliques)), flush=True)
    return plan


def charger(chemin):
    spec = importlib.util.spec_from_file_location("tuto_script", chemin)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, ICI)
    spec.loader.exec_module(m)
    return m.TUTO


def brouillon(tuto, dossier):
    """Minutage estimé (sans voix) et une image à la fin de chaque réplique : pour contrôler la mise en page."""
    actions, beats, t, fins = [], [], 0.6, []
    for r in tuto.repliques:
        duree = r.get("duree") or max(1.2, len(parle(r["texte"])) / 15.0)
        beats.append({"debut": t, "fin": t + duree, "section": r["section"], "note": r.get("note", "")})
        for g in r["gestes"]:
            g = dict(g); g["debut"] = round(t + g.pop("a") * duree, 3); g["duree"] = g.pop("d"); actions.append(g)
        if r["type"] == "pause":
            actions.append({"type": "pause", "debut": t, "duree": duree, "texte": r["texte"], "titre": r["titre"], "id": None})
        t += duree + r.get("apres", 0)
        fins.append(t - 0.05)
    actions.sort(key=lambda g: g["debut"])
    plan = os.path.join(tempfile.mkdtemp(), "plan.json")
    json.dump({"titre": tuto.titre, "beats": beats, "actions": actions, "total": t + 1, "ips": IPS}, open(plan, "w"))
    subprocess.run(["node", os.path.join(ICI, "capturer.js"), plan, dossier, "--images",
                    ",".join("%.2f" % f for f in fins)], check=True)
    print("brouillon : %d images dans %s, durée estimée %d min %02d" % (len(fins), dossier, int(t) // 60, int(t) % 60))


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[2] == "--brouillon":
        brouillon(charger(sys.argv[1]), sys.argv[3])
    else:
        produire(charger(sys.argv[1]), "fr-FR-HenriNeural")
