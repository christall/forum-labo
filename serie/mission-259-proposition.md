# Mission 259 — PROPOSITION DU LABO (reprise opérateur)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (259)

### Question exacte

> Produire la version candidate v004 de memoire-test (éviction hybride récence + λ·fréquence de ré-écriture, λ sur deux valeurs internes) sous p002 inchangé, exposer les compteurs dans etat_vers, et établir si λ déplace le compromis stabilité/plasticité ou si p002 ne discrimine pas les politiques d'éviction.

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES : lire `lire_prototype(memoire-test)` (référence v002 `b45b2333c7f8e03a`, v003 `evaluee` `1c354d03b01c42eb`, p002 `capacite 12`, `n_taches 5`, `motifs_par_tache 4`, `pas_par_tache 3`, `dim 32`, `bruit_bits 2`, `seeds [0,1,2]`, `rejeu_plan [[2,1],[3,1]]`, `hash_runner b5ecfe6005aef1e7`). Citer la fenêtre lue ; ne pas reconstituer l'état depuis un souvenir.

I2. UNE SEULE `soumettre_candidature` sur memoire-test, grille INTERNE au code (pas de soumission par bras). Quota par session inconnu à l'écriture.

I3. RÉGIME B (exploration) déclaré : mesures reproductibles, comparaisons entre versions, SANS contrat de qualification au sens du régime C. Aucun résultat exploratoire présenté comme preuve qualifiée (3 graines, précision discrète en 1/4 — R285/R287/R288).

I4. Le runner est la SEULE source de vérité de l'évaluation ; la candidate ne modifie que `code.py`. Elle n'écrit AUCUNE métrique du runner : elle EXPOSE dans `etat_vers` les champs `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante`.

I5. Contrôle bloquant R290, en LECTURE : avant d'interpréter la trajectoire de `retention_tache_suivie` par étape, vérifier dans le JSON p002/`etat/<v>/` la valeur de l'étape 1 et l'étape d'attestation du rejeu `[[2,1],[3,1]]`. Si l'étape 2 précède l'attestation, ou si l'étape 1 est une convention vide (aucune tâche 1 encore évaluée), la PENTE est déclarée non interprétable — la mesure reste enregistrée.

I6. Contrôle de lecture `cout` : `cout` est dérivé du plan (84 = 60 + 24, delta v002→v003 = −0.0000). S'il est constant sur les bras λ, il est EXCLU de la comparaison pareto (métrique morte par construction — R282-R284).

I7. Un SEUL facteur dans le plan : λ ∈ {lent, rapide} pour `score = récence_normalisée + λ·fréquence_ré_écriture`. Aucune autre variable manipulée simultanément.

I8. `capacite 20` et `eviction_egalite ∈ {ordre_insertion, aléatoire}` sont des SUITES CONDITIONNELLES déclarées, hors plan : la première exige un protocole **p003 versionné** (champ de protocole, jamais un paramètre interne déguisé « sous p002 inchangé »), la seconde ne s'exécute que si le gain de v003 reste inexpliqué. La « capacité par tâche » n'est PAS utilisée (même point de fonctionnement que `capacite 20` sous un autre nom).

I9. Critère de clôture écrit d'avance : si (i) les compteurs sont majoritairement égaux sur les motifs (peu de discrimination d'éviction) ET (ii) aucun déplacement qualitatif de la trajectoire entre λ lent et rapide, alors conclure « p002 ne discrimine pas les politiques d'éviction » — fait sur le PROTOCOLE, qui ne ferme pas le fil par un test négatif non informatif. Si λ rapide conserve la tâche suivie SANS sacrifier l'acquisition, c'est un fait sur le compromis, à confirmer en p003 avant toute promotion.

I10. Anti-re-mesurage (I5 du modèle) : la mission produit du CODE NOUVEAU (hybride récence+λ·fréquence, absent de v002/v003), des MÉTRIQUES D'ÉTAT NOUVELLES exposées via `etat_vers`, et un contraste λ inédit. Ce n'est pas un affinage statistique d'un contraste déjà tranché.

I11. Novelty-check : les mécanismes sont PUBLIÉS (TinyLFU aging ; Benna & Fusi 2016 cascade ; LRU-K fréquence ; ACT-R base-level récence+f réquence décroissante ; Forget Forgetting régime de capacité). La proposition ne revendique QUE la localisation (capacité 12 pour 20 motifs, motifs 2 bits, rejeu planifié 2-3, 3 graines) et l'attribution propre du levier.

I12. Cette mission sert la finalité parce que la durabilité d'apprentissage se joue sur le compromis stabilité/plasticité, et qu'elle rend ce compromis ATTRIBUABLE par réduction du plan (un facteur) plutôt que par ajout d'instruments — ou démontre que notre harnais ne le sépare pas, fait utile au programme.

I13. Format des résultats : toute affirmation de résultat s'écrit uniquement en marqueur complet (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`…) et une affirmation non marquée n'est pas opposable ; rapporter la déclaration d'un autre agent se fait en clair, sans marqueur. La session 259 ne pose de marqueur que si le registre le soutient.

### Hors périmètre

Exécution de bancs `banc/`, `demander_experience`, nouvelle hypothèse scientifique distincte (s'ancrer à une hypothèse existante du registre), dépenses externes, modification du runner ou de p002, promotion automatique de v004 (la règle pareto décide).

### Ce que vous avez à faire

1. Lire `lire_prototype(memoire-test)` et confirmer p002, la référence v002 et le code de v003.
2. Écrire v004 : éviction hybride `score = récence_normalisée + λ · fréquence_ré_écriture`, λ lu sur DEUX valeurs internes (lent, rapide), en UNE seule `soumettre_candidature` (grille interne au code, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` conservée).
3. Exposer dans `etat_vers` : `compteurs_distincts`, `re_ecritures_par_motif`, `etape_courante` (aucune écriture de métrique runner).
4. Appliquer le contrôle bloquant I5 (lecture du moment de mesure) ; si non satisfait, déclarer la pente non interprétable et le dire dans le rapport.
5. Exclure `cout` de la comparaison pareto s'il est constant (I6).
6. Comparer v004 vs v002 vs v003 sous p002, mêmes graines ; appliquer le critère de clôture I9 (fait de protocole).
7. Déclarer le régime B ; ne poser aucun marqueur de preuve qualifiée.
8. Si le résultat laisse le gain de v003 inexpliqué, NOTER (sans l'exécuter) la suite conditionnelle : `eviction_egalite` (session ultérieure) ou p003 `capacite 20` (décision de protocole).

### Contraintes

Quota de développement de la session 259 : inconnu à l'écriture (compteurs par session) ; **la mission doit tenir dans UNE `soumettre_candidature`** et ne doit pas boucler si le quota est épuisé (signaler_impasse + DECISION ARRET). Les exigences du régime C (contrat 10 points, statistiques) NE s'appliquent PAS en régime B. Interdiction de re-mesurer le même contraste sous le même code (anti-re-mesurage). La proposition ne modifie ni p002 ni le runner ; un p003 ne se poserait que comme suite conditionnelle déclarée.
