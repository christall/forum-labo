# Qualification de l'interface d'exécution — Mission 014 §4 (19/11/2026)

Livrable A. Cause technique vérifiée du défaut 013, correctif opérationnel,
test de qualification réel. **Sans LLM : tous les faits ci-dessous sont issus
du code exécuté et des fichiers produits.**

## 1. Cause technique des 10/10 échecs de la mission 013 (vérifiée dans le code)

Chaîne causale complète (chaque maillon vérifié dans le code réel) :

1. `_plan_executions_contractuelles(contrat, parametres_base)`
   (forum.py) construit le plan : l'**exécution principale** reçoit
   `parametres_base` = `{}` — jamais les paramètres du contrat. Seuls les
   témoins reçoivent `{parametre: valeur}` et les valeurs contrastées
   `{nom: valeur}`.
2. `sandbox_experience.ExecutionLocaleBubblewrap.executer` (origine
   `"nouveau"`) transmet chaque paramètre en CLI : `--<cle> <valeur>`.
3. Le code candidat de la mission 013 déclarait ses arguments argparse avec
   `required=True` → `parse_args()` échouait avec exit 2 sur l'exécution
   principale (0 argument transmis) ET sur chaque témoin (1 seul des N
   arguments requis transmis) → 10/10 échecs, avant la première attestation.
4. Le faux diagnostic « script dans banc/ » (violation R1) du Documentaliste
   a consommé les tours 4-5 : la cause était dans le code soumis, pas dans
   le banc.

## 2. Correctif (§4.2) : contrôle PRÉALABLE de lancabilité

Solution retenue : **les scripts doivent démarrer sans argument externe +
vérification automatique avant lancement** (la plus robuste : un default
absent est un défaut du script, pas une valeur à deviner ; et la moins
intrusive : aucune valeur de paramètre n'est inventée par le système).

- `sandbox_experience.verifier_lancabilite_plan(code, plan,
  fournis_automatiques=())` : analyse AST de la signature argparse (littérale
  seulement), refuse **avant toute exécution** si :
  1. un argument **requis** (`required=True`, ou positionnel sans
     default/nargs `?`/`*`) n'est pas fourni par CHAQUE exécution du plan
     (y compris l'exécution principale, lancée avec `{}`) ;
  2. un paramètre du plan n'est **pas déclaré** en option longue par le
     script (→ « unrecognized arguments » garanti) ;
  3. un **positionnel requis** est déclaré (la transmission ne fournit que
     des `--option valeur` : il ne peut jamais être satisfait).
  **Ne bloque que sur preuve certaine** : signature illisible (noms
  dynamiques, code non analysable) → `indecidable=True`, l'exécution décide.
- Câblé dans `outil_soumettre_developpement` (forum.py) et
  `outil_demander_experience` (forum.py, `--out` compté comme fourni
  automatiquement) : refus = événement `soumission_incompatible` + message
  correctif, **aucune tentative consommée, aucun dossier de run, aucune
  ligne au registre**. Rendu UI ajouté dans live_server.py
  (case `soumission_incompatible`).

## 3. Tests de régression et de qualification (§4.3)

`tests/test_interface_lancabilite.py` — 13 tests :

- **Régression du défaut 013** : code à arguments `required=True` + contrat
  à témoins → refus AVANT exécution, 0 run créé, 0 ligne au registre,
  événement émis, raisons précises (« ne fournit pas le(s) argument(s)
  requis --a, --condition, --seed »).
- **Transmission réelle** (backend local, même sémantique CLI que bwrap) :
  le script enregistre `sys.argv` dans metrics.json — exécution principale :
  `argv == []` (defaults lus) ; témoin : `argv == ["--condition", "temoin"]` ;
  contraste : `argv == ["--a", "0.25"]`. Sortie exploitable récupérée par
  l'outil.
- **Cas limites** : paramètre non déclaré refusé, positionnel requis refusé,
  positionnel `nargs="?"` accepté, `store_true` sans default accepté, noms
  dynamiques → indécidable (non bloqué), sans argparse : plan vide accepté /
  paramètres refusés, `--out` fourni automatiquement compté.

**Résultats** : local 292 tests OK (1 skip) ; VM 261 tests, 2F/2E = les 4
échecs préexistants documentés (banc/plasticite.py absent sur VM + chemins
RECHERCHE_IA), 0 régression.

## 4. Qualification réelle sur la VM (backend bubblewrap)

Exécutée le 19/11/2026 dans le thème labo-autonome (`.venv/bin/python`,
`ExecutionLocaleBubblewrap` réel, dossier /tmp/qualif-014-20261119) :

- **PRINCIPAL** : démarrage réel (exit 0), 0 argument transmis, defaults lus
  (`a=0.5`, `condition=memoire`), phase1 attestée (`_labo_evidence.jsonl`),
  métrique `retention=0.8` attestée, stdout exploitable, manifeste sha256
  `c29111845160090c…`.
- **TÉMOIN** : transmission réelle `--condition temoin` (argv vérifié dans
  metrics.json), condition témoin exécutée (`retention=0.2` attestée),
  sortie récupérée.
- **CONTRÔLE NÉGATIF** : le code du défaut 013 est refusé par le contrôle
  préalable avec 2 raisons précises — dans l'environnement réel.

## 5. Déploiement

In-place sur la VM (inodes 273870/263841/272938 préservés — hardlinks
multi-thèmes intacts, y compris recherche-ia qui partage le moteur comme
pour tous les correctifs précédents). Backups
`backups/*.avant-lancabilite-20261119`. Fichiers VM vérifiés byte-à-byte
identiques au local. `admin.py` n'importe pas forum.py : la prochaine
session prend le code sans redémarrage. Incident de patch (hunk tronqué
d'une ligne, return non fermé) détecté par py_compile, réparé par
restauration + ré-application : procédure de reprise bornée conforme au §11.
