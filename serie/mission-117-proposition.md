# Mission 117 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**MODÈLE CANONIQUE DE LA MISSION**

**Question exacte** : Le collapse des quatre courbes de perte de décodabilité en abscisse delta/‖poids_pre[bloc]‖ est-il établi ou réfuté par un test formel à graines appariées sur le banc tanh 6→2, tranchant la dissociation structure/échelle ?

**Invariants** :
I1. ÉTAT = SOURCES VIVANTES : lire SYNTHESE-TECHNIQUE.md (chap. 8–9) et SYNTHESE-BANALISEE.md ; inventaire_experiences ; relire 268 (VALID, `dev-20261202-230606-238759`) et **270** (VALID, `dev-20261202-233048-227999`, 45 enreg., ABSENTE des synthèses — trou de couverture à combler en étape 0, par_graine=true).
I2. NOVELTY-CHECK sourcé avant exécution : découpling magnitude/direction établie (arXiv:2606.25971) ; sonde exige témoin de contrôle (Hewitt & Liang D19-1275). Ne pas retester ces principes — tester le collapse.
I3. DESIGN : squelette 268 (sonde HOS gelée pré-dose, unit[bloc] tirée une fois par graine, permutation hors boucles de dose — R118/R119 vérifiés sur le CODE SOUMIS) ; abscisse delta/‖poids_pre[bloc]‖ ; critère de collapse numérique déclaré A PRIORI (borne SESOI fixée avant le run, style TOST, Lakens PMC5502906) ; témoins « labels permutés » ET « représentations permutées », distincts, tous deux rendus.
I4. CLAUSE D'ARRÊT DE CHAÎNE (R116) : collapse établi ⇒ fil « structure vs échelle sur ce banc » DÉCLARÉ CLOS, aucune mission 118 sur cet objet ; réfuté ⇒ une seule mission de caractérisation, puis clôture ; étape 0 échouée ⇒ mission clôturée NON_CONCLUANTE.
I5. TRAÇABILITÉ : chaque métrique rendue comme colonne nommée ; écart d'appariement relu avant toute conclusion ; citer dossier experiences_labo/ et SHA256 du manifeste.

**Hors périmètre** : nouvelle architecture ; dépenses externes ; ré-ouverture de l'objet dose-réponse face au témoin permuté (chaîne 080→115).

**Ce que vous avez à faire** : (1) étape 0 : relire 268 et 270 par graine ; (2) novelty-check web (collapse, perturbation relative par couche) ; (3) soumettre UN banc : test formel du collapse ; (4) conclure au critère a priori ; (5) DECISION P1 + pièce fermée.

**Contraintes** : quota de développement : 3 soumissions maximum cette session (quota réel à vérifier via verifier_fait_interface(quota_soumissions)) ; hypothèses : une au maximum, liée au collapse ; R117 (variable active à effet nul possible) et R118 (réalisation partagée à travers les niveaux du facteur) applicables.
