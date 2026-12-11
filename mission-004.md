# Mission004 — Préserver des associations compatibles lors d'une nouvelle acquisition

## Intention
Recherche ouverte sur unités, interactions et assemblages, horizon apprentissage/raisonnement général. Les essais présents sont de minuscules associations supervisées, pas une architecture générale. L'utilisateur autorise essais intuitifs et archivage des échecs ; on poursuit par petits mécanismes testables sans présupposer hiérarchie, géométrie ou modularité bénéfiques.

## MODÈLE CANONIQUE
### Question exacte
> Quelle modification minimale d'une règle ou d'une organisation permettrait de conserver des associations compatibles lors d'une nouvelle acquisition, et quel contrôle révélerait si le bénéfice dépend d'informations fournies artificiellement par le concepteur ?
### Invariants
I1. Les codes d'entrée, les cibles et le flux des essais sont imposés ; aucun apprentissage autonome de représentations n'est établi.
I2. Les résultats sont exploratoires et les contrôles informatiques ne valident pas une théorie de l'intelligence.
I3. Tâches contradictoires, partage des paramètres, décroissance imposée et états résiduels sont des causes différentes.
I4. Aucun résultat de notre série ne démontre nouveauté, supériorité générale, mémoire cérébrale ou raisonnement.
I5. Le coût, la supervision, les informations conservées et les ressources supplémentaires d'une proposition doivent être explicites.
### Hors périmètre
- Catalogues de logiciels, modèles géants, publication, entraînements coûteux.

## Correction impérative du cycle003
Votre rapport précédent proposait plusieurs explications fausses. Audit local réellement exécuté sur80matrices :
- Ajouter A→B conserve le spectre (triangulaire par blocs), différence maxrho(J)=1.62e−14 vs témoin, mais durée médiane+2pas. Le rayon spectral seul ne prédit pas la trajectoire finie.
- J=.75I+.25W, norm2(J)max=.928031<1 : amplification absolue ||J^t||>1 impossible ici. Les matrices peuvent être non normales sans croissance absolue de norme dans ce régime contractant.
- Trajectoires linéaires reconstruites par J^t*x0 à3.33e−16 près. Une régression sur un seul scalaire spectral n'a pas à reproduire ces trajectoires.
-128poids sans lien,192A→B,256réciproque. Asymétrie J−Jt n'est pas non-normalité : utiliser commutateur JtJ−JJt pour vérifier normalité.
- tanh sans biais conserve zéro ; contraction garantit son unicité dans ce banc, pas dans tous les régimes. La sigmoïde centrée sigma(x)−.5 n'ajoute pas de biais constant. Ne pas réutiliser les claims Taylor/Dambre inventés au cycle003.
Ces corrections doivent primer sur la mémoire narrative précédente. Ne pas consacrer le nouveau débat à une nouvelle régression spectrale.

## Accès et preuves disponibles
La campagne002 est archivée sur la VM sous /home/ubuntu/forum-themes/recherche-ia/recherche/campagne-002/ ; elle contient code,NPZ,CSV,bilans et manifesteSHA256. Les outils de ce forum ne lisent pas les fichiers locaux et n'exécutent pasPython. Vous disposez du compte rendu ci-dessous ; ne prétendez pas avoir vérifié le code ou reproduit les mesures. Demander un recalcul précis au coordinateur au besoin. Vos affirmations ne constituent pas des réplications indépendantes.

## Essai1 — contrôles d'interférence
4entrées one-hot,2sorties,huit poids positifs. C'=clip((1-d)C+.02outer(cible,entrée),0,1) pour Hebb ;delta remplace cible par cible−C@entrée. d0ou.01 global à chaque pas. Phase1 :100présentations e0->out0/e1->out1. Phase2 :200pas, répétition/inversion/nouveauxindices2-3/noncontingent/silence/rejeu4+1/placebo4+silence/gel.
Sonde : poids figés, état initial0,12pas y'=.75y+.25tanh(C@entrée), lecture fixe marge correcte−autre. Pas d'optimisation de lecture.206assertions dont formules analytiques, gel, colonnes disjointes et marges inversées opposées.
Sans décroissance, indices2-3 conservent EXACTEMENT anciens poids (contrôle construit). Inversion mêmes entrées : delta marge ancienne.54425->−.59641 ;nouvelle+.59641 ;Hebb cumule deux sorties et perd sélectivité. Ces tâches inversées sont incompatibles sans contexte : leur échec n'établit pas une incapacité à conserver des tâches compatibles. Avec décroissance globale, oubli même au silence :delta marge.39662->.05639 après200pas ;perte imposée par règle.
Reset total poids+état annule réponse ;état0 avec poids conservés permet de tester la modification des poids. Le diagnostic résiduel initialise un état SYNTHÉTIQUE à la dernière cible, pas un état simulé pendant apprentissage ; il ne prouve rien sur un état d'exposition effectivement observé.

