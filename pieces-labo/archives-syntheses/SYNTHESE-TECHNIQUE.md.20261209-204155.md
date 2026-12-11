# SYNTHESE-TECHNIQUE — état après mission 248 (désignation de la suite : bilan des acquis + novelty-check sourcé, proposition 249)

Format imposé : un chapitre par structure testée ; une propriété par ligne avec son résultat.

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
Structure et fonctionnement : bancs historiques recherche-ia ; puis tanh 6→2→1 (P=17), MSE, SGD lr=0.05, phase A 200 pas, ancrage si si=1, phase B rejeu contingent + pénalité SI, phase neutre de mesure ; 2×2 × 16 graines.
Propriétés testées et résultats :
- Fil dose/collapse — RÉFUTÉ comme voie (272) ; audit contrat↔metrics.json CLOS (284/286/287/289 VALID ; 285/288 INVALID) ; fil granularité CLOS faute d'expérience valide.
- I_s dans 324 — MORTE (identique ×4 cellules) ; primaires et budgets d'état VIVANTS ; témoin 'figee' NON EXÉCUTÉ ; point de calcul LOCALISÉ (197) ; I_s = B − A EXACTEMENT.
- Interaction rejeu × SI (329, 198) — ESTIMÉE : +0.3876, 16/16 en rétention ; acquisition HÉTÉROGÈNE ⇒ CONDITIONNELLE au régime.
- Effet simple du SI sans rejeu (334, 211) — NON ÉTABLI : +0.002013, IC [−0.010226 ; 0.012429], 12/16 ; fil SI CLOS comme NON TRANCHABLE sur P=17.

## Chapitre 5 — composition KV × rejeu : 325, 326, 330 (INVALIDE) puis 333
Structure et fonctionnement : banc KV × rejeu (325, 326, VALID) ; 330 (201) INVALIDE_METHODOLOGIQUEMENT ; 333 (209, VALID) : 2×2 kv × rejeu, 16 graines appariées, deux phases sur P=17, phase neutre de mesure.
Propriétés testées et résultats :
- Facteur KV sur les primaires de 325 — RÉFUTÉ (MSE identiques kv=0/kv=1) ; acquisition sous 330 DÉGRADÉE par chaque facteur ⇒ aucun bénéfice net revendicable.
- Interaction KV × rejeu sur 333 — NON CONCLUANTE : +0.0104, sd 0.0479, 10/16, IC (−0.0126 ; 0.0327) ⇒ borne ≲ 0.05 ; `I_kr` ABSENTE du code exécuté ; cinquième banc NON RECEVABLE (quatre artefacts VALID, ZÉRO verdict ⇒ I2).
- Statut de 330 — INVALIDE_METHODOLOGIQUEMENT (P1 de la 201) mais EXPERIMENT_VALID au REGISTRE ; témoin non satisfait ; facteur kv NON IDENTIFIÉ ; dérivée NON PUBLIÉE.
- « Trois agents convergents = trois validations indépendantes » — RÉFUTÉ ; conclusion autorisée AUCUNE : échec = résultat négatif propre sur l'INSTRUMENT.
- Interaction KV × rejeu PAR GRAINE sur 330 (228) — RÉFUTE les moyennes : I_old = +1.1596 (16/16), I_new = −0.1960 (16/16) ⇒ « aucune interaction » RÉFUTÉ, identité additive = ARTEFACT DE MOYENNE ; rejeu→old = −1.6986, rejeu→new = +0.5413.
- Code exécuté de 330 (228) — `kv=2` ≡ `kv=0` ; `predict` seulement après `_labo.phase('mesure')` ⇒ contraste CUMULATIF (R277).
- Régime « petit » invoqué en 228 — NON VIERGE : c'est le banc certifié 335.
- Statuts périmés récurrents — 270, 271, 330, 333, 340, 342 (23 occurrences en 231) ; 277 et 274 en 234 ; 344 en 236 ; 75 et 237 en 237 ; 239 en 238 ; 241 et 240 en 240 ; aucune en 241 ; UNE en 242 (268) ; UNE en 244 (268) ; UNE en 246 (268, même divergence rapport/registre) ; UNE en 248 (expérience 249 déclarée invalide par la Critique alors que le registre la donne EXPERIMENT_VALID).

