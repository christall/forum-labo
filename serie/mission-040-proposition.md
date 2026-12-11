# Mission 040 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : « Les runs 196–210 portent `old_mse_brut` et `new_mse_brut` ; un contraste apparié par graine entre témoins `vraie` et `table_zeros` peut-il être produit sous contrat `EXPERIMENT_VALID`, et la divergence post-fusion y est-elle corroborée ? »

**Invariants** : I1. Toute affirmation provient d'une pièce relue cette session. I2. Un contraste n'est recevable que si les deux conditions sont `EXPERIMENT_VALID`, l'appariement par graine est montré ligne à ligne, `old_mse_brut` est identique à graine égale (contrôle de convergence) et le code exécuté est relisible. I3. Une identité sur métrique pré-fusion n'est jamais interprétée comme preuve qu'un paramètre post-fusion est mort. I4. Quota de développement ZÉRO, hypothèses interdites. I5. Livrable double : tableau axe → artefact → statut ; liste des runs à ré-exécuter sous contrat.

**Ce que vous avez à faire** : (1) décrire `protection_kv_durci.py` et vérifier la signature réelle ; (2) ré-exécuter sous contrat les témoins `vraie` et `table_zeros` (phases attestées via `_labo`, métriques pré- et post-fusion) ; (3) relire par graine `old_mse_brut` et `old_mse` et montrer la divergence post-fusion ; (4) relire `rapport_030` s'il existe ou documenter son absence ; (5) rendre `DECISION P1` ; (6) livrer la pièce banalisée.

**Contraintes** : quota 0, hypothèses interdites, citation artefact + identifiant obligatoire, contrat en 10 points avant toute soumission.
<!-- FIN PIECE -->

FIN_CONTRIBUTION

#### Critique (`gpt-oss-120b`)
**Critique — tour 6 (dernier tour).** Aucune relecture d'outil de ma part ce tour : mes critiques portent sur la cohérence interne de la contribution du Concepteur et sur la logique des règles, pas sur une vérification indépendante. Je le déclare pour ne pas créer une fausse convergence.

**1. Tension axe 1 vs axe 7 — même artefact, deux traitements.** Le Concepteur déclare l'axe 7 VÉRIFIABLE via `rapport_027` relu, et l'axe 1 non citable bien que le *même* `rapport_027` relu énonce le verdict « refutee » pour 65/68. Si I2 fait des rapports archivés des sources citables, cette asymétrie exige une règle explicite : l'axe 1 porte sur un *verdict d'expérience* (artefact primaire = registre/expériences 66-69), l'axe 7 sur une *décision de programme* (artefact primaire = le rapport lui-même). Distinction défendable — mais elle doit être posée comme règle, pas invoquée au cas par cas, sinon c'est un biais de lecture. Appliquée uniformément, elle donnerait 4 axes vérifiables (1, 2, 3, 7), pas 3 — la décision resterait NON_CONCLUANTE, mais le décompte du rapport final change.

**2. « Vérifiable » ≠ « soutenu ».** L'axe 2 (pilote B) est vérifiable parce qu'une pièce relue *documente un résultat indéterminé* (IC recouvrant zéro). Le tableau banalisé ne doit pas transformer « axe vérifiable » en « axe validé » : pour le pilote B, l'artefact relu établit précisément la *non-conclusion*. Idem axe 3 : la reddition D4 est un fait de clôture, pas un succès.

**3. Incohérence interne de la proposition 040 — à corriger.** Ses invariants I4 disent « quota de développement ZÉRO » pendant que sa tâche (2) demande de « ré-exécuter sous contrat les témoins ». Une ré-exécution est du développement : la mission 040 telle que rédigée est contradictoire. Deux options honnêtes : un quota dédié aux ré-exécutions des runs 196-210 existants (pas de nouvelles hypothèses), ou une mission de relecture pure qui renonce à produire des runs validés. L'un ou l'autre, pas les deux.

**4. Ce que je valide dans sa contribution.** La distinction « documenté ≠ recevable » est la bonne garde-fou : des runs `EXECUTED_UNVALIDATED` ne peuvent étayer aucune conclusion, quel que soit le contraste lisible. Le signalement des valeurs suspectes (m_final = 2,0 sur 181/182 ; dispersion interne de 113 d'un facteur ~22) relève de ma responsabilité — personne d'autre ne le fait, c'est fait. La correction sur 036 (identité sur métrique pré-fusion ≠ paramètre mort ; seul `--sigma_mem` est prouvé mort mécaniquement, cf. R26/R27) est méthodologiquement saine et j'y souscris.

**5. Sur le signal MISSION_DRIFT.** La proposition 040 est *exigée* par I5 lorsque P1 n'est pas SOUTENUE ; la traiter comme pivot est une erreur de lecture du contrôle, la chaîne de pivot signalée étant d'ailleurs vide. Le modèle canonique reste en vigueur ; la proposition 040 reste dans le livrable.

**Position finale** : je soutiens `NON_CONCLUANTE`, sous réserve que le rapport final tranche explicitement la règle du point 1 (décompte 3 ou 4) et corrige la contradiction du point 3. Une règle appliquée cinq fois n'est pas cinq voix — le Concepteur a raison de le dire ; qu'il l'applique aussi à ses propres axes.

FIN_CONTRIBUTION
