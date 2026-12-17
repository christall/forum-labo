# Hypothèses d'assemblages de structures neuronales et principes de leur apprentissage

Matière d'orientation pour la stratégie étape 3 — rédigée par l'opérateur le 16/12/2026, à la demande de Christophe.

## Statut de ce document

Ce sont des **intuitions argumentées**, pas des résultats : leur source est double — (a) la
littérature neuro-inspirée et l'histoire de la classe des grands modèles de langage, telles
qu'absorbées à l'entraînement, et (b) un fait d'expérience unique : le rédacteur EST un
transformer monolithique, c'est-à-dire un contre-exemple vivant de l'ambition visée
(apprentissage long, consolidation, oubli organisé). Toute affirmation de littérature citée
ici doit être **vérifiée et sourcée par le labo** (novelty-check constructif, I2 du gabarit
de désignation) avant de fonder une expérience. Ce document alimente la stratégie étape 3,
il ne la remplace pas.

## 1. Le contre-exemple transformer — la liste de ce qui manque

Un modèle de la classe du rédacteur : monolithe (blocs identiques empilés), homogène (une
seule règle d'apprentissage, un seul optimiseur), appris en une fois (pré-entraînement par
prédiction du token suivant), puis aligné (données d'instructions, préférences humaines,
entraînements de raisonnement), puis **gelé** : aucun apprentissage en ligne, aucun
ajustement de poids en usage ; le seul apprentissage en ligne réel est l'apprentissage
**en contexte** (la fenêtre modifie les sorties sans changer un poids).

Ce que cette conception exclut par construction — et qui est exactement l'ambition :

- **accumulation** sans tout réapprendre (pas d'apprentissage continu) ;
- **consolidation** organisée (pas de répétition espacée, pas de transfert rapide→lent ;
  l'oubli est évité en apprenant tout d'un coup, pas en le maîtrisant) ;
- **séparabilité** (aucun module retirable ou remplaçable sans réentraîner le tout) ;
- **développement** (aucune étape : le système sait « tout » dès la première inférence).

Deux phénomènes mesurables de cette classe sont directement pertinents pour le labo :
l'**alignement dégrade des compétences acquises** (« alignment tax » — de l'oubli induit
par un réapprentissage, observable sur une vraie machine) et l'apprentissage en contexte
comme seul canal d'adaptation en ligne.

## 2. Hypothèses d'assemblage — trois candidats, tous connectés aux briques certifiées

