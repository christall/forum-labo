# Mission 271 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (271)

### Question exacte

> Une version candidate du prototype permanent, dotée d'une éviction hybride fréquence+récence à compteurs à décroissance et à capacité inchangée, obtient-elle une amélioration lue sur la paire acquisition × rétention de la tâche répétée, sans dégrader l'une pour gagner sur l'autre ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `lire_prototype("memoire-test")` intégral (documentation, registre append-only, résultats de la référence, protocole versionné) et `lire_archives` sur SYNTHESE-BANALISEE.md. Ne pas ré-établir l'état depuis zéro ; ne le contredire qu'avec un retour d'outil du jour.

I2. NOVELTY-CHECK AU SERVICE DE LA CONSTRUCTION. Avant `soumettre_candidature`, déclarer pour le mécanisme repris une source [SOURCE_LUE] ou [CLAIM_SUPPORTE] (Fusi 2005 / Benna & Fusi 2016 acquises ; ARC reste [URL_OK] seulement s'il n'est pas lu). Le but est d'exploiter la littérature, jamais de l'interdire.

I3. LE LIVRABLE PRINCIPAL est la version candidate. Si le quota de la session est **nul** (à vérifier par `verifier_fait_interface(quota_soumissions)` AVANT tout appel), le livrable est la candidate **écrite et documentée dans le rapport, NON SOUMISE** : la session déclare explicitement qu'elle n'a pas appelé `soumettre_candidature`, ne déclare jamais « candidate soumise » sur un appel refusé, et ne prononce aucun verdict. Si le quota est positif, la candidate est soumise via `soumettre_candidature`, interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` conservée.

I4. CRITÈRE DE VERDICT : LA PAIRE CONJOINTE. `acquisition` et `retention_tache_suivie` sont lues **ensemble** ; c'est un critère de verdict, pas une consigne de prudence. Une promotion mécanique où `acquisition` baisse au-delà de son seuil n'est pas un avancement de l'axe : c'est un **déplacement**, et il compte comme un **ÉCHEC** au décompte de I6(i). Précédent mesuré : v003 (acquisition −0.4000 pour retention_tache_suivie +0.3333, generalisation −0.4000).

I5. PERTINENCE. La mission sert la finalité parce qu'elle fait progresser la **courbe d'apprentissage du prototype permanent** sur la compétence qu'il déclare viser — conserver ce qui se répète sans sacrifier l'acquisition — par un **changement de code mesuré entre versions**, seule voie recevable en axe B. Régime déclaré : **(A) DÉVELOPPEMENT**, pas (C) qualification.

I6. CRITÈRE DE CLÔTURE, écrit d'avance. **État du décompte à l'ENTRÉE de 271 : 1 candidate effective (v003), 0 promotion pareto, 0 avancement ; v004 est inerte et exclue.** (i) Une **seconde** candidature **effective** (ni v004, ni candidate aux deltas tous nuls, ni non-exécution) sans promotion et sans déplacement au-delà des seuils ⇒ axe « éviction hybride » **clos sur négatif**, non reconduit (anti-entonnoir). (ii) Une candidate **strictement supérieure sur la paire** (les deux métriques dans le bon sens) ET **sans dégradation au-delà de leurs seuils de `retention` et `generalisation`** ⇒ l'axe avance à la difficulté suivante de la documentation (« rendre les tâches plus dures »), pas un affinage du même contraste. (iii) Une **non-exécution** (quota nul) **ne fait pas avancer le décompte** — ni vers la clôture, ni vers l'avancement.

I7. CONTRÔLES, DÉCLARATIFS (le canal `soumettre_candidature` ne prend pas de contrat en 10 points ; la session ne promet pas de contrôle mécanique). (a) `retention_tache_suivie` doit être calculée **après** les étapes de rejeu qu'elle prétend mesurer — la session le déclare et le documente. (b) Aucune conclusion sur l'éviction ne s'appuie sur `acquisition` seule. (c) `cout` a **deux sens incompatibles** dans les sources (protocole : « exemples vus cumulés » ; synthèse 265 : `_n_cles`, cardinal 4/8/12) : la session **déclare** lequel elle lit, **n'utilise aucun des deux comme condition de verdict**, et `cout` est **exclu** de la condition « non dégradées » de I6(ii). Garde-fous structurels conservés : précision dans [0,1], capacité 12, n_taches 5, motifs_par_tache 4.

I8. POINT OUVERT NOMMÉ, NON RÉSOLU. La documentation dit « 3 tâches », le protocole déclare `n_taches: 5` (268, ouverte). Sans effet sur la candidate (le runner est la seule source de vérité) ; à ne pas trancher ici.

### Hors périmètre

Nouvelle hypothèse du registre, `soumettre_developpement` de banc, audit externe du runner (fil clos 130-137), calcul de distances inter-motifs, modification du protocole versionné, création d'un second prototype.

### Ce que vous avez à faire

1. Lire `lire_prototype("memoire-test")` intégral ; appeler `verifier_fait_interface(quota_soumissions)` **avant** toute soumission.
2. Déclarer le régime (A), le mécanisme repris avec sa source, et la lecture retenue de `cout`.
3. Si quota > 0 : écrire et soumettre **une** version candidate (éviction hybride fréquence+récence à compteurs à décroissance, capacité 12, interface canonique). Si quota = 0 : écrire la candidate dans le rapport, **non soumise**, et s'arrêter là.
4. Si exécutée : relire les deltas contre la référence sur les cinq métriques ; prononcer la lecture conjointe (I4).
5. Appliquer I6 avec l'état d'entrée écrit, en excluant v004, toute candidate inerte et toute non-exécution.

### Contraintes

Quota de développement de la session : **3 soumissions** (compteur par session, consultable sans soumettre via `verifier_fait_interface(quota_soumissions)`) ; une candidate non exécutée ne consomme aucun verdict. Aucune hypothèse nouvelle. Toute affirmation de résultat s'écrit uniquement sous forme marquée (`##H<id>#CONFIRMEE#`, `##E<id>#VALID#`, etc.) et seulement si le fait du registre le soutient ; une déclaration d'un autre agent se rapporte en clair, sans marqueur.
