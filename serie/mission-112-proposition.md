# Mission 112 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (112)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur un MLP tanh 6→2, une dose de perturbation appliquée à UN bloc à fraction de norme fixée produit-elle un oubli fonctionnel (old_mse) au-delà d'une borne SESOI calculée sur le même banc, et cette mesure est-elle causale par bloc (test de réparation) plutôt que de simple sensibilité ?

**Invariants**
- **I1** — Avant tout développement : `decrire_experience` sur le script de banc choisi, puis `inventaire_experiences` ; citer la fenêtre lue.
- **I2** — La dose est en **fraction de norme du bloc ciblé**, jamais en amplitude absolue ; valeur réelle écrite en colonne nommée (R102).
- **I2bis** — La **norme par bloc** (W1/W2/b1/b2) doit être une colonne d'artefact rendue avant test ; si elle manque, arrêt (leçon 240 vs 257).
- **I3** — La borne SESOI est **calculée** par un bras témoin dédié sur le même banc et la même graine ; aucune borne transposée (R111).
- **I4** — La covariable d'appariement est rendue en colonne **par graine** ; si elle est constante à travers les valeurs du facteur manipulé, le contrat est invalide et l'expérience s'arrête (R113).
- **I5** — Chaque métrique attestée doit être présente dans les fichiers d'artefact, pas seulement dans l'évidence (leçon 263).
- **I6** — Le résultat par bloc est un **test de réparation** (restaurer le bloc, mesurer old_mse) ; un delta de norme ne conclut pas sur la causalité d'un bloc (arXiv:2608.03842 [SOURCE_LUE]).
- **I7** — Clause d'échec : si aucune dose candidate ne produit d'écart attendu > borne observée, produire NON_CONCLUANT documenté (R109).

**Hors périmètre** : nouvelles hypothèses hors cycle, dépenses externes, transfert à d'autres structures, conclusions sur des bancs non exécutés.

**Ce que vous avez à faire**
1. Lire l'état vivant (synthèses, inventaire) et citer la fenêtre.
2. Écrire le contrat en 10 points **avant** `soumettre_developpement`, phases dans l'ordre réel, poids concernés en listes.
3. Exécuter, relire `lire_resultats(par_graine=true)`, vérifier I2bis/I3/I4/I5 sur l'artefact réel.
4. Conclure par bloc : SOUTENUE / REFUTEE / NON_CONCLUANTE documentée.

**Contraintes** : quota de développement **3 soumissions maximum** pour la session ; aucune nouvelle hypothèse hors du cycle désigné ; tout dépassement de quota doit être signalé, pas contourné.

**Sources du novelty-check** : arXiv:2503.01595 [CLAIM_SUPPORTE] (perturbation = régulariseur, pas levier d'équivalence) ; Spurious Forgetting, ICLR 2025 [CLAIM_SUPPORTE] (bornes théoriques par couche, sans protocole TOST empirique par bloc).