## Chapitre 6 — banc 329, 331, 332, 335 : audits et bancs de mécanisme
Structure et fonctionnement : 329 (VALID, 16 graines) ; 331 — tirage {informe, aleatoire, aucun} × rejeu {0,1}, P=17, 16 graines ; 332 — σ {0 ; 0.005 ; 0.02} sur les POIDS, témoin σ=0 ; 335 — trois tâches, ordres appariés A→B→C vs C→B→A, rejeu RARE, 32 cellules (VALID).
Propriétés testées et résultats :
- Clés publiées de 329 — ONZE clés, 128/128 ; diff_simple ÉTABLIE comme old[(0,0)] − old[(1,0)] ; « double différence cachée » RÉFUTÉ.
- Témoin 'figee' de 329 — DISCRIMANT mais NON VALIDANT ; recalcul non reproductible graine 8 ⇒ INVALIDE au sens d'I4.
- Convention de signe des dérivées (210) — valeur publiée = OPPOSÉ EXACT du recalcul (corr −1.000) ; `max_abs_ecart_temoin_principal` de 334 INVALIDE comme dérivée (constante 0.0).
- « Masque informé > masque aléatoire apparié » — NON ÉTABLI ; facteur masque RÉFUTÉ comme mécanisme de rétention (206) : GEL TOTAL 17/17 paramètres (R220) ; informe ≡ aleatoire (32/32) ⇒ interaction NULLE PAR CONSTRUCTION ; gel partiel : AUCUNE dose mesurée.
- Contrôle no-op de 332 — VALIDÉ : e(σ=0)=0 exactement, 16/16 ; valide le CODE, PAS un résultat ; effet non nul mais hétérogène, signe NON CERTIFIÉ ; proportionnalité en σ ÉTABLIE EN POPULATION (R²=0.99955), NON exacte par graine.
- Effet de la position dans la séquence — NI ÉTABLI NI RÉFUTÉ ; SENS DÉJÀ TRANCHÉ (210) ⇒ I2 interdit de le reproposer ; effet d'ordre et identité de la tâche de départ (218) : inférence RETIRÉE.
- Identité de tâche entre ordres des clés `retention_pos*` de 335 — RÉFUTÉE (219) ; budget d'état apparié RÉFUTÉ (`n_rejeu_effectues` 0 vs 32–42).
- Graine publiée dans 335 (I8) — NON SATISFAIT : `seed` vide sur 32/32 ; `retention_pos3` = 0 exactement sur 32/32 ⇒ 335 n'est PAS un régime vierge ; sous `n_taches=3`, `pos3` est la tâche COURANTE, le témoin doit porter sur `pos1`/`pos2` (R277).

