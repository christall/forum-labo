# Mission 243 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (243)

### Question exacte

> Le prototype memoire-test, exécuté une fois sous un banc d'appel p002-v1 (3 graines × 3 positions × 3 pas), produit-il une matrice acquisition/rétention non dégénérée, avec rétention mesurée après les pas de la position suivante et double attestation des motifs passés et stockés ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives(SYNTHESE-TECHNIQUE.md)` (chapitre 12 inclus), `lire_archives(SYNTHESE-BANALISEE.md)`, `lire_prototype(memoire-test)`, `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. RÉGIME A (DÉVELOPPEMENT), DÉCLARÉ. Faire fonctionner l'objet et produire une première mesure observable. Les exigences du régime C (contrat en 10 points, statistiques, dispersion pré-enregistrée) NE S'APPLIQUENT PAS. Aucun résultat n'est présenté comme preuve qualifiée.

I3. BANC D'APPEL, PAS RÉIMPLÉMENTATION. Le script appelle le prototype par son interface canonique (`creer/apprendre/repondre/etat_vers`). Il ne réimplémente NI la table NI `repondre()` (contre-exemple exécuté : 345, EXPERIMENT_INVALID). Un banc d'appel est autorisé ; un banc parallèle ne l'est pas.

I4. DOUBLE ATTESTATION, AVEC DÉCOUVERTE DE CLÉ. Publier `n_motifs_passes` (journalisé par le script) ET `n_motifs_stockes` lu via `etat_vers(proto)` ; leur DÉSACCORD est l'information. Le contrat d'interface ne nomme aucune clé de table : le script DOIT découvrir la clé au runtime (entrée `str -> ndarray` dont la longueur est comparable à `n_motifs_passes`) et PUBLIER le nom trouvé. Une attestation par delta seul est insuffisante (346 déduplique les clés, chapitre 12).

I5. MOMENT DE MESURE SPÉCIFIÉ. `acquisition_pos<k>` est mesurée après les pas de la position k. `retention_pos<k>` est mesurée APRÈS les pas d'apprentissage de la position k+1 — jamais avant (leçon 343 : une métrique écrite avant la phase est bit-identique entre bras et ne teste rien). Le moment est écrit dans le nom de la métrique.

I6. BUDGET DÉCLARÉ ET ÉGAL. Publier `n_motifs_stockes_pos<k>` à côté de chaque précision : sans budget de stockage déclaré, l'écart entre positions confond capacité et mécanisme (MDPI 8(7):212, [CLAIM_SUPPORTE]). `cout` (exemples vus cumulés) est un contrôle d'égalité de budget, PAS une métrique de compétence : hors contraste.

I7. COHÉRENCE DÉCLARÉ / ÉCRIT. Chaque métrique déclarée est écrite dans `metrics.json` sous le même nom ; chaque argument `--<nom>` est réellement lu dans `args`. Une métrique attestée mais absente des artefacts invalide l'exécution — cause mécanique commune des échecs 345 et 346.

I8. CLÔTURE ÉCRITE D'AVANCE, QUATRE CAS. (a) Matrice produite avec au moins une valeur strictement dans ]0,1[ ⇒ sous-fil CLOS sur fait lu, quel que soit le signe. (b) Matrice plate et saturée à 1.0 partout ⇒ p002 déclaré NON DISCRIMINANT (fait de résolution, pas de mécanisme), fil prototype clos SUR CE CONSTAT, et la mission écrit d'avance QUELLE dureté elle ajouterait ensuite (le PROTOTYPE.md prédit cette saturation). (c) 0 enregistrement ⇒ fil prototype clos comme instrument défaillant, sans quatrième affinage. (d) Double attestation en désaccord non expliqué ⇒ mesure INVALIDE, pas résultat.

I9. FORMAT DES RÉSULTATS. Toute affirmation de résultat s'écrit UNIQUEMENT sous forme marquée : `##H<id>#CONFIRMEE#` / `##H<id>#REFUTEE#`, `##E<id>#VALID#` / `##E<id>#INVALID#`. Une affirmation non marquée n'est pas opposable ; rapporter la déclaration d'un autre agent se fait en clair, sans marqueur.

I10. ARTEFACT CITABLE. Tout résultat est rapporté avec le chemin `experiences_labo/...`, le SHA256 du manifeste et son statut de validité. Une métrique sans cet artefact n'est pas vérifiable.

### Hors périmètre

Créer une nouvelle hypothèse (interdiction mécanique), régime C, protocole p002 complet et gelé, bras témoin, comparaison inter-versions, modification de `code.py` hors `soumettre_candidature`, dépenses externes.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1) et vérifier le quota via `verifier_fait_interface(quota_soumissions)` avant toute soumission.
2. Écrire le banc d'appel : 3 graines (0,1,2), 3 positions, 3 pas ; découvrir et publier le nom de la clé de table (I4) ; mesurer `acquisition_pos<k>_apres_pas<k>` et `retention_pos<k>_apres_pas<k+1>` (I5).
3. Vérifier AVANT soumission que chaque métrique déclarée sera écrite sous le même nom et que chaque `--<nom>` est lu (I7).
4. Exécuter UNE SEULE fois ; relire `lire_resultats(..., par_graine=true)`.
5. Publier la matrice, le budget de motifs par position, le nom de clé découvert, et appliquer la clause I8 en désignant le cas atteint.
6. Rendre une décision P1 au format exact avec justification.

### Contraintes

Quota de développement : le quota standard du cycle de la session 243 (vérifier par `verifier_fait_interface(quota_soumissions)` AVANT toute soumission). Plafond d'exécutions ≤ 10 par contrat ; une seule exécution principale, aucun témoin. **Aucune nouvelle hypothèse ne peut être créée.** Toute affirmation de résultat s'écrit sous forme marquée (I9) ; le gate rejette un marqueur sans preuve au registre. Citer chemin `experiences_labo/...` et SHA256 du manifeste pour tout résultat (I10). Ne pas reproposer le fil « composition rejeu × SI × KV sur P=17 » (clos), ni « écrire p002 » (trois missions sans verdict), ni un témoin « sans consolidation » (prématuré sans première mesure), ni l'attestation simple par delta (réfutée, chapitre 12). Cette mission sert la finalité parce qu'elle produit la PREMIÈRE mesure réelle d'acquisition et de rétention sur un prototype apprenant — condition sans laquelle aucune progression de compétence fonctionnelle (niveaux 2–4 d'AMBITION.md) n'est évaluable.
