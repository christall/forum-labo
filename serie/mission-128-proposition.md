# Mission 128 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Le banc de contrôle d'intégrité parvient-il à LIRE les `metrics.json` des expériences du registre, et l'échec observé en 278 est-il dû au chemin de résolution des dossiers plutôt qu'à l'absence des fichiers ?

**Invariants**
- **I1. FAITS D'ABORD.** Relire `inventaire_experiences` et le ch. 15 de `SYNTHESE-TECHNIQUE.md` avant toute conclusion ; ne rien ré-établir depuis zéro.
- **I2. LA VARIABLE `racine` EST SUR LE CHEMIN DE CALCUL (R132).** La preuve n'est pas la variation seule : le code exécuté doit être relu (`voir_code=true`) et `args.racine` doit apparaître dans la construction du chemin de lecture. L'uniformité des taux est un signal à expliquer mécaniquement, jamais une réfutation automatique.
- **I3. CODE ≤ 8000 CARACTÈRES.** Le calcul décisif (résolution de racine, lecture, verdict) doit tenir dans la fenêtre de relecture 0–8000 ; au-delà, la preuve est mécaniquement impossible (R125, constaté ce jour sur 278 : 14356 car., `decalage` inopérant).
- **I4. COMPTEUR PAR IDENTIFIANT, NOMS DISTINCTS.** Le détail d'accès sort en **série archivée** (`_labo.serie`), lue par `lire_resultats(series=…)`, plus un agrégat `n_acces_reussis`/`n_attendus`. Jamais de clé répétée lue par `par_graine=true` (R129) ; jamais d'appel mêlant noms attendus et incertains (R131).
- **I5. SEUIL D'ARRÊT ÉCRIT.** Si `n_acces_reussis` < 16/16 sur le corpus figé, le verdict est « cause non tranchée », **pas** « réfuté ».
- **I6. CLÔTURE DU FIL VÉRIFICATEUR.** Ce cycle est le dernier affinage du vérificateur : code relu + explication mécanique d'abord ; si le mode est prouvé sur le chemin ET que les taux restent identiques sur ≥2 valeurs, c'est une explication suffisante pour clore (effet nul au seuil de résolution).

**Hors périmètre** : nouvelle hypothèse hors du registre, dépenses externes, modification des bancs certifiés de l'étape 1, toute conclusion tirée d'une expérience sans contrat.

**Ce que vous avez à faire**
1. Lire `inventaire_experiences` et le ch. 15 de la synthèse.
2. Décrire le banc avec `decrire_experience` avant tout appel.
3. Rédiger le contrat en 10 points et le passer dans l'argument `contrat` de `soumettre_developpement` : variables `racine` (≥2 valeurs contrastées : chemin relatif `experiences_labo`, chemin absolu, et un chemin volontairement faux comme témoin de non-lecture) et `mode` (≥2 valeurs) ; témoins mécaniques distincts ; métriques `n_acces_reussis`, `n_attendus`, `verdict` + série `acces_par_identifiant`.
4. Vérifier le plan contre `verifier_fait_interface(plafond_executions)` avant de soumettre.

**Contraintes**
- **Quota** : le quota de développement de la session 128 est celui affiché par `verifier_fait_interface(quota_soumissions)` ; il doit être consulté AVANT toute soumission et **ne se reporte pas d'une session à l'autre**. Plan d'exécutions ≤ 10 (proposition : 3 valeurs `racine` + 2 valeurs `mode` + 2 témoins distincts = 7).
- Code ≤ 8000 caractères, calcul décisif dans la fenêtre.
- Aucune conclusion sans verdict `[EXPÉRIENCE VALIDÉE]`.
