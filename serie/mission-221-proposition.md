# Mission 221 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (221)

### Question exacte

> Sur tanh 6→2 à trois tâches synthétiques, à capacité et budget d'exemples appariés, le classement publié « tampon équilibré > tampon déséquilibré » se reproduit-il, ou s'inverse-t-il comme le prédit un renversement conditionné par la capacité ?

### Invariants
I1. État de départ : synthèses vivantes après 220 et inventaire. 335 et 337 ne servent que d'instrument (335 : `seed`=None 32/32, `n_rejeu_effectues` 0 vs 32–42 ; 337 INVALID), jamais de résultat.
I2. **Ce qui est établi et ce qui est testé, avec la borne explicite du transfert d'analogie.** Est établi et n'est PAS testé : le sens âge/cible du rejeu (arXiv:2302.08243 [CLAIM_SUPPORTE]) ; le sens « équilibré > déséquilibré à budget mémoire égal » (NeurIPS 2025 d611d06e [CLAIM_SUPPORTE]) ; le coût/taille de tampon (survey sparse replay [CLAIM_SUPPORTE]) ; et le fait qu'un **renversement d'ordre conditionné par la capacité d'adaptateur** est un phénomène mesuré et déclarable comme quantité décisionnelle (arXiv:2609.03900v1 [CLAIM_SUPPORTE] : « the ordering reverses against rank-72 replay… with three seeds and on both training-template and held-out-paraphrase surfaces »). **Clause de bornage (obligatoire, non négociable) : le renversement sourcé porte sur l'axe *capacité/rang d'adaptateur*, sur LLM texte/paraphrase ; l'axe testé ici est la *politique de tampon* à capacité fixée, et AUCUNE source lue ne documente un renversement sur cet axe. La 221 teste donc un transfert d'analogie — elle ne le présume pas. Un résultat nul ne doit pas être lu comme un échec de réplication de arXiv:2609.03900, mais comme un résultat sur un axe neuf.**
I3. Trois tâches A, B, C ; deux phases (A→B puis B→C) ; un bras `politique_tampon` à deux valeurs décisionnelles : `equilibre` (autant d'exemples par classe dans chaque réinjection) et `desequilibre` (proportion du tampon bornée). Un bras `aucun` (0 exemple) est un témoin de construction, jamais la comparaison décisionnelle. **La capacité (largeur de la couche cachée et rang effectif) est une variable CONTRÔLÉE, fixée à une seule valeur dans toute la mission et publiée dans chaque enregistrement** — puisqu'aucune prédiction de renversement par la capacité n'est testée ici.
I4. Budget apparié attesté par compteurs suffixés par bras (R256/R261/R265) : `n_pas_sgd_effectues_<bras>`, `n_exemples_reinjectes_<bras>`, `n_params_modifies_<bras>`. Écart relatif > 2 % sur `n_exemples_reinjectes` ou `n_pas_sgd_effectues` entre `equilibre` et `desequilibre` ⇒ NON_TESTEE avec le compteur fautif nommé.
I5. La graine est PUBLIÉE dans chaque enregistrement (`seed` non vide) et l'appariement graine à graine est vérifié mécaniquement AVANT tout calcul d'écart. Graine vide ou non appariée ⇒ NON_TESTEE (défaut exact de 335).
I6. Quantité décisionnelle UNIQUE, déclarée avant exécution : écart `desequilibre − equilibre` de la rétention de la paire ancienne (MSE sur A mesurée APRÈS la phase B→C, réseau complet). Verdict : SOUTENUE si l'IC bootstrap 95 % exclut zéro **en faveur du déséquilibré** (renversement observé) ET si la dispersion inter-graines est publiée et inférieure à la moitié de la magnitude de l'écart ; RÉFUTÉE si l'IC exclut zéro **en faveur de l'équilibré** (le sens publié se transpose) ; NON_CONCLUANTE sinon, IC et dispersion publiés. **Aucun critère de compte de signes** : un seuil « k/16 graines » est un contrôle décoratif (R267) et n'est pas admis.
I7. Cette mission sert la finalité parce qu'elle établit si un mécanisme certifié de rejeu (228/294) conserve son effet connu quand on le compose à budget d'état compté sur une architecture différente — condition pour que le niveau 2 d'AMBITION (interaction de mécanismes) soit prédictible plutôt que supposé ; et elle est falsifiable dans les deux sens (un renversement réfute la transférabilité naïve, une reproduction la confirme).

### Hors périmètre
Re-test du **sens** âge du rejeu (arXiv:2302.08243) et du **sens** équilibrage (NeurIPS 2025) ; **test du renversement par la capacité d'adaptateur lui-même** (arXiv:2609.03900 — autre axe, autre montage) ; plan factoriel 2×2 interactionnel (sous-puissant, PMC305359/PMC2678722) ; dose de gel graduée (tautologique, 331 : 17/17 ou 0/17) ; contraste sur cellules existantes (333/335 non appariables) ; nouvelle hypothèse hors registre (`proposer_hypothese` est refusée mécaniquement cette mission).

### Ce que vous avez à faire
1. Écrire le banc trois tâches / trois bras avec `argparse` (chaque variable a un `default` ; l'exécution principale se lance sans argument et boucle sur sa grille), importer `_labo`, attester chaque phase et le moment de chaque mesure.
2. Publier par enregistrement : `seed` (jamais vide), la capacité fixée, les trois compteurs suffixés par bras, la MSE sur A **avant** et **après** la phase B→C, la MSE sur B et sur C.
3. Vérifier mécaniquement l'appariement des compteurs (I4) et des graines (I5) AVANT de calculer l'écart ; si l'un échoue, publier NON_TESTEE avec le compteur fautif nommé.
4. Calculer l'écart `desequilibre − equilibre` avec IC bootstrap et dispersion inter-graines, rendre le verdict selon I6, et rappeler en tête de résultat que l'axe testé n'est pas l'axe sourcé (I2).

### Contraintes
Quota de développement : 1 soumission (correction technique ≤ 1). Contrat en 10 points obligatoire avant toute soumission, avec phases, moments de mesure et témoins déclarés. Aucune nouvelle hypothèse hors registre. Les métriques se lisent par nom suffixé par bras (R256/R261/R265) ; toute clé fixe rendant `None` sur un bras est un défaut de banc, pas une valeur. La clause de bornage de I2 doit figurer dans le rapport de résultat, pas seulement dans le contrat.
