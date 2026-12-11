# Amorces d'idées pour l'axe B — document d'opérateur (10/12/2026)

**Statut** : amorces SOURCÉES par noms d'auteurs/années (jamais d'URL — le
novelty-check de la désignation fait les recherches et vérifie), à TRIER par
le labo, pas à adopter. Aucune n'est une décision ; chacune est une direction
publiée dont la composition avec le prototype `memoire-test` (capacité bornée,
éviction LRU) est OUVERTE. Le critère de choix : quelle direction donne à la
version v003 une compétence que les baselines (MLP, GRU, KV seule) n'ont pas,
à ressources comparables, mesurable par le runner.

## 1. Rejeu priorisé (pas naïf)

Le rejeu du labo rejoue les exemples dans l'ordre ou uniformément. La
littérature du rejeu PRIORISÉ (Schaul et al., Prioritized Experience Replay,
ICLR 2016 ; extensions récentes en apprentissage continu) sélectionne ce qui
est rejoué par un score (surprise, erreur, nouveauté). Question ouverte pour
nous : à capacité de rejeu bornée (budget de pas rejoués fixé), un score de
priorité simple (erreur de rappel, âge, ou gradient attendu) conserve-t-il
mieux la rétention qu'un rejeu FIFO/aléatoire, MESURÉ sur notre protocole ?

## 2. Cascade synaptique / consolidation multi-échelles

Fusi, Drew & Abbott (cascade model, 2005) : des poids à plusieurs échelles de
persistance (rapides/éphémères + lents/persistants) donnent de la consolidation
sans rejeu — les souvenirs récents vivent dans les poids rapides, seuls les
répétés migrent vers les lents. Benna & Fusi (2016) généralisent. Question :
une table/mémoire à DEUX niveaux de persistance (compteurs de co-occurrence
rapides + lents) fait-elle mieux que LRU seul sur la rétention à capacité
égale ?

## 3. Espacement (Ebbinghaus) comme politique d'écriture

La répétition espacée (Ebbinghaus 1885 ; modèles modernes type SM-2) décide
QUAND ré-écrire une association pour maximiser sa durée de vie. Question :
à budget d'écritures fixé, une politique d'espacement simple (intervalle
croissant, priorité aux associations les plus anciennes non rafraîchies)
bat-elle le LRU sur la rétention de profondeur > 1 ?

## 4. Plasticité des méta-paramètres (métaplasticité)

Zenke et al. 2017 (intelligent synapses) : un méta-paramètre par poids module
sa plasticité selon l'importance. Le labo a déjà une hypothèse réfutée sur
l'importance « à budget égal » (étape 2) — la piste reste ouverte sous une
forme plus simple : la CAPACITÉ d'éviction elle-même devient apprise (le
prototype apprend combien de paires garder par tâche selon la similarité des
motifs). Question : une capacité adaptative simple bat-elle une capacité fixe
sur acquisition ET rétention ?

## 5. Fast weights / mémoire de travail additive

Schmidhuber 1991 (fast weights) ; Ba et al. 2016 : des poids rapides additifs
capturent les associations récentes SANS écraser les lents. Question : une
table de paires + une matrice d'association additive (Hebb rapide) restitue-
t-elle mieux les motifs BRUITÉS (généralisation) que la table seule, à
ressources comparables ?

## 6. Hopfield moderne (mémoire associative à attracteurs denses)

Ramsauer et al. 2020 (Hopfield Networks is All You Need) : les mémoires
associatives denses avec fonction d'énergie exponentielle séparent des motifs
corrélés que le plus proche voisin classique confond. Question : la
généralisation sous bruit FORT (motifs similaires, bruit > 2 bits) d'un
attracteur dense simple bat-elle le 1-NN de v002 ?

## 7. Oubli actif par interférence contrôlée

Au lieu de subir l'oubli (LRU), le PROVOQUER sélectivement : effacer ce qui
est le plus prédictible depuis le reste (redondance minimale — principe des
mémoires à faible redondance, littérature des sparse distributed memories,
Kanerva 1988). Question : un critère d'éviction « redondance minimale »
conserve-t-il mieux la rétention utile qu'un critère d'ancienneté, à capacité
égale ?

## 8. Réservoir (reservoir computing) comme pré-traitement

Jaeger 2001 (echo state networks) ; Lukoševičius & Jaeger 2012 : un réservoir
aléatoire fixe projette les entrées dans un espace où la séparation des motifs
est meilleure, et seule la LECTURE s'apprend. Question : un réservoir fixe +
table apprise en sortie généralise-t-il mieux sur motifs corrélés que la table
brute, sans coût d'apprentissage supplémentaire ?

## Règle d'usage pour la désignation

La désignation lit ce document, vérifie chaque piste par novelty-check
(chercher_web + proposer_ressource : la référence est-elle réelle ? la
question précise est-elle OUVERTE ?), et EN ÉLIT UNE pour la proposition
constructive — ou en propose une autre, sourcée, qui vise la même chose : une
compétence que les baselines n'ont pas. Une mission qui affine encore la
statistique du contraste de v002 sous p001 n'est PAS recevable (I5, anti-re-
mesurage du 10/12).
