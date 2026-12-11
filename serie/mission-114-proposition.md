# Mission 114 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (114)

### MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Une sonde fonctionnelle entraînée sur les représentations d'un bloc, évaluée hors échantillon d'entraînement et contre un témoin plancher, dissocie-t-elle la perte fonctionnelle de la magnitude du delta de poids, à dose appariée sur le banc tanh 6→2 ?

**Invariants** :
I1. ÉTAT = SOURCES VIVANTES : lire les synthèses puis l'inventaire avant toute affirmation ; ne citer que des EXPERIMENT_VALID.
I2. ÉTAPE 0 DE VIABILITÉ OBLIGATOIRE : avant tout développement, vérifier dans le code exécuté de 257 que `delta_phase2_norm_<bloc>` et `ecart_appariement_relatif_W1_W2` sont rendus par bloc et par graine. Si non, la mission se clôt NON_CONCLUANT sans développement.
I3. CLAUSE D'ARRÊT DE CHAÎNE (R116) : si l'étape 0 échoue ou si la sonde ne bat pas le témoin plancher, 114 se clôt NON_CONCLUANT et le successeur change d'objet — aucun cinquième design sur le même objet sans source neuve.
I4. SONDE HORS ÉCHANTILLON : split train/test fixé a priori ; le témoin plancher est une sonde sur représentations aléatoires de même dimension. Une sonde qui ne bat pas le plancher ne prouve rien (Hewitt & Liang, D19-1275).
I5. La sonde mesure la décodabilité, PAS la performance de tâche (Davari et al., CVPR 2022 : la représentation peut changer sans perte de connaissance) ; toute conclusion formulée comme « oubli » est refusée.
I6. DÉCISION P1 sur sa propre ligne, format exact, jamais en gras.

**Hors périmètre** : entraînement de modèles plus grands, claims de type « spurious forgetting » transposés sans réplication, dépenses externes.

**Ce que vous avez à faire** : (1) étape 0 de viabilité sur 257 ; (2) écrire le contrat 10 points AVANT soumission ; (3) soumettre le banc sonde (quota selon session) ; (4) relire par graine avant toute conclusion ; (5) verdict P1.

**Contraintes** : quota de développement selon la session (0 si session de décision) ; aucune nouvelle hypothèse hors registre ; clause d'arrêt de chaîne obligatoire dans le rapport.
