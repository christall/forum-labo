# SYNTHESE-TECHNIQUE — état après mission 269

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.
(Version resserrée : acquis antérieurs conservés en forme condensée ; le détail mission par mission est dans la synthèse banalisée et les rapports archivés.)

## Chapitre 1 — tanh 6→2 avec mémoire KV fusionnée

![Mémoire externe KV — structure (fusion λ=0,5)](schema-brique-kv.svg)
Structure et fonctionnement : couche tanh 6→2 dont l'état est conservé par une mémoire KV fusionnée (archives).
Propriétés testées et résultats :
- Conservation d'état par fusion KV — VALIDÉ (archives).
- Composition KV×rejeu sur ce montage — NON TESTÉE ; 330 est INVALIDE_METHODOLOGIQUEMENT.

## Chapitre 2 — linéaires des pilotes B/C

![Banc quatre bras — quatre stratégies face à l'oubli](schema-brique-rejeu.svg)
Structure et fonctionnement : réseaux linéaires des pilotes B et C, oubli catastrophique séquentiel.
Propriétés testées et résultats :
- Oubli catastrophique séquentiel — VALIDÉ (pilotes B/C).
- Rejeu contingent seul — VALIDÉ (228, 294).
- Importance paramétrique SI seule — VALIDÉ (295) mais NON INTERPRÉTABLE.

## Chapitre 3 — LIF 64

![Réseau LIF — impulsions, éligibilité, modulation](schema-brique-lif.svg)
Structure et fonctionnement : réseau de neurones impulsionnels LIF à 64 unités.
Propriétés testées et résultats :
- Couche LIF isolée — VALIDÉ (archives).
- Composition impliquant LIF — NON TESTÉE.

## Chapitre 4 — bancs historiques recherche-ia et composition rejeu × SI (P=17)
Structure et fonctionnement : bancs historiques ; puis tanh 6→2→1 (P=17), MSE, SGD lr=0.05, phase A 200 pas, ancrage si=1, phase B rejeu contingent + pénalité SI, phase neutre de mesure ; 2×2 × 16 graines.
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (272) ; audit contrat↔metrics.json CLOS (284/286/287/289 VALID ; 285/288 INVALID) ; fil granularité CLOS faute d'expérience valide.
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets VIVANTS ; point de calcul LOCALISÉ (197) ; I_s = B − A EXACTEMENT.
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 5 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID) ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ ; rejeu→old = −1.6986, rejeu→new = +0.5413.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; contraste CUMULATIF (R277) ; régime « petit » NON VIERGE (= 335).
- Statuts périmés récurrents — 23 en 231 ; 277/274 en 234 ; 344 en 236 ; 239 en 238 ; aucune en 241 ; UNE en 242, 244, 246, 248 et 261 ; aucune en 249, 254, 257, 258, 259, 260 et 262 ; DEUX en 251 ; QUATRE en 263 (262 ×1, 355 ×3) ; AUCUN en 264, 265 et 266 ; UNE en 266 : expérience 357 déclarée invalide au rapport alors que le registre indique EXPERIMENT_VALID (statut périmé, non retenu) ; AUCUN statut périmé en 267 et en 268 ; UNE en 269 : expérience 357 de nouveau déclarée invalide par la Critique alors que le registre indique EXPERIMENT_VALID (statut périmé, non retenu ; les chiffres de 357 cités en 269 sont des LECTURES d'interface, non des résultats de 269).

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 — tirage {informe, aleatoire, aucun} × rejeu {0,1}, P=17, 16 graines ; 332 — σ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0 ; 335 — trois tâches, ordres appariés A→B→C vs C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; diff_simple = old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée.
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ (206) : GEL TOTAL 17/17 (R220) ; informe ≡ aleatoire (32/32).
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ EN POPULATION (R²=0.99955).
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; SENS DÉJÀ TRANCHÉ (210) ; effet d'ordre (218) : inférence RETIRÉE.
- Identité de tâche entre ordres dans 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide 32/32 ; `retention_pos3` = 0 sur 32/32 ⇒ PAS un régime vierge ; pos3 = tâche COURANTE (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343, 344
Structure et fonctionnement : 337 (INVALID, 64 enr.) ; 340 (VALID, 16 × 3) ; 341 (VALID, 16 × 2) ; 342 (VALID, 32 × 3) ; 343 (7 cellules × 32 graines) ; 344 (VALID, 2 bras × 32).
Propriétés testées et résultats :
- 337 — budget substitué PRODUIT mais NON CERTIFIÉ ; dose NON APPARIÉE (≈2.65× / 1.75×) ; SIGNE INVERSE entre ordres ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé.
- 340, budget apparié — SATISFAIT À 0 % mais NON DISCRIMINANT (3200/3200/0) ; colonne `bras` DÉCORATIVE ; corr 0.9997 = REPRODUCTIBILITÉ.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, disp. 0.459) ; d_acq NON CERTIFIÉ (0.0913, 14/16, disp. 1.022) ; confondant `n_exemples_vus` PUBLIÉ, NON CONTRÔLÉ.
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs (32/32) ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; localisation inter-bras RÉFUTÉE (R277) ; fil rejeu/β/position CLOS sur fait lu.
- 343, code exécuté — `mse_A_apres_A` et `mse_C_pas1` écrites AVANT la phase C ⇒ bit-identiques PAR CONSTRUCTION.
- 344 — non-identifiance VALIDÉE : deux métriques bit-identiques sur 32 graines ; `retention_A_apres_3` 33.680822 vs 36.212129 ⇒ seules ces dernières portent une conclusion.
- Attribution des trois INVALID (337, 338, 339) — RÉFUTÉE comme imputable au gate : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — prototype memoire-test (p002) : instrumentation du cardinal de table et de l'identité des prédictions (355, 356, 357)

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)
Structure et fonctionnement : prototype `memoire-test` sous protocole p002 inchangé (`hash_runner` d9a3dc34c264f576 ; capacité 12 ; 5 tâches ; 4 motifs/tâche ; 3 pas/tâche ; dim 32 ; seeds [0,1,2]). Interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis`. La mémoire est une table associative bornée à 12 clés (plus-proche-voisin Hamming), sérialisée dans le dict d'état sous les champs `cles`, `n_evictions`, `valeurs`. La candidate 357 mesure le cardinal de TABLE (`_n_cles(proto)`, nombre de clés de la table) après `apprendre`, après `etat_vers`, et après `etat_depuis(etat_vers(...))`, avec témoin `table_vierge` et comparaison des prédictions de `repondre` entre état appris et copie de cet état dont la table est vidée. Artefact : 357 EXPERIMENT_VALID, manifeste `8cdfe7ce6ce4e497f6909b79646023de354c98d16d5ef74cff1ca75b446478b5`.
Propriétés testées et résultats :
- Cardinal de TABLE (et non cardinal de schéma) lu après `apprendre`, publié par graine et par pas — VALIDÉ : 4 → 8 → 12, plafonné à 12 ; la mesure de 263 (`len(etat)` = 3, cardinal de schéma) est ainsi remplacée par un cardinal de table effectif.
- Témoin `table_vierge` (état initial non appris, cardinal attendu 0) — VALIDÉ : [0, 0, 0] sur les 3 graines.
- Round-trip de sérialisation `etat_depuis(etat_vers(...))` — VALIDÉ : cardinal 12/12, non paresseux, reconstruction déterministe, pas d'aliasing.
- Instrumentation de l'éviction (`n_evictions` publié par pas et par graine) — NON TESTÉ : le prototype sérialise un compteur `n_evictions` mais celui-ci est ABSENT de toutes les métriques du banc (recherche `'evict'` vide sur le metrics.json).
- `acquisition` comme mesure de rétention — INVALIDE_METHODOLOGIQUEMENT (auto-référentielle) : `_evaluer` interroge `(m, m)` (cible = motif testé) et `repondre` renvoie la valeur de la clé identique (plus-proche-voisin Hamming) ⇒ `acquisition` = 1.0 sur 3 × 15 pas, sans exception ; ce n'est pas une mesure de rétention.
- `retention_tache_suivie` comme contraste — NON CONCLUANT : 1.0 sur 3 × 15 pas, métrique sans variance (R284/R179) ⇒ le volet B de I6 (`politique=lru|frequence`) n'a pas été déclenché.
- Écart inter-graines de `retention` et `generalisation` — NUL par construction : les deux métriques varient (0.5/0.667/1.0 et 0.6/0.75/1.0) mais IDENTIQUEMENT sur les trois graines, malgré des `hash_p2_avant` distincts (956b…/8038…/1670…) ⇒ tout usage inférentiel interdit.
- `cout` comme coût — INVALIDE comme coût : `cout` = `_n_cles(proto)`, c'est un CARDINAL, cohérent avec CAPACITE = 12.
- Indice interne d'éviction — NON CONCLUANT : `retention` = 0.5 au pas 4 est le seul indice que l'éviction retire des clés effectivement interrogées plus tard ; il n'atteste pas l'objet évincé.
- Désaccord de prédictions entre état appris et état vidé (I4.b) — NON INTERPRÉTABLE : désaccord [20, 20, 20] sur p2↔p3 ; il oppose un PPV Hamming sur ≤ 12 clés à un vecteur nul et mesure l'ACCÈS et le chemin de repli, PAS la persistance d'un contenu sous éviction.
- Statut de I7.ii (« la table porte réellement les motifs ») — NON INTERPRÉTABLE : ni satisfait ni réfuté en portée ; le contrôle discriminant (interroger `repondre` sur les motifs effectivement évincés, au-delà des 12 conservés) n'a pas été exécuté (hors plan gelé, quota 3/6, aucun mandat).
- `retention_tache_suivie` = −1.0000 de la documentation v002 — INVALIDE_METHODOLOGIQUEMENT : arithmétiquement impossible pour une précision bornée, n'entre dans aucun rapport (I5).
- Verdict de mission 263 — NON CONCLUANTE (P1, 24 décisions) ; 356 reste EXPERIMENT_INVALID ; aucun delta intra-version, aucun contraste de capacité substituée, aucun ré-emploi de 356 n'a été introduit.
- Code exécuté de 357, fonction `_evaluer` (266) — `retention` est calculée sur un ensemble CROISSANT de motifs : `precedents = [m for tp in range(t) for m in motifs[tp]]`, puis `ret = _exactitude(proto, [(m,m) for m in precedents])`, tandis que `cout = _n_cles(proto)` est plafonné à CAPACITE = 12 ⇒ le dénominateur de `retention` croît (4→8→12→16→20 motifs) alors que la table reste à 12 clés : la décroissance de `retention` (1.0, 1.0, 1.0, 0.6667, 0.5 aux tâches 0-4) est ATTENDUE PAR CONSTRUCTION dès que le cardinal demandé dépasse la capacité, indépendamment de toute politique d'éviction.
- Attribution de la décroissance de `retention` à la politique d'éviction — RÉFUTÉ : le mécanisme observé est un artefact de formule (dénominateur croissant sur table plafonnée), pas un effet d'éviction ; la prémisse « cout constant + retention qui chute ⇒ la politique contribue » confond cardinal DEMANDÉ (croissant : 16 puis 20 motifs) et cardinal EN TABLE (constant 12).
- Contribution mesurable de la politique d'éviction dans 357 — NON OBSERVABLE : `retention` est constante entre les 3 pas d'une même tâche (0.6667 × 3 à t=3 ; 0.5 × 3 à t=4) alors que `cout` reste à 12 ; `desaccord_p2_p2prime_par_motif` = [0,0,0], hashes P2/P2′ identiques, `aliasing_p2_p3` = [False × 3] ⇒ aucune contribution intra-tâche attribuable à la politique sous la politique unique LRU de p002.
- Contraste de deux politiques d'éviction (LRU vs fréquence) sur ce prototype — NON TESTÉ : 357 ne teste qu'une politique ; aucune politique alternative n'est exécutée ; l'effet d'une politique alternative sous p003 est inconnu.
- Égalité inter-graines des courbes de 357 — CONSTATÉE : `retention` 1.0/1.0/1.0/0.6667/0.5 et `cout` 4/8/12/12/12 identiques sur les graines 0, 1 et 2 ⇒ aucune variabilité inter-graines exploitable pour une inférence sur cette métrique.
- Découpage de `retention` en matrice `R[i,j]` par tâche d'origine sous p002 inchangé — NON RECEVABLE comme mission : p002 déclare `"metrique_retention_tache": 1`, donc la `retention` publiée est R[i,1] pour tout i (axe j épinglé par paramètre) ; découper sans déplacer de facteur (capacité, nombre de tâches, dureté des motifs) serait un re-mesurage habillé (I5).
- Verdict de mission 266 — NON CONCLUANTE au sens propre : désignation pure, quota 0/0, aucune expérience soumise, aucun marqueur de résultat posé ; P1 = SOUTENUE (12 décisions) ; FINAL_GATE LIVRABLE_HOLD (inférences implicites non résolues) ; DRIFT_NONE ; aucun incident.
- Déclarabilité du protocole p003 (capacité > 12 et/ou n_taches > 5) par les agents (267) — NON ATTESTÉE : `lire_prototype` établit que p003 est un bloc JSON du runner, non déclarable par les agents ; le désaccord sur la RAISON du blocage (« l'interface manque » vs « la mesure sans rejeu n'est pas constructible au registre, états post-rejeu ») n'est pas tranché.
- Matrice `R[i,j]` à dénominateur fixe (exactitude sur les seuls motifs de la tâche d'origine j) — NON TESTÉE : aucune expérience soumise en 267 ni en 269 ; la publication par colonne par le runner est INFÉRÉE des métriques agrégées, non lue dans le code.
- Re-lisibilité des états `etat/v002` et `etat/v003` par le bac à sable — NON ATTESTÉE ; la re-lecture d'un état post-rejeu mesurerait une politique sur un état contaminé (j=1 déjà écrasée par `rejeu_plan [[2,1],[3,1]]`).
- Forme du compteur de fréquence de v003 (décroissance ou non) — NON ATTESTÉE : code non lu ; l'inférence « sans décroissance » n'est pas attestée ; la question reste ouverte après 269.
- Distance inter-motifs sous `dim=32, bruit_bits=2` — INCONNUE ; le niveau de bruit RELATIF n'est pas déclaré (confondant possible si banc et runner diffèrent en `dim`/bruit relatif).
- Verdict de mission 267 — NON TESTÉE (P1, 24 décisions, dernière par la Critique) : quota intact, aucune expérience soumise, aucune hypothèse enregistrée, aucune inférence déclarée ; FINAL_GATE LIVRABLE_REJECTED sur deux composants bloquants (mission_conflict : la question de la mission enfreint l'interdiction « LRU vs fréquence sous p002 » qu'elle porte elle-même ; active_question : aucune question active acceptée, rédaction non autorisée) ; DRIFT_NONE ; aucun incident ; 0,6366 USD (71 appels).
- Clôture du fil éviction sur un négatif (I8) — NON PRONONCÉE : un négatif sous compteur sans décroissance et sans publication des compteurs par clé serait localisé à l'INSTRUMENT, pas à la politique ; les trois contrôles de revue de code (moment de la mesure, mécanisme invoqué, ordre de grandeur) sont posés comme CRITÈRES, non appliqués faute de code p003 à auditer.
- Verdict de mission 269 (suite directe du fil éviction sous p002) — NON TESTÉE (P1, 24 décisions, dernière par la Critique) : quota de développement INTACT, aucune expérience soumise, aucune hypothèse enregistrée, aucune inférence déclarée, aucune expérience VALID relue (« expériences valides relues : aucune ») ; FINAL_GATE LIVRABLE_REJECTED sur deux composants bloquants (mission_conflict : la question exacte de 269 demande une mesure « par le runner », ce que le même énoncé interdit ; active_question : aucune question active sélectionnée, rédaction non autorisée) ; DRIFT_NONE ; aucun incident ; 0,6012 USD (73 appels modèles, 0 recherche web).
- Étape 0 de 269 (lire le calcul de rétention du runner AVANT de fixer R[i,j], I2) — NON FRANCHIE : `eval/runner.py` n'est pas accessible (le hash `d9a3dc34c264f576` est la seule attestation disponible) et aucun banc de `banc/` ne porte ce calcul ⇒ la définition de R[i,j] n'est PAS fixée depuis le code lu ; le seul calcul de rétention effectivement LU reste celui du banc de 357 (`_evaluer`, dénominateur croissant — chapitre 8 ci-dessus), qui n'est pas celui du runner.
- Constructibilité de `R[i,j]` par le runner (I3) — NON ATTESTÉE : cas I7(iii) déclenché en portée ; le livrable de 269 est un PARAMÈTRE RUNNER BLOQUANT NOMMÉ (nom exact, valeur actuelle, valeur requise), pas un résultat de mesure ; aucun chiffre de 269 n'est opposable.
- Publication conjointe de `R[i,j]` et de l'agrégat de `retention` (exigence de publication posée en 269) — NON SATISFAITE : exigence posée, non satisfaite faute de R[i,j] constructible ; ce n'est pas une condition de validité démontrée.
- Ordre d'agrégation de `retention` (graines × tâches) — NON DÉCLARÉ : aucune lecture ne le donne ; question ouverte après 269.
- Datation de la documentation `PROTOTYPE.md` (décrit-elle p001 ou p002 ?) — NON TRANCHEÉE : question de datation reformulée en 269, sans lien de causalité avec `cout` ; l'attribution de l'échec des décompositions de `cout` à la doc a été RETIRÉE (R286).
- Règle de comptage de `cout` — CONTRADICTION INTERNE NON RÉSOLUE (item e du livrable de 269) ; `cout:+0.0000`/`-0.0000` pour v003 et v004 est cohérent avec « exemples fixés par protocole », mais v003 porte AUSSI `retention:+0.1842` et `acquisition:-0.4000`.
- Clôture du fil éviction (I7 de 269) — NON PRONONÇABLE : l'issue (i) « IC bootstrap recouvrant zéro partout » est INOPÉRANTE faute de R[i,j], et la résolution est FINIE ET GROSSIÈRE (bornée, non « trois valeurs de moyenne ») ; l'issue (iii) est retenue en portée (paramètre bloquant nommé), sans que cela ferme l'axe.

## Chapitre 9 — désignation de la suite : bilan + novelty-check (missions 268 et 269)

![Le défaut d'instrument — canal inerte (R200)](schema-defaut-instrument.svg)
Structure et fonctionnement : missions de DÉSIGNATION / de PROPOSITION pure (quota de développement 0 ou intact). Le laboratoire lit les sources vivantes (synthèses, inventaire, `lire_prototype`), conduit un novelty-check sourcé sur les candidats finalistes (ressources archivées en trois états de confiance), puis écrit une proposition de mission successeur autonome et la juge en P1. Aucun code produit, aucune hypothèse créée, aucune expérience soumise : la seule production est un document de décision. En 269 le mode est ouvert et la mission est portée par la proposition écrite en 268.
Propriétés testées et résultats :
- Désignation par novelty-check sourcé sur le bilan réel des acquis (268) — VALIDÉ pour la session 268 : P1 = SOUTENUE (10 décisions, dernière par la Critique), proposition 269 complète et autonome ; FINAL_GATE LIVRABLE_OK, DRIFT_NONE, aucun incident ; 0,5767 USD (49 appels modèles + 9 recherches).
- Proposition du labo en mode ouvert (269) — NON ABOUTIE : le gate rejette le livrable sur `mission_conflict` (la question canonique de la mission enfreint une interdiction qu'elle porte elle-même : « le runner est la SEULE source de vérité de l'évaluation ») et sur `active_question` (aucune question active sélectionnée) ; la sortie alternative `proposer_angle` est REFUSÉE MÉCANIQUEMENT ⇒ impasse NOMMÉE, non contournée ; P1 = NON_TESTEE ×24.
- Exhaustivité de la couverture des preuves dans une mission de désignation/proposition — SANS OBJET : « expériences valides relues : aucune » ; le gate `couverture_preuves` est rendu N/A (la mission dispense de toute exigence de preuve expérimentale) et 99 expériences VALID restent non relues ni écartées — ce n'est pas un manque de la session, c'est son périmètre.
- Marquage des résultats déclarés — AUCUN marqueur `##H…#`/`##E…#` posé en 268 ni en 269 : aucune hypothèse, aucune expérience ; le gate `claims_experimentales` est PASS sur ce constat ; en 269, pas même un marqueur complet pour nier.
- Chiffres v002/v003/v004 cités en session — NON OPPOSABLES : ce sont des LECTURES D'INTERFACE (`lire_prototype`), pas des résultats produits par les sessions 268/269 ; ils ne peuvent étayer aucune conclusion propre à ces sessions ; aucun recalcul n'a été conduit (R286).
- Statut des sources du novelty-check — MIXTE et déclaré : GEM 2017 (Lopez-Paz & Ranzato) et alphaXiv « Recency Is Near-Optimal for LLM Prefix Caches » sont [CLAIM_SUPPORTE] ; « What Should an Agent Remember? » (arXiv:2610.00366) et le protocole equal-byte MDPI sont [CLAIM_SUPPORTE] ; **ARC (Megiddo & Modha, FAST 2003) reste [URL_OK] SEULEMENT (lu=false)** ⇒ le mécanisme hybride récence+fréquence est PUBLIÉ, son comportement sur ce prototype reste INCONNU. La frontière rétention ≠ récupération sous budget K strictement fixé est [CLAIM_SUPPORTE] (arXiv:2610.00366), et le dénominateur fixe par tâche est un standard publié (GEM, NeurIPS 2017) ⇒ la proposition 269 ne revendique aucune nouveauté méthodologique, elle applique un standard au prototype.
- Contradiction documentation ↔ protocole sur le nombre de tâches (doc « 3 tâches » vs p002 `n_taches: 5`) — NON RÉSOLUE : réserve NON BLOQUANTE signalée par le Critique et l'arbitre en 268, REPORTÉE au lancement de 269, et TOUJOURS OUVERTE après 269.
- Réserve de canal sur I4 (attestations de la candidate ≠ mesures du runner) — CONSIGNÉE, non bloquante ; à intégrer dans toute version relancée.
- Confondant trajectoire/valeur (lecture en valeur finale sur une référence qui s'érode) — DÉSACCORD CONSERVÉ, non résolu ; couvert comme condition d'interprétation (I8) dans la proposition.
- Positions RÉFUTÉES en 269, à ne pas réintroduire — « IC dégénéré par construction » (mécanisme non démontré, écarté par R286) ; « au plus 3 valeurs de moyenne à 3 graines » (arithmétiquement faux, remplacé par « résolution finie et grossière ») ; « 16 bits (doc) vs `dim: 32` (protocole) = deux descriptions incompatibles du même paramètre » (compare bits par motif et dimension) ; « la doc explique l'échec des décompositions de `cout` » (attribution causale gratuite) ; item (h) comme « condition de validité démontrée » (reste une exigence de publication).
- Clôture d'un axe par ces sessions — AUCUNE : ni 268 ni 269 ne produisent de verdict expérimental ni de négatif propre ; un REJECTED de gate n'est pas un négatif scientifique ; la grille d'avancement est inchangée sur le fond (aucun axe clos ni ouvert par 268 ni par 269).
