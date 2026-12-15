# Programme de recherche 2026-2027 — Banc T0 « apprendre à un petit Transformer »

*rédigé par Fable 5.2 (opérateur), 14/12/2026 — GO donné par Christophe.
Ce document fixe : les questions, la structure d'équipe, les portes, les
ressources, le budget, les délais et les critères de clôture ÉCRITS D'AVANCE.
Il se lit avec AMBITION.md (§7 expérience décisive, §12-14) et
ORIENTATION-STRATEGIQUE-20261211.md.*

## 0. En une phrase

À budget de calcul égal, changer le **processus d'apprentissage** d'un
Transformer entraîné de zéro (ordre des données, consolidation, révision,
transfert) produit-il des gains de compétence mesurables — et lesquels ?

## 1. Pourquoi ce programme (et ce qu'il remplace)

- **Le fil `memoire-test` est CLOS** (décision opérateur, 14/12/2026). Sa
  référence v007 (11/12) reste l'archive ; 10 versions candidates depuis
  (v008–v017), zéro promotion. Son échelle — dim 32, capacité 12, 5 tâches —
  ne porte plus l'ambition. On ne l'ouvre plus.
- **L'axe consigné (AMBITION.md §14) : même structure Transformer, autre
  processus d'apprentissage dès la naissance.** Jamais démarré. C'est lui.
- **Le patrimoine (145 fiches) est le point de départ documentaire** — il
  porte déjà : motivation intrinsèque par progrès d'apprentissage (Oudeyer,
  Kaplan & Hafner 2007 ; IMGEP/MAGELLAN ; SAGG-RIAC), l'échec des curricula
  prescrits (BabyLM 3e édition, 2025), la consolidation (EWC/SI/GEM, rejeu,
  Sleep framework, TTT), la théorie du regret en ligne, les inégalités de
  concentration, les métriques ACC/BWT/FWT. Le novelty-check se fait d'abord
  par `consulter_patrimoine`.
- **L'outil de mesure existe** : protocoles versionnés, registre, gate, et
  désormais deux **portes fortes** (Opus 5.5 par OAuth, `appel_modele_fort.py`).

## 2. Le banc T0 (prérequis — Q0)

**Ce que c'est** : un mini-banc reproductible sur la VM (4 Go, 2 vCPU, torch
CPU) — un Transformer décodeur (nanoGPT, licence MIT, ~0,3–1 M paramètres,
contexte 64–128) entraîné **de zéro**, sur des **tâches synthétiques à
difficulté graduable** (proposition : copie de séquences, parenthèses
équilibrées/Dyck, arithmétique modulaire ; difficulté = longueur), avec :

