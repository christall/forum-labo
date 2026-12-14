# Mission 304 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

304

### Question exacte

> Sur motifs binaires corrélés et à budget d'octets réellement compté (clé+valeur en bits), la rétention d'une table d'exemplaires à capacité bornée varie-t-elle avec la capacité et le tir d'évaluation (clés évincées), et la lecture exacte reste-t-elle plate quand la lecture par plus proche voisin décroche ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_prototype('memoire-test')` (référence v007, protocole p002), les deux synthèses, puis **relire l'expérience 370 (`EXPERIMENT_VALID`, dossier `experiences_labo/dev-20261213-141751-642984/sortie`, code `_candidat.py`) AVANT toute nouvelle exécution** : c'est le diagnostic de base, et son code montre que `capacite_effective = budget // 4` est un **proxy d'octets**, pas un comptage de bits.

I2. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE. (1) Lire au moins une [SOURCE_LUE] sur la question testée et en résumer le contenu en une phrase ; (2) `chercher_web` + `proposer_ressource` sur la question exacte — « la rétention d'une table discrète bornée en octets dépend-elle de sa capacité sur motifs corrélés, et à quel seuil ? » — avec verdict écrit (déjà établi / partiellement établi / ouvert) ; (3) n'exécuter que sur l'aspect NON établi. **Sont déjà établis et ne doivent PAS être re-testés** : « la fonction de lecture change la capacité » sur substrat linéaire à motifs aléatoires (arXiv:2605.05189v1) ; l'appariement en octets comme convention (Equal-Byte MDPI 8(7) 212). Si tout est établi, documenter et s'arrêter.

I3. BUDGET D'OCTETS RÉELLEMENT COMPTÉ. La capacité doit dériver d'un comptage de bits (`dim_cle × 1 bit + dim_valeur × 1 bit`, ou tout codage déclaré) et être écrite dans metrics.json ; `budget // 4` n'est pas recevable comme comptage d'octets. Une invariance déductible du code AVANT exécution n'est pas une mesure : la déclarer et restreindre la portée.

I4. TÉMOINS ET LEUR LECTURE DU FACTEUR. Tout témoin doit lire effectivement le facteur manipulé ; un témoin à valeurs identiques sur toutes les cellules est un témoin de CÂBLAGE, à retirer et déclarer. `seed` doit être publié **par cellule** (dans 370 il vaut `None` sur 36/36 : non exploitable).

I5. DEUX FACTEURS SÉPARÉS. Le plan est 2×2 ou plus : `lecture ∈ {exacte, plus-proche-voisin}` × `tir d'évaluation ∈ {motifs vus, motifs à clé évincée}`, à capacité croissante. Une manipulation qui fusionne lecture et tir dans un seul bras n'est pas recevable ; la politique d'éviction n'est pas modifiée (brique acquise, v007 pareto).

I6. FORMAT DES RÉSULTATS. Toute affirmation de résultat s'écrit uniquement sous forme marquée (hypothèse confirmée/réfutée, expérience valide/invalide, version évaluée) ; le gate rejette un marqueur sans preuve au registre. Une affirmation non marquée n'est pas opposable. Les chiffres de 370 ne sont pas des résultats de la 304.

### Hors périmètre

Re-mesurer 370 sur le même code et le même protocole ; raffiner la politique d'éviction ; créer un second prototype ; toute dépense externe ; toute nouvelle hypothèse hors registre existant.

### Ce que vous avez à faire

1. Lire l'état (I1), dont le code exécuté de 370, et conduire l'étude préalable (I2) avec verdict d'antériorité écrit.
2. Écrire un banc qui **compte les octets** (I3) et croise les deux facteurs (I5), avec `seed` par cellule (I4).
3. Exécuter sous contrat 10 points, régime B : mesurer `acquisition`, `retention`, `retention_tache_suivie`, `generalisation`, `n_evictions`, `capacite_effective`, à au moins trois capacités distinctes inférieures au nombre de motifs rencontrés.
4. Rendre un verdict écrit : courbe avec seuil (fil avance) ou platitude aux deux lectures (négatif propre, fil clos).

### Contraintes

Quota de développement : celui de la session (consulter `verifier_fait_interface(quota_soumissions)` avant tout appel). Aucune promotion de version sans règle pareto satisfaite. Toute métrique rapportée doit citer le chemin du dossier d'expérience et le SHA256 du manifeste. Régime B : aucun résultat exploratoire présenté comme preuve qualifiée.