## Chapitre 7 — banc 337, 340, 341, 342, 343, 344
Structure et fonctionnement : 337 (INVALID, 64 enregistrements) ; 340 (VALID, 16 graines × 3 bras) ; 341 (VALID, 16 × 2) ; 342 (VALID, 32 × 3) ; 343 (224 enregistrements = 7 cellules × 32 graines) ; 344 (VALID, 2 bras × 32 graines).
Propriétés testées et résultats :
- 337 — budget substitué PRODUIT mais NON CERTIFIÉ ; dose de projection ACTIVE mais NON APPARIÉE (≈2.65× / 1.75×) ; SIGNE INVERSE entre ordres ; contrat EN GABARITS ⇒ EXPERIMENT_INVALID.
- 340 — NON CONCLUANTE : IC (+0.000166 ; +0.003157) excluant zéro mais du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ; axe testé ≠ axe sourcé ⇒ prémisse NON TESTABLE.
- 340, budget apparié — SATISFAIT À 0 % mais NON DISCRIMINANT (3200/3200/0) ; colonne `bras` DÉCORATIVE ; corr 0.9997 ⇒ REPRODUCTIBILITÉ, pas généralisation.
- 341 — NON CONCLUANTE : d_ret CERTIFIÉ (0.3507, dispersion 0.459), d_acq NON CERTIFIÉ (0.0913, 14/16, dispersion 1.022 > 0.5) ; confondant `n_exemples_vus` 200 vs 150 PUBLIÉ, NON CONTRÔLÉ.
- 342 — DÉSAPPARIEMENT STRUCTUREL des compteurs, constant sur 32/32 graines ; sous-puissance 1.459 × ⇒ fixer a priori 32 graines.
- 343 — égalité du travail d'apprentissage RÉFUTÉE (R276) ; localisation par écart inter-bras RÉFUTÉE (R277) ; fil rejeu / β / position CLOS sur fait lu.
- 343, code exécuté — `mse_A_apres_A` et `mse_C_pas1` écrites AVANT la phase C ⇒ bit-identiques entre bras PAR CONSTRUCTION ; `beta_rejeu ∈ {0.0, 0.05}` MANIPULÉ ; position textuelle d'une métrique NON SUFFISANTE.
- 344 — non-identifiance VALIDÉE : `mse_A_apres_A` (0.030841) et `mse_C_pas1` (41.377157) bit-identiques sur 32 graines ; `retention_A_apres_3` 33.680822 vs 36.212129 ⇒ les deux premières ne portent AUCUNE conclusion.
- Attribution des trois INVALID (337, 338, 339) (231) — RÉFUTÉE comme imputable au gate ou au nommage : cause = DÉFAUT D'ÉCRITURE des MSE par le banc.

## Chapitre 8 — memoire-test : protocole p001, candidates sous p002 (345, 346) et canal d'exécution

![v001 — table associative illimitée + consolidation](schema-prototype-v001.svg)

