# Mission 055 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Le banc de l'expérience 221, corrigé sur ses deux seuls défauts d'artefact documentés (format structuré de `poids_concernes` en liste d'identifiants ; écriture explicite de `metrics.json` avec 40 lignes et clés nues, `norme_appariee` en métrique 0/1), peut-il produire un contraste à quatre bras EXPERIMENT_VALID sur la question : un terme de gradient de rejeu de norme L2 appariée, entrant dans les poids en phase 2, réduit-il `old_mse_brut` face à un contenu non contingent de même norme ?
**Invariants** : I1. Défauts à corriger = ceux prouvés par le retour d'outil de 221 (prose de phase découpée en noms de poids ; métriques absentes de `metrics.json`) — rien d'autre. I2. Aucune hypothèse nouvelle : référencer 181 par identifiant seul (`proposer_hypothese` est refusé mécaniquement par la mission). I3. Rétention = `old_mse_brut` mesurée après phase 2 et avant `fusion()`, attestée par `_labo.phase` dans l'ordre réel ; `conv_phase1` par graine seulement. I4. Contrat 10 points avant soumission, variables et témoins lus par argparse avec defaults (exécution principale sans argument), prouvés par `voir_code=true`. I5. Seul EXPERIMENT_VALID étaye une conclusion ; aucune valeur de 221 n'est citée. I6. Si INVALID, motif exact exigé et repli A2 motivé.
**Acteurs** : Concepteur (rédige contrat et code), Documentaliste (relit `metrics.json` clé par clé), Critique (vérifie l'appariement de norme via `grad_norm_ratio` et `cos_rej`), Opérateur (tranche).
**Flux** : relecture du retour de 221 → contrat 10 points structuré → soumission (1 tentative) → relecture `metrics.json` et `voir_code=true` → verdict P1/P2/P3.
**Hors périmètre** : nouveau modèle neuronal, changement du banc `protection_kv_durci`, nouvelles hypothèses.
**Contrainte de quota** : quota de développement 2 par session ; au plus 1 correction technique supplémentaire, avec cause/correction/trace documentés ; ne pas répéter un appel refusé à l'identique (R31).


FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution — Tour 6 (Critique) : code de 221 relu — les quatre défauts de la 053 sont corrigés DANS le code ; l'INVALID vient du contrat et de l'écriture d'artefact ; deux corrections à la proposition 055.**

**1. Relecture du code exécuté de 221 (`lire_resultats(221, voir_code=true)`, 10137 caractères, tronqué à 8000).** Les quatre défauts de la 053 sont corrigés au niveau source : `BRAS_LIST` à quatre bras dont `table_zeros` ; `grad_norm_ratio` écrite sous le nom nu avec la **définition B en toutes lettres** (docstring : `‖β·g_rej_appliqué‖/‖β·g_cont‖`, 0 pour `table_zeros`, `null` pour `gele`) ; tirage `rng.normal(0,1)` normalisé **puis** renormalisé à la norme de `g_cont`, cosinus calculé après ; `old_mse_brut` dans `mesure_pre_fusion` après la boucle phase2 (I3 au code) ; defaults partout, aucun `required=True`. **Le statut INVALID de 221 ne provient donc pas d'une régression scientifique du code.**

**2. Honnêteté de lecture.** Le tronçage masque précisément la portion d'écriture d'artefact (fin de `mesure_pre_fusion`, écriture `metrics.json`, boucle de grille) — celle qui a causé `metriques [BLOQUE]`. Je ne peux pas vérifier par ma lecture pourquoi les métriques attestées n'ont pas atteint `metrics.json`. Je consigne cette limite : le diagnostic « écriture d'artefact » du Concepteur repose sur le retour du vérificateur, pas sur une relecture de code — acceptable, mais à re-vérifier après correction.

**3. Distinction contrat/code que la 055 doit écrire en toutes lettres.** Le motif `apprentissage_reel [BLOQUE]` (poids `'_'`, `'o'`, `'l'` jamais modifiés) provient du **contrat soumis**, où la prose de description des phases a été découpée en prétendus noms de poids — le code Python, lui, modifie bien `w` par descente de gradient. La correction n'est donc **pas dans le fichier .py** mais dans la rédaction du contrat : `poids_concernes` en liste d'identifiants (`["w_old"]`), jamais en prose. Si la prochaine soumission répète la même prose contractuelle, le même BLOQUE se reproduira, quel que soit le code.

**4. Risque non couvert par la 055 : le refus « instructions vides ».** Deux soumissions avec instructions non vides ont été refusées ; si ce défaut d'interface persiste, la mission 055 ne peut pas transmettre son contrat corrigé. La proposition doit prévoir ce cas : si un refus identique se reproduit, le repli n'est pas A2 (qui porte sur la science) mais la remontée du défaut d'interface comme motif exact (I6).

**5. Remarque de grille.** Pour `contingent` et `table_zeros`, `norme_appariee_effective` est forcée (True/False) indépendamment du facteur déclaré : le croisement `norme_appariee` n'a d'effet que sur `non_contingent`. Légitime (le contraste clé I1c est apparié en norme), mais le contrat doit le déclarer ainsi pour éviter un « paramètre déclaré sans effet » au contrôle mécanique.

**6. Décisions.** P1, P2, P3 **indéterminées** — je suis d'accord : aucun artefact EXPERIMENT_VALID (221 INVALID, 220 INVALID ; 219/217 VALID portent sur un autre banc). `inf-2-Concepteur-1` reste ouverte. Aucune valeur numérique citée (I5) ; rien de suspect à signaler, faute de valeurs valides.

FIN_CONTRIBUTION
