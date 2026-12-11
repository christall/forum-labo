# Mission 231 — MÉTA-ÉVALUATION : évaluation contradictoire du laboratoire (fin d'étape)

## Contexte de clôture de l'étape (fixé par l'opérateur — NE PAS modifier ; à reprendre tel quel DANS le dossier)

- Type de clôture : cloture_strategique
- Motif : 0 composition TRANCHÉE sur 3 questions (001 close NON TRANCHABLE ; 002 et 003 bornées NON_CONCLUANTE malgré 94 EXPERIMENT_VALID au registre) ; les 2 sous-étapes restantes (201-F, 221-D) sont des raffinements de fils déjà bornés ; l'objectif N compositions tranchées est inatteignable à rendement raisonnable ; réorientation A/B validée par Christophe le 09/12/2026 — transition vers l'étape 3 (construction d'IA apprenantes)
- Objectif initial de l'étape : L'étape 2 est atteinte quand N compositions sont TRANCHÉES (verdict enregistré) — fixé par le labo en 218 (feuille de route des assemblages)
- Objectif chiffré enregistré (objectif_experiences) : 120
- État réel des axes au moment de la clôture :
  - [clos] Question 001 — Composition rejeu contingent × importance paramétrique ancrée (SI)
    verdict : Verdict ENREGISTRÉ en 198, clos en 199, CONFIRMÉ en 211 (334 VALID : effet simple SI sans rejeu = +0.002013, IC [−0.010226 ; 0.012429], 12/16 ⇒ NON ÉTABLI) ; fil CLOS comme NON TRANCHABLE sur P=17.
  - [ouvert] Question 002 — Composition KV × rejeu
    verdict : BORNÉE : 333 (209, VALID) publie I_kr = +0.0104 (sd 0.0479), 10/16, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE, borne ≲ 0.05 ; quatre artefacts (325, 326, 330, 333) sans verdict ⇒ I2 interdit un cinquième banc. En 228, le recalcul PAR GRAINE de 330 RÉFUTE « aucune interaction » (I_old = +1.1596, 16/16 ;
  - [ouvert] Question 003 — Politique de tampon (équilibré vs déséquilibré) à capacité fixée
    verdict : OUVERTE, bornée par un verdict ENREGISTRÉ en 221 (exp. 340, VALID) : écart déséquilibre − équilibre sur la MSE de A après B→C = IC [+0.000166 ; +0.003157], 12/16, dispersion 1.787 × ⇒ critère d'I6 ÉCHOUÉ ⇒ NON_CONCLUANTE. Axe testé (politique de tampon) ≠ axe sourcé (capacité/rang).
  - [clos] Chantier — discipline d'instrument des métriques dérivées
    verdict : Verdict ENREGISTRÉ en 201 (NÉGATIF PROPRE). Étendu en 211, 218, 221 et 228 : un EXPERIMENT_VALID atteste contrat↔code, ni l'activation du facteur, ni la lisibilité par l'axe d'enregistrement, ni la discrimination des compteurs ; une MOYENNE de cellule ne remplace pas le calcul PAR GRAINE (330 : inte
  - [ouvert] Chantier — désignation de la suite et novelty-check sourcé
    verdict : CLOS en 211, CONFIRMÉ en 218, ACHEVÉ en 221, RENOUVELÉ en 224 (SOUTENUE, LIVRABLE_OK). ÉCHEC EN 228 sur son sous-livrable propre : novelty-check renouvelé et sourcé et acquis réels établis, mais la PROPOSITION 229 N'EST PAS PRODUITE ⇒ P1 = NON_CONCLUANTE, LIVRABLE_HOLD.

Le verdict scientifique de l'étape N'A PAS changé avec cette clôture : les
statuts ci-dessus sont l'état réel, jamais un objectif atteint par
substitution. La méta-évaluation est LIBRE de contester la stratégie écoulée
ET l'orientation proposée (document d'orientation en pieces-labo) : elle
n'est tenue de valider ni l'une ni l'autre — son devoir est la mesure et
l'objection, pas la confirmation.

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> L'évaluation indépendante de l'étape écoulée produit-elle un dossier contradictoire — objections sourcées sur les données brutes, réponses de l'architecte avec preuves exécutées, désaccords conservés, six rubriques jugées — pour l'arbitrage de Christophe ?

### Invariants

I1. CONTEXTE DE L'ÉVALUATEUR : les DONNÉES BRUTES et l'historique — registre expérimental (inventaire_experiences), grille d'avancement, coûts cumulés, synthèses vivantes (lire_archives), journaux d'incidents (lire_journal), le registre métascientifique (lire_registre_meta), AMBITION.md (lire_archives), les dossiers méta précédents (lire_archives), et le CONTEXTE DE CLÔTURE ci-dessus (objectif initial, état réel, motif — à reprendre dans le dossier). JAMAIS l'interprétation de l'Architecte au premier tour : l'indépendance tient à l'ordre des phases, pas à l'amputation de l'historique.

I2. RÔLES ET SÉQUENCE : trois phases strictes — (1) l'Évaluateur produit ses objections ; (2) l'Architecte répond, chaque correction classée `corrigée_et_vérifiée` (preuve exécutée jointe), `proposée_non_réalisée` ou `diagnostic_non_tranché` ; (3) l'Évaluateur MAINTIENT ou RETIRE chaque objection, une par une, avec motif. Aucun des deux ne modifie la grille, le code, ni ses propres critères. Une preuve fictive n'est jamais exigée pour une correction dont la réalisation est interdite dans cette mission.

I3. SIX RUBRIQUES OBLIGATOIRES, chacune avec son verdict propre : (a) avancement administratif de l'étape — en distinguant OBJECTIF_ATTEINT, CLOTURE_STRATEGIQUE, INTERRUPTION et ECHEC_INSTRUMENTAL (le contexte de clôture dit lequel s'applique) ; (b) connaissances scientifiques produites ; (c) qualification des mécanismes neuronaux ; (d) progression vers l'IA fonctionnelle (AMBITION.md §9 dimensions 4-10 ; quand des prototypes existent : compétences effectivement acquises, progression cumulATIVE entre versions, séparation entre amélioration par apprentissage propre et par modification de code) ; (e) fiabilité du laboratoire ; (f) efficacité opérationnelle et coûts — en DISTINGUANT les coûts de construction et de qualification du laboratoire (infrastructure, correctifs, méta-évaluations) des coûts de production scientifique (missions d'étude et de désignation) : le rendement se mesure sur les seconds, jamais en mélangeant les deux. Deux règles : une étape close n'est pas une hypothèse tranchée ; un échec instrumental n'est pas une réfutation scientifique.

