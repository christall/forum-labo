# Mission 273 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (273)

### Question exacte

> Une candidate v005 de memoire-test (insertion froide + éviction hybride récence×fréquence à décroissance, capacité 12, p002 inchangé) franchit-elle la règle pareto (acquisition et generalisation ≥ 0.98, retention_tache_suivie > 0.77) là où v003 perd 0.40 d'acquisition ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_prototype(nom="memoire-test")` et le chapitre 8 de SYNTHESE-TECHNIQUE.md avant d'agir ; ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour. La doc PROTOYPE.md est périmée (dit « 16 bits, 3 tâches ») : le runner p002 fait foi (`dim=32, n_taches=5, motifs_par_tache=4, capacite=12, bruit_bits=2`).

I2. NOVELTY-CHECK DÉJÀ CONDUIT (272). ÉTABLI : hybride récence×fréquence (ARC, Megiddo & Modha FAST 2003) ; LFU pur stagne, la décroissance répond à un défaut nommé (LFU2/IJRITCC) ; rappel borné = rétention × récupération (arXiv:2610.00366). ANALOGIE DE MÉCANISME, NON MESURE SUR NOTRE OBJET : HPCA 2012, arXiv:2608.20280, arXiv:2607.00394 — p002 est un régime CANDIDAT au thrashing, pas un régime « documenté » sur memoire-test. La mission ne re-teste pas le principe : elle teste la supériorité sur CE prototype, capacité et budget fixés.

I3. LIVRABLE PRINCIPAL : une candidate v005 soumise UNE FOIS via `soumettre_candidature(nom="memoire-test")`, capacité 12 INCHANGÉE, interface canonique creer/apprendre/repondre/etat_vers/etat_depuis conservée, protocole p002 non modifié. La candidate DOIT modifier DEUX leviers : (a) politique d'éviction (score = récence normalisée + α × fréquence à décroissance) et (b) politique d'insertion (motif vu une fois inséré en position froide, promu en tête à la première ré-écriture). Une candidate qui ne change que (a) ne teste pas le levier que la littérature désigne en régime candidat au thrashing (v003 = fréquence pure a déjà perdu 0.40 d'acquisition).

I4. LECTURE CONJOINTE des métriques du runner sur la MÊME exécution, deltas vs v002 publiés. `acquisition`=1.0 chez v002 est un PLAFOND : la condition ≥ 0.98 est une GARDE ANTI-RÉGRESSION, pas un critère de gain (variance nulle au plafond, aucune comparaison appariée de moyennes n'a de sens). `cout` est structurellement insensible à la politique (exemples vus cumulés) et ne peut servir de gain.

I5. INSTRUMENTATION OBLIGATOIRE : publier par graine (a) `n_evictions` par tâche et par pas ; (b) `n_evictions_tache1_apres_etape3` (évictions frappant la tâche 1 entre le dernier rejeu et la mesure finale) ; (c) `n_motifs_tache1_presents_a_la_mesure_finale` (0..4) — grandeur DIRECTE, sans laquelle la branche (ii) n'est pas décidable par le runner (R279).

I6. PARAMÈTRES RÉELLEMENT LUS : la valeur de α effectivement lue doit être publiée (un paramètre déclaré jamais lu = mécanisme mort). Les compteurs doivent être sérialisés dans `etat_vers`/`etat_depuis`.

I7. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE, trois branches disjointes et décidables sur des grandeurs publiées : (i) `n_evictions_tache1_apres_etape3` = 0 ET `retention_tache_suivie` égale celle de v002 à l'IDENTIQUE par graine (support discret en 1/4, R283 ; 1/12 est hors support) ⇒ INSTRUMENTALEMENT VIDE (cf. v004, cinq deltas nuls), NON CONCLUANT, non clos ; (ii) pareto non franchie ET `n_motifs_tache1_presents_a_la_mesure_finale` = 0 ⇒ fil « politique » DÉCLARÉ CLOS sur un négatif propre, capacité NON TESTÉE (274 teste capacité 16) ; (iii) pareto franchie (`acquisition ∈ [0.98;1.0]` ET `generalisation ∈ [0.98;1.0]` ET `retention_tache_suivie > 0.77`) ⇒ `promouvoir_version`.

I8. LIMITES DÉCLARÉES : `retention_tache_suivie` confond rétention et récupération (arXiv:2610.00366) ; p002 est un régime CANDIDAT au thrashing (analogue aux régimes documentés HPCA 2012, NON mesuré sur memoire-test) — aucune conclusion de la 273 ne s'étend au-delà de la politique, à capacité 12. `acquisition`/`retention` du banc 357 sont documentées douteuses (auto-référence, artefact de formule) et ne sont pas invoquées ici. Toute valeur de `retention` ou `retention_tache_suivie` hors [0,1] ou un `cout` différent de v002 = bug de formule, refus du résultat.

I9. FORMAT DES RÉSULTATS : toute affirmation de résultat s'écrit uniquement sous forme marquée (##H<id>#CONFIRMEE# / ##E<id>#VALID#) et seulement si le registre le soutient ; une observation technique non validée s'écrit en clair, sans marqueur.

### Hors périmètre

Nouvelle hypothèse au registre, modification du protocole p002 ou du runner, changement de capacité, second prototype pour la même fonction, développement hors `soumettre_candidature`, re-mesurage statistique d'un contraste déjà tranché.

### Ce que vous avez à faire

1. Lire `lire_prototype(nom="memoire-test")` et le chapitre 8 : relever les cinq valeurs de v002 et les deltas de v003/v004.
2. Écrire la candidate : insertion froide pour une première vue, promotion en tête à la première ré-écriture, score d'éviction = récence normalisée + α × fréquence à décroissance (décroissance à chaque pas, α borné, bornes et valeur lue publiées) ; compteurs sérialisés dans `etat_vers`/`etat_depuis`.
3. Soumettre par `soumettre_candidature` — une seule fois, sans re-soumission sans raison nouvelle.
4. Relire les mesures du runner et publier les métriques + deltas vs v002, `n_evictions` par tâche et par pas, `n_evictions_tache1_apres_etape3`, `n_motifs_tache1_presents_a_la_mesure_finale`.
5. Appliquer I7 (trois branches) et écrire la décision de clôture correspondante.

### Contraintes

Quota de développement : les soumissions sont comptées par le mécanisme `soumettre_candidature` (même compteur que `soumettre_developpement`, plafond de session) — une candidate par mission, pas de re-soumission cosmétique. Aucune hypothèse nouvelle. Aucune expérience hors prototype. Le rapport final contient les mesures du runner et la décision de clôture. Toute affirmation de résultat suit I9.

Cette mission sert la finalité parce qu'elle mesure une compétence fonctionnelle du prototype — conserver ce qui se répète sans perdre la capacité d'apprendre — et non un instrument.
