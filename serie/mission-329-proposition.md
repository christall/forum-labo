# Mission 329 — PROPOSITION DU LABO (Q4 transfert, suite de la 328 : correction des 7 défauts de la 387)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (329)

### Question exacte

> Q4 (suite de la 328, expérience 387 jugée INVALIDE_METHODOLOGIQUEMENT) — après apprentissage sur A (Dyck), le même modèle apprend-il B plus vite que depuis l'init aléatoire, à budget égal (tokens→seuil) ?

### Invariants

I1. MÊME QUESTION Q4 ; LA 387 EST ÉCARTÉE. Expérience 387 `EXPERIMENT_VALID` au registre mais jugée INVALIDE_METHODOLOGIQUEMENT par le labo : trois défauts (modèle de régression logistique sur la balance fournie en entrée ; seed/graine non appariés ; seuil comparé entre moments différents). Aucun verdict Q4 n'est prononcé. Le contrat approuvé par Porte 1 (amendement v3.1) reste la base.

I2. LES SEPT CORRECTIFS DE LA 387 À APPLIQUER (recommandations du rapport 328) :
(a) MODÈLE DE SÉQUENCE RÉEL : le Transformer du banc T0 (exp. 384 : attention, D=192, MAXLEN=65) doit apprendre B ; l'entrée est la SÉQUENCE — jamais une variable qui contient déjà la réponse (sur P2 COPIE, pas de balance fournie en entrée : la structure doit être inférée).
(b) `seed` écrit sous le nom lu par le registre (`seed`, pas `graine`).
(c) SEUIL comparé à une loss de MÊME MOMENT et fixé hors du bras de référence, ou mesure de pente (loss à pas fixe / aire sous la courbe) — jamais courbe[10] contre courbe[0].
(d) RATTACHEMENT AU CYCLE consigné pour que l'inventaire le voie (l'inventaire du cycle 328 était vide).
(e) P2 : expliquer par écrit l'identité tokens_au_seuil=120 sur les 9 lignes (loss_0 quasi identique entre bras) ou abandonner P2 comme paire informative.
(f) COURBES archivées sous un nom lisible par lire_resultats(series=...).
(g) REDÉMARRAGE PROCESSUS RÉEL — un processus séparé qui relit le checkpoint sur disque, pas un rechargement en mémoire (MENTION_I2 de 387 : « rechargement en mémoire, pas redémarrage processus »).

I3. LE RESTE DU CONTRAT (327/328) EST INCHANGÉ : trois bras appariés par graine {0,1,2} — depuis-zéro, après-A (checkpoint + redémarrage + SHA-256 avant/après identique), après-A′ (tâches sans structure, budget A=1500 pas) ; paires P1 (Dyck n_paires 8 → 16) et P2 (Dyck → COPIE de 16 parenthèses, loss cible ≤ 0,10) ; loss par tâche (P1 positions cibles valides, P2 positions cibles seulement) ; B_MAX=400 pas ; jeu de test 400 exemples ; loss toutes les 20 pas ; pilote P1 = bras depuis-zéro graine 0 (seuil P1 = loss au pas 200, consigné avant les autres bras) ; mesure à zéro pas dans la même grandeur que le seuil ; censure → NON INFORMATIVE ; TROIS verdicts (POSITIF / NÉGATIF PROPRE / NON CONCLUANT, amendement v3.1) ; règle statistique écrite d'avance (ratio < 1 sur 3 graines, diff. moyenne appariée > 2 écarts-types, effet > bras A′).

I4. APPEL RÉEL — soumettre via soumettre_developpement (hypothese_id=533) au plus tard au tour 3 ; si refus statique ou sonde échoue : corriger et resoumettre au tour suivant, sans délibérer.

I5. RÉGIME ET PÉRIMÈTRE. Régime A. Aucun autre fil (Q1–Q3 hors périmètre). Aucun marqueur hors fait du registre. Budget Q4 = 20 $ plafond (dépensé à ce jour : ~3,3 $ sur 327-328).

### Hors périmètre

Q1/Q2/Q3 ; recalibrage du banc ; nouvelle hypothèse hors Q4 ; rouvrir memoire-test ; dépenses externes.

### Ce que vous avez à faire

1. Relire les recommandations du rapport 328 (§3, points (a)-(g)).
2. Écrire le protocole corrigé (I2–I3) et SOUMETTRE au plus tard au tour 3 (hypothese_id=533).
3. Exécuter, lire au registre, publier : tokens→seuil(B) par bras et par paire (3 graines, dispersion), verdict POSITIF / NÉGATIF PROPRE / NON CONCLUANT.
4. Rapport : les quatre conditions de l'expérience décisive vérifiées une à une.

### Contraintes

Quota de développement : tel qu'affiché par la session. Régime A. Aucun marqueur de résultat sans fait du registre.
