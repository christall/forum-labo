# Mission 207 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (207)

### Question exacte

> Le terme de perturbation sur les poids, isolé du shrink, exerce-t-il un effet principal sur notre banc P=17 à dose contrôlée, budget d'état compté et témoin dose nulle apparié, et avec quel signe ?

### Invariants

I1. Lire d'abord les sources vivantes : `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, et `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. Le mécanisme testé est le **terme de perturbation sur les poids, isolé du shrink** (jamais « bruit d'entrée », retiré faute de source). Novelty-check à quatre statuts : (a) **établi** [CLAIM_SUPPORTE] arXiv:2306.13812v3 — shrink-and-perturb = L2 **plus** perturbation, « both parts are needed » ; le terme seul n'est pas l'objet de la mesure publiée ; (b) **borné** [CLAIM_SUPPORTE] arXiv:2609.20162 — effet non monotone avec optimum de dose, portée limitée au sans-rejeu ; (c) **adjacent** UPGD (arXiv:2404.00781 ; fondateur arXiv:2302.03281), claim attribué à la Critique t7, non re-vérifié : perturbation modulée par une utilité par unité, non mesurée isolément à dose contrôlée avec témoin dose nulle ; (d) **non trouvé** : le terme seul, dose contrôlée, petit réseau, budget compté — non trouvé dans les trois sources lues et la recherche du jour. Statut [HYPOTHESE], jamais « ouvert établi ».

I3. **Un seul témoin σ=0** : `temoins: [{nom: "sigma", parametre: "sigma", valeur: 0}]`. Contrôle d'**implémentation** : `max|ΔW| = 0` entre la trajectoire avec module de bruit à σ=0 et la trajectoire **sans appel au module**, même graine, même séquence de données. Ce contrôle valide le code, il n'est **pas** un résultat expérimental.

I4. Tirage de bruit **apparié par graine ET par pas** entre bras (famille d'erreur R220).

I5. Deux seuils **distincts, écrits d'avance, publiés séparément** : (a) **vivacité** = ≥13/16 graines d'écart non nul ; (b) **signe stable** = ≥15/16 graines de même signe, **positif ou négatif** — le signe certifié est publié tel qu'il sort, « certifié » ne signifie jamais « favorable ».

I6. Trois branches qui **partitionnent** les cas : (i) **<13/16** vivantes → non certifiable, axe clos ; (ii) **≥13/16 vivantes et ≥15/16 de même signe** → mécanisme certifié seul, **signe publié (positif ou négatif)** ; (iii) **≥13/16 vivantes et 1 à 14/16 de même signe** → « vivant mais signe non certifié ».

I7. Cette mission sert la finalité du programme (axe B, compositions) parce qu'elle **certifie un facteur isolé avec son signe et sa condition de régime** — précondition minimale pour qu'une interaction future soit interprétable (mode d'échec documenté 324→331). Elle ne prétend **pas** lever à elle seule le verrou de composition : le fait du jour est qu'aucun banc du registre n'a deux facteurs simultanément vivants avec une dérivée d'interaction correctement émise.

I8. Le **régime de rejeu est une variable contrôlée publiée**, valeur fixée déclarée au contrat. Fait du jour, deux artefacts VALID divergents : sur 327 (`new_mse`) l'effet de `si` est positif 16/16 dans les deux régimes ; sur 329 (`old_mse_brut`) il vaut **+0.3237 à rejeu=0** (16/16 positifs) et **−0.0639 à rejeu=1** (2/16 positifs). **Le signe d'un facteur de régularisation peut donc s'inverser avec le régime sur nos propres bancs** : un effet principal mesuré sur un seul régime est **conditionnel à ce régime et ne se généralise pas**. La 207 publie le régime et ne conclut que pour lui.

I9. Le budget d'état est publié avec **trois états mutuellement exclusifs** (R215) : **(a) nul par construction** — bruit i.i.d. sans générateur persistant, zéro légitime à déclarer comme tel (R209) ; **(b) mesuré > 0** ; **(c) non mesuré / absent de l'artefact**. Fait du jour : ni 327 ni 331 ne publient de budget d'état SI/KV — l'état (c) est le cas de référence à déclarer, pas à omettre.

I10. Toute métrique dérivée (effet principal, écart au témoin) est **calculée dans la boucle cellule** depuis les primaires de la cellule courante (R217), **et émise une seule fois par graine** : le défaut constaté sur 329 est une valeur juste **dupliquée sur les 4 lignes** de la graine (`max|I_publie − I_recalcul| = 0.0`, mais 4 émissions identiques) ; un recalcul se dit « recalculé », jamais « publié par l'artefact ». Tout drapeau de contrôle (`*_vivante`, `vivacite_*`) est publié avec ses **trois états** et doit **varier** avec la métrique qu'il contrôle — `vivacite_controle = 1` sur 128/128 lignes de 329 est un drapeau mort.

### Hors périmètre

Exécution hors du banc P=17 ; composition effective avec un second mécanisme ; toute nouvelle hypothèse hors du terme de perturbation isolé ; dépenses externes.

### Ce que vous avez à faire

1. Lire synthèses vivantes et inventaire (I1).
2. Écrire le contrat en 10 points AVANT `soumettre_developpement` : `sigma` à 3 valeurs (0, σ1, σ2), un seul témoin σ=0, régime de rejeu fixé et publié (I8), phases avec poids concernés, métriques (effet principal, écart au témoin, budget d'état à trois états, contrôle no-op) avec moment de mesure.
3. Vérifier le plan contre le plafond (3 valeurs, σ=0 dédoublonné avec le témoin → 3 exécutions, max 10).
4. Exécuter une fois ; relire `lire_resultats` par graine avant toute conclusion ; vérifier que chaque dérivée est émise une fois par graine et que chaque drapeau varie.
5. Classer dans **une** branche de I6 et rendre le verdict, signe publié quel qu'il soit, en le déclarant conditionnel au régime fixé.

### Contraintes

Quota de développement : 1 soumission pour cette session d'exécution. Hypothèses : au plus une nouvelle, strictement le terme de perturbation isolé. Contrat obligatoire en 10 points, vérifié mécaniquement ; sans contrat, EXECUTED_UNVALIDATED, non citable. Témoin σ=0 unique et contrôle no-op obligatoires. Le code doit importer `_labo` et attester phases, métriques et graines.
