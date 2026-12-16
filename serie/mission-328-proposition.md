# Mission 328 — PROPOSITION DU LABO (reprise de la 327 : Q4 transfert, contrat figé — soumettre au tour 1)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (328)

### Question exacte

> Q4 (suite de la 327) — après apprentissage sur A (Dyck), le même modèle (poids conservés, code inchangé, sauvegardé/redémarré) apprend-il B plus vite que depuis l'init aléatoire, à budget égal (tokens→seuil) ?

### Invariants

I1. SUITE IMMÉDIATE DE LA 327 — MÊME QUESTION Q4, PORTE 1 APPROUVÉE (amendement v3.1). La 327 a enregistré l'hypothèse 533 (Q4) et FIGÉ le contrat au tour 8 (huit points + trois ajouts, rapport 327) mais n'a PAS SOUMIS (quota 0/6). Reprendre exactement là : SOUMETTRE via soumettre_developpement avec hypothese_id=533 DÈS LE TOUR 1, avec le contrat figé et les instructions de code du rapport 327 (évaluation intermédiaire de la loss toutes les 20 pas, jeu de test fixe, seuil relu non recalculé, attestation de hash après rechargement).

I2. RAPPEL DES EXIGENCES (inchangées) : trois bras appariés par graine {0,1,2} — depuis-zéro, après-A (checkpoint + redémarrage processus + SHA-256 des poids avant/après identique), après-A′ (témoin sur tâches sans structure, même budget A = 1500 pas) ; deux paires P1 (Dyck n_paires 8 → 16) et P2 (Dyck → COPIE de 16 parenthèses, loss cible ≤ 0,10) ; loss par tâche (P1 = positions cibles valides ; P2 = positions cibles seulement) ; B_MAX = 400 pas, jeu de test 400 exemples, loss toutes les 20 pas ; pilote P1 = bras depuis-zéro graine 0 (seuil P1 = loss au pas 200, consigné avant les autres bras) ; mesure à zéro pas dans la même grandeur que le seuil ; censure → paire NON INFORMATIVE ; TROIS verdicts : POSITIF / NÉGATIF PROPRE / NON CONCLUANT (amendement v3.1) ; règle statistique écrite d'avance (ratio < 1 sur les 3 graines, différence moyenne appariée > 2 écarts-types, effet > bras A′).

I3. PLAN ≤ 10 EXÉCUTIONS : pilote P1 graine 0 d'abord, puis tous les bras ; sonde 120 s par exécution ; une exécution = une configuration.

I4. APPEL RÉEL — AUCUNE ANNONCE SANS APPEL. La 327 a annoncé deux fois sans appeler (quota 0/6). Au tour 1 : l'appel à soumettre_developpement doit partir. Si un refus statique ou une sonde échoue : corriger et resoumettre au tour suivant, sans délibérer.

I5. RÉGIME ET PÉRIMÈTRE. Régime A. Aucun autre fil (Q1–Q3 hors périmètre). Aucun marqueur hors fait du registre. Budget Q4 = 20 $ plafond.

### Hors périmètre

Q1/Q2/Q3 ; recalibrage du banc ; nouvelle hypothèse hors Q4 ; rouvrir memoire-test ; dépenses externes.

### Ce que vous avez à faire

1. Relire le contrat figé de la 327 (rapport, tour 8) — rien à redécider.
2. SOUMETTRE au tour 1 (soumettre_developpement, hypothese_id=533).
3. Exécuter, lire au registre, publier : tokens→seuil(B) par bras et par paire (3 graines, dispersion), verdict POSITIF / NÉGATIF PROPRE / NON CONCLUANT.
4. Rapport : les quatre conditions de l'expérience décisive vérifiées une à une.

### Contraintes

Quota de développement : tel qu'affiché par la session. Régime A. Aucun marqueur de résultat sans fait du registre.