**H1 — Deux vitesses (hippocampe ↔ cortex).** Un magasin rapide et épisodique + un magasin
lent et sémantique ; la consolidation est le TRANSFERT du premier vers le second. C'est la
structure dont l'espacement et la courbe d'oubli (Ebbinghaus) émergent comme dynamique de
transfert, pas comme règles ajoutées. Littérature : Complementary Learning Systems
(McClelland et al., 1995) ; la famille EWC/SI (Kirkpatrick et al. 2017, Zenke et al. 2017)
documente le coût de ne pas l'avoir. **Correspondance avec les briques certifiées du
labo** : KV (magasin rapide) × rejeu (transfert/consolidation) × plasticité sélective
(porte d'écriture) — c'est la composition candidate déjà identifiée dans la SPEC de
réorientation (KV × rejeu × plasticité). H1 est l'hypothèse la plus proche de l'ambition
Ebbinghaus ; elle est testable sur les bancs de rejeu EXISTANTS.

**H2 — Colonnes progressives.** Un module neuf par tâche, connexions latérales vers les
colonnes précédentes : zéro oubli par construction, au prix d'une croissance linéaire
(Rusu et al., 2016). Pertinent si l'accumulation prime sur la compacité ; le candidat
« mémoire associative de séquences » (stratégie étape 3) s'y prête.

**H3 — Gating / neuromodulation.** Pas des modules qui « savent », mais des signaux
globaux qui décident OÙ et QUAND écrire (quelles colonnes s'activent, quelles portes
s'ouvrent, quel souvenir est saillant). Correspond au fil crédit synaptique /
métaplasticité du labo. H3 n'est pas concurrent de H1/H2 : c'est leur complément — la
couche de contrôle.

## 3. L'orchestration : des mécanismes, pas un homoncule

Position : il faut des mécanismes d'orchestration, et **surtout pas un « réseau chef »
entraîné de bout en bout avec l'ensemble**. Arguments :

1. Le cerveau n'a pas de superviseur : son orchestration est faite de sélection et de
   portes (ganglions de la base, attention, neuromodulation), pas d'un module décideur.
2. La classe du rédacteur le confirme par les deux bouts : dans un MoE, le routeur est un
   petit module entraîné avec le reste (et il dégénère souvent — routage instable,
   équilibrage de charge) ; en mode « agentique », un contrôleur GELÉ orchestre des
   outils sans rien apprendre — et ça marche.
3. Le piège décisif : un orchestreur co-entraîné réintroduit le problème monolithique au
   niveau méta — quand l'ensemble change, l'orchestreur doit tout réapprendre.

Règle dérivée : l'orchestration doit être soit **lente ou gelée** (asymétrie de vitesse,
comme le cortex face à l'hippocampe), soit **structurelle plutôt qu'apprise** (une règle
de routage, une porte, un agenda de consolidation). Dans les briques certifiées, le rejeu
et la plasticité sélective SONT déjà des orchestrateurs de cette nature.

## 4. Principes du programme d'apprentissage d'un assemblage

1. **Une règle d'apprentissage par structure, jamais une seule pour toutes.** Magasin
   rapide : pas d'apprentissage élevé, rétention courte. Magasin lent : pas faible,
   rétention longue. Portes : méta-signaux. Un optimiseur commun est l'anti-pattern —
   c'est précisément l'homogénéité du monolithe qu'on cherche à quitter.
2. **L'espacement et la consolidation comme agenda explicite**, pas comme propriété
   émergente espérée : intercaler l'expérience et le rejeu vers le magasin lent selon un
   planning mesurable. Les bancs de rejeu existants permettent de mesurer la courbe
   d'oubli et l'effet d'espacement dès aujourd'hui.
3. **Le développement avant l'échelle** : commencer simple, complexifier ensuite
   (l'axe AMBITION §14 — BabyLM, CurLL, apprentissage développemental). L'entraînement du
   monolithe était quasi uniforme et sans ordre : inefficacité connue, à ne pas copier.
4. **Évaluer sur le seul terrain où le monolithe perd** : l'accumulation sans tout
   réapprendre (transfert séquentiel, rétention espacée). Ne pas chercher à battre la
   « leçon amère » (Sutton, 2019) sur les benchmarks statiques — elle reste vraie là-bas.
   Le pari est justifié précisément parce que ce terrain-là n'a pas été gagné.

## 5. L'intelligence « différente » : trois propriétés mesurables

Aucune n'est une promesse de « meilleur que le monolithe » en général ; chacune est une
différence vérifiable, et la culture de mesure du labo est faite pour ça :

- **Séparabilité** : retirer/remplacer un module sans réentraîner le reste.
- **Accumulation** : apprendre une tâche nouvelle sans dégrader les anciennes, à coût
  d'apprentissage décroissant (pas de réentraînement global).
- **Étapes développementales** : un système qui ne sait pas tout dès la naissance, et dont
  les phases d'apprentissage sont observables (ce que le monolithe n'a jamais été).

## 6. Ce que ce document implique pour la stratégie étape 3

- **Le candidat de composition KV × rejeu × plasticité est confirmé comme premier
  prototype** par H1 : il est le plus petit assemblage qui possède les deux vitesses, et
  toutes ses briques sont déjà certifiées. La question de désignation naturelle : « le
  prototype à deux vitesses (KV + rejeu + plasticité sélective) montre-t-il, sur N
  tâches séquentielles, une rétention espacée supérieure à une baseline monolithique à
  budget égal — mesurée par une courbe d'oubli ? »
- **H2 et H3 restent des hypothèses de fond**, à garder consignées (registre) sans les
  imposer à la stratégie — le labo choisit.
- **La formation (thème formation-scientifique) devrait sourcer en priorité** : la
  littérature CLS/consolidation, l'effet d'espacement expérimental, et les échecs
  documentés des systèmes modulaires (routage dégénéré, coût d'orchestration) — c'est
  l'anti-réinvention du chantier.

## 7. Points de vigilance

- La « leçon amère » : ne pas combattre le monolithe sur du statique.
- Le risque « orchestrateur-monolithe » (section 3.3) : toute proposition d'architecture
  doit dire explicitement comment son orchestration échappe à ce piège.
- Le risque de re-mesure sans assemblage (I5, finalité avant instrumentation) : un
  cinquième banc sur le rejeu seul n'est recevable que s'il débloque une composition
  mesurée sur un objet durable — pas comme raffinement de plus.
- Le risque d'hypostase : ces « intuitions » ne sont pas des faits. Tout chiffre ou
  mécanisme cité ici doit passer le novelty-check et le sourçage du labo avant usage.
