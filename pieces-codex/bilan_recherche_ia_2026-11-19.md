# Bilan critique des recherches IA — 19 novembre 2026

**Périmètre :** Codex et le forum `recherche-ia` ; Claude Code et le forum `labo-autonome`.  
**Objet :** consolider les éléments étudiés, conclusions réellement étayées, limites, degrés de certitude et décisions.  
**Nature :** document de synthèse critique ; **il ne constitue pas un audit indépendant complet** de toutes les expériences.

> **Verdict central :** des mécanismes d'acquisition et de transfert ont été démontrés dans plusieurs bancs restreints ; ni l'invention autonome d'une nouvelle règle générale d'apprentissage, ni une supériorité scientifique du forum multi-agents sur un chercheur agent seul ne sont établies.

## A. Grille de certitude

- **Élevé (banc)** : observation étayée par le protocole et les témoins du banc rapporté. Ne vaut pas généralisation hors famille.
- **Élevé (observé / constat limité)** : constat direct sur l'organisation ou les discussions, sans déduction de réussite scientifique générale.
- **Modéré** : effet plausible ou rapporté avec limites de comparaison, de champ ou d'indépendance.
- **Faible** : constat exploratoire, preuve insuffisante, résultats annoncés sans contrôles adéquats.
- **Non établi** : hypothèse non testée, résultat non audité ou absence d'expérience discriminante.

Le mot « exécuté » signifie **qu'un script a tourné**, pas qu'une hypothèse est confirmée. Les résultats de `labo-autonome` pour la Mission 012 proviennent du compte rendu des agents transmis dans la conversation et **ne sont pas indépendamment recalculés** dans ce bilan.

## B. Synthèse par programme

| Programme | Éléments recensés | Constat principal |
|---|---:|---|
| Codex — expériences et résultats | 26 | Plusieurs effets locaux contrôlés, avec des témoins classiques souvent équivalents ou supérieurs. |
| Codex — pistes conçues | 8 | Protocoles précis, mais pas de validation expérimentale récente pour A1/A2/B/C/D1/D2/E/F. |
| Claude Code — recherche du labo | 10 | Recentrement thématique réel, conclusions sur mémoire externe encore fragiles. |
| Claude Code — méthode du labo | 9 | Outils et critiques fonctionnent partiellement ; fiabilité scientifique autonome non démontrée. |
| Forums / collaboration | 5 | De vraies objections parfois utiles ; apport net de la collaboration non mesuré. |

## C. Enseignements scientifiques transversaux

1. **La représentation acquise peut aider.** Encodeurs, graphes, règles conditionnelles et cartes de transition donnent des gains dans leurs bancs.
2. **La spécialisation a un coût.** En perdant l'accès à certaines informations, des structures compactes échouent sur de nouvelles familles ; des bibliothèques fixes préférentielles conservent mieux la couverture.
3. **Mémoriser, transférer des poids et transférer une règle de mise à jour sont trois phénomènes distincts.** Des remises à zéro ciblées sont indispensables pour les départager.
4. **Les témoins classiques restent déterminants.** Bayes, GRU, arbres, recherche exhaustive et planification fixe égalent ou dépassent souvent les nouvelles propositions.
5. **La nouvelle manière générale d'apprendre n'est pas découverte.** Les mécanismes d'extension déjà testés restent gouvernés par des grammaires, opérations ou déclencheurs en grande partie fournis.
6. **Le volume des hypothèses n'est pas une métrique de découverte.** Les hypothèses de mémoire clé-valeur de Mission 012 contiennent de nombreux doublons.

## D. Registre détaillé des éléments étudiés

Chaque notice reprend la portée des documents de recherche accessibles. Les références sont des *noms de fichiers / chemins du projet* et non des liens web garantis.


### 1. Codex — résultats expérimentaux

**C01 — Plasticité associative (Hebb / delta / interférence)**  
*Statut : Testé · Certitude : Modéré*  
**Conclusion :** Des associations apprises peuvent être dégradées par une acquisition ultérieure ; modèle de mise à jour fourni.  
**Limite :** Ne démontre ni organisation émergente ni règle d'apprentissage inventée.  
**Décision :** Capitaliser ; ne pas relancer isolément.  
**Source :** `audit-positionnement-scientifique.md`


