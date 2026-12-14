# Mission 308 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur une mémoire associative bornée à capacité fixe et à dénominateur de mesure publié, la rétention décroît-elle en fonction du NOMBRE D'ÉCRITURES (saturation) plutôt que du nombre de tâches, et quelle est la forme et le point de bascule de cette courbe sous budget d'octets compté ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `consulter_patrimoine` (fiches f1797158911-ec6d96 sur δ-mem et f1797159553-f82e18 sur la capacité d'un état borné — la première déclare la saturation comme SPÉCULATION NON MESURÉE), `lire_archives` sur SYNTHESE-TECHNIQUE.md et SYNTHESE-BANALISEE.md, `inventaire_experiences`, `lire_prototype('memoire-test')`. Ne pas ré-établir l'état depuis zéro.

I2. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE : (1) lire au moins une [SOURCE_LUE] réelle sur la question testée — candidate : arXiv:2610.29357 (loi d'échelle performance ↔ expérience ↔ capacité persistante), résumée en une phrase, contenu effectivement lu ; (2) `chercher_web` + `proposer_ressource` sur la QUESTION TESTÉE (forme et point de bascule de la courbe de saturation), verdict écrit : déjà établi / partiellement établi / ouvert ; (3) n'exécuter que sur un aspect NON établi — la décroissance générique items-retenus/items-présentés est DÉJÀ ÉTABLIE (loi d'échelle en mémoire, Phys. Rev. Lett. 124, 018101, [URL_OK] non lue) : ne pas la re-démontrer ; tester la FORME sur substrat binaire bruité avec éviction, à dénominateur fixe, et le COÛT. Si tout est établi, la mission documente et s'arrête sans expérience.

I3. DÉNOMINATEUR PUBLIÉ ET FIXE (condition constitutive, héritée des défauts 304). Toute métrique de rétention est calculée sur un ensemble de requêtes dont le cardinal est ÉCRIT dans metrics.json (`n_indices_retention`), CONSTANT entre conditions et entre étapes. Une rétention dont le dénominateur n'est pas publié ou varie n'est pas une mesure. Les clés présentes et les clés évincées sont comptées SÉPARÉMENT (`n_cles_presentes`, `n_cles_evincees`).

I4. RÉGIME DÉCLARÉ : EXPLORATION (B). Mesures reproductibles, comparaisons entre conditions, SANS contrat de qualification. Aucun résultat exploratoire n'est présenté comme preuve qualifiée.

I5. ANTI-RE-MESURAGE. Ne pas re-mesurer le contraste « table vs réseau à budget apparié » (fil 302-304, nouveauté déclarée étroite en 303). Ne pas re-mesurer la pente intra-version de v007 (déjà tranchée en 282, phénomène générique). Ce qui est mesuré ici est une courbe NOUVELLE : rétention à dénominateur fixe en fonction du nombre d'écritures.

I6. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. Si la courbe est plate à capacité fixe (pas de décroissance au-delà du seuil 0.02 du protocole), le fil est CLOS : la saturation n'est pas le mécanisme dominant sur ce substrat, et le prototype passe à un front neuf. Si elle décroît, le fil produit son premier chiffre opposable et la question devient « quelle politique d'écriture déplace le point de bascule ».

I7. PERTINENCE. Cette mission sert la finalité parce qu'un agent apprenant durablement doit savoir si sa mémoire bornée perd par SATURATION (écrasement par volume d'écritures) ou par INTERFÉRENCE (conflit entre contenus corrélés) — deux mécanismes que les protections paramétriques (EWC, rejeu) ne distinguent pas, et que le prototype n'a jamais séparés.

### Hors périmètre

Promotion de version du prototype (quota de candidature hors mission) ; re-mesure du contraste table vs réseau ; re-mesure de la pente intra-version de v007 ; toute candidate du prototype sans obstacle fonctionnel nommé ; dépenses externes.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1) et conduire l'étude préalable (I2) avec verdict écrit.
2. Construire un banc qui écrit N items successifs (N balayé : par exemple 12, 24, 48, 96) dans une table bornée à capacité fixe (12, politique v007), puis mesure la rétention sur un ensemble de requêtes à cardinal FIXE et PUBLIÉ, séparément pour clés présentes et clés évincées.
3. Publier dans metrics.json : `n_indices_retention`, `n_cles_presentes`, `n_cles_evincees`, `n_evictions`, `retention_presentes`, `retention_evincees`, plus la rétention par palier d'écriture (courbe complète, pas seulement la valeur finale).
4. Vérifier par `calculer` que chaque métrique déclarée au contrat est écrite dans metrics.json et que le dénominateur est constant entre conditions.
5. Rendre une décision P1 explicite au format canonique, quel qu'en soit le verdict.

### Contraintes

Quota de développement : 3 pour cette session. Aucune nouvelle hypothèse hors du registre. Toute affirmation de résultat s'écrit sous forme marquée (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`, `##V<id>#EVALUEE#`) — le gate vérifie le fait au registre et rejette un marqueur sans preuve ; une affirmation non marquée n'est pas opposable. Un témoin nommé dans le contrat doit être un PARAMÈTRE exécuté, pas une valeur de plus dans la grille (leçon 304, expérience 374). Chaque métrique déclarée doit être réellement écrite dans metrics.json (leçon 304, expérience 374).
