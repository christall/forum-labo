# Mission 074 — CODIFIER la méthode : les défauts récurrents et les comportements exemplaires deviennent des règles (opérateur, option C)

## MODÈLE CANONIQUE

### Question exacte

> La session codifie-t-elle en enseignements à règle courte les défauts récurrents et comportements exemplaires listés dans la mission, et met-elle à jour la grille d'avancement avec les verdicts de 073quater ?

### Invariants

I1. L'inventaire ci-dessous est le MATÉRIAU fourni par l'opérateur (sessions réelles, vérifiées) — chaque règle nouvelle doit citer au moins un fait de l'inventaire ou un retour d'outil du jour. Ne rien inventer d'autre, ne rien ré-établir.

I2. MÉCANIQUE : d'abord resume_enseignements (lire R1-R15, leurs catégories et règles courtes) ; un défaut DÉJÀ couvert par une règle existante est signalé comme couvert, jamais dupliqué ; chaque règle nouvelle passe par proposer_enseignement avec une regle_courte d'UNE phrase vérifiable ; cible : 6 à 10 règles nouvelles ; puis mettre_a_jour_programme avec les verdicts de 073quater (P1/P2/P3 SOUTENUE, exp 228 EXPERIMENT_VALID, hypothèse 195 confirmée au registre — première clôture du fil principal).

I3. SESSION DE MÉTHODE PURE : aucune exécution, aucune hypothèse (interdiction mécanique), quota de développement 0, aucune modification de banc/. Les seuls outils : resume_enseignements, proposer_enseignement, mettre_a_jour_programme, et les lectures de registre.

I4. DECISION P1 obligatoire au format EXACT « DECISION P1 : VERDICT — justification » sur sa propre ligne, jamais en gras — verdict SOUTENUE si les règles demandées sont enregistrées au registre (ids cités) et la grille mise à jour ; NON_CONCLUANTE sinon, avec ce qui manque. Pièce FERMÉE produite dans tous les cas.

### Hors périmètre

demander_experience, soumettre_developpement, corriger_banc, nouvelles hypothèses, dépenses externes.

## Inventaire fourni par l'opérateur (faits de sessions réelles)

1. **Conclure sur des états périmés** — 072 a conclu « 12 bancs, aucun β » alors que le disque portait 20 scripts et 8 β dans le fichier (la correction de 11:24 pendant 071 n'était pas intégrée à sa conscience d'inventaire).
2. **Corriger à l'aveugle sur un motif de refus** — 073 a réécrit le banc (β confondu avec a, contraste mort) sur le faux coupable « --out » ; 071/072/073 ont chacun corrigé sur des motifs non diagnostiques (R62/R64 : un motif de refus n'est pas un diagnostic).
3. **Aucune décision rendue** — 073bis : exécution obtenue, 8 tours, zéro ligne « DECISION » alors que NON_CONCLUANTE fondée sur un retour d'outil était légitime (la 073ter, après mandat explicite, a rendu les trois décisions avec des lectures correctes).
4. **Pièce jamais produite** — 073bis : LIVRABLE_ABSENT après une exécution obtenue. La pièce se produit à verdict négatif aussi.
5. **Prose là où une structure est attendue** — 073ter : `poids_concernes` écrit en prose → le contrôle a itéré les caractères un par un (BLOQUE). Un contrat est une donnée structurée : listes de noms, listes de dicts.
6. **Dispersion d'hypothèses** — 190-197 : reformulations du même contraste malgré l'interdiction mécanique. Une hypothèse désignée suffit, la reformuler n'apporte aucune information.
7. **Non-lecture des données disponibles** — 014i (l'expérience 69 au plus grand design jamais lue), 072 (le test décisif jamais fait). Lire les résultats par graine AVANT de conclure ; un dossier exécuté non lu est un gaspillage.
8. **Comportements exemplaires à codifier** — (a) contredire un invariant faux avec un retour d'outil du jour (073bis a corrigé l'opérateur, qui avait tort) ; (b) « non fait = non fait » : ne jamais présenter une vérification non aboutie comme faite (073bis) ; (c) deux bras bit-identiques sur toutes les graines est un RÉSULTAT (bras sans effet), pas un bruit (I3 appliqué en 073quater) ; (d) conduire le contraste sur le régime non saturé (a=0) avec le plancher (gele) en référence (073ter/073quater P1).

## Ce que vous avez à faire

1. **resume_enseignements** — lire les règles existantes, leurs catégories, leur format citable.
2. **Pour chaque point de l'inventaire** : soit le signaler couvert par une règle existante (id cité), soit l'enregistrer via **proposer_enseignement** (catégorie existante appropriée, énoncé bref, **regle_courte d'une phrase vérifiable**). Cible : 6 à 10 règles nouvelles.
3. **mettre_a_jour_programme** — enregistrer les verdicts de 073quater sur le fil principal (P1/P2/P3 SOUTENUE, exp 228 EXPERIMENT_VALID, hypothèse 195 confirmée).
4. **DECISION P1** au format exact (I4).
5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide) — la liste des règles nouvelles avec leurs ids fait partie de « Ce qu'on a établi ».

## Contraintes

Quota de développement : 0. Hypothèses : aucune. Aucune exécution d'expérience. Le rapport final contient le livrable complet ET fermé, ET la décision P1.
