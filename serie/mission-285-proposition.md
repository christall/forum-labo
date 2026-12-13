# Mission 285 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> Sur le prototype v007, `retention` et `retention_tache_suivie` mesurées sur base d'évaluation fixe diffèrent-elles des mêmes métriques mesurées sur base croissante, et le banc peut-il reproduire d'abord les valeurs du runner (0.7917 / 0.875) ?

(Compte : 253 caractères — sous la borne 400.)

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire d'abord `lire_archives` (SYNTHESE-TECHNIQUE.md, SYNTHESE-BANALISEE.md), `lire_prototype('memoire-test')`, `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE. (1) Lire au moins une [SOURCE_LUE] et en résumer le contenu en une phrase ; (2) `chercher_web` + `proposer_ressource` sur la question testée, avec verdict écrit : **convention établie** (jeu d'évaluation fixe pour la comparabilité — CLEVA-Compass) / **ouvert** (valeur du biais pour cette table à capacité 12 sous p002) / **écarté** ; (3) n'exécuter que sur l'aspect non établi. Un claim non enregistré au registre des ressources ne peut PAS être cité comme [CLAIM_SUPPORTE].

I3. RÉGIME B (EXPLORATION) DÉCLARÉ. Pas de contrat de qualification en 10 points ; mesures reproductibles, comparaison sur le **même code**, jamais présentées comme preuve qualifiée.

I4. INTERDICTION EXPLICITE : aucun réglage de politique d'éviction, aucune candidate v011, aucun raffinement de `rts`. Le fil éviction est clos (sept candidates, une promotion, rendement décroissant mesuré — [HYPOTHESE] que la politique d'allocation soit le levier principal, non nécessaire à cette clôture).

I5. TÉMOIN D'APPARIEMENT AU RUNNER, AVANT TOUTE MESURE (contrôle anti-358). Le banc doit reproduire, à graines [0,1,2] et même code, les valeurs de la référence v007 : `retention`=0.7917, `retention_tache_suivie`=0.875. **Tolérance écrite d'avance** : si le bruit est reproductible, |Δ| ≤ 1e-6 ; sinon déclarer la tolérance statistique utilisée (moyenne sur 3 graines, écart max publié). **Un échec du témoin est PUBLIÉ avec ses valeurs par graine** — jamais résumé en « non testable » sans chiffres.

I6. TROIS OBJETS DISTINCTS, JAMAIS CONFONDUS (C1). `retention` (précision moyenne sur tâches antérieures), `retention_tache_suivie` (tâche 1 répétée — la compétence visée par p002), et la pente intra-version de `retention`. La mission publie **valeurs finales ET par étape** des deux premières, et ne conclut jamais sur la pente à partir d'une comparaison de bases.

I7. DIFFÉRENCE MÉCANIQUE AVEC LES TROIS ÉCHECS ANTÉRIEURS (C4). La mission déclare en quoi son banc diffère de 359/360 (INVALID) et 361 (0 enregistrement) : import `code_proto` fourni par le backend (pas `importlib`), échelon 0 publié avant mesure, métriques nommées avec leur moment. Une troisième tentative identique est interdite.

I8. CRITÈRES DE SORTIE ÉCRITS D'AVANCE, un seul applicable : (a) base fixe ≈ base croissante (dans la tolérance déclarée) ⇒ **le biais de dénominateur n'explique pas la chute** — cela lève une explication concurrente, cela n'établit pas que la chute est réelle ; (b) les deux bases diffèrent ⇒ le biais est **quantifié** et `rts` du registre est déclaré **non interprétable** sous cette réserve ; (c) témoin d'appariement échoué ⇒ fil **clos comme non testable**, avec les valeurs d'échec publiées ; (d) `code_proto` ne se charge pas ⇒ clôture immédiate (précédent 279).

### Hors périmètre

Promotion de version, nouvelle hypothèse, soumission de candidate, modification de `eval/runner.py`, toute conclusion sur la politique d'éviction, rejeu de 361.

### Ce que vous avez à faire

1. Bilan (I1) sur les sources vivantes.
2. Étude préalable (I2) avec verdict d'antériorité écrit, distinguant convention établie et delta ouvert.
3. Échelon 0 (I7) : publier que `code_proto` (référence v007) se charge et qu'`apprendre`/`repondre` fonctionnent sur une tâche.
4. Témoin d'appariement (I5) : reproduire 0.7917 / 0.875 à graines [0,1,2], tolérance déclarée, valeurs d'échec publiées si échec.
5. Mesure (I6) : `retention` ET `retention_tache_suivie` sur base fixe (jeu arrêté au nombre de tâches vues à l'étape de mesure) vs base croissante (formule `_evaluer` actuelle), même code, mêmes graines, même bruit ; valeurs par graine ET par étape.
6. Appliquer I8 et rendre un verdict explicite.

### Contraintes

Quota de développement : 1 soumission maximum, corrigée au plus une fois. Aucune nouvelle hypothèse. Aucune promotion. Régime B. Toute valeur de rétention hors [0,1] est signalée **suspecte**, jamais citée comme acquise. Toute affirmation de résultat s'écrit sous forme marquée (`##E<id>#VALID#` / `##E<id>#INVALID#`).
