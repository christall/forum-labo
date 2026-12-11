# Mission 045 — memoire_seule EXPERIMENT_VALID avec le contrat modèle fourni (opérateur)

## MODÈLE CANONIQUE

### Question exacte

> Le témoin memoire_seule (λ=1, table vraie) exécuté avec le CONTRAT MODÈLE fourni ci-dessous devient-il EXPERIMENT_VALID — et le bornage du contenu (I6 de 044) est-il alors établi ?

### Invariants

I1. Tout chiffre provient d'une ligne relue pendant CETTE session — jamais d'un souvenir.

I2. Le défaut des runs 214/215 était CONTRACTUEL (poids_concernes découpé caractère par caractère, phase mal nommée — diagnostic du labo en 044) : utiliser le contrat modèle fourni TEL QUEL, sans le réécrire.

I3. Un contraste n'est recevable que si les conditions sont EXPERIMENT_VALID et l'appariement par graine montré.

I4. Ré-exécution via demander_experience avec contrat = autorisée à quota 0 ; quota de développement ZÉRO ; aucune nouvelle hypothèse.

### Hors périmètre

Code nouveau, nouvelles hypothèses, réécriture du registre, dépenses externes.

## Le contrat modèle à transmettre TEL QUEL à demander_experience

```yaml
phenomene: Le témoin memoire_seule (lambda=1, table vraie) borne-t-il le contenu de la table sur protection_kv_durci ?
variables_manipulees:
- nom: a
  valeurs:
  - 0.0
  - 0.5
variables_controlees:
- graine identique entre executions (le banc fixe les graines en interne)
phases:
- nom: phase1
  poids_concernes:
  - W
- nom: memoire
- nom: phase2
  poids_concernes:
  - W
- nom: evaluation
temoins:
- nom: Témoin memoire_seule
  parametre: temoin
  valeur: memoire_seule
metriques:
- nom: conv_phase1
  moment: apres_phase1
- nom: old_mse_brut
  moment: apres_phase2
- nom: new_mse_brut
  moment: apres_phase2
- nom: old_mse
  moment: apres_phase2
- nom: new_mse
  moment: apres_phase2
predictions_falsifiables:
- Si la table est lue sans erreur à lambda=1, old_mse doit être proche de zéro.
- Un old_mse éloigné de zéro contredit la lecture mémoire pure.
criteres_validite:
- Le témoin exécuté avec graines appariées
- Phases attestées dans l'ordre déclaré
criteres_soutien:
- old_mse proche de zéro pour memoire_seule
criteres_refutation:
- old_mse élevé malgré lambda=1
criteres_ouverte:
- Résultat dépendant de l'initialisation de W
archive_predictions: true
```

## Ce que vous avez à faire

1. **Décrire** protection_kv_durci.py (confirmer la signature et les phases).
2. **Exécuter** via demander_experience avec le contrat modèle CI-DESSUS transmis tel quel (script protection_kv_durci.py, témoin memoire_seule).
3. **Relire par graine** : conv_phase1, old_mse_brut, old_mse — et le statut de validité du run.
4. **Rendre la décision** au format exact :

`DECISION P1 : <VERDICT> — <justification citant le run et sa validité>`

- `SOUTENUE` : le run est EXPERIMENT_VALID et le bornage du contenu est établi (old_mse ≈ 0) ;
- `REFUTEE` : le run VALID contredit la lecture mémoire pure ;
- `NON_CONCLUANTE` : le run reste INVALID/UNVALIDATED (dire pourquoi précisément).

5. **Livrable OBLIGATOIRE** — marqueurs exacts `<!-- DEBUT PIECE -->` et `<!-- FIN PIECE -->`, sections Titre ; Ce qu'on a testé ; Ce qu'on a établi ; Ce qui reste ouvert ; Pourquoi c'est utile ; Notes de vérification (non vide). PUIS, SI P1 n'est PAS SOUTENUE, la section « ## Proposition de mission suivante (046) » commençant par « ## MODÈLE CANONIQUE DE LA MISSION ».

## Contraintes

Quota de développement : 0. Hypothèses : interdites. Le rapport final cite les relectures, rend P1 et contient le livrable complet ET fermé.
