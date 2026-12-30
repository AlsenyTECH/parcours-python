/* Les trois outils du parcours : le programme pas à pas, les prédictions et les ateliers « programme ».
   Aucune dépendance. Python est exécuté dans un fil séparé, par le fichier atelier-worker.js du moteur. */
(function () {
  // module-1.html?etape=<clé> (lien venu de l'application) : ouvrir cette étape. site.js écoute l'ancre.
  var voulue = new URLSearchParams(location.search).get('etape');
  if (voulue && document.getElementById(voulue)) location.hash = voulue;
  var PREFIXE = 'python-';
  function el(balise, classe, texte) {
    var e = document.createElement(balise);
    if (classe) e.className = classe;
    if (texte !== undefined) e.textContent = texte;
    return e;
  }
  function html(classe, contenu) { var e = el('div', classe); e.innerHTML = contenu; return e; }
  function bouton(texte, classe, action) {
    var b = el('button', classe, texte); b.type = 'button'; b.addEventListener('click', action); return b;
  }
  function lire(cle) { try { return localStorage.getItem(PREFIXE + cle); } catch (e) { return null; } }
  function garder(cle, v) { try { localStorage.setItem(PREFIXE + cle, v); } catch (e) {} }

  var donnees = null;
  function charger() {
    if (!donnees) donnees = fetch('python.json').then(function (r) {
      if (!r.ok) throw new Error('python.json : ' + r.status);
      return r.json();
    }).catch(function (e) { donnees = null; throw e; });
    return donnees;
  }

  // ----- 1. pas à pas -----
  document.querySelectorAll('[data-pas]').forEach(function (hote) {
    var d = JSON.parse(hote.dataset.pas), n = 0;
    hote.replaceChildren();
    hote.append(el('p', 'lab', 'Pas à pas'));
    var scene = el('div', 'pas-scene'), prog = el('div', 'pas-code'), droite = el('div', 'pas-etat');
    var lignes = d.code.split('\n').map(function (t, i) {
      var l = el('div', 'pas-ligne'); l.append(el('span', 'pas-no', String(i + 1)), el('code', '', t));
      prog.append(l); return l;
    });
    var vars = el('div', 'pas-vars'), sortie = el('pre', 'ecran');
    droite.append(el('p', 'pas-titre', 'Les variables'), vars, el('p', 'pas-titre', "L'écran"), sortie);
    scene.append(prog, droite);
    var dit = el('p', 'pas-dit'); dit.setAttribute('role', 'status');
    var avant = bouton('Reculer', 'btn ghost', function () { n--; montrer(); });
    var suite = bouton('Exécuter la ligne suivante', 'btn', function () { n = n < d.etapes.length ? n + 1 : 0; montrer(); });
    var barre = el('div', 'atelier-b'); barre.append(avant, suite);
    hote.append(scene, dit, barre);
    function montrer() {
      var e = n ? d.etapes[n - 1] : null, vieux = n > 1 ? d.etapes[n - 2].variables : {};
      lignes.forEach(function (l, i) { l.classList.toggle('ici', !!e && e.ligne === i + 1); });
      vars.replaceChildren();
      var noms = e ? Object.keys(e.variables) : [];
      if (!noms.length) vars.append(el('span', 'pas-vide', 'aucune pour le moment'));
      noms.forEach(function (k) {
        var v = el('span', 'pas-var' + (vieux[k] !== e.variables[k] ? ' change' : ''));
        v.append(el('span', '', k), el('strong', '', e.variables[k])); vars.append(v);
      });
      sortie.textContent = e && e.ecran ? e.ecran : ' ';
      dit.textContent = e ? 'Ligne ' + e.ligne + '. ' + e.dit : "Rien n'est encore exécuté. Quelle ligne va s'exécuter en premier ?";
      avant.disabled = n === 0;
      suite.textContent = n < d.etapes.length ? 'Exécuter la ligne suivante' : 'Recommencer';
    }
    montrer();
  });

  // ----- 2. prédictions : les exercices à choix du format 4 -----
  var NIVEAUX = ['', 'Application', 'Entraînement', 'Défi'];
  function prediction(hote, x, numero) {
    hote.className = 'prediction';
    var tete = el('p', 'lab', 'Prédiction ' + numero + ' : ' + x.titre + ' (' + NIVEAUX[x.niveau || 1].toLowerCase() + ')');
    var choix = el('div', 'pred-choix'), retour = el('div', 'pred-retour'), indices = el('div', 'pred-indices'), vus = 0;
    retour.setAttribute('role', 'status');
    x.reponse.choix.forEach(function (c) {
      var b = bouton('', 'pred-c', function () {
        choix.querySelectorAll('button').forEach(function (o) { o.classList.remove('juste', 'faux'); });
        b.classList.add(c.juste ? 'juste' : 'faux');
        retour.className = 'pred-retour ' + (c.juste ? 'juste' : 'faux');
        retour.innerHTML = c.juste ? '<p><strong>Juste.</strong></p>' + x.correction
          : '<p><strong>Non.</strong></p>' + (c.retour || '') + '<p>Relis le code et choisis à nouveau.</p>';
        if (c.juste) { plus.hidden = true; choix.querySelectorAll('button').forEach(function (o) { o.disabled = true; }); }
      });
      b.innerHTML = c.texte; choix.append(b);
    });
    var plus = bouton('Un indice', 'btn ghost', function () {
      indices.append(html('', x.indices[vus++]));
      if (vus >= x.indices.length) plus.hidden = true; else plus.textContent = 'Un autre indice';
    });
    plus.hidden = !(x.indices || []).length;
    hote.replaceChildren(tete, html('pred-enonce', x.enonce), choix, retour, indices, plus);
  }
  // La classe « atelier » dit au site que l'étape n'est validée qu'avec cet atelier réussi.
  document.querySelectorAll('.compte').forEach(function (h) { h.classList.add('atelier'); });
  var places = document.querySelectorAll('[data-composant="exercice"]');
  if (places.length) charger().then(function (d) {
    document.querySelectorAll('section.lesson').forEach(function (s) {
      var numeros = { choix: 0, programme: 0 };
      s.querySelectorAll('[data-composant="exercice"]').forEach(function (h) {
        var x = d.exercices[h.dataset.cle], sorte = x.reponse.type;
        (sorte === 'programme' ? atelier : prediction)(h, x, ++numeros[sorte]);
        if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([h]).catch(function () {});
      });
    });
  }, function () {
    places.forEach(function (h) { h.textContent = 'Exercice non chargé : ouvre le site en ligne, ou recharge la page.'; });
  });

  // ----- 3. ateliers « programme » -----
  // Même fil Python que l'atelier du moteur (assets/atelier-worker.js) : une boucle infinie ne bloque pas la page.
  var fil = null, DELAI = 10000;
  function executer(code, etat, retour) {
    var minuteur = null, neuf = !fil;
    if (neuf) { etat('Chargement de Python (une dizaine de Mo la première fois)…'); fil = new Worker('assets/atelier-worker.js'); }
    function finir(r) { clearTimeout(minuteur); if (r.casse) { fil.terminate(); fil = null; } retour(r); }
    function envoyer() {
      etat('Exécution…');
      minuteur = setTimeout(function () {
        finir({ casse: true, erreur: 'Arrêté après 10 secondes : ton programme ne se termine pas. Cherche une boucle qui tourne sans fin.' });
      }, DELAI);
      fil.postMessage({ code: code, tests: [] });
    }
    fil.onmessage = function (ev) {
      if (ev.data.type === 'pret') envoyer();
      else if (ev.data.type === 'resultat') finir(JSON.parse(ev.data.json));
      else finir({ casse: true, erreur: "Python n'a pas pu se charger. Vérifie ta connexion, puis réessaie." });
    };
    fil.onerror = function () { finir({ casse: true, erreur: "Python n'a pas pu se charger. Vérifie ta connexion, puis réessaie." }); };
    if (!neuf) envoyer();
  }
  var MOTS = {
    SyntaxError: "erreur d'écriture : Python ne comprend pas la ligne", IndentationError: 'erreur de décalage : les espaces au début de la ligne',
    TabError: 'mélange de tabulations et d\'espaces', NameError: 'nom inconnu : variable jamais créée, ou mal écrite',
    TypeError: 'mauvais type : par exemple un texte à la place d\'un nombre', ValueError: 'bonne sorte de donnée, mais valeur impossible à convertir',
    ZeroDivisionError: 'division par zéro', EOFError: 'le programme demande une valeur de plus que celles qui sont tapées',
    UnboundLocalError: 'variable utilisée avant d\'avoir une valeur', AttributeError: "cet objet n'a pas ce nom"
  };
  function erreur(e) {
    var p = el('div', 'prog-erreur');
    p.append(el('code', '', (e.ligne ? 'line ' + e.ligne + '\n' : '') + e.type + ': ' + e.message));
    p.append(el('p', '', (e.ligne ? 'Ligne ' + e.ligne + '. ' : '') + (MOTS[e.type] ? e.type + ' : ' + MOTS[e.type] + '.' : 'Lis le type, puis la ligne, puis le message.')));
    return p;
  }
  function atelier(hote, x, numero) {
    var d = x.reponse, cle = 'programme-' + hote.dataset.cle, vus = 0;
    d.entrees = d.entrees || [];
    var valide = !!hote.closest('.compte');
    hote.className = 'programme';
    var indices = el('div', 'pred-indices');
    var plus = bouton('Un indice', 'btn ghost', function () {
      indices.append(html('', x.indices[vus++]));
      if (vus >= x.indices.length) plus.hidden = true; else plus.textContent = 'Un autre indice';
    });
    plus.hidden = !(x.indices || []).length;
    // Le corrigé attend un premier test.
    var corrige = el('details', 'prog-corrige');
    corrige.append(el('summary', '', 'Voir le corrigé'), html('', x.correction));
    corrige.hidden = !lire(cle + '-essai');
    hote.replaceChildren(el('p', 'lab', 'Atelier ' + numero + ' : ' + x.titre + ' (' + NIVEAUX[x.niveau || 1].toLowerCase() + ')'),
      html('pred-enonce', x.enonce));

    var zone = el('textarea', 'at-code'); zone.value = lire(cle) || d.depart; zone.spellcheck = false;
    zone.rows = d.depart.split('\n').length + 5; zone.setAttribute('aria-label', 'Ton programme Python');
    zone.setAttribute('autocapitalize', 'off'); zone.setAttribute('autocorrect', 'off');
    zone.addEventListener('input', function () { garder(cle, zone.value); });
    zone.addEventListener('keydown', function (ev) {
      var a = zone.selectionStart, b = zone.selectionEnd, v = zone.value, ajout = null;
      if (ev.key === 'Tab' && !ev.shiftKey) ajout = '    ';
      else if (ev.key === 'Enter') {
        var ligne = v.slice(v.lastIndexOf('\n', a - 1) + 1, a);
        ajout = '\n' + ligne.match(/^ */)[0] + (/:\s*$/.test(ligne) ? '    ' : '');
      } else if (ev.key === 'Escape') zone.blur();
      if (ajout === null) return;
      ev.preventDefault(); zone.setRangeText(ajout, a, b, 'end'); garder(cle, zone.value);
    });
    var etiquette = el('label', 'prog-clavier', 'Valeurs tapées au clavier, une par ligne (pour « Exécuter ») ');
    var clavier = el('textarea', 'at-code'); clavier.value = d.entrees.join('\n'); clavier.rows = Math.max(2, d.entrees.length);
    clavier.spellcheck = false; etiquette.append(clavier);
    var etat = el('span', 'atelier-etat'); etat.setAttribute('role', 'status');
    var res = el('div', 'atelier-res'); res.hidden = true;
    var b1 = bouton('Exécuter', 'btn ghost', function () {
      lancer('jouer', [zone.value, clavier.value.split('\n').map(function (s) { return s.trim(); }).filter(Boolean)], function (r) {
        res.append(el('p', 'lab', "L'écran"), el('pre', 'ecran', r.ecran || '(rien)'));
        if (r.coupe) res.append(el('p', 'at-info', 'Affichage trop long : la suite est coupée.'));
        if (r.erreur) res.append(erreur(r.erreur));
        else if (r.reste) res.append(el('p', 'at-info', 'Ton programme n\'a pas lu toutes les valeurs : il en reste ' + r.reste + '.'));
      });
    });
    var b2 = bouton('Tester mon programme', 'btn', function () {
      lancer('rapport', [zone.value, d.cas, d.exige || [], d.interdit || [], d.entrees], function (r) {
        var ok = r.cas.filter(function (c) { return c.ok; }).length, tout = r.reussi;
        res.append(el('p', tout ? 'at-ok' : 'at-ko', ok + ' essai' + (ok > 1 ? 's réussis' : ' réussi') + ' sur ' + r.cas.length));
        if (r.consigne) res.append(el('p', 'at-ko', r.consigne));
        var ul = el('ul', 'at-tests');
        r.cas.forEach(function (c) {
          var li = el('li', c.ok ? 'ok' : 'ko'); li.append(el('strong', '', c.nom));
          if (!c.ok) {
            li.append(el('div', '', 'Attendu : ' + c.attendu), el('div', '', 'Obtenu : ' + (c.obtenu.trim().replace(/\n/g, ' puis ') || 'rien')));
            if (c.erreur) li.append(erreur(c.erreur));
            else if (c.reste) li.append(el('div', '', 'Ton programme n\'a pas lu toutes les valeurs : il en reste ' + c.reste + '.'));
          }
          ul.append(li);
        });
        res.append(ul);
        garder(cle + '-essai', '1'); corrige.hidden = false;
        if (tout && valide && window.MCS) {
          var manque = window.MCS.etape(hote.closest('section.lesson'), 'atelier');
          res.append(el('p', 'at-ok', manque.length ? 'Il reste le test de sortie (temps 4) pour valider l\'étape.' : 'Étape validée.'));
        }
      });
    });
    var b3 = bouton('Réinitialiser', 'at-reinit', function () { zone.value = d.depart; garder(cle, d.depart); res.hidden = true; });
    var barre = el('div', 'atelier-b'); barre.append(b1, b2, b3, etat);
    hote.append(zone, etiquette, barre, res, indices, plus, corrige);

    function lancer(fonction, args, afficher) {
      b1.disabled = b2.disabled = true;
      function fini(message) { b1.disabled = b2.disabled = false; etat.textContent = ''; res.replaceChildren(); res.hidden = false; if (message) res.append(el('p', 'at-ko', message)); }
      charger().then(function (x) {
        // Les arguments passent en JSON, jamais collés dans du code Python.
        var appel = x.harnais + '\nenvoyer("' + fonction + '", json.loads(' + JSON.stringify(JSON.stringify(args)) + '))';
        executer(appel, function (t) { etat.textContent = t; }, function (r) {
          fini(r.erreur); if (!r.erreur) afficher(JSON.parse(r.sortie));
        });
      }).catch(function () { fini("L'atelier n'a pas pu se charger. Ouvre le site en ligne, ou recharge la page."); });
    }
  }
})();
