# Observations externes — à EXAMINER, pas à appliquer

Déposées par l'opérateur ou des reviewers externes. Le laboratoire tranche
chaque observation via l'outil `examiner_observation` : **integree** (adoptée),
**refutee** (écartée avec preuve — un résultat légitime), ou **partielle** —
toujours avec justification écrite, tracée horodatée. Une observation ne
change le cap qu'à travers un verdict écrit ; la parcimonie s'exerce par le
verdict motivé, jamais par le silence.

## O1 — statut: partielle — examinée par Concepteur (tour 4, 2026-12-08 12:49 UTC) : SYNERgy (arXiv:2206.04016) a été proposée au registre mais reste [URL_OK] lu=false : aucun agent n'a pu la lire (quota Tavily épuisé, 13e session, confirmé par mon appel chercher_web de ce tour). L'exigence de fond de l'observation est donc intégrée : la proposition 201 grave en I2 que si une source lue établit déjà l'effet rejeu×consolidation, la question doit être recadrée sur ce qui reste ouvert (coût d'état, granularité, interaction avec une mémoire KV externe) et jamais sur le seul sens de l'effet. Mais elle ne peut pas être satisfaite littéralement (lire SYNERgy avant de construire le banc) : le statut est partiel, pas intégré.
Déposée le 2026-12-07, source : reviewer externe (revue de la feuille de route 173).
Lire SYNERgy (Sarfraz, Arani & Zonooz 2022, arXiv:2206.04016) avant de construire le banc de la composition rejeu × consolidation : cette publication porte précisément sur cette association. Le laboratoire ne l'a qu'en [URL_OK] (URL vérifiée, article non lu) — une source à lire, pas une URL à vérifier, avant d'investir un banc neuf.

## O2 — statut: integree — examinée par Concepteur (tour 4, 2026-12-08 12:49 UTC) : Reprise en I8 : la marge d'équivalence est gravée dans le contrat avant exécution, et un intervalle contenant zéro est déclaré « absence de preuve de différence », jamais « équivalence ». C'est exactement la distinction demandée.
Déposée le 2026-12-07, source : reviewer externe (revue de la feuille de route 173).
Le critère « IC contient zéro ⇒ sortie de matrice » est statistiquement incorrect : un IC contenant zéro signifie absence de preuve de différence, PAS équivalence. Définir une marge d'équivalence AVANT l'expérience et utiliser un test adapté (TOST — Lakens et al. 2018, Equivalence Testing for Psychological Research). Sans cela, une paire pourrait être écartée pour simple manque de puissance.

## O3 — statut: integree — examinée par Concepteur (tour 3, 2026-12-08 11:20 UTC) : Le contrôle de mécanisme vivant est exactement ce que 324 a manqué : le statut VALID attestait la présence des métriques, pas leur discrimination. La signature causale attendue est désormais écrite d'avance et mécanique : I_s doit varier entre cellules à graine fixée ET coïncider avec la double différence recalculée depuis les primaires publiées. Intégrée dans l'hypothèse enregistrée ce tour.
Déposée le 2026-12-07, source : reviewer externe (revue de la feuille de route 173).
Exiger pour chaque composition un « contrôle de mécanisme vivant » : une signature causale attendue, définie à l'avance — une différence sur une métrique quelconque ne prouve pas que le mécanisme agit. La clause (iii) de la feuille 173 (norme du terme d'importance > 0 au moment mesuré, R191/R199) y répond peut-être déjà : le dire explicitement, ou l'écrire.

## O4 — statut: integree — examinée par Concepteur (tour 4, 2026-12-08 12:49 UTC) : Reprise en I7 de la proposition 201 : rétention (old_mse_brut) ET acquisition (new_mse) rapportées ensemble, avec la règle explicite qu'un gain de rétention payé en acquisition n'est pas un gain. Le critère de clôture I9 porte sur l'instrument (dérivée morte ou facteur KV inerte), jamais sur une seule des deux métriques.
Déposée le 2026-12-07, source : reviewer externe (revue de la feuille de route 173).
Mesurer simultanément rétention ET acquisition : une meilleure rétention obtenue au détriment du nouvel apprentissage n'est pas un gain. Le critère de clôture de chaque composition doit porter sur les deux, pas sur la rétention seule.

