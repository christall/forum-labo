# Analyse locale du cycle 001 — 16 novembre 2026

Source : rapport-001.md, session 20261116-recherche-ia-001 terminée à 15:40 UTC.
Statut : exploration utile, cadrage partiellement atteint, aucune hypothèse validée et aucune expérience exécutée.

## Bilan d'exécution
Trois tours, trois agents, zéro invitation acceptée, 53 appels modèles dont 17 en échec, 15 recherches. Coût estimé : 0,1201 USD de modèles + 0,1200 USD de recherches = 0,2401 USD. Aucun incident déclaré par le moteur ; cela ne signifie pas absence de défauts de sortie. FINAL_GATE : LIVRABLE_HOLD.

## Avancées à conserver
- Distinguer organisation, règle de plasticité, mémoire et politique d'exploration. Leurs combinaisons ne sont pas nécessairement des théories concurrentes.
- Comparer les mécanismes par retraits ou remplacements contrôlés, en mesurant acquisitions nouvelles, rétention et transfert.
- Déclarer les budgets d'interactions, calcul et mémoire ; éviter les scores composites et seuils de réussite sans justification.
- Étudier le lien causal entre ce qui est appris et ce que le système choisit ensuite d'explorer.

## Limites scientifiques
Les trois familles proposées (hiérarchie prédictive, replay/méta-apprentissage, modularité dynamique) sont des pistes issues de travaux existants, pas des inventions démontrées ni des architectures spécifiées. Le rapport ne donne ni équations complètes de mise à jour, ni spécification comparable des représentations, ni protocole fermé.
Le raisonnement abstrait et l'apprentissage local, pourtant centraux dans l'intention humaine, sont peu approfondis. La conversation bascule rapidement vers un benchmark RL et l'outillage. Une grille peut servir d'instrument limité ; sa réussite ne démontrerait pas la généralité.
Un signal commun dont la perturbation dégrade deux capacités ne prouve pas à lui seul un couplage bidirectionnel : une dépendance commune ou un dommage global peuvent produire le même effet. Il faut des interventions séparées et des contrôles de dommage.
Un plan factoriel n'est pas la seule méthode possible. Les facteurs proposés ne sont pas encore définis de manière indépendante ou interchangeable. Cinq graines et p<0,05 ne garantissent ni puissance ni validité ; distinguer résultat exploratoire et confirmation.
Les critiques internes du Bâtisseur ne sont pas toutes établies : une mesure composite ne rend pas automatiquement une hypothèse infalsifiable ; l'égalité du nombre de paramètres n'égalise pas tous les budgets ; un échec local ne réfute pas une famille entière.

## Vérifications bibliographiques ciblées
1. Mattar & Daw (2018), texte primaire consulté : https://www.princeton.edu/~ndaw/md18.pdf . Correction importante : la priorité est gain × need ; need désigne l'occupation future attendue d'un état, avec actualisation, pas son incertitude. L'article précise qu'il ne fournit pas un mécanisme efficace pour trouver les souvenirs prioritaires. Les mentions « exactement implémentable en quelques lignes » et « gain × incertitude » ne sont pas justifiées. Cette erreur contamine plusieurs contributions et la mémoire du forum : joindre cette correction à toute mission suivante.
2. pymdp, résumé primaire consulté : https://arxiv.org/abs/2201.03904 . Bibliothèque d'inférence active sur POMDP discrets ; ce résumé ne justifie pas de la présenter comme une implémentation directe du réseau neuronal hiérarchique proposé. Dépôt indiqué par le forum à vérifier via l'article : infer-actively/pymdp ; ne pas reprendre tebeka/pymdp.
3. MAML, résumé primaire consulté : https://arxiv.org/abs/1703.03400 . Optimise des paramètres pour une adaptation en quelques pas de gradient ; n'établit pas à lui seul l'apprentissage continu sans oubli ou une plasticité biologiquement locale.
4. Neural Module Networks, résumé primaire consulté : https://arxiv.org/abs/1511.02799 . Composition de modules entraînés conjointement à partir de la structure des questions en VQA ; ne démontre pas leur croissance neuronale autonome.
Vérification partielle, pas une revue de littérature exhaustive. Les autres références et outils ne sont pas validés par cette analyse.

## Défauts du dispositif
Les prompts initiaux génériques ont été conservés : l'Automatiseur recherche explicitement des plateformes pour réduire le travail humain, ce qui explique en partie la dérive vers les outils. J'aurais dû adapter les rôles avant le lancement.
Plusieurs contributions s'arrêtent au milieu d'une table ou phrase, dont la dernière inférence du Bâtisseur. Le texte est manifestement tronqué ; le motif technique précis nécessite l'examen des journaux API. Le plafond de réponse de 2000 tokens est une cause plausible, non vérifiée ici.
La synthèse finale est surtout un catalogue de logiciels, avec des comptes de cellules contradictoires (6, 9 et contrôles ajoutés), et ne remplit pas les cinq livrables attendus.
Le modèle canonique dégradé ne contient aucun invariant : MODEL_OK / DRIFT_NONE n'attestent pas la fidélité scientifique. Le statut CLAIM_SUPPORTE repose sur une URL accessible et une déclaration de l'agent ; ce n'est pas une validation indépendante de l'article.
Le HOLD résulte de l'absence de verdict factuel final et d'une inférence tronquée. Il indique un processus incomplet, pas une réfutation scientifique du projet.

## Prochaine étape proposée — sans lancement
Mission 002 : comment un système peut-il décider quelle connaissance modifier, préserver ou rechercher, avec une information locale et un budget borné ?
Demander trois mécanismes concurrents précisément décrits, une fiche de lecture vérifiable par mécanisme, les limites de chaque analogie biologique et un scénario permettant de distinguer leurs prédictions. Préserver comme questions ouvertes les unités de connaissance et de raisonnement, les connaissances introduites par le concepteur et les conditions de transfert.
Écarter pour ce cycle les catalogues d'outils et le vaste plan 45 runs. Aucun code expérimental avant une spécification minimale. Adapter les rôles au thème uniquement : documentaliste scientifique, concepteur de mécanismes, contradicteur méthodologique ; contributions courtes terminées et synthèse finale structurée selon la mission. Injecter explicitement les corrections ci-dessus et des invariants adaptés à la recherche.
