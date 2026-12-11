# Synthèse des acquis — étape 1 « structures élémentaires » (close 8/8 le 24/11/2026)

Document de base pour l'étape 2. Chaque structure est décrite (structure +
fonctionnement), puis ses propriétés ÉTABLIES (ce qu'elle possède) et
RÉFUTÉES/INDÉTERMINÉES (ce qu'elle ne possède pas ou qu'on ne sait pas).
Toutes les affirmations renvoient à des verdicts enregistrés (rapports,
registre, runs EXPERIMENT_VALID) — voir le Dossier de preuves pour les
identifiants.

---

## 1. Mémoire externe clé-valeur avec fusion (design 65/68, bancs protection_kv / protection_kv_durci)

**Structure et fonctionnement.** Un réseau tanh (6 entrées → 2 sorties) apprend la
tâche A (phase 1), puis une table clé→valeur est remplie avec les paires
(pattern, cible) de A ; pendant/après l'apprentissage de la tâche B (phase 2), la
sortie est la FUSION `y = (1−λ)·tanh(Wu) + λ·m` où `m = softmax(similarité/σ) @
valeurs`. Témoins : vraie (table correcte), permutee (valeurs permutées),
table_zeros (présence sans contenu), sans_memoire (λ=0), memoire_seule (λ=1),
non_selective (σ=1e6).

**Possède (établi).**
- Protège la SORTIE post-fusion : old_mse(vraie) ≪ old_mse(sans_memoire) après
  la phase 2 (66-69 VALID ; 212/213/217 VALID).
- L'identité des prédictions dépend du contenu de la table (026 SOUTENUE ;
  037 SOUTENUE sur la mesure réparée).
- Le contenu agit à présence égale : vraie bat table_zeros à λ fixé
  (028 P1 SOUTENUE).
- Le contraste pré/post-fusion est RECEVABLE : runs VALID appariés par graine
  (041 P1 SOUTENUE).
- À λ=1 (lecture mémoire pure), old_mse ≈ 0,0098 contre la prédiction
  analytique 1 pour une table nulle (217, EXPERIMENT_VALID) : la performance
  sur les anciens exemples passe PAR la fusion.

**Ne possède PAS (établi).**
- AUCUNE protection des POIDS : old_mse_brut (pré-fusion) est IDENTIQUE entre
  témoins à graine appariée — la rétention apparente est un effet de lecture,
  pas un apprentissage protégé (036/050).
- La clause directionnelle « le gain décroît avec a » est RÉFUTÉE : le gain
  croît avec a (registre : 65/68 refutee).
- σ est INERTE sur les cues d'apprentissage (par construction : clés
  retrouvées quel que soit σ) ; son effet vit sur les cues NOUVEAUX.
- Le témoin sans_memoire est DÉGÉNÉRÉ par construction (λ=0 ⇒ old_mse ≡
  old_mse_brut) — inutilisable comme contrôle du rétrécissement (042).
- L'expérience 65 est INVALID (poids déclarés jamais modifiés).

**Ouvert.** L'effet de σ sur les cues nouveaux à a>0 (mesuré mais non
re-certifié sur métrique pré-fusion) ; la dépendance à l'initialisation de W.

---

## 2. Projecteurs de bas rang / gels (pilote B, estimation 24 mondes)

**Structure et fonctionnement.** Projection de rang 8 sur l'espace des poids
avec six bras : B_o (originaux), B_u (unitaires), B_a (appris), B_c (contraint),
F (gel), R (référence). Contraste primaire B_o−B_u, bootstrap 97,5 %.

**Possède (établi).**
- B_u−F = −0,144 : la révision contrôlée apporte une amélioration RÉELLE
  sur le gel.
- R = 0,069 domine le contraste.

**Ne possède PAS.**
- Avantage spécifique des projecteurs : B_o−B_u = −0,027, IC [−0,105 ;
  +0,037] chevauchant zéro — INDÉTERMINÉ.

---

## 3. Loi de mise à jour w′ = w − (aI + b·vvᵀ)g (pilote C)

**Structure et fonctionnement.** Huit bras (C_c, C_m, G, L, R_r, R_d, K_r, K_o)
testant des variantes de la matrice de préconditionnement ; validation sur
[0,128), transfert à tête neuve, diagnostic de colinéarité.

**Possède (établi).**
- Gain SCALAIRE réel vs témoins : 1,796 vs R_r, 1,675 vs L, 1,461 vs K_o.

**Ne possède PAS.**
- Avantage SPÉCIFIQUE : colinéarité 0,06, aucune discrimination propre —
  ABANDONNÉ par reddition D4.

---

## 4. Coefficient de plasticité méta-appris (neuro_meta, axe B)

**Structure et fonctionnement.** Réservoir LIF 64 neurones, coefficient global
m appris par méta-gradient (différences finies moyennées sur 2 sous-graines),
comparé à grille de validation et à m fixe, à BUDGET ÉGAL de pas de plasticité
(3 200).

**Possède (établi).**
- La grille de validation BOUGE m décidément (0,1 ou 2,0) : le signal existe.
- Le banc garantit l'égalité de budget par construction.

**Ne possède PAS.**
- Le méta-gradient ne bat PAS le coefficient réglé à budget égal
  (025 REFUTEE).

---

## 5. Assemblage neuro-inspiré LIF + éligibilité + modulation + mémoire KV (neuro_assemblee)

**Structure et fonctionnement.** 64 neurones LIF discrets, plasticité à
éligibilité pré-synaptique bornée, modulation globale M (fixe ou apprise par
validation), mémoire KV optionnelle ; deux tâches séquentielles A puis B.

**Possède (établi).**
- Discrimination saine des témoins ; la métrique pré-fusion old_mse_brut est
  mesurable et distincte de la post-fusion.
- Le témoin sans_memoire (alias) a été retiré ; graine paramétrable
  (--graine_debut).

**Ne possède PAS.**
- L'ASSEMBLAGE ne dépasse pas ses composants sur la métrique non confondue :
  029 REFUTEE (old_mse_brut).
- (Le témoin sans_memoire était un alias exact de modulation_fixe — retiré,
  audit 031.)

---

## 6. Méthode (acquis transverses, base de l'étape 2)

- **Validité à deux niveaux** : EXECUTED_UNVALIDATED ≠ EXPERIMENT_VALID —
  seul un contrat 10 points vérifié mécaniquement rend une exécution
  citable comme preuve (18 VALID à ce jour).
- **Métriques pré-fusion obligatoires** : toute conclusion de rétention doit
  reposer sur une mesure AVANT fusion (leçon 035 P2/050) — c'est la règle
  n°1 de l'étape 2.
- **Témoins : vérifier qu'ils ne sont pas dégénérés par construction**
  (sans_memoire, table_zeros à λ) avant de les interpréter.
- **Contrats** : les échecs contractuels (poids découpés caractère par
  caractère, phases mal nommées) sont des défauts de RÉDACTION — utiliser
  un contrat modèle vérifié.
- **Anti-dispersion** : quota 0 + hypothèses interdites pour les sessions de
  décision ; la prolifération d'hypothèses reste le défaut à surveiller.

## 7. Questions ouvertes désignées pour l'étape 2

1. L'effet de σ sur les cues nouveaux, re-mesuré sur métrique PRÉ-fusion.
2. L'identité des prédictions exemple par exemple, pré vs post fusion.
3. La fiabilisation de la boucle autonome (formats, pauses, plafonds).
4. (Le programme exact est laissé aux preuves de la mission 052.)
