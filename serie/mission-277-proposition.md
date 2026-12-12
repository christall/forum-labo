# Mission 277 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (277)

### Question exacte

> Une nouvelle version candidate du prototype `memoire-test`, exécutée sous p002, produit-elle un delta sur `retention` ou `acquisition` qui dépasse le seuil relatif, sachant que `retention_tache_suivie` est déclarée non discriminante (valeur +0.3333 identique sous trois leviers distincts au registre) ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_prototype('memoire-test')` (documentation, registre des versions, protocole p002, résultats de la référence v002) ; ne rien ré-établir de mémoire. Le protocole p002 **lu** fait foi, jamais PROTOTYPE.md (contradiction documentée : « 16 bits, 3 tâches » vs `dim=32, n_taches=5`).

I2. `retention_tache_suivie` EST DÉCLARÉE NON DISCRIMINANTE AVANT EXÉCUTION. Justification au registre : v003, v005, v006 publient tous `+0.3333` malgré des leviers différents ; v004 publie `0.0000`. Granularité 1/4 sur `motifs_par_tache=4`. Aucune conclusion ne peut s'appuyer sur un delta de `rts`, qu'il soit nul ou non nul. La seule voie admise est de **constater** la valeur et de la rapporter en clair.

I3. LE VÉHICULE EST `soumettre_candidature` SOUS p002, ET RIEN D'AUTRE. Aucun banc `banc/` ne mesure le runner (aucun script du prototype n'y figure) ; `demander_experience` est inapplicable ; p003 n'est pas déclarable. Un banc local important `code_proto` ne compte pas comme mesure du runner : il code un second protocole (source : arXiv:2205.13452, la valeur publiée dépend du protocole d'évaluation).

I4. BUDGET D'ÉTAT COMPTÉ. `capacite=12` est une contrainte dure ; la candidate doit publier le nombre d'évictions observées par étape et par graine. Une clé présente dans le metrics.json n'est pas un compteur vivant (R291) : vérifier que la valeur VARIE.

I5. LA MODIFICATION PORTE SUR LE LEVIER, PAS SUR L'INSTRUMENT. Interdit : modifier le calcul d'une métrique, changer les seeds, changer le protocole. Autorisé : modifier l'éviction, les compteurs, la capacité par tâche, la politique de réécriture — dans `code.py` seulement.

I6. PHRASE DE FINALITÉ OBLIGATOIRE dans le rapport : « cette mission sert la finalité parce que... » — sans elle, le verdict est NON_CONCLUANTE.

I7. FORMAT DES RÉSULTATS : toute affirmation sur une hypothèse ou une expérience s'écrit `##H<id>#CONFIRMEE#` / `##H<id>#REFUTEE#` / `##E<id>#VALID#` / `##E<id>#INVALID#`, avec `<id>` littéral dans les exemples. Une affirmation non marquée n'est pas opposable.

### Hors périmètre

Création d'un second prototype ; modification du runner ou du protocole ; déclaration d'une preuve qualifiée (régime B, exploration) ; toute conclusion sur `rts`.

### Ce que vous avez à faire

1. Lire `lire_prototype('memoire-test')` et l'inventaire des expériences ; consigner en clair la contradiction PROTOTYPE.md ↔ p002.
2. Rédiger et soumettre **une** version candidate via `soumettre_candidature`, avec la modification du levier précisément décrite.
3. Lire le retour mécanique (deltas vs v002) et rapporter `retention`, `acquisition`, `generalisation`, `cout` et le nombre d'évictions.
4. Conclure **uniquement** sur les métriques discriminantes ; rapporter `rts` en clair, sans conclusion.
5. Écrire la phrase de finalité (I6).

### Contraintes

Régime B (exploration) : pas de contrat en 10 points, pas de preuve qualifiée. Quota de développement : celui de la session (le nombre réel est affiché à chaque appel ; ne pas le supposer). Une seule candidate par mission. Aucun banc `banc/` n'est recevable comme mesure du runner. La promotion n'est pas un objectif : une version régressive est un résultat.
