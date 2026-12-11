# Mission 025 — Axe B : coefficient appris par méta-gradient vs coefficient réglé, à budget égal

## MODÈLE CANONIQUE

### Question exacte

> Sur le banc neuro_meta, un coefficient de plasticité appris par méta-gradient (différences finies) bat-il un coefficient réglé (fixe ou choisi par validation), à budget d'opérations de plasticité égal ?

### Invariants

I1. Tout chiffre provient d'une ligne relue pendant CETTE session (lire_resultats, par_graine) — jamais d'un souvenir.

I2. Les comparaisons sont appariées par graine (graines fixées en interne par le banc : 1000+g, appariement garanti par construction) ; les contrastes se calculent sur les MÊMES graines.

I3. Les trois bras (meta_coeff, grille_iso, fixe_iso) dépensent EXACTEMENT le même budget de plasticité (B_EXTRA = 3200 pas + les deux phases) par construction du banc — le vérifier par decrire_experience, pas par supposition : c'est la condition de validité de la question.

I4. NOVELTY-CHECK OBLIGATOIRE (2 à 4 sources lues et citées) : positionner la question contre Miconi et al. 2018 (arXiv 1804.02464, differentiable plasticity) et Miconi et al. 2021/2022 (arXiv 2112.08588, méta-méta-apprentissage). Une question déjà répondue dans la littérature est écartée, pas re-testée.

I5. Les métriques non confondues sont old_mse_brut (rétention réelle, PRÉ-fusion) et new_mse_brut (acquisition) ; m_final documente la convergence du méta-gradient. old_mse/new_mse en sont des alias (pas de fusion dans ce banc).

I6. Exécutions SANS contrat : les exécutions seront EXECUTED_UNVALIDATED — assumé, la décision porte sur les chiffres relus par graine. Quota de développement à ZÉRO, aucune nouvelle hypothèse.

### Hors périmètre

Nouvelles expériences de développement, revendications biologiques, réécriture du registre, ouverture des réserves, dépenses externes.

## Ce que vous avez à faire

1. **Décrire le banc** (`decrire_experience` sur neuro_meta.py) : confirmer les 3 bras, le budget égal (I3), les métriques.
2. **Novelty-check (I4)** : sources lues et citées.
3. **Exécuter les 3 bras** — une exécution par témoin — via `demander_experience` (le banc lance 5 graines en interne).
4. **Relire par graine** (`lire_resultats`, par_graine) : m_final, old_mse_brut, new_mse_brut.
5. **Calculer les contrastes appariés**, par graine : (a) meta_coeff vs fixe_iso ; (b) meta_coeff vs grille_iso ; (c) grille_iso vs fixe_iso — chacun sur old_mse_brut ET new_mse_brut, en précisant le sens (sur old_mse_brut, plus petit = moins d'oubli).
6. **Rendre la décision** au format exact :

`DECISION P1 : <VERDICT> — <justification par contraste, chiffres cités>`

- `SOUTENUE` : le coefficient méta-appris bat les deux coefficients réglés, de façon reproductible sur les graines ;
- `REFUTEE` : un coefficient réglé atteint ou bat le coefficient méta-appris ;
- `NON_CONCLUANTE` : contrastes instables, dispersion qui ne tranche pas, ou mesure manquante.

7. **Livrable de banalisation OBLIGATOIRE** — entre les marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, dans la contribution de l'agent qui l'assemble : Titre ; Ce qu'on a testé (en langage courant : « un petit réseau apprend-il mieux à quel point il doit se modifier quand il l'apprend par essais, plutôt que quand ce réglage est fixé à l'avance — à effort d'apprentissage égal ? ») ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide, lignes relues citées). Aucune survendue, aucune prétention biologique.

## Contraintes

Quota de développement : 0. Hypothèses : interdites (session de décision). Le rapport final cite les lignes relues, rend les trois contrastes et contient le livrable complet (marqueurs exacts inclus).
