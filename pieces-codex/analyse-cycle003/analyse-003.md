# Analyse du forum 003 et audit local — 17 novembre 2026

Rapport : rapport-003.md, session terminée le 16/11/2026 à16:45:02 UTC. Coût estimé .0802USD modèles +.0800USD recherches =.1602USD.49appels dont22échecs ;10recherches ;0incident déclaré. HOLD procédural : pas de verdict factuel final et deux inférences opérationnelles non résolues. Le Documentaliste T3 n'a pas son marqueur final, donc ne pas annoncer neuf sorties intégralement conformes.

## Jugement

Discussion partiellement utile, bilan final scientifiquement peu fiable. Elle consacre presque toute son attention aux durées d'impulsion et néglige les autres essais. Elle reformule parfois des limites déjà annoncées comme des erreurs nouvellement découvertes. Les propositions de recalcul restent à contrôler : les agents n'ont pas lu les données ou exécuté de code.

## Recalcul réellement exécuté

Script banc/audit_spectral.py ;80matrices du banc001 et20comparaisons appariées. CSV et resume.json dans banc/audit-forum003/. Aucune nouvelle architecture ni entraînement.

- Rayon spectral de J=.75I+.25W identique entre sans lien et A→B à erreur numérique près : max différence1.62e−14. La durée augmente pourtant de2pas médians. Le couplage unidirectionnel préserve le spectre car la matrice est triangulaire par blocs. L'explication centrale « A→B change les valeurs propres donc allonge la durée » est réfutée pour ce contraste.
- Norme opérateur maximale J sur les80matrices : .928031, inférieure à1. Donc aucune amplification absolue de norme par J^t au-delà de1 n'est possible ici. La non-normalité peut influencer une décroissance finie relativement au spectre, mais la croissance absolue >1 proposée dans le bilan final est exclue dans ce banc contractant.
- Les trajectoires linéaires sont reconstruites par J^t x0, erreur max3.33e−16. Le spectre réduit à un seul rayon ne contient ni vecteurs propres, ni alignement d'entrée, ni couplages/Jordan. Une régression sur rho ne doit donc pas reproduire exactement toutes les durées, même en linéaire ; son échec ne justifierait pas de jeter le banc.
- Poids actifs :128sans lien,192A→B,256réciproque,128redistribution. Le forum attribue à tort128poids ajoutés au bras A→B : il en ajoute64. Les différences de ressources étaient déclarées dans la mission ; elles limitent la conclusion sans rendre l'expérience d'ajout ininterprétable.
- Un exemple normal non symétrique a ||J−Jt||F=2.8284 mais commutateur JtJ−JJt nul. Asymétrie ne mesure pas la non-normalité. Les matrices internes gaussiennes ne sont pas symétriques, contrairement à une affirmation du Concepteur.

## Autres corrections conceptuelles

Le zéro est point fixe exact sans biais, et unique dans le banc contractant. L'offset constant attribué au terme cubique de tanh est inventé : ce terme dépend de x et s'annule en zéro. Hors contraction, l'existence du zéro ne prouve pas l'absence d'autres attracteurs ; l'étalon scalaire de la campagne le montre déjà.
La sigmoïde logistique centrée sigma(x)−1/2 n'introduit pas de biais constant : elle est impaire. Affirmer le contraire dans le bilan final est faux.
Ajouter des poids nuls n'égalise pas les ressources actives. Ajouter de nouveaux poids non nuls puis réutiliser les anciennes durées est également invalide : il faudrait recalculer la dynamique.
Un résultat non significatif sur20tirages n'établit pas l'absence de valeur d'une organisation. Des seuils ±1pas ou une régression proposée sans justification ne deviennent pas des critères d'abandon obligatoires.
Les citations CLAIM_SUPPORTE associées à des détails de Taylor ne sont pas des validations indépendantes. Cette analyse n'a pas vérifié les nouvelles références : les corrections ci-dessus sont algébriques ou calculées sur nos matrices, pas empruntées à une bibliographie.

## Avancée à conserver

Il existe maintenant un cas concret utile : mêmes valeurs propres, mêmes poids internes, mais trajectoire globale et durée différentes lorsque A→B transmet de l'activité à B. L'explication transitoire doit tenir compte de la transmission et des modes, pas seulement d'un scalaire spectral. Cela ne constitue pas une mémoire fonctionnelle ni un effet nouveau dans la littérature.

## Suite recommandée

Étudier l'utilité d'une trace et l'interférence après une association, avec état et poids séparément remis à zéro ; ou assembler des modules dont la réponse isolée est connue et comparer la réponse composée exacte. Ne pas lancer le pseudo-spectre ou les régressions du forum comme passage obligé : leurs hypothèses sont déjà partiellement incompatibles avec le banc. Conserver la géométrie et la plasticité comme axes ouverts, sans surinvestir la seule durée au seuil. Aucun nouveau forum lancé pendant cet audit.