- un **protocole versionné** (comme p002 l'était) : dimensions, pas, graines,
  métriques ;
- une **baseline de référence** (entraînement aléatoire standard) reproduite
  et publiée dans le rapport ;
- le **coût mesuré** en tokens/exemples, pas en secondes ;
- le critère d'acceptation : deux exécutions même graine → mêmes courbes ;
  la baseline dépasse le hasard de façon nette sur au moins une tâche.

**Livrable** : `banc-t0/` (code, protocole, résultats) + un rapport T0.
**Budget** : 15–30 $ — durée 2–3 jours.

## 3. Les questions

Chaque question a un **verdict écrit** : RÉPONSE POSITIVE / NÉGATIF PROPRE
(l'effet est nul ou négatif à budget égal — un résultat valide) / NON
CONCLUANT. Un fil tranché est clos, jamais re-mesuré.

### Q1 — Curriculum émergent (le signal « progrès d'apprentissage ») sur un Transformer de zéro

**Question** : à budget de tokens strictement égal, un échantillonnage des
données piloté par le **progrès d'apprentissage mesuré** (par bandes de
difficulté) obtient-il un meilleur résultat (exemples jusqu'au seuil, loss
finale, généralisation) que (a) l'ordre aléatoire et (b) le curriculum
prescrit simple→complexe ?

**Pourquoi elle est ouverte** : BabyLM 3e édition établit que les curricula
PRESCRITS n'apportent généralement pas les bénéfices espérés ; le curriculum
ÉMERGENT (sélection par progrès — la brique d'IMGEP, testée en RL, jamais
sur un Transformer de lanque) n'est pas tranché à cette échelle.
**Bras** : aléatoire ; prescrit ; émergent (progrès). 3 graines minimum,
budget par bras identique.
**Métriques** : tokens→seuil (primaire) ; loss finale ; généralisation
(prompt hors distribution).
**Bascule** : si l'émergent ne bat aucun des deux à budget égal → négatif
propre, fil clos.

### Q2 — Consolidation en flux non stationnaire : quel signal de rejeu, à budget égal ?

**Question** : sur une séquence de tâches (ou une dérive de distribution),
à budget d'exemples rejoués égal, la sélection par la **surprise** (erreur)
réduit-elle l'oubli (BWT) davantage qu'un rejeu uniforme, pour un petit
Transformer ?

**Pourquoi elle est ouverte** : le rejeu est une baseline forte établie ;
what se joue est le SIGNAL de sélection à budget égal (la fiche
« budget d'évaluation en apprentissage continu » le nomme). Les métriques
ACC/BWT/FWT sont au patrimoine.
**Bras** : fine-tune naïf ; rejeu uniforme ; rejeu priorisé par surprise ;
(+ option EWC/SI en référence). 3 graines.
**Métriques** : BWT, rétention (matrice), stabilité.
**Bascule** : si aucun bras ne se détache → négatif propre, fil clos.

### Q3 — Révision d'une connaissance devenue fausse (désapprendre)

**Question** : quand une partie du monde change (règle ou étiquettes
modifiées), le modèle révise-t-il plus vite — et avec moins d'oubli
collatéral — quand les exemples contredits sont **rejoués sélectivement**
plutôt que par ré-entraînement naïf sur le flux ?

**Pourquoi elle est ouverte** : la révision ciblée renvoie au 2026 « Learning
from Correction » (58 M depuis zéro, corrections adaptées) ; la question
« revoir ce qui est devenu faux sans casser le reste » n'est pas tranchée à
cette échelle. C'est « apprendre, désapprendre pour mieux réapprendre »
(AMBITION §12-13) rendu mesurable.
**Bras** : flux naïf ; révision ciblée (rejeu des contradits) ; (+ réentraînement
complet comme plafond). 3 graines.
**Métriques** : temps de révision (exemples→seuil sur les exemples retournés) ;
oubli collatéral (rétention des non-concernés).
**Bascule** : positive si révision plus rapide ET oubli non aggravé.

### Q4 — Transfert : l'expérience décisive (AMBITION §7)

**Question** : après apprentissage sur une tâche A, le même modèle (poids
conservés, code inchangé, sauvegardé/redémarré) apprend-il une tâche B
**plus vite** que depuis l'init aléatoire — et de combien ?

C'est l'**expérience décisive** écrite dans AMBITION.md §7. Elle ne se
déclare positive que si : sauvegarde → redémarrage → environnement inédit →
apprentissage plus rapide que depuis zéro, à budget égal.
**Métriques** : tokens→seuil(B) après A vs depuis zéro ; transfert positif
mesuré sur ≥2 tâches A/B appariées.

## 4. Gouvernance — l'équipe

**Étage exécution (deepseek, coût 1–2,5 $/mission) — thème labo-autonome
existant, gabarits inchangés** :
- désignation : transforme la question du programme en mission (protocole,
  critères) — puis verdict ;
- expérimentateur + dev-agent : code, exécute, mesure ;
- critique interne.

**Étage jugement — PORTES FORTES (Opus 5.5, OAuth, `appel_modele_fort.py`,
1 appel par porte, 0 $ API)** :
- **Porte 1 (avant dépense)** : l'auditeur reçoit la question + design +
  budget ; verdict APPROUVE / REFUSE. Rien ne démarre sans elle.
- **Porte 2 (après cycle)** : l'auditeur reçoit le rapport ; verdict
  soutenu / non / dérive — et la décision de clore ou de poursuivre.

**Étage humain (Christophe)** : go/no-go aux jalons de phase ; tranche les
désaccords. **Opérateur (Fable 5.2)** : gardien du programme ; révise le
document à ta demande.

**Règles** : budget écrit d'avance par question ; un seul fil actif à la
fois ; le patrimoine d'abord ; chaque cycle produit un verdict ; un fil
tranché est clos ; un budget dépassé est un échec de gouvernance, pas une
rallonge.

**Artefacts** : `pieces-labo/PROGRAMME-RECHERCHE-20261214.md` (ce document) ;
`banc-t0/` ; `registre.sqlite` ; `patrimoine/` ; `PROGRAMME-JOURNAL.md`
(état, dépenses, verdicts).

## 5. Ressources, budget, calendrier

**Ressources**
- **VM actuelle** (4 Go, 2 vCPU, 40 Go, torch CPU) : suffit pour T0
  (Transformer ≤1 M param., runs de quelques minutes à ~30 min CPU).
- **GPU (optionnel)** : à décider après la phase 0 — louer à l'heure si la
  phase 1 bute sur le temps machine (prix à vérifier chez OVH).
- **Modèles** : deepseek pour l'exécution (~1–2,5 $/mission) ; Opus 5.5 par
  OAuth pour les portes (abonnement Pro — appels ponctuels, quotas à
  ménager). La clé API reste en secours.
- **Logiciel** : moteur forum existant ; nanoGPT (MIT) à récupérer ; torch
  CPU installé ; données synthétiques auto-générées.
- **Humain** : ~2 décisions par semaine.

**Budget / délais / résultat espéré (ordres de grandeur)**

| Phase | Contenu | Durée | Budget |
|---|---|---|---|
| 0 — Banc T0 | construction + baseline | 2–3 j | 15–30 $ |
| 1 — Q1 | curriculum émergent | 3–5 j | 40–80 $ |
| 2 — Q2 | rejeu sélectif | 3–5 j | 40–80 $ |
| 3 — Q3–Q4 | révision, transfert | 5–8 j | 60–120 $ |
| **Total** | | **2–3 semaines** | **150–310 $** |

Espérance honnête : un **livrable certain** (banc T0 reproductible + rapports) ;
**probable** : des résultats négatifs propres ou des réplications ; **possible** :
un petit résultat original publiable ; **très improbable** : une percée.

## 6. Risques connus et parades

- **Le piège historique : re-mesurer le connu.** Parade : novelty-check
  patrimoine-first + antériorité de la question testée, dans le gabarit
  (déjà en vigueur).
- **Le piège de la dérive instrumentale** (instrumenter sans fin). Parade :
  le verdict de constructivité, porte 2.
- **La dérive des agents faibles.** Parade : portes fortes (Opus) à
  l'entrée et à la sortie de chaque cycle.
- **La pauvreté du banc** (tâches trop faciles → plafond). Parade :
  difficulté graduée ; critère de censure au plafond écrit d'avance.
- **Le temps CPU.** Parade : modèle ≤1 M paramètres ; sinon GPU en option.