## Essai2 — partage mais tâches mathématiquement compatibles
4entrées,2sorties,huit poids signés initiaux0. Règle C'=clip(C+.05outer(cible−C@entrée,entrée),−1,1), aucun clipping effectif ni décroissance. Cibles.5onehot ; l'erreur delta porte sur préactivation, pas sur sortie tanh. Les cibles de sonde sont transformées en conséquence.
Phase1 :1000présentations alternées e0->[.5,0],e1->[0,.5]. Phase2 :2000pas. Nouveaucode u2=a*e0+b*e2 cible[0,.5] et u3=a*e1+b*e3 cible[.5,0], b=sqrt(1−a²), a0/.25/.5/.75. Tous codes normés1. Codes et changements sont fournis par le concepteur, pas appris.
Solution simultanée exacte vérifiée sans l'utiliser pour entraîner : C*colonnes e0=[.5,0],e1=[0,.5],e2=[−.5a/b,.5/b],e3=[.5/b,−.5a/b], toutes valeurs dans[−1,1]. Donc capacité suffisante et associations compatibles.
Conditions :2000nouveaux seuls ;rejeu4nouveaux+1ancien (1600nouveaux+400anciens) ;placebo4nouveaux+1silence (1600nouveaux+400silences) ;mixéquilibré (1000nouveaux+1000anciens) ;gel. Sondes indépendantes état0,poids figés12pas ;MSEpréactivation et marges parentrée enregistrées avec flux et poids.
Résultat a.75 : nouveauxseuls apprennent nouvelleassociation à erreur≈0, mais ancienneMSE=.10986328125 et marge ancienne≈−.13850036. Àa0, colonnes anciennes inchangées sous nouveauxseuls. Le contrôle analytique suit la projection du gradient sur les codes partagés ; pas découverte d'un mécanisme biologique.
Rejeu contreplacebo à mêmes1600nouveaux : MSEancienne≈4.04e−5 vs.1098633 ;nouvelle≈1.95e−6 vs≈0. Le mixéquilibré finit à MSEancienne≈1.25e−7/nouvelle≈1.37e−7, mais n'a que1000nouveaux. Aucune conclusion d'avantage à budget d'information identique : le rejeu fournit d'anciennes cibles explicitement.
C'est une dégradation de réponses anciennes compatibles sous la règle et le flux choisis ; pour a.25/.5, marge ancienne peut rester positive malgré erreur accrue. Ne pas parler d'effacement total dans tous les cas.

## Mission des trois tours
Tour1 : interpréter UNE observation et chercher une explication ou un défaut susceptible de la changer. Le documentaliste consulte au plus2sources primaires ciblées sur cette situation, en distinguant abstract et section lue ; aucune prétention à nouveauté ou de vérification de nos fichiers.
Tour2 : proposer AU TOTAL au plus3prochaines expériences. Une modification minimale par expérience ; préciser mécanisme, information disponible à la connexion/module, critère fonctionnel ancienETnouveau, contrôle négatif/positif, budget et résultat qui ferait abandonner. Possibilités à critiquer : protéger certains poids ; allouer un petit sous-circuit ; utiliser un contexte ; réactiver des exemples. Aucune n'est choisie d'avance. Si une solution utilise oracle d'identité de tâche, masque de poids fourni par humain, stockage des anciennes cibles ou ressources supplémentaires, le signaler et proposer le témoin approprié.
Tour3 : Critique final résume fiable/plausible/invalide/recalculnécessaire, puis une expérience prioritaire ET une alternative avec désaccords conservés. Ne pas se proclamer validation finale. Le coordinateur local vérifiera vos propositions.
Réponses<=450mots, une idée principale, pas de grande table, FIN_CONTRIBUTION. DernierCritique<=650mots. Ne pas répéter l'historique, ne pas confondre répétition et confirmation indépendante. La recherche doit rester ouverte, mais chaque prochain essai doit être spécifié assez précisément pour être falsifiable localement.