**C02 — Protection des poids / crédit synaptique**  
*Statut : Testé · Certitude : Modéré*  
**Conclusion :** Protection utile dans certains flux ; avantage du crédit sous une configuration bruitée particulière.  
**Limite :** Petit système ; effet dépendant du bruit et des géométries ; validation externe limitée.  
**Décision :** Ne poursuivre qu'avec transfert discriminant.  
**Source :** `audit-positionnement-scientifique.md ; PROGRAMME.md`


**C03 — Mémoire de petits réseaux récurrents**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Une trace du passé reste décodable ; le réseau modulaire n'est pas systématiquement supérieur au réparti.  
**Limite :** Décodabilité ≠ utilité pour une nouvelle tâche ; pas de mécanisme de croissance.  
**Décision :** Acquis à conserver.  
**Source :** `analyse-assemblages-memoire.md`


**C04 — Transfert d'encodeur temporel**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Un encodeur acquis améliore certaines acquisitions sur tâches temporelles inédites.  
**Limite :** Les transformations et familles restent bornées au simulateur.  
**Décision :** Acquis limité ; référence pour futurs transferts.  
**Source :** `analyse-transfert-temporel.md`


**C05 — Calendrier appris des mises à jour (deux pas)**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Le calendrier appris apporte parfois un gain mais dégrade aussi des tests à peu d'exemples.  
**Limite :** Pas de supériorité générale d'une règle d'apprentissage transférée.  
**Décision :** Ne pas proclamer de métapprentissage général.  
**Source :** `analyse-transfert-temporel.md`


**C06 — Mémoire stable, fuyante et bistable**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Compromis entre résistance au bruit et possibilité de corriger une erreur ancienne.  
**Limite :** Les mécanismes de mémoire sont fournis au départ.  
**Décision :** Conserver comme contrôle.  
**Source :** `analyse-cooperation-stabilite.md`


**C07 — Coopération entre mémoire et réaction**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Les deux composants associés réussissent là où chacun isolé échoue ; un système classique intégré fait aussi bien.  
**Limite :** Aucune supériorité démontrée de la modularité.  
**Décision :** Écarter la revendication de nouveauté.  
**Source :** `analyse-cooperation-stabilite.md`


**C08 — Porte d'écriture apprise**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Le système apprend à conserver certaines observations ; résultat proche d'un GRU classique.  
**Limite :** La fonction de porte est fournie ; témoin GRU compétitif.  
**Décision :** Résultat de référence, pas priorité.  
**Source :** `analyse-coordination-memoire.md`


**C09 — Découverte d'un indice de pertinence**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Une porte non linéaire découvre un indice utile dans une famille d'observations.  
**Limite :** Sensibilité aux changements de repère et au codage.  
**Décision :** Tester seulement avec une question de transfert claire.  
**Source :** `analyse-pertinence-adaptation.md`


**C10 — Recalibrage de la pertinence / de la fiabilité**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** La réponse peut s'ajuster après changement ; des inversions non observables exigent de nouvelles étiquettes.  
**Limite :** Certaines transitions sont informationnellement indiscernables.  
**Décision :** Consigner la borne d'information.  
**Source :** `analyse-pertinence-adaptation.md`


**C11 — Banque de politiques / retour à une compétence**  
*Statut : Testé · Certitude : Modéré*  
**Conclusion :** Le maintien d'anciennes politiques accélère parfois leur réemploi mais peut sélectionner une solution périmée.  
**Limite :** Dépend des indices de régime et du coût de sélection.  
**Décision :** Acquis ; pas d'extension immédiate.  
**Source :** `analyse-politiques-continues.md`


**C12 — Calendrier de rejeu / répétition**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Le placement du rejeu n'apporte pas de gain propre systématique lorsque l'information est identique.  
**Limite :** Le contenu de consolidation reste plus important que l'horaire dans le banc.  
**Décision :** Éviter de développer un « sommeil » spécifique.  
**Source :** `analyse-politiques-continues.md ; analyse-consolidation-hors-ligne.md`


