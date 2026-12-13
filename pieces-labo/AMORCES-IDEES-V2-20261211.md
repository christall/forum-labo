# Amorces v2 — architectures neuronales apprenantes À INTÉGRER (11/12/2026)

**Remplacent les amorces v1 pour la suite du chantier.** Décision d'opérateur
après la revue externe : v001-v007 sont sept variantes d'une MÊME brique
(politiques de cache — LRU/LFU/LRFU/ARC, antériorités Lee 1999, ARC 2003,
Qureshi 2007, Megiddo & Modha 2003, Cover & Hart 1967). La brique est
ACQUISE (v007 pareto, vérifiée par l'opérateur le 11/12). **L'optimisation
isolée des politiques d'éviction est SUSPENDUE** : une candidature qui ne
fait que raffiner la table n'est plus recevable (I5).

La suite = des **architectures neuronales dont les paramètres évoluent avec
l'expérience**, intégrées depuis leurs implémentations publiées, puis leur
COMPOSITION avec la mémoire associative persistante (niveau 2 d'AMBITION).
Règle : intégrer/adapter une implémentation existante (licence vérifiée),
jamais ré-étudier ses propriétés isolées ; la recherche de propriétés ne
reprend que sur un obstacle fonctionnel identifié.

## A. Le composant réseau apprenant minimal

1. **MLP en ligne + rejeu** — le réseau le plus simple qui apprend en continu.
   Implémentations publiées partout (continual learning baselines : Avalanche,
   Continuum). Question de composition : le réseau apprend des
   REPRÉSENTATIONS des motifs ; la table sert de mémoire externe. La
   compétence nouvelle mesurable : généralisation inter-tâches (motifs jamais
   vus d'une tâche connue) que la table 1-NN n'a pas.
2. **Réservoir (Echo State Network)** — Jaeger 2001. Un réservoir fixe
   aléatoire projette les entrées ; seule la LECTURE s'apprend (régression
   ridge). Coût d'apprentissage quasi nul, implémentation triviale, et c'est
   un vrai « pré-traitement apprenant » à composer avec la table. Compétence :
   séparation de motifs corrélés au-delà du 1-NN brut.

## B. Mécanismes de protection/consolidation (à intégrer AU réseau)

3. **EWC** — elastic weight consolidation (Kirkpatrick et al., PNAS 2017) :
   pénalité quadratique sur les poids importants. Implémentations publiées
   (code officiel + dizaines de réimplémentations).
4. **SI** — synaptic intelligence (Zenke et al., ICML 2017).
5. **GEM** — gradient episodic memory (Lopez-Paz & Ranzato, NeurIPS 2017 —
   déjà sourcé par le labo) : contraintes de gradient sur un tampon
   d'exemples. Compose naturellement avec notre tampon/rejeu.
6. **Rejeu priorisé** (Schaul et al., ICLR 2016) : QUOI rejouer quand le
   budget de rejeu est borné — le réseau + la table décident ensemble.

## C. Mémoires internes (au-delà de la table)

7. **Hopfield moderne dense** (Ramsauer et al., ICLR 2021) — mémoire à
   attracteurs à capacité exponentielle ; implémentations publiées. Candidat
   pour REMPLACER la table 1-NN par une mémoire interne apprenante.
8. **Sparse Distributed Memory** (Kanerva 1988) — mémoire distribuée à
   adressage par similarité ; implémentations publiées. Robustesse au bruit,
   oubli naturel par interférence.
9. **Fast weights** (Schmidhuber 1991 ; Ba et al., ICLR 2016) — une matrice
   d'association additive capte le contexte récent sans écraser les poids
   lents.

## D. La composition (l'objectif réel)

Le premier prototype COMPOSÉ : réseau apprenant (A) + protection (B, une au
choix) + mémoire externe (la table v007, promue référence) — le réseau
apprend des représentations, la table mémorise les associations durables,
la protection empêche l'oubli. Le protocole p003 (à versionner quand la
première version composée existera) mesurera : acquisition, rétention,
généralisation inter-tâches, et la séparation de rôles (ce que la table
seule ne fait pas).

## Règle d'usage pour la désignation

La désignation lit ce document, vérifie par novelty-check l'antériorité et
la DISPONIBILITÉ d'une implémentation (chercher_web + proposer_ressource),
et élit UN composant à intégrer pour la proposition constructive — le
critère : la version composée gagne une compétence que la table seule n'a
pas. Une candidature de politique d'éviction isolée est refusée (I5).

## E. Motivation intrinsèque : le progrès d'apprentissage, pas la surprise (12/12/2026)

Consigne Christophe : la curiosité doit récompenser la COMPRÉHENSION — un
phénomène aléatoire surprend indéfiniment sans rien apprendre. À intégrer
DIRECTEMENT depuis leurs publications (jamais re-découvrir) :

10. **Progrès d'apprentissage comme boussole** — Oudeyer, Kaplan, Hafner
    (2007), « Intrinsic motivation systems for autonomous mental
    development » : l'agent mesure où sa compréhension PROGRESSE et s'y
    dirige (ni le déjà-su, ni l'incompréhensible) — le principe de la
    zone proximale de développement, mécanisé. Candidat pour la faculté
    « Motivation intrinsèque » d'AMBITION.md §12.
11. **Agents autotéliques + modèles de langage** (travaux ~2023, équipe
    d'Oudeyer et consorts) : des buts GÉNÉRÉS par l'agent lui-même servent
    de curriculum auto-déterminé — c'est le mécanisme candidat pour
    « l'IA se fixe ses propres objectifs » (AMBITION.md §7, après la
    découverte des régularités d'un environnement simple). Implémentations
    publiées à identifier (chercher_web + proposer_ressource).

Règle d'usage : ces composants s'intègrent À la suite des architectures
A-D, quand l'objet a une mémoire, une plasticité et une anticipation
mesurables — une motivation sans objet à orienter est une instrumentation
sans lien au fond (I5).

## F. Axe majeur proposé : Transformer formé de zéro, apprentissage développemental (12/12/2026, Christophe)

Même structure (GPT/Transformer), autre processus d'apprentissage dès la
naissance — cf. AMBITION.md §14. Travaux et implémentations à INTÉGRER
directement, jamais redécouvrir :

12. **nanoGPT** (Andrej Karpathy) — implémentation minimale et éprouvée
    pour entraîner de petits Transformers depuis zéro, CPU-compatible :
    le substrat expérimental de l'axe.
13. **BabyLM** (2023-2026) — entraîner des modèles de langage avec
    beaucoup moins de données, méthodes inspirées du développement
    humain. À étudier EN PRIORITÉ ; résultat 2025 : les méthodes
    progressives testées n'ont généralement pas apporté les bénéfices
    espérés — la question reste ouverte, et nos hypothèses devront être
    plus précises qu'un simple curriculum (consolidation, plasticité
    sélective, sélection propre des données, révision).
14. **CurLL** (2025) — entraîner un Transformer par étapes de
    développement, mesurer rétention et transfert des compétences.
15. **Active Curriculum Language Modeling** (2025) — programme
    d'apprentissage adapté activement.
16. **Learning from Correction** (2026) — 58 M de paramètres depuis zéro,
    corrections adaptées aux productions du modèle.
17. **Nested Learning** (Google, 2025) — organisation de l'apprentissage
    à plusieurs échelles temporelles.

Règle d'usage : si l'axe est activé, la première mission est une
STRATÉGIE (pas une étude) : définir le protocole A/B à la naissance
(mêmes poids initiaux, mêmes ressources, régimes contrastés), les
métriques (perplexité, rétention, transfert, vitesse d'apprentissage sur
tâche nouvelle — l'expérience décisive d'AMBITION.md §7), et l'échelle de
départ (quelques centaines de milliers de paramètres, puis montée
progressive).