I4. DÉSACCORDS CONSERVÉS : une objection maintenue n'est ni tranchée ni lissée — elle part au dossier avec les deux versions. Un retrait argumenté n'est pas une correction : il est consigné comme retrait.

I5. REGISTRE MÉTASCIENTIFIQUE : chaque objection du dossier devient une entrée du registre (outil consigner_meta) avec son statut initial : OUVERTE (maintenue), REFUTEE (retirée par preuve), CONFIRMEE (problème confirmé sans correction), CORRECTION_PROPOSEE, CORRIGEE_VERIFIEE, ARBITREE ou REAPPARUE (lien vers l'entrée d'origine). Toute résolution porte une preuve vérifiable.

I6. LIVRABLE : le dossier contradictoire complet — six rubriques, objections avec statuts, désaccords — dans la pièce fermée ET dans pieces-labo/DOSSIER-META-231.md. Le dossier REPREND le contexte de clôture (objectif initial, état réel, motif) tel quel.

### Hors périmètre

Exécution d'expérience, soumettre_developpement, nouvelle hypothèse, modification du code du forum, de la grille ou des critères d'évaluation, dépenses externes, reprise de la recherche scientifique, modification du contexte de clôture.

### Ce que vous avez à faire

1. Évaluateur (phase 1) : lire l'état complet (I1), produire les objections factuelles — efficacité, capitalisation, stratégie vs ambition (l'ancienne comme la nouvelle orientation), fonctionnement, fiabilité.
2. Architecte (phase 2) : répondre à chaque objection avec preuves exécutées (calculs, inspections, tests non destructifs — indépendants du quota scientifique), en classant chaque correction (I2).
3. Évaluateur (phase 3) : maintenir ou retirer chaque objection avec motif ; remplir les six rubriques (I3) ; consigner le registre (I5) ; écrire le dossier (I6) ; pièce fermée.

### Contraintes

Quota de développement : 0. Hypothèses : aucune nouvelle. La mission ne modifie rien hors du dossier et du registre métascientifique — l'arbitrage appartient à Christophe.
