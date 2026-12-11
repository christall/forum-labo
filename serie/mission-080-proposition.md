# Mission 080 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur le banc vide 237 (EXPERIMENT_VALID, 0 enregistrement), complété d'un bras de dissociation, quel axe — support d'entrée ou règle de cible — porte la protection contre l'oubli, et le verdict est-il stable par graine et identique en comparaison par bandes et appariée ?

**Invariants** :
I1. ÉTAT = sources vivantes : `lire_archives`(SYNTHESE-TECHNIQUE.md, SYNTHESE-BANALISEE.md) puis `inventaire_experiences` AVANT toute conclusion. Ne pas ré-établir l'état depuis zéro.
I2. Ce qui existe déjà : 234 (hyp 195, 96 enreg., EXPERIMENT_VALID) et 235 (hyp 212, 160 enreg., EXPERIMENT_VALID) portent des MESURES ; 237 est EXPERIMENT_VALID **avec 0 enregistrement** — c'est un banc, jamais un résultat. 233 est INVALID (poids t/u/s morts) et ne peut étayer aucune conclusion.
I3. Avant d'écrire un bras nouveau : `decrire_experience` sur le script concerné et `lire_resultats(237, voir_code=true)`. La cartographie bras ↔ cellules du plan 2×2 doit être **lue dans le code**, jamais supposée depuis un nom de bras ; la consigner dans la contribution avant l'exécution.
I4. Le design doit couvrir la cellule de dissociation manquante (support nul + cibles courantes, ou l'équivalent que le code révèle) ; sans elle, un écart n'attribue à aucun axe (SYNTHESE-TECHNIQUE ch.7 prop. 7, RÉFUTÉ de conception).
I5. `old_mse` mesuré APRÈS la phase de rejeu du bras concerné ; le moment est attesté dans le code et vérifiable par relecture.
I6. Critère de clôture double (R84) : comparaison EN BANDES ([min,max] inter-graines vs bande `gele`) ET appariée par graine ; divergence entre les deux → NON_CONCLUANTE.
I7. Claim restreint : arXiv:1809.10635 (van de Ven & Tolias) et arXiv:1812.02464v6 [CLAIM_SUPPORTE] établissent l'efficacité du replay, **aucune ne teste la dissociation support × cible** ; SERS (OpenReview, HTTP 403) = [URL_NON_CONFIRMEE], consigné ; **aucune revendication de « première dissociation »**.
I8. Seule une EXPERIMENT_VALID fonde une conclusion ; un run invalide se corrige, il ne se cite pas. Le quota se lit à `verifier_fait_interface(quota_soumissions)`, jamais au texte de mission.

**Hors périmètre** : modifier les bancs certifiés de l'étape 1 ; conclure sur un run non valide ; dépenses externes.

**Ce que vous avez à faire** :
1. Lire les deux synthèses et l'inventaire ; citer les expériences existantes avec leur statut réel.
2. `decrire_experience` sur tout script de `banc/` avant usage ; `lire_resultats(237, voir_code=true)` pour cartographier les bras.
3. `proposer_hypothese` : hypothèse unique et falsifiable sur la dissociation support × cible.
4. Contrat 10 points : variables manipulées = les deux axes (≥2 valeurs chacun) ; témoins = plancher `gele` + cellule de dissociation ; phases dans leur ordre réel avec poids concernés ; métriques avec leur moment ; prédictions falsifiables ; critères validité/soutien/réfutation/ouverture.
5. `soumettre_developpement` avec le contrat rédigé AVANT ; l'exécution principale est lancée SANS argument — chaque `--<nom>` doit avoir un `default`, le script boucle sur sa grille.
6. `lire_resultats(par_graine=true)` avant toute conclusion ; signaler comme suspect tout ordre de grandeur surprenant.

**Contraintes** : quota de développement de la session à respecter (nombre réel consultable via `verifier_fait_interface(quota_soumissions)`) ; hypothèse unique par cycle ; pas de conclusion sur un run EXECUTED_UNVALIDATED ; citer chaque résultat avec dossier d'expérience, SHA256 du manifeste et validité registre ; sources citées avec leur état de confiance réel.