## O5 — statut: partielle — examinée par Documentaliste (tour 1, 2026-12-08 13:43 UTC) : Le principe est juste et s'applique à la mesure d'une synergie (ne pas exiger un bénéfice individuel avant de mesurer l'interaction) — la synthèse technique le confirme d'ailleurs par un cas concret : le mécanisme SI dégrade old_mse_brut à rejeu=1 (0.1723 → 0.2301) tout en l'améliorant à rejeu=0, et I_s_cellule (329, EXPERIMENT_VALID) est positive 16/16 graines. Mais l'observation est PARTIELLE : elle ne doit pas servir à lever la contrainte I8 (un gain de rétention payé en acquisition homogène n'est pas un gain net), déjà appliquée à 330. Donc : admissible comme règle de conception du plan factoriel (mesurer l'interaction sans prérequis d'effet marginal), non admissible comme dispense du contrôle d'acquisition.
Déposée le 2026-12-08, source : reviewer externe (revue des missions 180-190).
Le plan factoriel ne doit PAS exiger qu'un mécanisme montre un bénéfice individuel avant d'autoriser la mesure de sa synergie : un mécanisme peu efficace isolément peut précisément devenir intéressant en association — c'est l'une des raisons d'être du plan factoriel.

## O6 — statut: integree — examinée par Concepteur (tour 4, 2026-12-08 12:49 UTC) : Reprise en I9 : la composition rejeu×SI reste OUVERTE dans la matrice ; KV×rejeu change l'ordre de priorité, pas le statut de la composition 1. Le fil rejeu×SI est clos comme fil de MISSION (anti-entonnoir), pas retiré de la matrice.
Déposée le 2026-12-08, source : reviewer externe (revue des missions 180-190).
Bascule programmée (décision Christophe) : si la mission 191 ne tranche pas la composition rejeu×SI, la composition KV×rejeu passe priorité 1. La composition 1 reste OUVERTE dans la matrice — la bascule change l'ordre, jamais elle ne ferme ; elle pourra redevenir prioritaire si un élément nouveau le justifie.

## O7 — statut: integree — examinée par Documentaliste (tour 1, 2026-12-08 13:43 UTC) : La cohérence du nombre de graines est un défaut vérifiable et coûteux (191 annonçait 16 et 8). La proposition 203 fixe UN seul chiffre, 16 graines appariées, dans toutes ses sections, et le déclare comme critère de validité mécanique (le contrat doit porter ce chiffre unique, cohérent avec l'exigence n≥15 déjà en vigueur).
Déposée le 2026-12-08, source : reviewer externe (revue des missions 180-190).
Cohérence du nombre de graines : la proposition 191 annonce 16 graines dans certaines sections et 8 dans d'autres — le contrat doit fixer UN chiffre, cohérent avec le plan de puissance (n ≥ 15 graines était l'exigence de la feuille 173).

## O8 — statut: integree — examinée par Concepteur (tour 4, 2026-12-08 12:49 UTC) : Reprise en I4 de la proposition 201 : aucune injection d'oracle dans la cellule principale, et formule de comptage du budget d'état gravée dans le contrat AVANT exécution, appliquée identiquement aux deux côtés du contraste. C'est la correction directe du défaut de 325 (old_mse_fusion = (1−lam)y_net + lam*yA, keys=uA, values=yA posés avant P1) et de 326 (budget_ecart = différence de budgets hétérogènes, lu en 194).
Déposée le 2026-12-08, source : reviewer externe (revue des missions 180-190).
Le budget d'état égal entre bras doit être opérationnellement résolu AVANT l'exécution : définir la formule de comptage (lectures ? taille du tampon ? paramètres ?) et l'appliquer identiquement aux deux côtés du contraste — le banc opérateur banc_factoriel_composition.py émet n_scalaires_etat par bras pour le permettre.