**C13 — Transfert d'une représentation à travers rotations**  
*Statut : Testé · Certitude : Modéré*  
**Conclusion :** Un code commun aide dans certains repères transformés.  
**Limite :** Indice d'orientation ou mécanisme d'alignement déjà disponible ; généralité limitée.  
**Décision :** Ne pas extrapoler à un transfert autonome.  
**Source :** `analyse-politiques-continues.md`


**C14 — Sondes avant allocation d'une compétence**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Les probabilités changent, mais la décision finale reste la même : les sélecteurs allouent.  
**Limite :** Échec à démontrer le bénéfice de décision attendu.  
**Décision :** Classer comme résultat négatif.  
**Source :** `analyse-sondes-competences.md`


**C15 — Apprentissage cumulatif de transitions**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Un agent réutilise des effets appris pour atteindre des objectifs nouveaux plus vite (9,96 tours contre 23,92).  
**Limite :** Perte de l'avantage quand les commandes changent ; planification structurée par le concepteur.  
**Décision :** Conserver comme étalon de transfert.  
**Source :** `analyse-prototype-cumulatif.md`


**C16 — Induction de règles conditionnelles**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** 144/144 buts résolus dans une famille contre 133/144 pour la table jointe.  
**Limite :** Un arbre de décision classique rivalise et gagne sur certains recodages ; grammaire fournie.  
**Décision :** Ne pas revendiquer une invention de raisonnement.  
**Source :** `analyse-induction-transitions.md`


**C17 — Expérimentation active**  
*Statut : Testé · Certitude : Modéré*  
**Conclusion :** Distinction testée entre curiosité informative et valeur d'une observation pour atteindre un but.  
**Limite :** Supériorité générale non établie dans les sources synthétisées ici.  
**Décision :** Exiger un contraste précis avant toute reprise.  
**Source :** `audit-positionnement-scientifique.md`


**C18 — Consolidation hors ligne de règles**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** La réanalyse d'observations améliore certains résultats ; synthèse hors ligne et synthèse en fin d'éveil font jeu égal.  
**Limite :** Pas d'effet propre du sommeil ; risques de renforcer des erreurs simulées.  
**Décision :** Classer « réanalyse utile », sans théorie du sommeil.  
**Source :** `analyse-consolidation-hors-ligne.md`


**C19 — Promotion prudente de connaissances**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Une validation indépendante des nouvelles règles réduit certaines régressions.  
**Limite :** Peut ralentir l'adaptation lorsque l'environnement change vite.  
**Décision :** Garder le mécanisme de témoin indépendant.  
**Source :** `analyse-consolidation-hors-ligne.md`


**C20 — Apprentissage du choix de vérifier une affirmation**  
*Statut : Testé · Certitude : Modéré*  
**Conclusion :** L'apprenant réduit sa perte, sans supériorité robuste établie face au témoin bayésien.  
**Limite :** Familles proches et intervalle de comparaison recouvrant zéro.  
**Décision :** Ne pas classer comme réussite démontrée.  
**Source :** `analyse-esprit-critique.md`


**C21 — Révision de confiance envers les outils**  
*Statut : Testé — négatif · Certitude : Élevé (banc)*  
**Conclusion :** L'agent ajuste ses statistiques, mais détecte 0/40 inversions selon le critère, contre 37/40 pour Bayes.  
**Limite :** Le transfert décisif échoue.  
**Décision :** Abandonner la revendication de supériorité ; garder négatif.  
**Source :** `analyse-revision-outils.md`


