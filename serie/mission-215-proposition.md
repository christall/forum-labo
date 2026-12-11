# Mission 215 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (215)

### Question exacte

> La mission 215 mesure-t-elle une interaction INTERPRETABLE entre rejeu contingent et importance parametrique : dose de penalite calibree par graine, derivee calculee cellule par cellule, deux branches de cloture ?

### Invariants

I1. AVANT TOUTE DIRECTION : appeler `proposer_hypothese` en PREMIÈRE action (quota de développement 3 ; enregistrement obligatoire avant tout développement — R250).

I2. LE SENS EST ÉTABLI, LA MISSION TESTE LA FORME. Sarfraz et al. (PMLR v199) établit que consolidation synaptique et rejeu se bénéficient mutuellement : ne pas retester le sens de l'effet. Ce qui est ouvert et testé ici : la **forme** de l'interaction (signe, amplitude, dépendance à la dose) à budget apparié.

I3. APPARIEMENT EN DOSE MESURÉE, PAS EN COMPTAGE. Un comptage constant (`budget_si_parametres`=4, `budget_rejeu_exemples`=1600 dans 334) ne discrimine rien. Le terme d'importance est calibré **par graine** : recherche de λ tel que `norme_terme` tombe dans une bande déclarée d'avance (±20 % d'une cible fixée avant exécution). Publier par graine et par bras : λ retenu, `norme_terme`, ratio `norme_terme/Σ(omega_moyen_*)`. Le témoin permuté est **re-dosé** par le même protocole.

I4. DÉRIVÉE CALCULÉE DANS LA BOUCLE GRAINE, CELLULE PAR CELLULE. La dérivée d'interaction doit être la double différence des quatre `old_mse` primaires de la graine, calculée à ce moment-là ; le banc publie côte à côte dérivée et recalcul depuis les primaires (contrôle R240) et sa dispersion par graine. Une dérivée constante par graine est un échec de contrat.

I5. PHASE NEUTRE DE MESURE. Toute mesure de rétention est prise après une phase neutre sans mise à jour de poids ; une MSE de récence ne peut pas être étiquetée « rétention » (R251 ; 335 VALID, min=max=0 sur 32/32).

I6. DEUX BRANCHES DE CLÔTURE, ÉCRITES D'AVANCE. (a) Bande non atteinte sur ≥14/16 graines ⇒ INVALIDE_METHODOLOGIQUEMENT, fil composition **clos faute d'instrument**, non reproposé. (b) Bande atteinte mais demi-largeur d'IC bootstrap > |I| ⇒ `criteres_ouverte`, fil clos pour manque de puissance. Jamais de quatrième passe.

I7. COMPTE D'EXÉCUTIONS DÉCLARÉ. Vérifier par `verifier_fait_interface(plafond_executions)` avant soumission, écrire le plan dans le contrat ; les ≥16 graines bouclent **dans** chaque exécution (jamais une exécution par graine).

I8. CONTRAT EN 10 POINTS avant `soumettre_developpement` : variables manipulées (`rejeu`, `si`) avec ≥2 valeurs, contrôles, phases dans l'ordre réel avec poids concernés, témoins (paramètre+valeur), métriques avec leur moment de mesure, prédictions falsifiables, critères de validité/soutien/réfutation/ouverture.

### Hors périmètre

Nouveaux mécanismes, nouvelles architectures, position/ordre des tâches (fil clos), KV×rejeu (fil clos par anti-entonnoir), SI seul sur P=17 (fil clos), instrumentation sans lien à l'interaction, dépenses externes.

### Ce que vous avez à faire

1. `proposer_hypothese` (I1), puis `verifier_fait_interface(plafond_executions)` et écrire le plan d'exécutions.
2. `decrire_experience` sur le banc visé avant tout appel ; ne rien supposer d'un nom de paramètre ou de métrique.
3. Implémenter le calibrage de λ par graine (I3) et le calcul de la dérivée par cellule (I4) ; publier λ, `norme_terme`, ratios, dérivée vs recalcul.
4. Soumettre avec le contrat en 10 points (I8) ; lire les résultats par `lire_resultats` (par graine) avant toute conclusion.
5. Rendre le verdict selon les deux branches (I6), en citant la fenêtre lue.

### Contraintes

- Quota de développement : 3 soumissions maximum pour cette session ; aucun dépassement.
- Aucune conclusion sur une expérience qui n'est pas EXPERIMENT_VALID ; un `[EXÉCUTÉE SANS CONTRAT DE VALIDITÉ]` ne vaut rien.
- Toute valeur dont l'ordre de grandeur surprend est signalée comme suspecte, jamais citée comme acquise.
- Un recalcul hors artefact se cite comme calcul, jamais comme résultat.
