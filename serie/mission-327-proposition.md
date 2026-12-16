# Mission 327 — PROPOSITION DU LABO (Q4 du programme 2026-2027 : transfert A→B — l'expérience décisive ; Porte 1 APPROUVE, amendement v3.1)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (327)

### Question exacte

> Q4 — après apprentissage sur une tâche A (Dyck), le même modèle (poids conservés, code inchangé, sauvegardé/redémarré) apprend-il une tâche B plus vite que depuis l'init aléatoire, à budget égal — tokens→seuil(B) ?

### Invariants

I1. C'EST Q4 DU PROGRAMME — L'EXPÉRIENCE DÉCISIVE (PROGRAMME-RECHERCHE-20261214 §3 ; AMBITION §7). Ni Q1, ni Q2, ni Q3. Le banc T0 (expérience 384, EXPERIMENT_VALID) est l'outil ; les expériences 385/386 sont INVALID (inopposables). Phase 0 close ; Porte 1 franchie (budget Q4 = 20 $).

I2. LES QUATRE CONDITIONS DE L'EXPÉRIENCE DÉCISIVE (AMBITION §7) : SAUVEGARDE (état sur disque), REDÉMARRAGE (processus séparé qui recharge), ENVIRONNEMENT INÉDIT (B jamais vue pendant A), APPRENTISSAGE PLUS RAPIDE QUE DEPUIS ZÉRO à budget égal. Un verdict POSITIF exige les quatre.

I3. LES TROIS BRAS APPARIÉS (graines 0,1,2 ; même initialisation) :
- « depuis-zéro » : le modèle apprend B directement ;
- « après-A » : apprend A (budget A = 1500 pas), SAUVEGARDE sur disque un checkpoint {poids nommés, état Adam (moments), pas, graine, RNG}, REDÉMARRE le processus, recharge avec contrôle d'intégrité (SHA-256 des poids nommés après rechargement == avant sauvegarde, bloquant), puis apprend B ;
- « après-A′ » : témoin de démarrage à chaud générique — même budget que A (1500 pas) sur une tâche SANS STRUCTURE (séquences de parenthèses aléatoires), puis apprend B.
Le calendrier de taux d'apprentissage repart à zéro sur B, identique aux trois bras ; l'état Adam est rechargé tel quel.

I4. TÂCHES FIXÉES (même vocabulaire V=5, même code, même modèle) :
- P1 (proche, référence) : A = Dyck n_paires=8 ; B = Dyck n_paires=16 ;
- P2 (hors grammaire, non triviale) : A = Dyck n_paires=8 ; B = COPIE : le modèle reçoit une chaîne aléatoire de 16 parenthèses ('(' ou ')') préfixée BOS et suivie d'un séparateur, et doit la recopier (cible = les 16 symboles + EOS).
Le verdict POSITIF exige les 2 paires, dont P2.

I5. LOSS DE B, TÂCHE PAR TÂCHE : P1 = loss sur positions cibles valides (comme 384) ; P2 = loss sur positions CIBLES SEULEMENT (16 symboles + EOS ; l'entrée aléatoire n'entre pas dans la loss). SEUILS : P2 : loss cible ≤ 0,10 (précision ≳ 0,95 ; hasard ln 2 = 0,693). P1 : PILOTE « depuis-zéro » graine 0 exécuté D'ABORD, compté dans le budget ; seuil P1 = loss mesurée au point d'évaluation du PAS 200 (50 % du budget B), consigné par écrit AVANT de lancer tous les autres bras. Le pilote P1 (graine 0) EST le bras depuis-zéro de la graine 0 (réutilisé, signalé comme bras ayant servi à fixer le seuil). Définition opératoire : temps jusqu'au seuil = premier point d'évaluation (tous les 20 pas) où la loss est ≤ seuil. B_MAX = 400 pas (≈ 90 000 tokens effectifs), identique à tous les bras ; jeu de test fixe de 400 exemples ; loss évaluée toutes les 20 pas. MESURE À ZÉRO PAS : avant tout gradient sur B, publier la LOSS de B (même grandeur que le seuil) ; si ≤ seuil → paire NON INFORMATIVE. CENSURE : bras depuis-zéro censuré sur les 3 graines → paire NON INFORMATIVE ; un bras censuré compte pour le budget total (400 pas) et est signalé.

I6. RÈGLE STATISTIQUE ÉCRITE D'AVANCE (AMENDEMENT 327-v3.1 de la Porte 1, consigné avant tout calcul) : TROIS verdicts possibles — POSITIF, NÉGATIF PROPRE, NON CONCLUANT. Si une paire est non informative (I5 : loss à zéro pas déjà ≤ seuil, ou bras depuis-zéro censuré sur les 3 graines), le verdict est NON CONCLUANT, publié avec les valeurs par graine. NÉGATIF PROPRE est réservé au cas où les 2 paires sont informatives et où un critère échoue. POSITIF si, sur les 2 paires dont P2 : ratio tokens→seuil (après-A / depuis-zéro) < 1 sur les 3 graines, ET différence moyenne appariée > 2 écarts-types des différences appariées, ET effet supérieur à celui du bras A′. Valeurs par graine publiées avec la règle.

I7. HYPOTHÈSE : question nouvelle — l'enregistrer via proposer_hypothese (origine forum) et l'utiliser comme hypothese_id. Ne pas réutiliser 531 (hypothèse du banc T0).

I8. TECHNIQUE : squelette de 384 (precision_init avant gradient, phases, poids nommés écrits par `-=`, tokens_vus effectif) ; sonde 120 s par exécution ; une exécution = une configuration ; le rechargement est vérifié par le hash (sonde bloquante).

I9. RÉGIME ET PÉRIMÈTRE. Régime A. Aucun autre fil (Q1–Q3 hors périmètre). Aucun marqueur hors fait du registre. Budget Q4 : 20 $ plafond (Porte 1) — le dire dans le rapport. Seuil jamais atteint → non concluant, le dire.

### Hors périmètre

Q1/Q2/Q3 ; recalibrage du banc ; nouvelle hypothèse hors Q4 ; rouvrir memoire-test ; dépenses externes.

### Ce que vous avez à faire

1. Lire le programme (Q4) et le point de reprise (banc 384 VALID).
2. Écrire le protocole (I2–I6) et SOUMETTRE via soumettre_developpement (hypothese_id = la nouvelle hypothèse Q4) au plus tard au tour 3 : d'abord le pilote P1 graine 0 (seuil à consigner), puis tous les bras.
3. Exécuter, lire au registre, publier : tokens→seuil(B) par bras et par paire (3 graines, dispersion), verdict POSITIF, NÉGATIF PROPRE ou NON CONCLUANT (amendement v3.1).
4. Rapport : les quatre conditions de I2 vérifiées une à une.

### Contraintes

Quota de développement : tel qu'affiché par la session. Régime A. Aucun marqueur de résultat sans fait du registre.
