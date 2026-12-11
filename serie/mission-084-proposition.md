# Mission 084 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (084)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur un banc neuf, à volume de présentations apparié et sans générateur, le croisement support d'entrée (iid / nul) × règle de cible (courante / figée / zéros) produit-il une signature mesurable qui départage quel axe — support ou règle — porte la protection des anciennes clés, et à quel coût d'acquisition ?

**Invariants**
- **I1. État = sources vivantes.** Lire `SYNTHESE-TECHNIQUE.md` et `SYNTHESE-BANALISEE.md`, `inventaire_experiences`, enseignements injectés. Ne pas ré-établir l'état depuis zéro.
- **I2. Banc neuf obligatoire.** Chaque facteur (support, cible) doit modifier au moins une colonne dédiée, attestée. Interdit de « relire » 237/238 : 238 est inerte par construction (`sep_f0` avant boucle, `lr_eff=0` pour gele, `--cible` ignoré par `cible_recalculee`).
- **I3. Volume apparié, déclaré.** Le nombre de présentations de rejeu et le nombre de mises à jour effectives (`lr_eff>0`) doivent être **égaux entre cellules** ; la définition du coût est déclarée AVANT codage (R87) : opérations de la règle au point d'application, pas appels au gradient.
- **I4. Témoins non redondants.** `gele` = plancher ; `no_replay` = référence sans composante rejeu ; `nul_recalculee ≡ nul_zeros` **n'est pas un témoin indépendant** (à support nul, `Y_rep` ne diffère que par le biais) : son atol doit être **dérivée d'une borne sur l'effet biais maximal**, écrite dans le contrat.
- **I5. Identité de graine.** Clé d'enregistrement `bras|support|cible|seed` ; comparaison EN BANDES **et** APPARIÉE par graine ; divergence → NON_CONCLUANTE (R84).
- **I6. Contrat 10 points** obligatoire avant `soumettre_developpement`, avec les trois réserves du Critique t6 instruites (atol I4, comptage de (iii) pour gele, redondance recalculée).
- **I7. Novelty-check déjà fait.** Atkinson arXiv:1812.02464v6 et Shin arXiv:1705.08690 [CLAIM_SUPPORTE] ; NeurIPS 2025 self-evolving pseudo-rehearsal [CLAIM_SUPPORTE] : le SENS est établi, seul le croisement est testé. Aucune revendication de « première ».

**Hors périmètre** : modifier le banc 078 ; conclusions tirées d'un canal ne rendant pas les métriques par graine ; toute revendication au-delà de ≤64 neurones / 2 tâches.

**Ce que vous avez à faire** : (1) lire les synthèses et l'inventaire ; (2) `decrire_experience` avant tout usage de `banc/` ; (3) rédiger le contrat 10 points (variables : `--support {iid,nul}`, `--cible {courante,figee,zeros}`, `--volume` ; témoins `gele`, `no_replay`, `nul_recalculee`) ; (4) `soumettre_developpement` avec `_labo` importé, phases et métriques attestées, arguments argparse **avec default** (l'exécution principale est lancée sans argument) ; (5) relire par `lire_resultats(par_graine=true)` et trancher.

**Contraintes** : quota de développement selon l'affichage système (consulter `verifier_fait_interface(quota_soumissions)` avant tout appel) ; contrat 10 points exigé ; aucune conclusion sans EXPERIMENT_VALID ; plafond de 10 exécutions par contrat ; une valeur d'ordre de grandeur surprenante est signalée comme suspecte, pas citée comme résultat.
