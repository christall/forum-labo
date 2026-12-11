# Mission 219 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (219)

### Question exacte

> Sur un banc P=17 à budget d'état apparié par substitution de pas, l'écart de rétention, mesuré par nom de tâche à moment apparié entre deux ordres, entre rejeu contingent seul et rejeu + projection dure survit-il à un changement d'ordre à lois de tâches différentes ?

### Invariants

I1. PREMIÈRE ACTION : `proposer_hypothese` pour enregistrer l'hypothèse au nom du forum (R250). Sans cet enregistrement, la mission est NON_TESTEE.

I2. Lire d'abord les sources vivantes (`lire_archives` SYNTHESE-TECHNIQUE.md ch. 5, 6, 9, 12, 15, 16 ; SYNTHESE-BANALISEE.md ; `inventaire_experiences` ≥30). Ne contredire qu'avec un retour d'outil du jour.

I3. QUANTITÉ DÉCISIONNELLE UNIQUE ET COMPARABLE ENTRE ORDRES. MSE de **la même tâche identifiée par son nom**, à moment apparié (fin de séquence), moyennée sur les tâches **non-dernières** de chaque ordre. INTERDIT : toute clé indexée par un RANG de position (`retention_posN`). Preuve (335, `dev-20261208-174743-549068/sortie/_candidat.py`) : `ORDRE_POSITIONS = {"fixe": ["A","B","C"], "permute": ["C","B","A"]}`, `mesurer_retention` prend `seq[0]` ⇒ `retention_pos1` = A en fixe, C en permuté (R251/R254).

I4. TRAJECTOIRE INDEXÉE PAR NOM ET ATTESTÉE PAR PHASE (R255 + Critique t4 §1a). Publier (tâche nommée × moment) avec **une phase attestée par tâche entraînée, nommée `apres_<tache>`**. Dans 335, `_labo.phase("mesure")` est unique et terminale : la trajectoire y est non attestable. Déclarer comment la tâche de départ est traitée (arXiv:2611.04309).

I5. RÉCONCILIATION DES NOMS AVANT TOUTE CONCLUSION (R253). Publier, pour chaque clé `retention_*`/`mse_*`, le couple (tâche, moment) indexé ; vérifier qu'aucune ne porte le nom d'un rang.

I6. Budget d'état APPARIÉ par SUBSTITUTION de pas — protocole JAMAIS exécuté au laboratoire : dans 335, le rejeu est un slot DANS le pas (`n_pas__rare == n_pas__nul` par construction, docstring du code exécuté). Publier `n_pas_<bras>` par bras, démontrer le total constant, ET exécuter un témoin de substitution (même total de pas, rejeu en pas substitué vs en slot).

I7. Second mécanisme = PROJECTION DURE active à chaque pas, JAMAIS pénalité SI (Ω sous-résolu, 211 clos) ni gel partiel (non testé ; 331 = gel TOTAL 17/17). DOSE publiée : `proj_actives_<bras>`, `proj_norme_empechee`. Projection jamais active = échec d'INSTRUMENT.

I8. Chaque dérivée recalculable depuis les primaires filtrées sur `temoin == 'principal'` ; primaires et dérivées séparées ; max|publié − recalculé| vérifié (R248). Graine PUBLIÉE par enregistrement (335 : `seed` vide sur 32/32).

I9. PUISSANCE DÉCLARÉE AVANT EXÉCUTION, formule **appariée** cohérente avec I8 (Critique t4 §2) : `EMD = t_{0.975, n-1} · σ_d,declare · sqrt(1/n)`, où σ_d,declare est la dispersion attendue des **différences intra-graine** (pas des niveaux), déclarée dans le contrat AVANT lancement, publiée avec sa justification ET l'horodatage de son écriture (Concepteur t4). RÈGLE DE PRIORITÉ : si EMD > effet attendu, résultat classé « INSTRUMENT SOUS-PUISSANT » — ni clôture ni cinquième passe. Un EMD recalculé après exécution est invalide.

I10. Critère de clôture, applicable SEULEMENT si I9 ne déclenche pas : si, dans aucun ordre, l'écart n'atteint ≥13/16 graines du même signe ET un IC bootstrap excluant zéro, le fil « composition mesurable sur P=17 » est CLOS comme non tranchable sur P=17, et le fil position/ordre (208→210→213→335) se clôt AUSSI. Aucune cinquième passe.

I11. Échec d'instrument = résultat négatif propre sur l'INSTRUMENT, jamais sur le mécanisme. Formulations interdites : « pas d'effet donc nul », « composition sans bénéfice », « la projection n'aide pas ».

I12. DESIGN DÉCLARÉ (Critique t4 §1b) : tâches de **lois différentes** (sinon l'identité de tâche est absente et l'effet d'ordre de la littérature non reproductible) ; limitation déclarée : difficulté et identité partiellement confondues ; contrôle : la même tâche de départ dans les deux ordres. Déclarer si le banc boucle en interne sur la grille (plafond non bornant) ou reçoit un bras en argument, et vérifier `verifier_fait_interface(plafond_executions)` AVANT soumission.

I13. Phrase de finalité obligatoire : cette mission sert la finalité parce qu'elle produit la première mesure d'une composition de mécanismes certifiés (niveau 2 d'AMBITION §4) à budget d'état apparié par substitution de pas, robustesse à l'ordre testée sur tâches de lois différentes.

### Hors périmètre

Cinquième banc KV×rejeu (quatre artefacts VALID, zéro verdict). Réouverture du fil SI sur P=17 (clos en 211). Régime de rejeu RARE (facteur neuf à ne pas empiler). Gel partiel (non testé). Audit de contrats clos (284–289). Toute dépense externe.

### Ce que vous avez à faire

1. Enregistrer l'hypothèse (I1), lire les sources vivantes (I2), produire le bilan réel.
2. Déclarer la forme du banc et vérifier le plafond (I12), déclarer σ_d,declare horodaté et publier l'EMD apparié avec sa formule (I9) AVANT toute exécution.
3. Écrire et exécuter UN banc conforme à I3–I8, I12 (2 compositions × 2 ordres × 16 graines appariées, budget substitué + témoin de substitution, projection active publiée, graine publiée, phases `apres_<tache>` attestées).
4. Publier la réconciliation des noms (I5), la dose de projection (I7), primaires et dérivées séparément (I8), puis l'écart entre compositions par ordre sur la quantité de I3 avec IC bootstrap apparié.
5. Appliquer la règle de priorité I9 puis le critère I10, et rendre la décision P1 au format canonique.

### Contraintes

Quota de développement : 1 soumission (`soumettre_developpement`) — aucun script de `banc/` ne porte ce protocole. Avant soumission : `decrire_experience` et `verifier_fait_interface(quota_soumissions)`. Hypothèses : une seule (I1). Aucune dépense externe. Le rapport final contient le livrable complet ET la décision P1.
