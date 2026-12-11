# Mission 076 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** (≤400 car.) : Le bras à contenu nul (table de zéros, β>0) acquiert-il le contenu nouveau comme le bras non_contingent à a=0, ou se dégrade-t-il vers le bras contingent — et l'égalité éventuelle dépend-elle de la norme des poids plutôt que du contenu ?

**Invariants**
- I1. État de départ : exp 228 EXPERIMENT_VALID, hypothèse 195 confirmée ; fil « protection DANS les poids » CLOS ; 228 ne fournit que 5 graines et aucun bras à contenu nul.
- I2. Le bras à contenu nul est un bras **β>0** (même β nominal que contingent) dont la table de contenu est remplie de zéros ; il s'ajoute aux quatre bras existants, il n'en remplace aucun.
- I3. Deux variantes : (c-principale) β nominal sans renormalisation ; (c-secondaire) **norme initiale des poids** appariée au bras contingent à l'initialisation. Le secondaire est **obligatoire** pour interpréter (g) ; ce n'est pas un choix de l'exécutant.
- I4. Décision finale au format « DECISION P1 : VERDICT — justification », pièce fermée produite dans tous les cas.

**Conditions de validité du run (a)–(g), écrites avant exécution**
- (a) ≥8 graines appariées entre tous les bras (228 n'en a que 5 — exigence du run futur, pas lecture rétroactive).
- (b) Aucune comparaison inter-manifestes hors du verrou (d).
- (c) Variante principale et secondaire à norme appariée, toutes deux exécutées.
- (d) Verrou d'instrument : (i) ordre des médianes **à a=0** = non_contingent < no_replay < contingent ; (ii) chaque médiane **à a=0** du nouveau run dans un facteur ×2 de la médiane 228 du même bras (références 0.002240 / 0.004877 / 0.006580 / 2.918493). **(ii) ne s'applique qu'aux quatre bras présents en 228 et qu'à a=0** ; le bras à contenu nul en est exempt (sa médiane est un résultat, jamais un contrôle — R76) ; les valeurs à a=0.5 ne sont pas couvertes (l'anomalie old==new y reste un résultat, R76). ×2 = convention conservatrice calibrée sur les étalements intra-bras de 228 (max 1.80, marge ×1.11). Le verrou ne peut servir qu'à déclarer le run INVALIDE.
- (e) Métrique `new_mse_brut` pour tous les bras ; `no_replay` est la référence de coût.
- (f) Appariement extinction/no_replay prouvé par `conv_phase1` identique bit à bit par graine (déjà vrai en 228).
- (g) Prédiction discriminante formulée avant exécution, **classification par enveloppes par graine de 228 à a=0** : ≈ non_contingent si la médiane du bras à contenu nul tombe sous 0.002437 ; ≈ no_replay si dans [0.004778, 0.004924] ; ≈ contingent si au-dessus de 0.006111 ; **intermédiaire** sinon — issue interprétable uniquement avec le secondaire (c). **L'issue intermédiaire est l'issue probable a priori** (zones 0.002437–0.004778 et 0.004924–0.006111) : ne pas la traiter comme un échec de classification. Toute interprétation de (g) cite le secondaire ; le fil (c) se clôt dans les quatre cas.

**Hors périmètre** : reprise du fil « protection DANS les poids » (clos), A2, σ-cues, consolidation.

**Ce que vous avez à faire** : décrire le nouveau banc (`decrire_experience`), enregistrer l'hypothèse du contraste contenu-nul, soumettre avec contrat 10 points (phases attestées, poids lus, témoins exécutés), relire par graine (R79), classer selon (g), conclure par DECISION P1.

**Contraintes** : quota de développement ≤3 soumissions ; aucune conclusion sans EXPERIMENT_VALID ; R75 (« non fait = non fait ») ; R76 (identité bit consignée comme résultat).
