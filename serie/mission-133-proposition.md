# Mission 133 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (133)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur un banc neuf à deux bras (boucle interne, exec. principale sans argument), un `contrat.json` persisté dans le dossier de run permet-il de mesurer, par l'outil du forum et après exécution, l'écart nom-déclaré↔clé-écrite avec dénominateur connu — un bras conforme vs un bras à clé renommée sépare-t-il cet écart ?

**Invariants**

- **I1. ÉTAT = SOURCES VIVANTES.** Lire `lire_archives` (SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md), `inventaire_experiences`, enseignements injectés. Fil « chemin/vérificateur » (126→131) **clos par anti-entonnoir I2**, non reproposable sans argument nouveau.
- **I2. NOUVEAUTÉ RECADRÉE.** Persister un contrat est prescrit (AI-Researcher, [CLAIM_SUPPORTE]) ; le diff schéma↔artefact existe (toolkit-data-contracts, [CLAIM_SUPPORTE]). 133 ne teste **ni** persister **ni** diffémer : elle teste l'audit **ex post via l'outil du forum**, dénominateur connu. Prior le plus proche à écarter explicitement : DeepScientist ([URL_OK], contrôle des clés requises **à la clôture** du run, pas ex post).
- **I3. TÉMOIN 278 : NI PERFORMANCE, NI VALIDITÉ.** Valeurs à confronter : `lecture_partielle=0`, `n_experiences_vues=16`, `lecture_brute_impossible=16`, `verdict_global="anomalie"`, `taux_faux_positifs_269=1.0` (artefact du 03/12). 278 = écart d'émission documenté, jamais preuve de performance du vérificateur.
- **I4. DEUX BRAS EN BOUCLE INTERNE + CONTRAT PERSISTÉ.** Pas de `required=True`, pas de témoin paramétré : `bras=["conforme","renommee"]` codé, chaque argument argparse avec default. `contrat.json` écrit (nom littéral + moment par métrique), puis `metrics.json`. Bras `renommee` : une métrique sous un autre nom, **chaîne** dans `ecart_emission_liste`, jamais métrique déclarée. `ecart_emission_n` calculé **APRÈS** écriture de `metrics.json`, par relecture disque.
- **I5. `contrat_present` NON TAUTOLOGIQUE** (R144) : évalué en phase distincte par relecture disque, jamais par la variable qui vient d'écrire.
- **I6. MÉTRIQUES SUFFIXÉES LITTÉRALES** (R141, piège 281) : `contrat_present__<bras>`, `ecart_emission_n__conforme`, `ecart_emission_n__renommee`, `ecart_emission_liste__<bras>`, `temoins_278_relus`, `noms_absents_du_rendu` (R150). Chemins relatifs au dossier de run, variable de résolution issue de la grille (R139/R142/R143).
- **I7. LE BANC N'EST PAS SON PROPRE ORACLE.** Relecture forum des fichiers bruts (`contrat.json`+`metrics.json`) ET `lire_resultats(..., voir_code=true)` sur le dossier du run ; désaccord consigné, pas moyenné. R150 s'applique au banc et à la relecture de 278.
- **I8. CLÔTURE** : fil clos quand `ecart_emission_n__<bras>` est mesuré avec dénominateur connu, **quel que soit le signe**. Audit rétrospectif large **reporté**.
- **I9. RÉFUTATION** : si `ecart_emission_n__renommee=0`, c'est l'**instrument** qui est réfuté, pas l'hypothèse « noms toujours conformes ».

**Hors périmètre** : exécution hors sandbox, réseau, contacts externes, réouverture fil chemin/vérificateur, nouvelle hypothèse dose/collapse, audit rétrospectif large.

**Ce que vous avez à faire**

1. Lire les synthèses vivantes et l'inventaire (I1).
2. Écrire le banc à boucle interne (I4, I5, I6), contrat en 10 points, aucun `required=True`, clés suffixées.
3. Relire 278 et confronter les cinq valeurs (I3).
4. Point d'arrêt I7 : relecture forum des fichiers bruts + `voir_code=true`, publier `ecart_emission_n__<bras>` avec dénominateur.
5. Conclure selon I8/I9, DECISION P1 sur sa propre ligne, pièce fermée.

**Contraintes**

- **Quota de développement : au plus 2 soumissions cette session** (nombre réel via `verifier_fait_interface(quota_soumissions)` ; resoumission = raison nouvelle exigée).
- Aucune nouvelle hypothèse hors du fil contrat d'émission.
- Marquer [HYPOTHESE] toute extension ; distinguer URL_OK / SOURCE_LUE / CLAIM_SUPPORTE ; les cinq [URL_OK] de la session ne sont pas des preuves.
- Corps encadré par `<!-- DEBUT PROPOSITION -->` / `<!-- FIN PROPOSITION -->`, chacun seul sur sa ligne, une seule fois.
