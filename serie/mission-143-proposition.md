# Mission 143 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## Proposition de mission suivante (143)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur un census déclaré d'artefacts EXPERIMENT_VALID du registre, la valeur recalculée hors run depuis les artefacts déposés coïncide-t-elle avec la valeur publiée dans metrics.json, et les écarts localisés relèvent-ils d'un défaut d'écriture ou d'un déficit de couverture ?

**Invariants** :
- **I1. ÉTAT = SOURCES VIVANTES.** Lire `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md) et `inventaire_experiences(tous_les_cycles, limite=100)`. Le registre est TRONQUÉ : écrire la fenêtre lue et déclarer la troncature. Fait du jour : aucun id ≥ 291 ; les synthèses s'arrêtent au ch. 16 (mission 128).
- **I2. CENSUS DÉCLARÉ PAR FAMILLE (remplace tirage et « échantillon raisonné » vague).** Trois familles à risque distinctes, dénombrées séparément : F1 dicts sérialisés (R163) ; F2 gabarits résiduels / métriques déclarées jamais écrites (R165/R167/R169) ; F3 artefacts sans aucun enregistrement (couverture nulle). La colonne « métriques » du registre n'est PAS une preuve de nombre d'enregistrements : les deux colonnes sont indépendantes (249 = gabarit + 96 enreg. ; 287 = gabarit + 0 enreg.). Publier inclus, exclus motivés, et la fenêtre d'inventaire utilisée. Aucune inférence sur la population du registre.
- **I3. DEUX FAMILLES D'ÉCARTS SÉPARÉES.** (a) défaut d'écriture (valeur publiée ≠ recalculée) ; (b) déficit de couverture (valeur non recalculable faute de série brute ou de clé). Un scalaire par famille, jamais fusionnés.
- **I4. RECALCUL, PAS RE-EXÉCUTION.** Toute valeur exigeant une nouvelle exécution est hors périmètre et déclarée telle.
- **I5. RÉFÉRENCE RELUE PAR CHEMIN DÉCLARÉ (D2).** Le script lit `metrics.json` du dossier d'artefact par chemin explicite ; `lire_resultats` est un contrôle croisé HORS RUN de l'agent, jamais une exigence du code soumis.
- **I6. RÉSOLUTION DÉCLARÉE (R172).** Sortie négative écrite « écart non détecté à la résolution employée (familles listées, seuil fixé) », jamais « aucun écart ».
- **I7. CONTRAT 10 POINTS AVANT `soumettre_developpement`.** Variables manipulées (argparse + default, ≥2 valeurs), contrôles, phases dans l'ordre réel, témoins (paramètre+valeur), métriques (nom exact + moment), prédictions falsifiables, critères validité/soutien/réfutation. Code importe `_labo`, atteste phases/métriques/graines.
- **I8. RÉGIMES PRÉ-DÉCLARÉS.** `n_publie_absent`, `n_incalc_brute_absente`, `n_incalc_cle_absente` : chaque régime est un RÉSULTAT compté, jamais un retrait silencieux.
- **I9. NOMS RÉSOLUS AU CONTRAT (A6).** Aucun gabarit `co_ecrit_<id>` dans les métriques déclarées (R167) : scalaires par famille + un dict d'indicateurs par artefact publié et signalé comme sérialisé (R163). Co-écriture codée comme covariable, écarts séparés co-écrits / non co-écrits (A3).
- **I10. ÉTALONNAGE DOUBLE (D3).** (i) recalcul scalaire sur **287** — teste la chaîne lecture→comparaison, pas la dérivation ; 287 est EXCLU du census et listé comme exclusion motivée. (ii) dérivation d'agrégat depuis la série brute d'un artefact **à enregistrements** désigné au contrat (**274**, 1830 enreg. ; **270**, 45 enreg. avec `old_mse_recalcule` — la valeur doit être RECALCULÉE depuis la série, jamais relue). Un échec de (i) invalide la chaîne de lecture ; un échec de (ii) invalide la dérivation.
- **I11. PARSING DÉCLARÉ.** Deux pièges vus dans les artefacts : dicts sérialisés en chaîne (287, R163) et **NaN non standard JSON** (289 : `dict_contrat_relu__nan_valeur`). Le contrat déclare le parsing (json.loads sur chaînes, `math.isnan`/identité de bits pour NaN — NaN ≠ NaN interdit la comparaison d'égalité naïve) et une métrique `n_parsing_echecs`.

**Hors périmètre** : nouvelle hypothèse hors de la question de recalculabilité ; re-exécution d'expériences ; audit du fil déterminisme BLAS ; dépenses externes.

**Ce que vous avez à faire** : (0) si aucune hypothèse du registre ne couvre la question, `proposer_hypothese` avec l'énoncé de recalculabilité ; (1) lire synthèses et inventaire, consigner fenêtre et troncature ; (2) établir le census F1/F2/F3 chiffré et publier inclus/exclus (I2) ; (3) contrat 10 points puis `soumettre_developpement` produisant par artefact valeur recalculée, valeur publiée relue par chemin, écart signé, et les trois compteurs de régimes ; (4) classer (a)/(b), coder la co-écriture, exécuter le double étalonnage (I10) et le parsing déclaré (I11) ; (5) conclure en formulation R172, sans préjuger de la validité scientifique des verdicts : un écart remet en cause la traçabilité d'une valeur publiée, pas automatiquement la conclusion du verdict.

**Contraintes** : quota de développement limité par la session (vérifier `verifier_fait_interface(quota_soumissions)` avant toute soumission) ; une seule soumission, pas de resoumission sans raison nouvelle ; rapport final avec DECISION P1 au format exact.
