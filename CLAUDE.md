# CLAUDE.md : parcours Python, Git et Bash

À lire au début de chaque conversation, avec `SUIVI.md`. Mettre à jour « État » à la fin.

## But

1. Alseny maîtrise Python, Git et Bash **sans IA**. 2. Le parcours qui l'a servi est publié dans MathNexus.
Si les deux s'opposent, son apprentissage passe d'abord. Tout est en français simple.

## Règles

- **Jamais plus d'une étape d'avance**, même s'il le demande un soir de motivation : lui rappeler cette règle.
- Une étape devient `publie` seulement quand Alseny le décide, après avoir réussi son test de sortie.
- Ne jamais montrer une solution avant son essai. Une question à la fois.
- Prévenir quand une notion n'a pas encore été vue. Avant l'étape 2.1, pas de fonctions : ateliers `programme`.
- Données fictives. Aucun secret. Réseau et attaques : sa machine ou un laboratoire autorisé.
- Ni le moteur ni la plateforme ne se modifient depuis ce dépôt : décrire le besoin.
- Jamais de crédits ElevenLabs sans coût annoncé et accord. Script vidéo validé avant production.
- Une clé publiée ne change jamais (`cles.lock`). Le slug `python-de-zero` ne change plus après le premier import.

## Commandes

```bash
pip install -r requirements.txt
python outils/verifier_etapes.py      # exécute tout le code du cours, les corrigés, et essaie le paquet
moteur verifier
python outils/paquet_relecture.py      # le paquet envoyé en brouillon dans MathNexus (étapes écrites, brouillons compris)
python outils/video/tuto.py outils/video/tutos/<clé>.py   # la vidéo, voix gratuite (pip install edge-tts soundfile numpy)
moteur construire --brouillons        # aperçu dans _apercu/
cd _apercu && python -m http.server   # http://localhost:8000
```

## Organisation

```
contenu/registre.py       les 11 modules et 74 étapes
contenu/moduleN.py        le cours : CORPS["<clé>"] = etape(…)
contenu/_briques.py       pas_a_pas, prediction, programme, exemple (le code des exemples est exécuté à la construction)
contenu/exercices/        prédictions (« choix ») et ateliers (« programme », format 5) : écrits une fois pour le site et pour l'application
contenu/pages.py          l'accueil et python.json (données lues par modele/python.js)
modele/                   python.js et python.css
outils/video/             la fabrique des vidéos (éditeur, variables, console) ; scripts/ à valider avant production
videos/                   les vidéos et leurs sous-titres
```

Le site publié montre les étapes `publie`. Les brouillons sont dans `/apercu/`, sans lien depuis l'accueil.

## Pour écrire une étape

Modèle : `py-boucle-for` dans `contenu/module1.py`. Un atelier = un fichier dans `contenu/exercices/`, placé par
`programme("<clé>")` ; son corrigé est le premier `<pre>` de `correction`, que `outils/verifier_etapes.py` exécute.
Une prédiction dont le nom commence par `outils-` parle du terminal : son énoncé n'est pas exécuté.
Le banc d'essai est celui du moteur (`moteur/partages/banc.py`), le même que dans l'application.

## Besoins notés pour le moteur

- Les exercices ne sont pas affichés sur le site public : `modele/python.js` le fait ici (choix et programmes).
- La v0.8.0 (format 5) n'a pas d'étiquette : `requirements.txt` épingle son commit.

## Envoi vers MathNexus

Après chaque fusion ici, lancer « Relais Python » dans `mathnexus-terminale` (il a déjà la clé). Le paquet arrive **en brouillon** :
Alseny le relit et le publie dans l'application. Tant qu'il reste des brouillons, les vidéos sont lues dans `/apercu/`.
Les ateliers s'exécutent dans l'application. Un lien vers le site s'écrit `module-1.html?etape=<clé>` : avec une ancre, l'application le prendrait pour une étape à elle.

## État

- 27/12/2026 : plan accepté, test de niveau passé (1.1, 1.2, 1.3 sautées). **Étape pilote 1.7 écrite, en brouillon, avec sa vidéo** :
  Alseny la suit, dit ce qui n'est pas clair, puis on fixe le modèle.
- Alseny a demandé (27/12) de fusionner directement ici et d'envoyer en brouillon dans l'application, où il valide.
- 01/01/2027 : Alseny a réussi le test de sortie de 1.7 (5 sur 5) ; l'étape est `verifie`, il décide de la publier. Ses deux
  erreurs y sont ajoutées. Étape 0.1 écrite, sans vidéo (script à lui montrer). Ne pas écrire 0.2 avant qu'il ait réussi 0.1.
- 30/12/2026 : ateliers passés au format 5 (exécutés dans l'application). Pages est activé.
