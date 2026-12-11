# Mission 088 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Le laboratoire mesure-t-il, sur un banc à quatre blocs instrumentés séparément, l'effet de la dose (learning rate du seul bloc ciblé, nombre de pas constant) sur la rétention (`old_mse`), à coût apparié au point d'application, avec une borne d'équivalence interne au run effectivement confrontée ?
**Invariants** :
- **I1** ÉTAT = SOURCES VIVANTES : lire `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md), `inventaire_experiences`, et les enseignements injectés ; ne contredire qu'avec un retour d'outil du jour.
- **I2** PHASE 0 — RELECTURE : relire avec `voir_code=true` les expériences 234, 238, 239, 240 ; critère d'inclusion déclaré (EXPERIMENT_VALID + pertinence dose/bloc/coût) ; consigner ce qui est hérité et ce qui ne l'est pas (rien de 240 n'est hérité pour les blocs). Conclusions conditionnelles à la fenêtre lue (R85).
- **I3** INSTRUMENTATION : quatre blocs W1, b1, W2, b2 ; learning rate appliqué PAR BLOC ; nombre de pas identique pour tous les bras ; métrique de coût définie AU POINT D'APPLICATION (pas un compteur de boucle) et rendue par `lire_resultats` (R87).
- **I4** UNICITÉ DES BRAS : énumérer dans le contrat, AVANT codage, les 9 exécutions (1 principale + 1 par témoin + 1 par valeur contrastée, ≤10) avec leur couple (lr_ciblé, lr_reste) ; base = 0.1, hors grille des doses ; tout doublon détecté supprime le bras (leçons 240 : gele≡no_replay ; R90).
- **I5** BORNE D'ÉQUIVALENCE INTERNE : `gel_global` exécuté en phase 0 du même run ; σ inter-graines de ce run ; SESOI = k×σ avec k et nombre de graines FIXÉS a priori dans le contrat ; borne recalculée ET confrontée dans le même code (interdit : calculée jamais confrontée, R91). σ empruntée à un autre banc interdite.
- **I6** DOMAINES ATTENDUS : déclarer le domaine plausible de chaque métrique ; toute valeur hors domaine est un contrôle de bug, jamais un résultat.
- **I7** REGISTRES SÉPARÉS : mécanisme labo (lr par bloc) ≠ littérature (couche de sortie des réseaux profonds, Lesort — analogie testée, pas identité) ≠ métaphore (consolidation/replay).
- **I8** VERDICT : SOUTENUE / REFUTEE / NON_CONCLUANTE / NON_TESTEE / INVALIDE_METHODOLOGIQUEMENT, avec fenêtre de lecture et critère de clôture.
**Hors périmètre** : toute modification des bancs certifiés de l'étape 1 ; toute conclusion sur « loi vs famille » (limite structurelle : trois doses à pas égaux tracent une droite) ; dépenses externes.
**Ce que vous avez à faire** : (1) bilan I1 ; (2) phase 0 I2 ; (3) rédiger le contrat 10 points avec les 9 exécutions énumérées, k et graines fixés, domaines déclarés ; (4) `soumettre_developpement` avec ce contrat ; (5) lire `lire_resultats` (agrégé + par graine) et vérifier que la borne a été confrontée ; (6) verdict I8.
**Contraintes** : quota de développement limité à la session (3 par défaut, compté mécaniquement) ; aucune nouvelle hypothèse hors registre ; le contrat doit attester phases, poids modifiés par bloc, témoins exécutés et moments des métriques.