![v002 — capacité bornée + éviction LRU sur l'écriture](schema-prototype-v002.svg)

![Le paradigme : deux tâches qui se succèdent](schema-paradigme.svg)
Structure et fonctionnement : mémoire associative = table de paires + consolidation, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ; p001 (`hash_runner` e4fb211cee5ebe04) : quatre métriques (acquisition, retention, generalisation, cout), `seeds [0,1,2]`, `dim=16`, `n_taches=3`, `motifs_par_tache=4`, `bruit_bits=2`, `pas_par_tache=3`, promotion pareto ; témoins `kv_table` (PLAFOND) et `mlp`. Registre : v001 `executee` (237, `73354cbc42ed1d3c`), v002 `executee` (239, `b45b2333c7f8e03a`), référence courante AUCUNE.
Propriétés testées et résultats :
- P1 de la mission 237 — NON CONCLUANT : 345 et 346 toutes deux EXPERIMENT_INVALID, 0 enregistrement.
- Registre des versions (238) — VIDE à l'issue de 236, 237 et 238.
- p001, structure de phase — ABSENTE : ni `phase`, ni `moment`, ni découpage par position, ni métrique `identifiant_*` ⇒ clauses p002 « moment », « non-égalité », « retention formelle » CRÉATRICES (VALIDÉ).
- 345, motif d'invalidité — `--bras` et `--bruit_test_bits` JAMAIS LUS ⇒ 0 enregistrement.
- 346, motif d'invalidité — `identifiant_<m>` et `n_graines_discordantes_<m>` JAMAIS MESURÉES ⇒ 0 enregistrement.
- 346, câblage — DÉFAUT ÉTABLI : `bruit_test_bits` n'atteint que `generalisation_test` ⇒ bit-égalité NON interprétable ; « métrique morte / facteur inerte » RÉFUTÉ comme diagnostic.
- `courbe_retention_pos2` du code de 346 — `None` : « la courbe démarre à 0.0 » RÉFUTÉ ; défauts `motifs_par_tache=3`, `pas_par_tache=4` CONTRAIRES à I5.
- Contrôle de non-égalité binaire — INSUFFISANT : trois indicateurs (inerte / saturée / résolution insuffisante) + TRAÇABILITÉ du câblage facteur→métrique ; identifiance à évaluer sur la GRILLE COMPLÈTE.
- Triplet (granularité, n_graines, effet_min_detectable) comme condition SUFFISANTE — RÉFUTÉ ; MDES sous 346 ≈ 0.08 (ordre de grandeur) ; conditions (a)–(g) ÉNONCÉES, AUCUNE DÉMONTRÉE ; p002 NON GELÉ (R268).
- Canal d'exécution du prototype (238) — ÉTABLI : les agents ne modifient QUE `code.py` via `soumettre_candidature` ; le runner est la SEULE source de vérité ; aucun point d'écriture de métriques dans l'interface.
- Candidate « écrire les métriques après chaque pas » — RÉFUTÉE : critère INATTEIGNABLE ; « difficulté réelle = procédurale (canal) » NON PROUVÉE (`inf-1-Concepteur-1` OUVERTE).
- Quota de soumissions — 0 en 238 ; 239 : 1/6 ; 241 : 3/6 disponibles, AUCUNE consommée ; 242, 244 et 246 : 0 (sessions de décision) ; 247 : 6/6 disponibles, AUCUNE consommée (quota NON BLOQUANT) ; 248 : 0 (session de décision).
- Non-informativité de p001 (246) — ÉTABLIE dans son périmètre strict : la difficulté réelle n'est PAS d'obtenir le statut `evaluee` (plomberie, visée en 245) mais la non-informativité de p001 (quatre scalaires sans dimension graine ; `retention` = 1.0 sur toutes les graines ne discrimine rien) ; la saturation est DÉCLARÉE (PROTOTYPE.md § Limites connues), PAS observée — aucune baseline de p001 n'a jamais été exécutée ⇒ « la difficulté réelle EST la difficulté de la tâche » LAISSÉE HORS PÉRIMÈTRE de l'inférence vérifiée.

### Mission 239 — candidate à table bornée + éviction LRU sous p001 (v002)

Structure et fonctionnement : `code.py` modifié en table de paires à capacité bornée avec éviction LRU, paramètre `capacite` (4 paires / ≥12 paires), contraste apparié par graine (I4, R278) ; une seule soumission consommée.
Propriétés testées et résultats :
- v002 `executee` (code `b45b2333c7f8e03a`), AUCUNE entrée `evaluee`, référence courante AUCUNE ⇒ I8(i) NON SATISFAIT ; aucun échec au runner ⇒ branche I9 « échec au runner » SANS OBJET.
- Matrice de performance par graine — ABSENTE (4 métriques SCALAIRES, `seeds [0,1,2]`) ⇒ I8(ii) NON SATISFAIT ; contraste `retention`(4) < `retention`(≥12) NON TESTÉ, I8(iv) NON ÉVALUABLE.
- I6 (vivacité de `capacite`) NON TESTABLE (aucune `_candidat.py` relisible, cycle 425 vide) ; « facteur inerte » NON PRONONÇABLE ⇒ NON TESTÉ ; I7 NON VÉRIFIABLE (aucune valeur par graine, un seul `cout` = 36).
- `retention` = 1.0 sur v002 — TROIS CAUSES INDISCERNABLES (plafond de tâche / absence d'érosion / mesure avant éviction) ⇒ NON CONCLUANT ; « précision 1-NN triviale » = PLAFOND DÉCLARÉ, PAS UNE BORNE DÉMONTRÉE.
- Branche 3 d'I9 retenue ⇒ sous-fil CLOS sans quatrième affinage ; cause structurelle = ARTEFACT SCALAIRE sans dimension graine × capacité ; lecture cognitive de « mémoire » ÉCARTÉE ; quatre pistes de protocole NON TESTÉES.
- Décision P1 de la 239 — AUCUNE ⇒ LIVRABLE_HOLD ; couverture : aucune expérience relue, 94 non relues ; coût 0,7361 USD, DRIFT_NONE.

### Mission 247 — faisabilité d'un chemin d'exécution des trois baselines sur p001

Structure et fonctionnement : p001 gelé de `memoire-test` (`hash_runner` e4fb211cee5ebe04, `seeds [0,1,2]`, `dim 16`, `n_taches 3`, `motifs_par_tache 4`, `bruit_bits 2`, `pas_par_tache 3`) ; trois baselines de référence déclarées dans PROTOTYPE.md sous forme de trois CHEMINS DE RÉPERTOIRES (`eval/baselines/mlp/`, `rejeu/`, `kv_table/`) + glose, SANS aucun nom de module Python importable ; interface canonique décrite comme contrat `code.py` → `eval/runner.py`. Mission de faisabilité : I3 exige d'établir par retour d'outil qu'un chemin d'exécution existe, faute de quoi l'issue (iii) d'I8 se conclut par citation textuelle. Quota : 6/6 soumissions disponibles, aucune consommée.
Propriétés testées et résultats :
- `lire_prototype(memoire-test)` — `référence courante : aucune` ; v001 `executee` (237, `73354cbc42ed1d3c`), v002 `executee` (239, `b45b2333c7f8e03a`) ; AUCUNE `evaluee` ; « Baselines de référence » = trois chemins de répertoires, AUCUN nom de module importable.
- `decrire_experience` (sans argument) — 13 scripts disponibles + 6 non disponibles ; AUCUN intitulé ne désigne `mlp/`, `rejeu/`, `kv_table/` ; aucun exécuteur de `eval/baselines/` sur p001.
- `verifier_fait_interface(ou_sont_les_scripts)` — « Le code produit par soumettre_developpement est exécuté UNE SEULE FOIS depuis son propre dossier de développement (experiences_labo/dev-*) et n'est JAMAIS ajouté à banc/ » ⇒ un banc soumis n'est pas un exécuteur réutilisable, aucun chemin attesté vers `eval/`.
- `verifier_fait_interface(quota_soumissions)` — « soumissions 0/6 consommées … Reste 6 soumission(s) » ⇒ le quota n'est PAS le blocage.
- Chemin d'exécution des trois baselines sur p001 — NON ATTESTÉ : aucun outil agent n'expose d'exécuteur de `eval/baselines/{mlp,rejeu,kv_table}` ; clôture sur l'issue (iii) d'I8 PAR DÉFAUT D'ATTESTATION, requalifiée « absence d'INSTRUMENT EXPOSÉ AUX AGENTS » — NON comme preuve d'inaccessibilité de `eval/` ni d'inexistence des baselines (I9).
- Voie « banc soumis importe les baselines » — RETIRÉE (`inf-1-Concepteur-1`) : un échec d'import dans un banc soumis serait classé INVALID/EXECUTED_UNVALIDATED, régime qui ne peut fournir le « motif cité textuellement » exigé par I8(iii) ; au registre, 345 (0 enreg.) et 346 (0 enreg.) INVALID ⇒ un artefact à 0 enregistrement n'est pas un motif opposable.
- Voie « banc soumis réimplémente les baselines » — FERMÉE PAR L'INVARIANT, PAS PAR LA TECHNIQUE : un script soumis pourrait en principe coder un perceptron from scratch, mais I4 l'interdit formellement.
- Porte (d) « une synthèse d'agent atteste l'absence d'exécution » — TESTÉE SANS TRACE : une synthèse tenue par les agents est un document de SECONDE MAIN, son affirmation n'est pas un relevé du runner ⇒ « refermée » NON retenu.
- Porte (a) « point d'entrée de runner exposé par l'opérateur » — NON TESTÉE POSITIVEMENT, hors d'atteinte des outils agents ; désaccord résiduel (Critique : « testée sans trace » ; Documentaliste : « refermée ») ; réconciliation sur la formulation faible, aucune preuve de runner ne tranche.
- Précisions `acquisition` / `retention` / `generalisation` par graine 0/1/2 — NON TESTÉES : aucun triplet n'existe ⇒ ni écart max−min, ni dispersion, ni saturation calculables ; plafond nominal 1.0 DÉCLARÉ, NON INSTANCIÉ, jamais dérivé d'observations (I5).
- `cout` par graine — NON TESTÉ : aucune valeur observée ; aucune conclusion tirée (I7).
- Grille de plausibilité 1/12 — ÉNONCÉE, NON APPLIQUÉE : valide seulement si le dénominateur est bien 4 motifs × 3 tâches, ce que p001 déclare mais qu'AUCUN run n'a confirmé.
- Contrôles consignés pour toute collecte future — quatre : moment de `retention` ; non-mélange des mécanismes ; plausibilité d'ordre de grandeur ; cohérence de grille (précision dans [0,1] et, à 12 essais, sur {0, 1/12, …, 1} ; `cout` entier positif croissant par tâche).
- Décision P1 de la 247 — NON_CONCLUANTE (vingt-quatre décisions successives, la dernière par la Critique) ; FINAL_GATE LIVRABLE_OK ; DRIFT_NONE ; aucun incident ; 0,7696 USD (86 appels, 0 recherche web, 0 échec).
- Couverture des preuves (247) — AUCUNE expérience valide relue ; 72 identifiants non relus (66 à 344) ; AUCUNE écartée avec motif ⇒ rien à auditer : aucun code exécuté, aucun `metrics.json` produit.
- Convergence indépendante en 247 — AUCUNE revendiquée : quatre voix, mêmes retours d'outil ⇒ RÉPÉTITION, PAS VALIDATION CROISÉE.

### Mission 248 — désignation de la suite (bilan + novelty-check, proposition 249)

Structure et fonctionnement : mission de DÉSIGNATION pure (quota de développement 0, aucune exécution, aucune hypothèse nouvelle) ; bilan sur les sources vivantes (synthèses + registre), novelty-check sourcé par recherche web pour chaque candidat finaliste, puis écriture de la proposition 249 lancée telle quelle par l'enchaîneur.
Propriétés testées et résultats :
- Existence d'un acquis expérimental nouveau en 248 — AUCUN : session de décision, aucune expérience exécutée, aucune relue, aucun `metrics.json` produit ; la couverture des preuves reste nulle (66 identifiants valides non relus ni écartés, 66 à 344).
- Novelty-check de la 248 — OBTENU et SOURCÉ : 12 recherches web, 14 vérifications de ressources ; cinq sources [CLAIM_SUPPORTE] neuves au dossier (alphaXiv 2504.04560 : auto-interactions et charge/recouvrement en réseaux associatifs ; arXiv:2307.05747 : interleaving et taille de buffer modulent l'oubli ; arXiv:2511.19794 : protocole de bootstrap apparié pour petits effets sous faible budget de calcul ; MDPI 2504-4990/8/7/212 : évaluation reproductible par graine pour la régression par rejeu ; arXiv:2512.16871 et De Lange et al. : séquençage et stability gap) ; une source [URL_OK] (décomposition de la variance d'un score et différence minimale détectable) ; UNE [URL_NON_CONFIRMEE] (OneNoughtOne, HTTP 403) — écartée comme preuve.
- Revendication du novelty-check — SITUATION, PAS INTERDICTION : le SENS « charge/recouvrement dégradent la récupération » et le SENS « séquence/interleaving module l'oubli » sont DÉJÀ TRANCHÉS par la littérature ⇒ la proposition ne les reteste pas ; ce qui reste ouvert est la LOCALISATION sur `memoire-test` (règle d'apprentissage non hebbienne, mesure par plus proche voisin potentiellement triviale).
- Décision P1 de la 248 — SOUTENUE (treize décisions successives, la dernière par la Critique ; deux NON_CONCLUANTE intermédiaires) ; FINAL_GATE **LIVRABLE_HOLD** (unique composant bloquant : `inference_validation`, `infi-8-livrable-1` — une inférence implicite « donc la proposition reste lançable telle quelle » à prémisses absentes, impact OPERATIONAL).
- Correction d'arbitre consignée (248) — « une inférence opérationnelle non prouvée se réécrit en RECOMMANDATION » : le désaccord conservé sur un chiffre (« 6 réel ») est déclaré sans effet sur le plafond, mais la conclusion opérationnelle (« reste lançable telle quelle ») ne doit pas être présentée comme un fait.
- Contrôle de dérive (248) — DRIFT_NONE ; question active = question exacte de la mission ; 24 verdicts MODEL_OK ; aucun incident ; aucun agent invité ni retiré.
- Coût et volume (248) — 1,0639 USD au total (99 appels deepseek, 0,9679 USD + 12 recherches Tavily, 0,0960 USD) ; 0 appel en échec.
- Statut périmé relevé en 248 — expérience **249** déclarée invalide par la Critique ALORS QUE le registre la donne EXPERIMENT_VALID ; divergence rapport/registre consignée, SANS effet sur le plafond (règle R231 : les statuts prononcés au fil des tours sont périmés).
- Convergence indépendante en 248 — AUCUNE revendiquée : les voix partagent les mêmes sources et les mêmes retours d'outil ⇒ répétition, pas validation croisée.

## Chapitre 9 — désignations et missions de décision 238, 240, 242, 244, 246, 248

Structure et fonctionnement : missions de désignation pure (quota de développement 0, aucune exécution) ; bilan sur les sources vivantes, novelty-check par recherche web, écriture de la proposition suivante.
Propriétés testées et résultats :
- 238 → proposition 239 — P1 SOUTENUE (sept décisions) ; gate LIVRABLE_HOLD (`inference_validation`) ; 0,7451 USD.
- 240 → proposition 241 — P1 SOUTENUE (onze décisions) ; HOLD (`inf-2-Critique-1` OUVERTE : un contraste nul resterait interprétable de trois façons) ; 0,5207 USD.
- 242 → proposition 243 — P1 SOUTENUE (quinze décisions) ; HOLD (`infi-8-livrable-1` : p001 ne peut produire de matrice R[i,j], tenue pour VALIDÉE par l'arbitre) ; 0,6779 USD.
- 244 → proposition 245 — P1 SOUTENUE (trois décisions) ; LIVRABLE_OK, DRIFT_NONE ; deux réserves consignées avant lancement (phrase de finalité hors fenêtre ; « coût lu via `etat_vers` » non attesté) ; 0,9937 USD.
- 246 → proposition 247 — P1 SOUTENUE (quatre décisions) ; LIVRABLE_OK, DRIFT_NONE ; inférence principale VÉRIFIÉE pour son noyau (statut ≠ difficulté réelle), cause unique hors périmètre ; 1,2598 USD (110 appels, 27 recherches).
- 248 → proposition 249 — P1 SOUTENUE (treize décisions) ; LIVRABLE_HOLD (`infi-8-livrable-1`, inférence implicite à prémisses absentes, réécrite en recommandation par l'arbitre) ; DRIFT_NONE ; 1,0639 USD (99 appels, 12 recherches, 0 échec).
- Novelty-checks — OBTENUS à chaque fois (21, 6, 3+5 ressources, 22, 27 recherches) : [CLAIM_SUPPORTE] Avalanche (arXiv:2104.00405), CLEVA-Compass (arXiv:2110.03331), arXiv:2602.16763 (saturation des benchmarks), Renndoerfer (effets plafond), Lakens (pré-enregistrement), AGP (αc ≈ 0.138·N) ; ÉCARTÉES : OneNoughtOne [403], Auckland [403], AI-AGENT-Skills [404], FeynmanWiki [404].
- Portée — AUCUN résultat expérimental nouveau dans ces six sessions ; couverture des preuves nulle (94 non relues en 238-244, 66 à 344 en 246 et 248).

## Chapitre 10 — discipline de clôture anti-entonnoir (missions 239 et 247)
Structure et fonctionnement : missions d'exécution sous protocole gelé, clause de clôture écrite d'avance (issues énumérées, fil clos à l'une d'elles).
Propriétés testées et résultats :
- Clôture sur clause écrite d'avance — APPLIQUÉE deux fois : 239 (branche 3 d'I9, faits d'artefact) ; 247 (issue (iii) d'I8, défaut d'attestation).
- « Le mode d'échec observé n'est pas celui prévu » — RÉFUTÉ en 239 (aucun échec au runner) ; « contraste non mesurable PAR CONSTRUCTION » — LAISSÉE OUVERTE.
- « Une recommandation n'est pas un fait » — CONFIRMÉ (248 : inférence opérationnelle non prouvée réécrite en recommandation) ; « un résultat négatif propre ferme un axe » — APPLIQUÉ.
- Fil 247 (baselines de p001) — CLOS sur l'issue (iii) : aucune cinquième désignation ; évaluation d'une candidate DIFFÉRÉE faute d'instrument, nommée comme telle.
