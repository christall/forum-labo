# Forum004 — analyse et essai local de protection, 17novembre2026

## Exécution du forum

Session terminée à08:10:49UTC.40appels modèles dont17échecs ;9recherches ;coût estimé .0596USD+.0720USD=.1316USD. Le Documentaliste T1 n'a pas rendu de contribution ; huit contributions avec marqueur final. HOLD faute de verdict factuel final : statut procédural, pas évaluation scientifique.

## Ce qui est utile

Protéger les anciens paramètres, comparer au même nombre de paramètres gelés ailleurs, distinguer réduction globale du pas et réduction ciblée. La direction est testable. En revanche la liste des paramètres à protéger est fournie par l'expérimentateur : aucun choix autonome, aucune nouveauté démontrée.

## Erreurs et limites du débat

- Le Concepteur affirme que geler les colonnes0/1 empêche la nouvelle acquisition. Faux dans ce banc : C* montre déjà que colonnes2/3 peuvent compenser tout en préservant0/1.
- La projection G(I−P) sur le complément du sous-espace ancien équivaut ici au gel de colonnes. Cette équivalence n'invalide pas le mécanisme ; elle en précise le contenu et l'information oracle utilisée.
- Le masque du Critique est écrit avec un produit de matrices de dimensions incompatibles (G2x4 et e_s e_s^T4x4 en Hadamard). L'essai local spécifie explicitement un vecteur de quatre facteurs appliqué aux colonnes : c'est une clarification d'implémentation, pas une validation de la notation originale.
- Le facteur eta(1−a) est un simple taux constant dans notre flux où a est fixé, pas une protection par poids. Le témoin à taux réduit uniforme est donc nécessaire.
- Une projection aléatoire renouvelée chaque pas ne contrôle pas simplement une projection fixe. Nous utilisons les SIX masques fixes possibles de deux colonnes, sans sélectionner une graine favorable.
- Les critères MSE<.02 et1e−4 sont arbitraires et ne servent pas de seuil universel de découverte. On conserve les valeurs complètes et les prédictions calculables.
- EWC/GEM et autres références citées restent non vérifiées par cet audit. Nous n'implémentons ni ne décrivons ici ces méthodes sous leur nom. Les lectures non effectuées par les agents ne constituent pas des appuis.

## Essai réellement exécuté

banc/protection.py et banc/resultats-protection-001/. Même phase1, mêmes codes, cibles et règle de base que interference_partage.py (campagne002). Phase2 :2000nouveaux exemples, aucun rejeu, état remis à zéro à chaque sonde, poids figés pendant sonde. Quatre recouvrements0/.25/.5/.75 ; neuf conditions :baseline,réduction uniforme.2,réduction ciblée.2surcolonnes0/1, six gels exhaustifs de deux colonnes.36conditions, historiques poids et sondes archivés.
Le facteur de colonne est fourni et reste fixe. La mise à jour est C'=clip(C+.05*outer(cible−C@u,u)*facteurs[None,:],−1,1). Les ressources de poids et les2000exemples nouveaux sont identiques, mais l'information contenue dans le masque diffère.
37contrôles analytiques passent : conservation stricte des anciennes colonnes quand gelées et poids finaux prédits par la solution finie de la récurrence lorsque le clipping n'est pas actif. Certains mauvais masques saturent àa.25 : événements comptés et conservés, pas masqués. Aucune saturation dans les neuf cas àa.75. Une assertion initiale trop forte supposait absence de saturation pour tous les masques ; elle a été remplacée par le comptage du clipping, conformément aux bornes du modèle, puis l'essai recalculé.

### Résultats à recouvrement.75

| Condition | MSEancienne | MSEnouvelle | Margeancienne |
|---|---:|---:|---:|
| Baseline | .1098633 | ~3.3e−31 | −.1385004 |
| Taux uniforme multiplié par.2 | .1098538 | 3.64e−10 | −.1384755 |
| Plasticité ancienne multipliée par.2 | .0145274 | 1.17e−25 | .2347972 |
| Gel colonnes anciennes0/1 | 6.61e−24 | 1.20e−20 | .4474790 |
| Gel colonnes nouvelles2/3 | .3472222 | 3.24e−26 | −.5643225 |

Les quatre autres masques produisent des compromis différents (données intégrales CSV). Le gel ciblé conserve exactement les poids anciens ; la nouvelle erreur finie n'est pas exactement nulle, elle est numériquement petite. La réduction uniforme ralentit sans protéger les anciens une fois la nouvelle tâche acquise ; la réduction ciblée modifie la direction des mises à jour et leur compromis. Les contrôles analytiques permettent d'expliquer ces différences sans récit d'émergence.

## Conclusion locale

Dans ce banc supervisé, préserver certaines connexions n'interdit pas la nouvelle acquisition lorsque d'autres composantes compatibles sont disponibles. C'est un témoin de suffisance avec information oracle, pas une règle autonome de consolidation. Le forum a produit une intuition exploitable et des affirmations erronées que l'exécution a départagées.

## Prochain problème de recherche

Comment identifier à partir de l'expérience les directions/connexions à protéger, sans liste de colonnes fournie ? Un prochain contrôle devra appliquer une rotation aux codes : un mécanisme reposant uniquement sur nos axes0/1 pourrait perdre son bénéfice. Il faudra aussi tester l'épuisement des composantes disponibles plutôt que supposer une réserve infinie. La géométrie et les assemblages de petits modules restent ouverts ; ne pas transformer cet étalon associatif en architecture finale.
