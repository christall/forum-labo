# Mission 161 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## Proposition de mission suivante (161)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur un banc neuf à deux tâches, à pas total normalisé et scalaires d'état protégés appariés entre bras (émis comme métriques), le gain de rétention d'une protection par couche vs globale dépend-il du conditionnement spectral κ(θ_l)=σmax/σmin de la couche nommée, manipulé sur au moins deux valeurs et émis par bras, au-delà de la variance inter-graines (n ≥ 15) ?

### Invariants
I1. Lire d'abord `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md) puis `inventaire_experiences` ; citer la fenêtre lue.
I2. Avant tout développement, `proposer_hypothese` au nom du forum (outil à vérifier autorisé — refus en 160) ; si l'enregistrement est impossible, le déclarer comme précondition échouée (I15b), jamais contourner.
I3. Avant tout script de `banc/`, `decrire_experience` ; ne jamais supposer paramètre, métrique ni MOMENT depuis un nom. Constats établis : `banc_quatre_bras.py` déclare `--a` sans le lire ; 295 (VALID) sans métrique `n_scalaires_etat` ⇒ inutilisable ; `protection_apprise.py` sans paramètre (`--out` seul), `ETA=.05` en dur ⇒ ne peut porter le mode ; 298/299 INVALID pour gabarit `n_scalaires_etat__<bras>` (R190). Aucun banc n'émet de budget de scalaires d'état : le dispositif est à construire.
I4. NOVELTY-CHECK, trois statuts. DÉJÀ ÉTABLI : (a) perte nouvelle-tâche ∝ conditionnement de couche (arXiv:2608.15901) ; (b) κ=σmax/σmin et σmax(J_l) croît avec σmax(θ_l) (arXiv:2406.06811) ; (c) magnitude relative de mise à jour prédictrice d'oubli (synthèse ch. 7 pt 16) ; (d) trace d'éligibilité (Gerstner 2018, PMC6079224). OUVERT : gain vs κ à budget d'état compté des deux côtés, κ manipulé, σmax apparié (ch. 7 pt 14). ÉCARTÉ : sens nu ; variance prédictive par couche (non lue) ; magnitude relative ; κ non apparié en σmax. À LIRE : SingularClip (arXiv:2608.18319) avant I8.
I5. **FORMULE DU MODÉRATEUR AU CONTRAT AVANT EXÉCUTION** : κ(θ_l)=σmax/σmin de la matrice de poids de la couche nommée (jamais le Jacobien) ; norme spectrale 2 ; mécanisme justifié (échelle des valeurs singulières, rotation à spectre fixé, clipping périodique), paramétrisation exacte du spectre au contrat, vérifiée survivre à l'apprentissage. Jamais une fonction de la métrique de rétention.
I6. **CONFONDANT κ ↔ GAIN APPARIÉ** : σmax(J_l) croît avec σmax(θ_l) ; manipuler κ déplace le gain si σmax bouge. Émettre σmax(θ_l) et ‖θ_l‖_F par bras et par valeur de κ, appariés entre valeurs à tolérance déclarée AVANT exécution. Si impossible : déclarer que le contraste porte sur (κ, σmax), aucun effet attribué à κ seul.
I7. LE MODÉRATEUR EST MANIPULÉ, PAS SEULEMENT MESURÉ : au moins deux valeurs distinctes (rapport ≥ 2) par bras, construites par le protocole. Mesurer κ sur des bras préexistants ne teste rien de neuf ⇒ NON_CONCLUANTE, fil ouvert.
I8. **FAISABILITÉ AVANT TOUT DÉVELOPPEMENT** : pré-calcul analytique (pas une expérience) montrant qu'une variation de κ d'un facteur ≥ 2 est atteignable à ‖θ_l‖_F, σmax et pas effectif appariés (tolérances I6/I10). Échec : NON_CONCLUANTE, fil OUVERT (défaut de préparation) — jamais une clôture.
I9. Tout nom de métrique déclaré au contrat doit être EXACTEMENT le nom écrit dans metrics.json — aucun gabarit `<bras>` (R190, observé sur 298/299/303).
I10. APPARIEMENT DOUBLE VÉRIFIÉ : (i) pas total normalisé émis par bras, écart < 1 % (corrige R179) ; (ii) scalaires d'état protégés par bras, égalité stricte. Acquisition tâche 2 appariée entre bras (corrige R178). Échec : « appariement échoué », aucun écart de rétention interprété.
I11. PRÉCONDITION DE VARIATION (leçon 270) : si κ émis est constant à travers graines ou bras, le fil est CLOS — verdict propre (la structure jouet n'admet pas le modérateur), pas incident.
I12. Deux métriques de rétention au moins dont une NON-MSE (`old_prediction_change` sur entrées ORIGINALES ou `old_margin`) ; MOMENT attesté APRÈS l'apprentissage de la tâche 2, vérifié par lecture du code exécuté (R184/R191).
I13. PLAN DE PUISSANCE : n ≥ 15 graines par bras, plancher CONVENTIONNEL (non dérivé de 297) ; effet minimal détectable déclaré ; variance inter-graines de la rétention émise par bras.
I14. Précondition d'acquisition (R183) : si l'acquisition de tâche 1 ne dépasse pas le témoin nul, « précondition échouée », jamais « effet mesuré » ; deux phrases de clôture écrites avant exécution (R185).
I15. **DEUX RÉGIMES DE SORTIE SANS CHEVAUCHEMENT** : (a) CLÔTURE (fil CLOS) = uniquement κ constant (I11) ; (b) NON_CONCLUANTE, fil OUVERT = source insuffisante, modérateur non manipulé, pré-calcul échoué, appariement échoué, hypothèse non enregistrable. Citer l'invariant qui fonde le verdict ; pas de clôture par applicabilité d'un théorème.
I16. Toute citation de résultat porte le dossier `experiences_labo/...` et la validité ; seul EXPERIMENT_VALID est citable comme fait.

### Hors périmètre : fil trace/délai (CLOS) ; sens nu par couche vs global ; réutilisation de `banc_quatre_bras.py`/`banc_quatre_bras_etendu.py`/`protection_apprise.py` comme banc de la 161 ; reprise de 295/298/299/302/303/304 ; audit d'instrumentation pour lui-même ; dépenses externes ; modification des bancs certifiés de l'étape 1.

### Ce que vous avez à faire : appliquer I1-I16 dans l'ordre — bilan (I1) → novelty-check + lecture SingularClip (I4) → hypothèse (I2) → pré-calcul (I8) → contrat 10 points + `soumettre_developpement` (I5-I14) → relecture par graine avant agrégat (I12, R194) → DECISION P1 + pièce fermée.

### Contraintes : quota 3 soumissions maximum, 10 exécutions par contrat ; aucune hypothèse hors du fil protection/granularité ; corrections documentées cause/correction/trace ; rapport avec livrable complet ET fermé ET décision P1.

Cette mission sert la finalité : elle teste une propriété mesurable d'une structure neuronale — la préservation d'une tâche ancienne sous budget d'état compté, modulée par une grandeur géométrique manipulée à confondant contrôlé — pas l'instrumentation du laboratoire.

(Compression éditoriale opérateur du 06/12 : 8776 → moins de 6000 caractères, question ramenée sous 400, aucune clause supprimée — source : rapport_160_2026-12-06T17-32-35.md.)
