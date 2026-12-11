# Mission 205 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (205)

### Question exacte

> À P=17, à densité de masque nommée et à vivier de tirage identique entre bras, un masque de gradient interagit-il avec le rejeu contingent, et le signe de cette interaction en rétention et en acquisition survit-il au témoin aléatoire de densité égale ?

### Invariants

I1. L'état de départ est celui des sources vivantes : `lire_archives` sur SYNTHESE-TECHNIQUE.md (chapitres 5, 6, 7, 8) et SYNTHESE-BANALISEE.md, plus `inventaire_experiences`. Toute contradiction avec ces sources exige un retour d'outil du jour.

I2. **Aucun chiffre de 330 n'est citable** (témoin `sans_memoire` identique à la cellule (0,0), écart 0.0 sur 16/16 ; budgets constants 80/80) et **aucun signe attendu de la 205 n'en est dérivé**, même à titre indicatif. L'affichage `EXPERIMENT_VALID sans motif` est un défaut du registre, à consigner.

I3. Rejeu×SI est clos (199) et KV×rejeu clos pour défaut d'instrument : ni reproposés, ni la re-lecture de 324/327.

I4. Le facteur isolation est une **densité de masque déclarée comme liste de noms de poids** (`poids_concernes` ⊂ {W1, b1, W2, b2}), jamais une fraction scalaire ; argument argparse réellement lu, à deux valeurs contrastées de densité.

I5. **Vivier de tirage constant entre bras** (même liste de paramètres candidats pour le masque informé et le masque aléatoire) — condition de validité, pas facteur manipulé (arXiv:2610.12744, « parameter-pool confound »). La composition effective du masque est publiée par nom de variable.

I6. **Plan déclaré et compté** : 2×2 sur (rejeu 0/1 × densité A/B) **plus un** témoin à masque aléatoire de densité égale, déclaré comme témoin au contrat (`parametre`/`valeur`). Nombre d'exécutions prévu écrit au contrat : **6** (vérifié sous plafond 10).

I7. Le désaccord arXiv:2610.12744 (informé ≤ aléatoire apparié) vs arXiv:2609.32771 (informé > aléatoire apparié) est consigné : le sens de l'effet n'est PAS établi, il est contesté. Le témoin aléatoire contrôle la densité ; il ne tranche pas ce désaccord.

I8. **Budget déclaré, jamais apparié scalairement** : `budget_rejeu_exemples`, `budget_isolation_params`, `budget_total_params` publiés séparément (arXiv:1909.08383) ; « apparié » ne s'emploie que sous la forme « appariement déclaré, unités hétérogènes ».

I9. Régime **task-free déclaré** : aucune identité de tâche fournie à un canal sans l'être à l'autre.

I10. Les dérivées sont calculées dans la boucle graine, à partir des primaires **indexées par cellule**, et **une seule formule porte un nom donné** (leçon 329 : deux formules disjointes sous `I_s_cellule`). Les primaires sont publiées par graine pour un recalcul indépendant (R217).

I11. **Critère de clôture écrit d'avance**, sur 16 graines : (a) recalcul indépendant depuis les primaires publiées = valeur publiée, 16/16 ; (b) dérivée d'acquisition publiée, **sans direction attendue** (signe stable ou instable, les deux étant informatifs) ; (c) non-inertie de la densité : ≥14/16 graines avec au moins une primaire déplacée ; (d) témoin aléatoire de même vivier exécuté, lisible, distinct de la cellule de base sur ≥14/16 ; (e) deux compteurs publiés et non constants. Échec de (a), (c) ou (d) → verdict d'instrument, fil clos, sans réouverture par affinage. Une dérivée constante est MORTE, jamais « interaction nulle » (R211/R214).

I12. **Borne de plausibilité** : toute MSE hors d'un intervalle déclaré d'avance (ordre de grandeur des primaires connues, ex. < 10) est signalée comme suspicion d'explosion numérique, jamais interprétée comme effet (R208).

### Hors périmètre

Reproposition de rejeu×SI ou KV×rejeu ; conclusion sur le sens de l'effet principal (déjà établi) ; appariement scalaire inter-mécanismes ; usage de 330 comme preuve ou prédiction ; re-lecture de 324/327.

### Ce que vous avez à faire

1. `proposer_hypothese` **avant** toute soumission (sinon refus faute d'`hypothese_id`).
2. Bilan I1 : synthèses vivantes + inventaire ; consigner l'écart registre↔verdict sur 330.
3. Construire le banc 2×2 + témoin aléatoire de même vivier, P=17, 16 graines, budgets en deux compteurs, primaires et dérivées par graine, une formule par nom.
4. Vérifier mécaniquement I11 (recalcul, non-inertie, lisibilité du témoin) avant toute interprétation.
5. Rendre un verdict : résultat de composition, ou verdict d'instrument avec clôture.

### Contraintes

Quota de développement : 3 soumissions au maximum, dont au plus 2 corrections techniques. Aucune nouvelle hypothèse hors celle de l'étape 1. Toute citation de résultat porte le chemin du dossier et le SHA256 du manifeste avec son statut : seul `EXPERIMENT_VALID` est citable comme fait.