**C22 — Graphe de 8 détecteurs acquis sur 128**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Une structure apprise facilite fortement les compositions compatibles (4,0 % d'erreur à 16 exemples).  
**Limite :** Les opérations et les 128 détecteurs possibles sont prédéfinis ; hors structure, échec fréquent.  
**Décision :** Acquis sur spécialisation, pas découverte de primitives.  
**Source :** `analyse-architectures-evolutives.md`


**C23 — Structure acquise versus préférence de recherche**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Une recherche fixe exhaustive dotée d'une préférence acquise rejoint le graphe et préserve les motifs disjoints.  
**Limite :** Coût de recherche et dépenses historiques à apparier avant conclusion d'efficacité.  
**Décision :** Utiliser comme témoin fort des futurs modèles.  
**Source :** `analyse-architectures-evolutives.md`


**C24 — Ajout d'un registre d'état appris**  
*Statut : Testé · Certitude : Élevé (banc)*  
**Conclusion :** Un bit d'état dont six transitions sont inférées distingue des histoires confondues par le résumé initial.  
**Limite :** L'existence du registre, sa grammaire et la recherche sont fournies.  
**Décision :** Résultat d'extension relative, pas invention ex nihilo.  
**Source :** `analyse-invention-operations.md`


**C25 — Déclenchement de l'extension de mémoire**  
*Statut : Testé — fragile · Certitude : Élevé (banc)*  
**Conclusion :** Le critère de collision rate des besoins de mémoire et déclenche à tort sous bruit (18/24 mondes).  
**Limite :** Un mécanisme systématique réussit mieux sur les tâches compatibles ; coût et fausses extensions restent ouverts.  
**Décision :** Ne pas optimiser indéfiniment le déclencheur.  
**Source :** `analyse-invention-operations.md`


**C26 — Transfert de l'opération hors famille**  
*Statut : Testé — négatif · Certitude : Élevé (banc)*  
**Conclusion :** Sur des lois de transition disjointes, erreur de 42,5 % pour le registre appris contre moins de 1 % pour l'exhaustif.  
**Limite :** Spécialisation trop étroite pour généralité revendiquée.  
**Décision :** Conserver comme résultat négatif majeur.  
**Source :** `analyse-invention-operations.md`



### 2. Codex — hypothèses et protocoles encore non testés

**H-A1 — Recâblage local par essais causaux**  
*Statut : Protocole · Certitude : Non établi*  
**Conclusion :** Tester si une intervention locale sur une arête produit une topologie transférable.  
**Limite :** Aucun résultat expérimental nouveau ; coûts des essais et crédit causal non vérifiés.  
**Décision :** En réserve.  
**Source :** `dossier-auto-organisation.md ; programme-organisations-acquises.md`


**H-A2 — Division locale du travail / scission-fusion**  
*Statut : Protocole · Certitude : Non établi*  
**Conclusion :** Tester spécialisation par double dissociation et transplantation d'un câblage à poids remis à zéro.  
**Limite :** Pas d'expérience exécutée ; comparaison avec mélange d'experts et recâblage classique à produire.  
**Décision :** Deuxième priorité, après décision D2.  
**Source :** `programme-organisations-acquises.md`


**H-B — Mémoire réversible et preuves conservées**  
*Statut : Protocole · Certitude : Non établi*  
**Conclusion :** Tester la réparation d'un résumé qui a éliminé une information nécessaire.  
**Limite :** Gain vs simple buffer uniforme, à octets et calcul égaux, non mesuré.  
**Décision :** Suspendre en gardant protocole.  
**Source :** `dossier-auto-organisation.md ; programme-organisations-acquises.md`


**H-C — Métaplasticité / loi de mise à jour transférée**  
*Statut : Protocole · Certitude : Non établi*  
**Conclusion :** Tester le transfert de la seule loi de mise à jour après remise à zéro des états de tâche.  
**Limite :** Supériorité sur RLS / Kalman non mesurée.  
**Décision :** Suspendre en gardant protocole.  
**Source :** `dossier-auto-organisation.md ; programme-organisations-acquises.md`


**H-D1 — Découverte de séquences d'actions**  
*Statut : Protocole · Certitude : Non établi*  
**Conclusion :** Comparer la découverte de mots utiles à une extraction de macros/fragments classiques.  
**Limite :** Simple composition peut expliquer les gains.  
**Décision :** Témoin de D2.  
**Source :** `programme-organisations-acquises.md`


**H-D2 — Découverte d'opérations définies par leurs effets**  
*Statut : Protocole prioritaire · Certitude : Non établi*  
**Conclusion :** Tester l'interchangeabilité de plusieurs réalisations et le transfert vers des buts neufs après remise à zéro du planificateur.  
**Limite :** Pas encore de résultat ; témoin planificateur avec même modèle et même calcul crucial.  
**Décision :** Lancer expérimentation avec forum recherche-ia.  
**Source :** `programme-organisations-acquises.md ; contrat-problemes-organisations.md`


**H-E — Échéances de calcul apprises**  
*Statut : Hypothèse · Certitude : Non établi*  
**Conclusion :** Apprentissage distribué des instants de calcul sous coût de communication.  
**Limite :** Proche des méthodes de calcul adaptatif ; aucune expérience exécutée.  
**Décision :** Archiver ; pas de lancement.  
**Source :** `dossier-auto-organisation.md`


**H-F — Échange de contre-exemples entre apprenants**  
*Statut : Hypothèse · Certitude : Non établi*  
**Conclusion :** Partage des cas de divergence pour favoriser une adaptation collective.  
**Limite :** Distinguer gain d'information du simple surplus de modèles et d'essais.  
**Décision :** Archiver ; pas de lancement.  
**Source :** `dossier-auto-organisation.md`



### 3. Claude Code — recherches scientifiques du laboratoire

**L01 — Crédit synaptique, cycle 006**  
*Statut : Testé (rapport) · Certitude : Modéré*  
**Conclusion :** Un bénéfice de rétention dans certains flux est rapporté.  
**Limite :** Effet restreint, budgets et transfert non pleinement corroborés dans le matériel fourni.  
**Décision :** Acquis provisoire ; exiger réplication hors famille.  
**Source :** `PROGRAMME.md ; rapport Mission 012 communiqué`


**L02 — Généralisation du crédit, mission 007-A**  
*Statut : Inachevé · Certitude : Non établi*  
**Conclusion :** La mission a cherché un protocole de transfert et des références de banc.  
**Limite :** Expérience de transfert concluante non fournie.  
**Décision :** Suspendre, conserver le registre.  
**Source :** `PROGRAMME.md ; AUDIT-LABO-AUTONOME-20261117.md`


**L03 — Assemblages récurrents et méta-apprentissage, mission 007-B**  
*Statut : Inachevé · Certitude : Non établi*  
**Conclusion :** Proposition d'essais sur l'organisation et une loi d'apprentissage transmissible.  
**Limite :** Aucun résultat comparatif convaincant attribuable à cette mission.  
**Décision :** Ne pas comptabiliser comme résultat.  
**Source :** `PROGRAMME.md ; AUDIT-LABO-AUTONOME-20261117.md`


**L04 — Seuils métaplastiques / protection modulaire, missions 008–010**  
*Statut : Exploré · Certitude : Faible*  
**Conclusion :** Environ 28 hypothèses initiales déclarées dans la même famille de plasticité synaptique.  
**Limite :** Concentration excessive ; aucun transfert indépendant solidement établi dans le compte rendu.  
**Décision :** Arrêter l'itération locale sans question nouvelle.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**L05 — Replay hors ligne génératif**  
*Statut : Bibliographie / hypothèse · Certitude : Non établi*  
**Conclusion :** Des précédents scientifiques sont cités ; des essais sont proposés.  
**Limite :** Aucune expérience locale contrôlée de replay génératif n'est démontrée dans le compte rendu.  
**Décision :** Distinguer rejouer les données, mémoire KV et replay génératif.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**L06 — Table de prototypes externe, hypothèse 63**  
*Statut : Exécution déclarée — non auditée · Certitude : Faible*  
**Conclusion :** Une old_mse très basse (8,45×10^-6) est annoncée pour une configuration.  
**Limite :** Un seul cas, témoins non appariés ; calcul après interférence à vérifier ; coût mémoire important.  
**Décision :** Audit du code, métriques et témoin avant interprétation.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**L07 — Mémoire clé-valeur, hypothèses 64–69**  
*Statut : Exécution déclarée — non auditée · Certitude : Non établi*  
**Conclusion :** Un script avec 1 350 enregistrements et manifeste est annoncé.  
**Limite :** Agrégats et comparaisons manquants ; répétition de formulations ; k=8 dépasse plafond de 24 scalaires invoqué.  
**Décision :** Audit des artefacts 63/67 ; réduire hypothèses en doublon.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**L08 — Raisonnement compositionnel**  
*Statut : Proposé · Certitude : Non établi*  
**Conclusion :** Idée de décomposer les tâches en sous-problèmes puis de combiner des modules.  
**Limite :** Aucun test discriminant présenté.  
**Décision :** Archiver, pas prioritaire.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**L09 — Coopération entre modules / mélange d'experts**  
*Statut : Proposé · Certitude : Non établi*  
**Conclusion :** Hypothèses de coopération et routage, sans gain collectif démontré.  
**Limite :** Un ensemble de modèles ou davantage de calcul peuvent expliquer un éventuel avantage.  
**Décision :** Exiger témoin mono-modèle à budget identique.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**L10 — Réorganisation architecturale dynamique**  
*Statut : Proposé · Certitude : Non établi*  
**Conclusion :** Piste d'ajout/suppression de connexions ou de modules.  
**Limite :** Aucun test causal effectué dans le laboratoire autonome.  
**Décision :** Ne pas confondre avec piste A2 de Codex.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`



### 4. Claude Code — fonctionnement du laboratoire autonome

**M01 — Forum multi-agents / délibération**  
*Statut : Observé · Certitude : Élevé (observé)*  
**Conclusion :** Les agents génèrent des hypothèses, objections et protocoles.  
**Limite :** Pluralité de messages ≠ indépendance des raisonnements.  
**Décision :** Conserver la confrontation, mesurer les apports.  
**Source :** `AUDIT-LABO-AUTONOME-20261117.md ; compte rendu Mission 012`


**M02 — Génération et exécution de scripts**  
*Statut : Développé / usage déclaré · Certitude : Modéré*  
**Conclusion :** Le laboratoire peut soumettre des développements et faire exécuter certains scripts dans un bac à sable.  
**Limite :** Succès d'exécution ≠ expérience scientifiquement contrôlée.  
**Décision :** Exiger artefacts, métriques et ré-exécution indépendante.  
**Source :** `AUDIT-LABO-AUTONOME-20261117(1).md ; compte rendu Mission 012`


**M03 — Choix autonome des thèmes**  
*Statut : Évalué · Certitude : Modéré*  
**Conclusion :** Mission 012 a élargi les propositions au-delà de la plasticité synaptique.  
**Limite :** Diversité réelle moindre que le nombre d'IDs ; maintien d'un sujet dominant KV.  
**Décision :** Diversité par mécanisme, non par nombre d'hypothèses.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**M04 — Mémoire méthodologique durable**  
*Statut : Développé — effet non vérifié · Certitude : Faible*  
**Conclusion :** Des enseignements et corrections sont archivés pour les sessions suivantes.  
**Limite :** Pas de démonstration robuste de modification durable du comportement des agents.  
**Décision :** Tester sur erreurs déjà rencontrées lors de nouveaux cycles.  
**Source :** `PROGRAMME.md ; compte rendu Mission 012`


**M05 — Contrôle anti-fabrication**  
*Statut : Développé — fragile · Certitude : Faible*  
**Conclusion :** Trois faux positifs signalés lors des trois premières sessions réelles ; correction d'un conditionnel.  
**Limite :** Absence de vrais positifs détectés ≠ absence de fabrication ; taux de faux négatifs inconnu.  
**Décision :** Évaluer corpus positif/négatif avant confiance.  
**Source :** `Compte rendu Claude Code Mission 012`


**M06 — Critique croisée entre agents**  
*Statut : Observé · Certitude : Élevé (observé)*  
**Conclusion :** Le Concepteur et le Critique contestent plusieurs affirmations du Documentaliste.  
**Limite :** Les erreurs critiquées reviennent ; leur résolution finale n'est pas garantie.  
**Décision :** Fonder le verdict sur les pièces, pas sur consensus.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**M07 — Gates / validation automatique des livrables**  
*Statut : Développé · Certitude : Modéré*  
**Conclusion :** Des verdicts PASS/HOLD/REJECTED et journaux structurés existent.  
**Limite :** Validation mécanique porte sur critères codés, pas sur validité scientifique de fond.  
**Décision :** Distinguer conformité, validité expérimentale et découverte.  
**Source :** `AUDIT-LABO-AUTONOME-20261117.md`


**M08 — Recentrage scientifique de Mission 012**  
*Statut : Observé · Certitude : Élevé (constat limité)*  
**Conclusion :** Les agents ont quitté leur restriction à la seule plasticité synaptique.  
**Limite :** Diversification du vocabulaire et des hypothèses ne prouve pas le gain scientifique.  
**Décision :** Capitaliser ; vérifier innovations réelles.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**M09 — Autonomie scientifique vérifiée**  
*Statut : Non démontré · Certitude : Faible*  
**Conclusion :** Le laboratoire exécute une partie de la chaîne recherche/hypothèse/prototype.  
**Limite :** Les validations décisives nécessitent encore correction ou supervision ; preuves de transfert absentes.  
**Décision :** Priorité à fiabilité, non à volume de production.  
**Source :** `AUDIT-LABO-AUTONOME-20261117.md ; compte rendu Mission 012`



### 5. Forums et valeur de la collaboration multi-agents

**F01 — Forum comme espace de diversité d'idées**  
*Statut : Observé · Certitude : Modéré*  
**Conclusion :** Des hypothèses concurrentes apparaissent dans certains débats.  
**Limite :** Absence de comparaison Codex seul vs Codex + forum.  
**Décision :** Réactiver, mesurer la diversité substantielle.  
**Source :** `AUDIT-LABO-AUTONOME-20261117.md ; échanges de projet`


**F02 — Détection d'erreurs par discussion**  
*Statut : Observé · Certitude : Élevé (observé)*  
**Conclusion :** Les agents peuvent identifier des chiffres non sourcés, hypothèses redondantes et manque de témoins.  
**Limite :** Ces critiques ne sont pas nécessairement appliquées aux résultats suivants.  
**Décision :** Tracer objection, réponse, correction vérifiée.  
**Source :** `Compte rendu Mission 012 (fourni le 18/11/2026)`


**F03 — Indépendance de la critique**  
*Statut : Non démontré · Certitude : Non établi*  
**Conclusion :** Plusieurs modèles et rôles existent.  
**Limite :** Les mêmes prémisses et documents peuvent produire de la pseudo-convergence.  
**Décision :** Exiger hypothèses initiales indépendantes et reviewer externe.  
**Source :** `AUDIT-LABO-AUTONOME-20261117.md`


**F04 — Valeur ajoutée mesurable du forum**  
*Statut : Non mesuré · Certitude : Non établi*  
**Conclusion :** Le forum peut influer sur l'orientation des travaux.  
**Limite :** A/B Codex seul vs collaboration non réalisé.  
**Décision :** Tester la qualité des objections et décisions, pas le nombre de messages.  
**Source :** `Échanges du programme recherche-ia`


**F05 — Collaboration Codex + forum sur D2**  
*Statut : Décidé — à réaliser · Certitude : Non établi*  
**Conclusion :** Codex démarre D2 tout en sollicitant `recherche-ia` pour critique et nouvelles hypothèses.  
**Limite :** Pas de retour de cette nouvelle collaboration dans les pièces examinées.  
**Décision :** Démarrer les deux activités sans blocage mutuel.  
**Source :** `Programme-organisations-acquises.md ; décision du 19/11/2026`


## E. Lacunes majeures / alertes

| Alerte | Pourquoi elle compte | Réponse recommandée |
|---|---|---|
| Hypothèses presque identiques renommées | Produit de la quantité sans diversité scientifique | Dédupliquer dans un registre ; conserver les identifiants historiques |
| Lancement d'un correctif après chaque résultat négatif | Enferme le programme dans le perfectionnement de prototypes spécialisés | Pré-définir les critères d'arrêt et un nombre de cycles borné |
| Validation par performance brute seule | Confond mémoire supplémentaire, meilleures données et mécanisme original | Ressources, observations et accès aux modèles appariés |
| « Mesure faible » assimilée à preuve | Peut masquer des erreurs de protocole ou un problème trop simple | Rejouer la condition témoin dans **le même code** |
| Bugs et retours du forum discutés sans correction durable | Ne crée pas d'apprentissage méthodologique | Journaliser objection → correction → réexamen, avec preuve |
| Tests réservés connus dans leurs principes | Peut favoriser indirectement les architectures préparées | Geler les interfaces ; réplication ultérieure sur famille tierce indépendante |
| « Nouvelle opération » confondue avec une macro | Ne prouve aucune nouvelle capacité fondamentale | Tester l'effet, les réalisations substituables et le transfert à planificateur neuf |
| Supériorité collective supposée | Les agents peuvent partager le même biais | Comparer Codex seul / forum + Codex sur les mêmes questions et coûts |

## F. Décisions de recherche proposées

| Priorité | Programme | Action / critère de sortie |
|---|---|---|
| **P1** | Codex + forum `recherche-ia` | **Lancer D2** avec discussion collective simultanée. Témoin décisif : planificateur classique ayant mêmes observations, même modèle du monde et calcul comparable. Résultat réservé conforme au protocole, puis décision poursuivre/abandonner. |
| **P2** | Codex | Conserver **A2** comme hypothèse concurrente de réserve ; ne pas convertir immédiatement toutes les pistes en chantiers actifs. |
| **P3** | Claude Code + `labo-autonome` | Auditer d'abord 63 et 67 ; séparer exécution réussie / expérience valide / hypothèse soutenue ; évaluer le détecteur anti-fabrication avec vrais et faux cas. |
| En attente | Codex B/C, A1, E, F | Préserver les protocoles. Pas de nouvelles simulations sans question discriminante et capacité d'interprétation. |
| Instrument transversal | Forums | Mesurer valeur ajoutée par **objections causales utiles et modifications vérifiées des décisions**, pas par nombre de tours. |

### Règles de décision pour les prochaines missions

Avant tout nouveau chantier, répondre explicitement à ces quatre questions :
1. **Nouveauté :** quelle proposition testable n'est pas déjà expliquée par une méthode connue ?
2. **Preuve :** quel témoin fort pourrait produire le même résultat, avec les mêmes ressources ?
3. **Dispersion :** quelle priorité existante cette mission remplace-t-elle, et pourquoi ?
4. **Arrêt :** quelle observation conduira à abandonner l'hypothèse au lieu de la corriger encore ?

**Critique de stratégie :** deux ambitions coexistent et doivent rester distinctes : *(a)* découvrir des mécanismes de calcul et d'apprentissage ; *(b)* rendre une équipe d'agents capable de faire une recherche fiable de façon autonome. Une amélioration de l'outillage de (b) n'est pas, en soi, une découverte scientifique sur (a).

## G. Sources et traçabilité

**Sources Codex directement disponibles sous forme de documents :**  
`analyse-assemblages-memoire.md`, `analyse-cooperation-stabilite.md`, `analyse-coordination-memoire.md`, `analyse-transfert-temporel.md`, `analyse-pertinence-adaptation.md`, `analyse-politiques-continues.md`, `analyse-sondes-competences.md`, `analyse-prototype-cumulatif.md`, `analyse-induction-transitions.md`, `analyse-consolidation-hors-ligne.md`, `analyse-esprit-critique.md`, `analyse-revision-outils.md`, `analyse-architectures-evolutives.md`, `analyse-invention-operations.md`, `audit-positionnement-scientifique.md`, `dossier-auto-organisation.md`, `programme-organisations-acquises.md`, `contrat-problemes-organisations.md`.

**Sources laboratoire :** `AUDIT-LABO-AUTONOME-20261117.md`, `AUDIT-LABO-AUTONOME-20261117(1).md`, `PROGRAMME.md`, ainsi que le compte rendu de **Mission 012 du 18 novembre 2026** transmis par l'utilisateur, non accompagné dans cette demande des scripts et métriques primaires des expériences 63/67.

**Limite de ce document :** les niveaux de certitude sont une appréciation critique de la force des preuves disponibles, pas des probabilités calculées. Les expériences présentées comme « élevées » le sont à l'échelle de leur banc ; aucune revendication générale n'en découle automatiquement.
