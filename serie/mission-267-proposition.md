# Mission 267 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (267)

### Question exacte

> Sur memoire-test sous un protocole p003 à saturation contrôlée et dénominateur fixe, la matrice R[i,j] d'exactitude par tâche d'origine diffère-t-elle entre éviction LRU et éviction par fréquence, sur au moins une cellule strictement dans (0,1), à cardinal de table identique ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, `lire_prototype(memoire-test)`, `inventaire_experiences`. Faits du jour à ne pas ré-établir : 357 (EXPERIMENT_VALID, dev-20261211-115655-822657) publie une trace par étape où `retention` (exactitude sur l'ensemble croissant des motifs antérieurs) décroît 1.0→0.6667→0.5, **identique sur les 3 graines** ; `cout`=`len(cles)` de table (4→8→12) ; `retention_tache_suivie`=1.0 partout ; v004 ≡ v002 (deltas nuls).

I2. NOVELTY-CHECK AU SERVICE DE LA FINALITÉ. Régime (a) constructif ; sources : Lopez-Paz & Ranzato 2017 (NeurIPS ; `R ∈ R^{T×T}`, `R_{i,j}` = exactitude sur la tâche j après apprentissage de i — [URL_OK], à relire et déclarer [SOURCE_LUE] en mission) et arXiv:2610.00366 ([CLAIM_SUPPORTE] : rappel = rétention sous accès à l'historique tenu fixe). Constat du novelty-check : le contraste LRU vs fréquence sous `R[i,j]` à capacité bornée **n'est pas tranché** par la littérature consultée (les sources d'éviction trouvées concernent les caches, pas la mémoire associative). Interdit : « LRU vs fréquence sous p002 » (259, capacité 12 saturée dès la tâche 2) et re-mesurage du contraste de 357 sous p002 inchangé.

I3. ANTI-RE-MESURAGE — CONTRASTE DE POLITIQUES. p003 doit déplacer au moins un facteur par rapport à p002 (capacité > 12 et/ou n_taches > 5) **et** contraster au moins deux politiques d'éviction (LRU et fréquence) à capacité et cardinal de table identiques. Publier `R[i,j]` sous une seule politique est irrecevable : la dégradation de 357 mêle croissance du dénominateur et politique, sans les départager.

I4. SATURATION VISÉE, PAS SUBIE. Le couple (capacité, n_taches × motifs_par_tache) est choisi tel que la table ne soit PAS pleine à la tâche 2 et le devienne en cours de route ; le rapport déclare le pas exact de première saturation. Une table jamais saturée rend `R[i,j]` plate par construction ; une table saturée dès la tâche 2 rend la mesure non attribuable.

I5. DÉNOMINATEUR FIXE ET AXE j DÉSÉPINGLÉ. La cellule `R[i,j]` est l'exactitude sur les seuls motifs de la tâche d'origine j (dénominateur constant = motifs_par_tache), pas une agrégation sur l'ensemble croissant. Publier toutes les colonnes j, par pas i et par politique ; `metrique_retention_tache: 1` de p002 fige j=1 et ne doit pas être réutilisé comme mesure décisive.

I6. MÉTRIQUE DÉCISIVE HORS PLAFOND, SANS PUISSANCE PAR GRAINE. La métrique décisive est une cellule `R[i,j]` d'une tâche non répétée, support strictement inclus dans (0,1), vérifié à la lecture. `retention` de 357 étant identique sur les 3 graines (comptage déterministe, multiples de 1/motifs_par_tache), la comparaison porte sur la **différence inter-politiques à graines appariées** ; aucun test de signe par graine (R283/R285/R288).

I7. PUBLIER L'OBJET COMPTÉ. Par pas et par politique : le cardinal de table réellement écrit (jamais `len(etat)`), la liste des clés en table et l'identité de la clé évincée à chaque franchissement de capacité. Un compteur qui s'incrémente sans identification de l'évincé ne vaut pas preuve.

I8. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. Si `R[i,j]` est identique pour LRU et fréquence à cardinal de table identique et saturation contrôlée, la mission rend un négatif propre et le fil éviction se déclare **clos** — il n'est pas reconduit.

I9. LA PROPOSITION 268 sera lancée telle quelle : bloc canonique complet, question exacte ≤ 400 caractères comptés, titres de niveau 3, invariants « I1. », marqueurs `<!-- DEBUT PROPOSITION -->` / `<!-- FIN PROPOSITION -->` uniques.

I10. PERTINENCE ET EFFICACITÉ. Cette mission sert la finalité parce qu'un prototype dont la seule mesure de rétention a un dénominateur croissant et une politique unique ne permet d'attribuer aucune progression d'apprentissage à une tâche ni à une politique de mémoire : publier `R[i,j]` à dénominateur fixe sous deux politiques est le préalable à toute courbe d'apprentissage interprétable (IA apprenant durablement).

### Hors périmètre

Création d'un second prototype pour la même fonction ; re-mesurage du contraste v002/v003 ou de 357 sous p002 inchangé ; modification des bancs certifiés ; toute conclusion tirée d'une cellule au plafond ; test de signe par graine sur une métrique déterministe ; dépenses externes.

### Ce que vous avez à faire

1. Bilan (I1) sur les sources vivantes ; reprendre les faits du jour sur 357 sans les ré-établir.
2. Déclarer p003 (I3, I4) avec le facteur déplacé, les deux politiques contrastées, le pas de première saturation attendu, la métrique décisive (I6) et le critère de clôture (I8) AVANT exécution.
3. Soumettre la ou les versions candidates publiant `R[i,j]` toutes colonnes à dénominateur fixe, le cardinal de table et la clé évincée par pas (I5, I7) ; deux bras LRU et fréquence sous le même p003.
4. Lire les artefacts ; vérifier à la lecture que le support de la cellule décisive est strictement dans (0,1) et que les deux politiques diffèrent sur au moins une cellule ; si non, localiser la cause (paramètre mort, saturation trop précoce/tardive, effet trop faible) et l'écrire.
5. Rapporter en forme marquée, ou rendre un NON_CONCLUANT avec la cause instrumentale localisée.
6. Produire la proposition 268 complète et autonome.

### Contraintes

Quota de développement : 3 soumissions maximum pour cette session d'exécution (vérifier via `verifier_fait_interface(quota_soumissions)` avant tout appel) ; corrections techniques déclarées cause/correction/trace, plafonnées à 2. Toute hypothèse nouvelle est enregistrée par la mission via `proposer_hypothese` avant toute expérience. Toute affirmation de résultat s'écrit UNIQUEMENT sous forme marquée (`##H<id>#CONFIRMEE#`, `##H<id>#REFUTEE#`, `##E<id>#VALID#`, `##E<id>#INVALID#`) ; une affirmation non marquée n'est pas opposable. Un résultat exploratoire n'est jamais présenté comme preuve qualifiée. Citer le chemin `experiences_labo/...` et le SHA256 du manifeste pour tout résultat rapporté.
