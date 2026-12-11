# Mission 195 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## Proposition de mission suivante (195)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Le laboratoire peut-il, avant toute exécution, geler le contrat d'un banc composition rejeu × KV externe à table apprise et budget d'état compté, avec auto-test de vie de la métrique d'interaction au contrat (seuil a priori), signature causale attendue par facteur et mesure simultanée rétention/acquisition — pour que l'exécution ne reproduise pas l'échec de 324/325/326 ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md ; `inventaire_experiences(cycle=193)` (325 et 326, EXPERIMENT_VALID) ; `lire_resultats(326, voir_code=true)` — le code exécuté est la pièce maîtresse, pas un souvenir.

I2. LE CONTRAT GELÉ EST LE LIVRABLE. La mission écrit un contrat en 10 points (phénomène, variables manipulées, contrôlées, phases, témoins, métriques, prédictions falsifiables, critères de validité/soutien/régulation/ouverture) pour un banc NEUF rejeu × KV. Aucune exécution (quota dev = 0). Le contrat doit être directement soumettable tel quel à `soumettre_developpement` avec un `hypothese_id` valide.

I3. LA KV DOIT ÊTRE APPRISE ET LUE APRÈS LA PHASE OÙ ELLE AGIT. Interdiction mécanique : `K = uA, V = yA` (oracle posé, comme dans 325) ; `K`/`V` figés en phase 2 (comme dans 326). Le contrat doit déclarer : (a) écriture de `K`/`V` en phase 1 + phase 2 par règle de gradient déclarée ; (b) lecture de la mémoire en phase 3 uniquement ; (c) `lam` identique dans TOUS les bras (sinon la fusion est tautologique) ; (d) `delta_V_norm` non nul ET corrélé à `old_mse` en témoin positif.

I4. AUTO-TEST DE VIE DE LA MÉTRIQUE D'INTERACTION, SEUIL FIXÉ A PRIORI. Le contrat déclare : `I_s` calculée par graine sur `old_mse` mesuré en phase neutre, avec un test d'invariance (R210) : si `I_s` est identique dans les 4 cellules d'une même graine sur ≥12/16 graines, l'expérience est déclarée MORTE et aucun verdict sur l'interaction n'est tiré. Le seuil du test de vie (≥3 valeurs distinctes sur ≥12/16 graines) est fixé AVANT exécution et ne peut être ajusté après lecture.

I5. SIGNATURE CAUSALE ATTENDUE PAR FACTEUR, DÉCLARÉE AVANT. Pour chaque facteur (rejeu, kv), le contrat nomme la métrique qui porte l'effet et le moment de mesure (O3). Une métrique mesurée avant la phase où le facteur agit ne peut pas le tester (leçon de 325). Le contrat déclare les trois signatures falsifiables : (i) rejeu ↓ old_mse ; (ii) kv_apprise ↓ old_mse à lam apparié ; (iii) kv_apprise ↑ new_mse (compromis).

I6. MESURE SIMULTANÉE RÉTENTION ET ACQUISITION (O4). Aucun critère de soutien ne peut porter sur `old_mse` seul : le critère est bidimensionnel (old_mse ET new_mse), avec une marge d'équivalence déclarée a priori (O2) — un IC contenant zéro n'est PAS une équivalence.

I7. BUDGET D'ÉTAT OPÉRATIONNEL (O8). Le contrat définit la formule de comptage du budget : `budget_kv = 2 × n_slots × D_K` (nombre de scalaires de la table, compté identiquement des deux côtés), `budget_rejeu = M_REPLAY × D_IN`, `budget_total = N_PARAMS + budget_kv + budget_rejeu`, et `budget_ecart` publié par cellule. La table KV doit être dimensionnée pour que `budget_ecart` soit borné par une marge fixée a priori.

I8. AUCUN NOUVEAU FRONT. La mission ne teste pas une nouvelle hypothèse scientifique : elle gèle un contrat. Si le contrat ne peut pas être gelé (défaut découvert en cours de rédaction), la mission se conclut NON_CONCLUANTE et consigne le défaut — c'est un résultat.

### Hors périmètre

Exécution d'expérience, `soumettre_developpement`, `demander_experience`, nouvelle hypothèse, dépenses externes. Le contrat est écrit, pas exécuté.

### Ce que vous avez à faire

1. Lire les sources vivantes (I1) et le code exécuté de 326.
2. Rédiger le contrat en 10 points pour le banc rejeu × KV, en respectant I3–I7.
3. Déclarer la signature causale attendue par facteur (I5) et le test de vie (I4).
4. Déclarer le critère de clôture : si le banc produit `I_s` vivante et un effet bidimensionnel significatif sur ≥12/16 graines → fil CLOS (verdict enregistré) ; sinon déclarer le fil clos faute d'instrument et ouvrir un front neuf (anti-entonnoir I2).
5. Écrire la proposition 196 (mission suivante).

### Contraintes

Quota de développement : 0 pour cette session de décision. Hypothèses : aucune nouvelle. Le rapport final contient le contrat gelé complet ET la décision P1.
