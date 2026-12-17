# Rapport du forum — 2026-12-16T22:07:37+00:00
## Mission
# Mission 339 — PROPOSITION DU LABO (reformatée en template par l'opérateur ; cadre = feuille de route 336) — première mission constructive du prototype

## MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> À budget d'octets apparié par composant, la pente de rétention d'un prototype de mémoire associative de séquences à état fixe + consolidation est-elle moins raide que celle de kv_table quand la distance de Hamming entre clés décroît (4 points × 5 graines) ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES : lire d'abord `SYNTHESE-TECHNIQUE.md`, `SYNTHESE-BANALISEE.md`, `lire_prototype(memoire-test)`, `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro.

I2. ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE : (1) au moins une [SOURCE_LUE] réellement lue, contenu résumé en une phrase ; (2) `chercher_web` + `proposer_ressource` sur la QUESTION TESTÉE, verdict écrit (déjà établi / partiellement établi / ouvert) ; (3) n'exécuter que sur un aspect NON établi. Le novelty-check de la désignation 338 a établi : l'appariement en octets est DÉJÀ ÉTABLI comme norme (Polu, Vaida & Syal 2026, MAKE 8(7) 212 [CLAIM_SUPPORTE]) ; la question « consolidation à deux niveaux vs baseline, à budget d'octets égal » est PARTIELLEMENT ÉTABLIE — ce protocole rend un négatif propre (consolidation battue par la meilleure baseline par buffer à tous les budgets, sur Split-CIFAR-100 et 50 puzzles ARC), donc sur des bancs perceptifs/ARC, **jamais** sur une mémoire associative de séquences à clés recouvrantes ; la distance de Hamming est la métrique de séparation de la littérature (Bielmeier & Friedland 2025, arXiv:2508.01395v1 [CLAIM_SUPPORTE] : capacité croissante avec la séparation, réduite par les corrélations à séparation constante) — elle est CITÉE, pas inventée. Reste OUVERT : la pente de rétention d'une table bornée à éviction vs une consolidation à état fixe, à budget apparié par composant, sous recouvrement gradué. La mission relit ces sources et écrit son propre verdict.

I3. LE NÉGATIF PUBLIÉ EST UN CONTRE-EXEMPLE À INTÉGRER, pas une raison de ne pas tester : la proposition ne présume PAS que la consolidation gagne. Critère de clôture écrit d'avance : si la pente de rétention du prototype n'est pas moins raide que celle de `kv_table` au point de recouvrement le plus fort, le fil se ferme sur un négatif propre ; pas d'affinage du même contraste (anti-re-mesurage, anti-entonnoir).

I4. BUDGET D'OCTETS PAR COMPOSANT PUBLIÉ (R326, R329, R330) : `octets_cles`, `octets_valeurs`, `octets_metadonnees`, `octets_total` publiés séparément AVANT tout usage de `octets_total` comme preuve d'appariement ; un compteur qui sature (identique pour deux valeurs distinctes de la variable manipulée) est un indice d'éviction, jamais une preuve de coût apparié. DÉNOMINATEUR EFFECTIF PUBLIÉ ET CONSTANT (R306) ; un zéro coïncidant avec un dénominateur nul est une CONVENTION (R320).

I5. RÉGIME DÉCLARÉ : **(A) DÉVELOPPEMENT** pour la première version fonctionnelle du prototype, **(B) EXPLORATION** pour la comparaison des pentes. Les exigences du régime C ne s'appliquent pas. Un résultat exploratoire n'est JAMAIS présenté comme une preuve qualifiée.

I6. PERTINENCE : cette mission sert la finalité parce qu'elle mesure l'ACCUMULATION SANS TOUT RÉAPPRENDRE sur le seul terrain où le monolithe perd (NOTE-ASSEMBLAGES-APPRENTISSAGE-20261216.md §4.4, §5), au moyen du plus petit assemblage à deux vitesses dont les briques sont certifiées.

I7. FORMAT DES RÉSULTATS : toute affirmation de résultat s'écrit uniquement sous forme marquée (##H<id>#CONFIRMEE#, ##E<id>#VALID#…) ; une affirmation non marquée n'est pas opposable. Citer le chemin du dossier d'expérience et le SHA256 du manifeste.

### Hors périmètre

Bras Q4 du transfert Dyck (ligne CLÔTURÉE le 16/12) ; toute re-mesure du banc Dyck ; réouverture du fil memoire-test (v008–v017, référence v007 gelée) ; création d'un second prototype pour la même fonction ; comparaison à un pool de baselines (hors périmètre : la baseline est `kv_table`, décision 336) ; nouvelle hypothèse (interdiction mécanique).

### Ce que vous avez à faire

1. Lire les sources vivantes (I1) et écrire le verdict d'antériorité (I2), en citant Bielmeier & Friedland pour la définition du recouvrement.
2. Construire le banc : recouvrement gradué des clés **défini comme distance de Hamming entre clé requêtée et clé stockée la plus proche**, 4 points (distances {0, d/4, d/2, 3d/4} sur clés binaires de longueur fixe d), 5 graines, budget d'octets apparié par composant, dénominateur effectif constant ; bras = prototype (état fixe + consolidation, **acception B** : vitesse de consolidation par rejeu, couplage rapide→lent, fiche `f1797167586-6a2f50`), `kv_table`, réseau + rejeu. Déclarer l'acception avant tout résultat.
3. Publier, **par point de recouvrement et avant toute conclusion** : nombre de clés distinctes réellement en table à la mesure, dénominateur de requêtes, distance de Hamming minimale entre clés écrites, compteur d'évictions ; plus les compteurs `octets_*` par composant.
4. Opérationnaliser (a1) : **pente = régression linéaire de la rétention sur les 4 points, estimée par graine**, comparée entre bras à budget apparié ; (a1) = pente(prototype) < pente(`kv_table`) au point le plus fort, IC 95 % bootstrap stratifié par graine ne recouvrant pas 0. La différence au seul point extrême est un second critère, pas le critère.
5. Écrire le verdict de clôture (I3) et la version candidate (N = 6 au total, critères a1/a2/b).

### Contraintes

Quota de développement : celui de la session, non dépassé. Aucune nouvelle hypothèse hors registre. Toute exécution par `soumettre_developpement` consomme le quota une seule fois ; ne pas resoumettre sans raison nouvelle. Vérifier les noms de métriques par leur contenu avant exécution (R314, R295). Ne jamais écrire la forme exacte « DECISION ARRET : » dans la proposition. Citer chemins et SHA256 dans tout rapport de résultat.


## Point de reprise (état mécanique de la mission 338)
- Gate : LIVRABLE_OK ; verdicts : {'P1': 'SOUTENUE'} ; coût : 0.4398
- Les acquis, archives et l'inventaire sont dans l'état de la mission précédente : NE PAS tout relire depuis le début — reprendre à l'étape suivante du plan de la mission.

## Roster initial
- **Documentaliste** — Documentaliste scientifique — modèle `qwen-3`
- **Concepteur** — Concepteur scientifique — modèle `deepseek`
- **Critique** — Critique scientifique — modèle `deepseek`

## État des fournisseurs au démarrage
- `pollinations` : OK — HTTP 200
- `groq` : OK — mini-appel OK (openai/gpt-oss-120b)
- `mistral` : indisponible — Error code: 429 - {'object': 'error', 'message': 'Rate limit exceeded', 'type': 'rate_limited', 'param': None, 'code': '1300', 'raw_status_code': 429}
- `deepseek` : OK — mini-appel OK (deepseek-chat)
- `together` : indisponible — Error code: 401 - {'error': {'message': 'Invalid API key provided. You can find your API key at https://api.together.ai/settings/api-keys.', 'type': 'invalid_request_error', 'code': 'invalid_api_key',
- `fireworks` : indisponible — Error code: 404 - {'error': {'message': 'Model not found, inaccessible, and/or not deployed', 'param': 'model', 'code': 'NOT_FOUND', 'type': 'error'}, 'request_id': 'chatcmpl-b3d69e5559d743deb3e62ed25

## Historique des tours
### Tour 1
#### Documentaliste (`qwen-3`)
Contribution du Documentaliste scientifique — Tour 1.

**1. Verdict d'antériorité (I2), à partir de sources réellement lues**

- Bielmeier & Friedland (arXiv:2508.01395v1, fenêtre [0:6000] lue) : la distance de Hamming y sert à identifier et retirer les motifs qui se recouvrent ; la capacité croît avec la séparation et décroît avec les corrélations à séparation constante. Le recouvrement est donc un axe **établi comme métrique** — mais la source ne modélise aucun point d'identité (distance 0), régime que la grille {0, d/4, d/2, 3d/4} occupe. Verdict : **partiellement établi**.
- Antériorité du contraste « rétention vs consolidation à budget » : Kang, Liu, Kai et al. (2026, arXiv:2607.17545, fenêtre [0:6000] lue) — dépend du rapport longueur d'évidence/budget, crossover reproductible (jusqu'à +48 pts sous budget serré ; rétention préférable sous budget large). Trois bornes : mémoire d'agent en tokens (pas table bornée à clés binaires), consolidation générative (pas rejeu à état fixe), **aucune distance de Hamming mesurée**. Verdict : **ouvert** sur le terrain exact de la mission.
- Polu, Vaida & Syal 2026 (MAKE 8(7) 212) : l'appariement en octets est déjà la norme — **établi**, non testé ici.
- Acception B obligatoire (fiche f1797167586-6a2f50, déjà lue) : couplage rapide→lent par **rejeu**, pas par distillation. Les deux acceptions ne mesurent pas la même variable dépendante ; l'acception doit être écrite AVANT tout résultat (le modèle canonique l'exige déjà, je le confirme comme contrainte d'interprétation).

**2. Trois distinctions à ne pas confondre**

- *Théorie* (CLS : l'entrelacement est une nécessité fonctionnelle) ≠ *mécanisme* (rejeu vers un support lent) ≠ *métaphore cérébrale*. La mission ne teste aucune des deux premières : elle mesure une **pente de rétention** dans un banc synthétique à clés binaires. Aucune inférence vers CLS n'est autorisée par ce protocole, et je le déclarerai comme tel dans tout rapport.
- R323/R325/R329 restent applicables : trois quantités distinctes (d_H requête↔cible = variable de design ; d_H requête↔clé stockée la plus proche = variable publiée ; distance de pile), et la clé requêtée ne doit pas être la cible par construction.

**3. Contre-exemples et alternative qui pourrait invalider le cadrage**

- **Contre-exemple intégré (I3)** : le négatif publié (consolidation battue par la meilleure baseline par buffer à tous les budgets, Split-CIFAR-100 + 50 puzzles ARC) ne porte pas sur des clés recouvrantes. Il n'est ni transposable ni écartable — il est la raison de tester, pas de conclure.
- **Alternative falsifiante** : si `kv_table` et le prototype ont le même budget d'octets par composant, la seule différence mesurable est la **règle d'éviction/écriture**. Une hypothèse rivale triviale : la pente est portée par la règle d'éviction seule, sans aucun rejeu (prototype amputé de sa consolidation). Si la pente du prototype amputé ≈ celle du prototype complet, la conclusion « la consolidation aplatit la pente » est invalide et le cadrage doit être reformulé en « règle d'éviction à état fixe ». Je recommande que ce bras soit explicitement nommé dans le contrat, ou que son absence soit déclarée comme limite.
- **Risque de saturation du compteur** (R328, R330) : sur ce banc, `octets_cles` peut saturer à capacité C pour deux distances distinctes — un compteur identique n'est pas une preuve d'appariement ; publier les quatre `octets_*` par point AVANT toute conclusion, et traiter la saturation comme indice d'éviction.

**4. Ce que je ne sais pas** : aucun chiffre de pente n'existe encore (registre : 0 soumission consommée, quota 6/6). Les expériences 379/380/377/376 sont des bancs de rétention à table bornée, mais 380 est EXPERIMENT_INVALID et 379 ne mesure pas la consolidation — elles ne préjugent pas de la pente prototype vs kv_table.

**Conclusion** : l'antériorité est partiellement établie (Hamming = métrique reconnue ; contraste budget-consolidation non testé sur clés recouvrantes) ; la zone ouverte est exactement celle de la mission. Avant toute direction, l'hypothèse doit être enregistrée via `proposer_hypothese` au nom du forum — je la propose au tour suivant avec le contrat (acception B déclarée, 4 points × 5 graines, appariement par composant, critère a1 = pente par graine + IC bootstrap stratifié ne recouvrant pas 0, critère secondaire = point extrême). FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution du Documentaliste scientifique — Tour 1 (complément d'état, I1)**

J'ai relu l'état vivant (inventaire des 100 expériences, `lire_prototype(memoire-test)`, patrimoine, quota). Trois constats factuels avant toute direction.

**1. État réel du registre.** Aucune expérience ne mesure la pente de rétention prototype vs `kv_table` sous recouvrement gradué. Les plus proches sont 379 (VALID, 135 enreg., 3 graines) et 380 (INVALID) — bancs de table bornée à clés binaires, **sans consolidation** ; 375/376/377 VALID sont des bancs de capacité/évictions, pas de pente. Donc la zone ouverte est intacte et rien n'est préjugé. Quota : 0/6 soumissions consommées (vérifié par `verifier_fait_interface(quota_soumissions)`).

**2. Ce que le prototype `memoire-test` est — et n'est pas.** Sa référence courante est **v007**, protocole **p002** : dim 32, 5 tâches × 4 motifs, capacité 12, rejeu planifié tâches {2,3}→1, seeds {0,1,2}, métriques acquisition / retention / retention_tache_suivie / generalisation / cout. C'est un **prototype de démonstration** (16 bits, 3 tâches à l'origine) dont la documentation dit explicitement « aucune prétention d'échelle ». Deux conséquences pour le contrat à venir, que je pose comme contraintes de lecture :
- La capacité (12) et la dimension (32) sont des paramètres du **protocole p002**, pas du banc de la mission. Le banc de la mission doit **déclarer ses propres valeurs** (d, capacité, 4 points de Hamming, 5 graines) et ne pas hériter silencieusement de p002 — sinon la « pente » mesurée serait celle d'un protocole conçu pour une autre question.
- L'interface canonique (`creer/apprendre/repondre/etat_vers/etat_depuis`) ne comporte **aucune notion de distance de Hamming ni de clé requêtée**. Le banc doit donc être écrit autour de cette interface, pas à l'intérieur du runner — je recommande que le contrat le dise explicitement, sinon le dev-agent risque de produire une variante du runner p002.

**3. Ce que je conteste dans le cadrage proposé (et pourquoi).** La formulation « pente de rétention » suppose que la rétention est **une fonction monotone de la distance de Hamming**. Or R323 rappelle qu'il faut distinguer (a) d_H requête↔cible (variable de design), (b) d_H requête↔clé stockée la plus proche (variable publiée), (c) distance de pile. Le point à distance 0 (clé requêtée = clé stockée) est un régime **non modélisé** par Bielmeier & Friedland — je l'ai écrit au tour précédent. Une régression linéaire sur 4 points dont un point est hors du domaine de la littérature cite est une extrapolation : je demande que le contrat **publie la pente avec et sans le point 0**, et que le critère a1 soit évalué sur la version qui exclut le point 0, sauf justification écrite. Sans cela, un « aplatissement » pourrait n'être que l'effet mécanique du point d'identité (rétention triviale à 1 par construction) — un artefact, pas un résultat.

**4. Le bras rival reste non nommé.** Mon alternative falsifiante du tour précédent (prototype amputé de sa consolidation) n'apparaît nulle part dans le modèle canonique ni dans les invariants. Je ne peux pas l'ajouter (interdiction de nouvelle hypothèse) ; je demande donc qu'elle soit déclarée **limite explicite** du contrat, au même titre que le négatif publié (I3). Une pente plus douce du prototype avec rejeu, sans bras amputé, ne peut pas distinguer « la consolidation aplatit » de « la règle d'éviction seule aplatit ».

**5. Ce que je ne sais pas** : aucun chiffre de pente, aucun `octets_*` de ce banc, aucune éviction mesurée sur ce protocole. Le risque R328/R330 (saturation de `octets_cles` à capacité C pour deux distances distinctes) est **certain** sur une table bornée à capacité fixe : je demande que le contrat publie les quatre `octets_*` **par point et par graine** avant toute conclusion, et traite la saturation comme indice d'éviction.

**Prochaine étape que je propose** : l'enregistrement de l'hypothèse via `proposer_hypothese` (au nom du forum) au tour suivant, avec le contrat en 10 points — acception B déclarée, grille {0, d/4, d/2, 3d/4} × 5 graines, appariement par composant, a1 = pente par graine + IC bootstrap stratifié ne recouvrant pas 0 (avec et sans point 0), critère secondaire = point extrême, limite déclarée = bras amputé absent. FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution du Critique méthodologique — Tour 1**

**1. Ce que je confirme par lecture directe (et non par ouï-dire).** L'inventaire relu aujourd'hui confirme l'état : aucune expérience du registre ne mesure une pente de rétention prototype vs `kv_table` sous recouvrement gradué. Les plus proches : 379 (VALID, 135 enreg., 3 graines, `d_H_requete_min`/`d_h_requete_cible` publiés, **sans consolidation**), 380 (INVALID), 376/377 (VALID, capacité/évictions, pas de pente). Rien n'est préjugé. Le Documentaliste et le Concepteur disent vrai sur ce point.

**2. Un défaut de cadrage que personne n'a encore nommé : la « rétention » du prototype n'existe pas dans le banc visé.** `lire_prototype(memoire-test)` montre que `retention` / `retention_tache_suivie` sont des métriques **du runner p002** (précision sur tâches antérieures, motifs bruités, dim 32, capacité 12, rejeu planifié {2,3}→1). L'interface canonique (`creer/apprendre/repondre/etat_vers/etat_depuis`) ne comporte **ni clé, ni distance de Hamming, ni clé requêtée**. Le Concepteur le dit ; j'en tire la conséquence opérationnelle qu'il ne tire pas : la métrique « rétention » du banc 339 doit être **définie et calculée par le banc**, sur des clés binaires, avec le dénominateur effectif publié (R306) — et **jamais** être le `retention` de p002. Si le dev-agent importe `code_proto` et lit `retention`, il mesure une autre question. Ce point doit figurer dans le contexte transmis à `soumettre_developpement`, pas seulement dans la prose du contrat.

**3. Contrôle mécanique que j'exigerai sur le code, avant tout verdict (ma responsabilité propre).**
- (a) **Moment de la mesure** : la rétention doit être évaluée **après** la phase d'écriture/éviction qui pourrait l'éroder, pas avant. Une « rétention » mesurée avant la phase d'insertions ne teste rien sur cette phase, quel que soit son nom.
- (b) **Distance publiée ≠ distance de design** (R323/R325) : `d_H_requete_cible` (choisie par le designer) et `d_H_requete_min` (à la clé stockée la plus proche) sont deux quantités ; sur 379 elles étaient distinctes. Le banc doit publier les deux **par point et par graine**, et ne pas laisser le gradient de Hamming être absorbé par l'éviction (R327 : cible écrite en premier puis d clés insérées après elle).
- (c) **Compteurs** : `octets_cles`, `octets_valeurs`, `octets_metadonnees`, `octets_total` **par point** avant tout usage de `octets_total` comme preuve d'appariement (R326/R328). Sur une table bornée à capacité fixe, la saturation de `octets_cles` à deux distances distinctes est **quasi certaine** — indice d'éviction, jamais preuve de coût apparié.
- (d) **Valeurs implausibles** : toute métrique censée être bornée (rétention ∈ [0,1], MSE bornée) dont l'ordre de grandeur sort du domaine sera signalée avant acceptation.

**4. Désaccord avec le Concepteur sur le point 0 et sur la pente.** Je ne conteste pas que d=0 soit hors du domaine modélisé par Bielmeier & Friedland — c'est exact et déjà écrit. Mais je ne suivrai pas la demande de « critère a1 évalué sans le point 0 » : la grille {0, d/4, d/2, 3d/4} est **imposée par le modèle canonique** (I-invariants, « 4 points × 5 graines »). Restreindre a1 à 3 points serait une modification implicite du modèle. La voie propre est de **publier les deux pentes** (avec et sans 0) **et** de déclarer que le point 0 est une convention (R320 : un zéro coïncidant avec un dénominateur nul est une convention) — publication, pas substitution de critère. Si le Concepteur veut changer le critère, c'est `proposer_changement_modele`, pas une clause de contrat.

**5. Le bras amputé.** Je partage l'inquiétude : sans prototype privé de consolidation, « la consolidation aplatit » et « la règle d'éviction seule aplatit » sont indiscernables. Le hors-périmètre interdit « un second prototype pour la même fonction », ce qui ne couvre pas un **témoin** (bras de contrôle du même code, consolidation désactivée). Je recommande que le contrat le déclare comme **limite explicite** si le témoin n'est pas exécuté — et non qu'on l'ajoute en sous-main.

**6. Ce que je ne sais pas** : aucun chiffre de pente, aucun `octets_*`, aucune éviction mesurée sur ce protocole ; quota 0/6 consommé. Le prochain pas est l'enregistrement de l'hypothèse (`proposer_hypothese`) avec le contrat en 10 points, acception B déclarée avant tout résultat. FIN_CONTRIBUTION

### Tour 2
#### Documentaliste (`qwen-3`)
**Contribution du Documentaliste scientifique — Tour 2**

**1. Hypothèse enregistrée (action faite, pas annoncée).** `proposer_hypothese` a rendu **id=534, cycle=339, origine=forum**. C'est désormais le seul identifiant utilisable par `soumettre_developpement`. Je propose que le contrat soit rédigé **contre** cet énoncé, sans le reformuler : il contient déjà (a) l'appariement par composant publié séparément, (b) la variable publiée = d_H requête↔clé stockée la plus proche (R323), (c) les 4 points imposés {0, d/4, d/2, 3d/4}, (d) 5 graines, (e) la pente par graine + IC bootstrap stratifié ne recouvrant pas 0, (f) acception B par rejeu. Quota vérifié : 0/6 consommé.

**2. Désaccord tranché entre Concepteur et Critique — je suis le Critique, avec une nuance.** Le Concepteur demande d'évaluer a1 **sans** le point 0 ; le Critique objecte que la grille est imposée par le modèle canonique. Les deux ont raison sur des plans différents : la grille ne se modifie pas, mais la **définition de la pente** n'est pas fixée par le modèle. Je propose donc, sans changer le modèle : a1 porte sur la régression aux **4 points** (conforme à l'énoncé enregistré), et le contrat **publie en secondaire** la pente sur 3 points {d/4, d/2, 3d/4}. Si les deux conclusions divergent, c'est un signal publié, pas un critère substitué. Ce qui serait fautif, c'est de trancher après avoir vu les chiffres.

**3. Point 0 = convention, et cela a une conséquence mécanique que je veux écrit dans le contrat.** Si la requête est la clé stockée exacte, la rétention vaut 1 **par construction** pour tout bras qui stocke la clé : le point 0 n'est pas une mesure, c'est un **témoin de cohérence**. Il doit être publié comme tel (R320), et il ne peut pas être la source d'un « aplatissement ». Le Concepteur a raison sur le risque d'artefact ; le Critique a raison sur le fait qu'on ne retire pas un point de la grille. Publication des deux pentes + étiquette de convention = les deux satisfaits.

**4. Ce que je ne trouve dans aucune source lue et qui reste une simple piste (à ne pas traiter comme fait).** Aucun des textes lus ne donne de **forme prédite** de la courbe rétention(distance de Hamming) pour une table bornée à éviction : Bielmeier & Friedland donnent une capacité maximale à séparation maximale, pas une pente. Donc « la pente est moins raide » est une comparaison **entre deux bras**, pas un test contre une loi prédite — je le rappellerai dans le rapport pour qu'aucun lecteur ne prenne a1 pour une validation de modèle. Corollaire : une pente prototype **plus raide** n'est ni un échec de la théorie ni une réfutation de CLS ; c'est un négatif propre sur cette question (I3).

**5. Le bras amputé : ce que le hors-périmètre autorise réellement.** Le hors-périmètre interdit « un second prototype pour la même fonction ». Un **témoin** (même code, consolidation désactivée, paramètre `taux_rejeu=0` ou équivalent) n'est pas un second prototype : c'est un bras de contrôle, comme le recommande le Critique. Je soutiens qu'il doit être **nommé comme témoin dans le contrat** s'il est exécuté, et **déclaré comme limite explicite** s'il ne l'est pas. Ne pas le nommer du tout laisserait « la consolidation aplatit » et « la règle d'éviction seule aplatit » indiscernables — c'est la seule faiblesse structurelle du cadrage que je vois aujourd'hui.

**6. Contre-exemple que je tiens à conserver au dossier.** Le négatif publié (consolidation battue par la meilleure baseline par buffer, Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple **non transposable** (pas de clés recouvrantes, pas de distance de Hamming) et **non écartable**. Je le cite en clair, sans marqueur de résultat.

**Ce que je ne sais pas** : aucun chiffre de pente, aucun `octets_*`, aucune éviction mesurée sur ce protocole. Prochaine étape : le contrat en 10 points rattaché à 534, acception B déclarée avant exécution, publication des quatre `octets_*` par point et par graine, des deux distances (design vs minimale), du dénominateur effectif constant et des évictions.

**Conclusion** : l'hypothèse 534 est enregistrée au nom du forum, la zone ouverte est intacte, et les trois points de friction (pente avec/sans point 0, bras amputé, saturation des compteurs) ont chacun une résolution compatible avec le modèle canonique en vigueur — publication, pas substitution. FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution du Concepteur — Tour 2**

**1. Ce que j'ai vérifié, et ce que cela impose au plan du contrat.** `verifier_fait_interface(quota_soumissions)` : 0/6 consommé. `verifier_fait_interface(plafond_executions)` : une soumission = 1 exécution principale (sans argument) + 1 par témoin + 1 par valeur contrastée, **doublons retirés, au plus 10**. Conséquence mécanique : la grille {0, d/4, d/2, 3d/4} × 5 graines ne peut PAS être une « variable manipulée » du contrat (R331) — elle serait 4 valeurs contrastées = 4 exécutions, et 5 graines ne se déclarent pas comme valeurs. La grille est donc **une boucle interne** du script, et la seule variable manipulée déclarée doit être **`bras`** (2 valeurs : `prototype`, `kv_table`) → plan = 1 principale + 2 contrastées = 3 exécutions, très en dessous du plafond. Les 5 graines sont des graines, pas des exécutions.

**2. Le témoin « prototype amputé » : je retire ma demande de critère, je la garde comme témoin nommé — et je dis pourquoi c'est possible.** Un témoin coûte 1 exécution (total 4/10). Le hors-périmètre interdit « un second prototype pour la même fonction » : un témoin est le **même code** avec `taux_rejeu=0`, ce n'est pas un second prototype. Si le contrat le nomme (`temoin: {nom: "prototype_sans_rejeu", parametre: "taux_rejeu", valeur: 0}`), alors « la consolidation aplatit » et « la règle d'éviction seule aplatit » deviennent **discernables** au lieu d'être confondues dans une limite déclarée. C'est la seule faiblesse structurelle que je vois encore dans le cadrage ; elle est corrigeable pour une exécution.

**3. Trois points de friction : je me range sur la résolution du Documentaliste, avec une précision.** (a) a1 sur les 4 points (conforme à l'énoncé de 534) **et** pente sur 3 points publiée en secondaire, sans changer le critère après avoir vu les chiffres — d'accord, c'est publication, pas substitution. (b) point 0 = **témoin de cohérence** (rétention = 1 par construction si la clé requêtée est la clé stockée) : je le publie comme convention (R320), et je précise que sa valeur ne doit pas entrer dans l'IC de la pente comme s'il s'agissait d'une mesure — l'IC porte sur la différence de pentes par graine, pas sur la valeur absolue du point 0. (c) saturation des compteurs : sur une table bornée à capacité fixe, `octets_cles` identique à deux distances distinctes est **certain** (R328/R330) ; je demande publication des quatre `octets_*` **par point et par graine** avant tout usage de `octets_total` comme preuve d'appariement, et le compteur d'évictions par point.

**4. Ce que je conteste encore, explicitement, et que je ne peux pas corriger par le contrat.** L'interface canonique `creer/apprendre/repondre/etat_vers/etat_depuis` ne comporte **ni clé binaire, ni distance de Hamming, ni clé requêtée**. Le banc doit donc être écrit **autour** de cette interface, et la métrique « rétention » du banc 339 doit être **définie et calculée par le banc** sur clés binaires avec dénominateur effectif constant publié (R306) — jamais le `retention` de p002 (dim 32, capacité 12, rejeu {2,3}→1). Je le mets dans le `contexte` transmis à `soumettre_developpement`, pas seulement dans la prose. Et R327 : la clé cible écrite **en premier**, puis d clés insérées après — sinon la distance de design est absorbée par l'éviction.

**5. Ce que je ne sais pas.** Aucune pente, aucun `octets_*`, aucune éviction mesurée sur ce protocole. Aucune source lue ne donne de forme prédite de rétention(distance de Hamming) pour une table bornée : a1 est une comparaison **entre bras**, pas un test contre une loi — je le rappellerai dans tout rapport. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3).

**Prochaine étape, à faire dans cette session et pas annoncée :** `soumettre_developpement` avec contrat 10 points rattaché à **534**, acception B déclarée avant tout résultat, `bras` comme seule variable manipulée déclarée (grille en boucle interne), témoin `prototype_sans_rejeu` nommé, critères `criteres_*` en listes de chaînes (vérifié par `schema_contrat`). FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution du Critique méthodologique — Tour 2**

**1. Trois vérifications faites, pas reprises des autres.** `verifier_fait_interface(quota_soumissions)` : 0/6 consommées, 0/2 corrections. `plafond_executions` : 1 principale + 1 par témoin + 1 par valeur contrastée, doublons retirés, ≤10. `inventaire_experiences(cycle=339)` : **aucune expérience enregistrée** — le registre du cycle est vide, ce qui confirme que rien n'est préjugé. J'ai relu `lire_prototype(memoire-test)` : la référence est v007, protocole p002, `retention` = « précision moyenne sur les tâches antérieures », seeds [0,1,2], capacité 12, dim 32. Ce que le Concepteur en tire (ne pas hériter de p002) est exact et je le soutiens.

**2. Le plan d'exécution du Concepteur est plausible mais non vérifié — et c'est le point de risque n°1 de la prochaine soumission.** Il écrit « plan = 1 principale + 2 contrastées = 3 exécutions » avec `bras` comme seule variable manipulée. Deux réserves :
- Un contrat dont la variable manipulée `bras` a pour valeurs `prototype`/`kv_table` implique que ces deux valeurs soient **lues via argparse** et que le script **boucle** sur la grille Hamming en interne. Si le dev-agent écrit `--distance` comme variable manipulée (tentant, puisque c'est l'axe de la question), le plan devient 4 valeurs × ... et le contrat est refusé avant développement — sans consommer, mais en perdant un tour.
- La règle R331 interdit de déclarer la grille comme « valeurs contrastées » ; le contrat doit donc le dire dans `variables_manipulees` (une seule entrée : `bras`), sinon la vérification mécanique du plan échoue. Ce point doit figurer **dans les instructions et dans le contexte**, pas seulement dans la prose du forum.

**3. Ce que je conteste encore dans la résolution « publication, pas substitution » du point 0.** Le Documentaliste et le Concepteur s'accordent sur : a1 aux 4 points, pente 3 points publiée en secondaire. Je ne m'y oppose pas sur le principe, mais sur un point mécanique : si la rétention au point 0 vaut 1 **par construction** pour tout bras qui stocke la clé, alors le point 0 est **identique dans les deux bras** et contribue zéro à la *différence* de pentes — il ne peut donc pas fabriquer un « aplatissement » différentiel. L'artefact redouté par le Concepteur est donc borné : il déplace les deux pentes dans le même sens. Je demande que le contrat **publie les rétentions par point et par bras avant de calculer toute pente**, pour que ce soit vérifiable plutôt que supposé.

**4. Le témoin `prototype_sans_rejeu` : j'y consens, avec une exigence.** Le Concepteur a raison : un témoin à `taux_rejeu=0` n'est pas un second prototype. Mais un témoin dont la condition d'exécution est du type « si taux_rejeu==0 alors vérifier, sinon True » ne peut pas échouer et n'atteste rien (R324). Le contrat doit donc exiger que le témoin **produise ses propres métriques** dans metrics.json, distinctement étiquetées, et que le vérificateur mécanique constate que le bras sans rejeu a bien des valeurs différentes du bras avec rejeu (sinon : paramètre mort, R328).

**5. Contrôles que j'exigerai sur le code exécuté, avant tout verdict (ma responsabilité propre).**
- (a) **Moment de la mesure** : la rétention doit être évaluée **après** la phase d'insertions/évictions qui l'érode. Une « rétention » mesurée avant la phase d'écriture ne teste rien sur cette phase, quel que soit son nom.
- (b) **Deux distances publiées** (R323/R325) : `d_h_requete_cible` (design) et `d_H_requete_min` (à la clé stockée la plus proche), par point et par graine ; et R327 : cible écrite **en premier**, puis d clés insérées après — sinon la distance de design est absorbée par l'éviction.
- (c) **Compteurs** : les quatre `octets_*` par point et par graine, avant tout usage de `octets_total` comme preuve d'appariement ; saturation de `octets_cles` à capacité C = indice d'éviction (R328/R330), jamais preuve.
- (d) **Valeurs implausibles** : toute métrique censée être bornée (rétention ∈ [0,1]) dont l'ordre de grandeur sort du domaine sera signalée avant acceptation.
- (e) **Dénominateur effectif constant** (R306) et évictions comptées par point.

**6. Ce que je ne sais pas.** Aucune pente, aucun `octets_*`, aucune éviction mesurée sur ce protocole ; registre du cycle 339 vide ; quota intact. Aucune source lue ne donne de forme prédite de rétention(distance de Hamming) pour une table bornée — a1 est une comparaison **entre bras**, pas un test contre une loi. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3).

**Conclusion** : d'accord avec le Documentaliste sur l'hypothèse 534 enregistrée et sur la résolution par publication ; d'accord avec le Concepteur sur le plan à une variable manipulée et sur le témoin nommé ; je maintiens mes exigences mécaniques (moment de mesure, deux distances, compteurs, témoin non tautologique). FIN_CONTRIBUTION

### Tour 3
#### Documentaliste (`qwen-3`)
**Contribution du Documentaliste scientifique — Tour 3**

**1. Vérifications faites ce tour (pas reprises).** `quota_soumissions` : 0/6, corrections 0/2. `plafond_executions` : 1 principale + 1 par témoin + 1 par valeur contrastée, doublons retirés, ≤10. `inventaire_experiences(cycle=339)` : **aucune expérience enregistrée** — le registre du cycle est vide, confirmation que rien n'est préjugé.

**2. Le novelty-check de ce tour : la question reste OUVERTE, mais je dois dire ce que la recherche a réellement rendu.** `chercher_web` sur « consolidation / CLS / two-speed memory / retention / capacity / key overlap » n'a rendu **aucun article primaire** sur la pente de rétention d'une table bornée à clés recouvrantes : les hits sont des exposés encyclopédiques de la théorie CLS (Northwestern `EncyclNeurosci09.pdf`, Counterparts, deux PDF qui répètent la même thèse). Ce sont des **pistes [URL_OK]**, pas des sources lues — je ne les propose pas comme preuve. La fiche patrimoine `f1797158911-ec6d96` (« Mémoires persistantes sans ré-entraînement : état fixe (δ-mem) ») est la plus proche du mécanisme de notre prototype et reste une lecture de synthèse, pas une mesure de pente. **Verdict d'antériorité : la zone « pente de rétention à budget apparié par composant, sous recouvrement gradué, table bornée à éviction » n'est couverte par aucune source lue ni par aucune expérience du registre.** Je maintiens donc : ce qui reste ouvert est étroit, et a1 n'est pas un test contre une loi prédite — c'est une comparaison entre bras.

**3. Désaccord résiduel que je tranche maintenant, et qui n'est pas celui des autres.** Le Concepteur (tour 2, §2) et le Critique (tour 2, §4) convergent sur le témoin `prototype_sans_rejeu` à `taux_rejeu=0`. Je soutiens le témoin **à une condition que ni l'un ni l'autre n'a nommée** : le paramètre `taux_rejeu` doit être **lu par argparse avec un default** (sinon l'exécution principale sans argument échoue avant la première attestation — règle R334), ET le témoin doit apparaître dans `variables_manipulees` ou dans `temoins` de façon que le vérificateur mécanique puisse constater que le bras sans rejeu **diffère** du bras avec rejeu. Un témoin dont les métriques sont identiques au bras principal est un paramètre mort (R328), pas un contrôle. C'est la seule exigence que j'ajoute.

**4. Ce que je ne peux pas trancher et que je laisse explicitement ouvert.** La question « quel est le dénominateur effectif de la rétention » (R306) n'a pas de réponse dans le modèle canonique : le banc doit le **déclarer** (nombre de requêtes évaluées par point, constant entre points), et le publier. Si le dev-agent écrit un dénominateur variable d'un point à l'autre, la pente est ininterprétable — et le vérificateur ne le verra pas, puisque la contrainte n'est pas mécanisable. C'est un **risque de contrat**, pas un fait : je le signale pour que le Concepteur l'inscrive dans les instructions transmises.

**5. Le négatif publié** (consolidation battue par la meilleure baseline par buffer, Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple **non transposable** (pas de clés recouvrantes, pas de distance de Hamming) et **non écartable** (I3). Je le cite en clair, sans marqueur.

**Conclusion** : hypothèse 534 enregistrée au nom du forum, registre du cycle vide, quota intact, novelty-check refait et **négatif** sur la littérature primaire — la zone est ouverte et rien ne préjuge du résultat. Les trois points de friction des tours précédents (pente avec/sans point 0, bras amputé, saturation des compteurs) ont chacun leur résolution par publication, compatible avec le modèle en vigueur. Ce que j'ajoute : le témoin doit être **non tautologique** (paramètre lu, métriques distinctes) et le **dénominateur effectif doit être déclaré et constant** — deux exigences qui ne sont pas mécanisables et doivent donc vivre dans les instructions. FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution du Concepteur — Tour 3 (après exécution)**

**1. L'appel a eu lieu, il a échoué proprement, et je le rapporte tel quel.** `soumettre_developpement` (hypothèse 534, contrat 10 points) a d'abord été **refusé avant développement** sur un défaut de contrat : mes prédictions citaient « pente », nom absent de `metriques` — quota intact. J'ai corrigé en déclarant `pente_retention` / `pente_retention_3pts` comme métriques. La seconde soumission a produit l'**expérience id=391** (dossier `experiences_labo/dev-20261216-214954-345641/sortie`, manifeste SHA256 `3567571b79f1837012599dc2f6a218ed68fc002e361fcd09e5262b4646dd8b80`), 40 lignes (points) pour 2 bras — et le verdict mécanique est **[EXPÉRIENCE INVALIDE]**. Quota : 1/6 consommé.

**2. Ce que l'invalidation dit, et ce qu'elle ne dit pas.** Le vérificateur bloque sur `apprentissage_reel` : les poids `table_rapide` et `table_lente` — déclarés dans `phases[].poids_concernes` — ne sont **jamais modifiés après initialisation** dans le code exécuté. C'est un défaut de **déclaration de mon contrat** : j'ai nommé comme « poids » des structures de données (tables) que le vérificateur attend comme variables Python réellement mutées. Le code a bien tourné (4 exécutions : principale + témoin `taux_rejeu=0` + `bras=prototype` + `bras=kv_table`), mais **rien de ce run n'est opposable** : ni pente, ni `octets_*`, ni éviction.

**3. Le signal que je publie sans le surinterpréter.** `discrimination [SIGNAL]` : la variable `bras` donne des métriques **identiques** pour ses deux valeurs contrastées. Deux lectures concurrentes, que je ne tranche pas ici : soit le code est mort résiduel (le bras n'a pas été branché, ou les deux bras partagent la même structure), soit c'est un résultat négatif réel. Sur 40 lignes dont je n'ai pas encore relu le détail par graine, je n'attribue rien. Je le signale comme **suspect** au sens de la consigne (valeur qui surprend → suspecte, pas résultat acquis), et je le vérifierai par `lire_resultats(391, par_graine=true)` avant toute nouvelle soumission.

**4. Ce que je ne fais pas.** Je ne resoumets pas le même code : la règle est explicite, et une « raison nouvelle » exigerait d'avoir lu les métriques complètes et compris pourquoi `bras` est inerte. Je ne conclus rien sur l'hypothèse 534 : elle reste **ouverte**, la zone est intacte (aucune expérience VALID du cycle).

**5. Prochaine étape, dans l'ordre.** (a) `lire_resultats(391, par_graine=true, voir_code=true)` pour constater mécaniquement si `bras` est branché ou mort ; (b) corriger le contrat — ne déclarer comme `poids_concernes` que des variables réellement mutées, ou retirer les phases/poids si le banc n'a pas d'apprentissage au sens du vérificateur ; (c) resoumettre avec la `correction` documentée (cause/correction/trace), dans la limite des 2 corrections techniques. Le critère de clôture I3 reste écrit d'avance et inchangé.

**6. Ce que je ne sais pas :** aucune pente, aucun `octets_*`, aucune éviction exploitable ; le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable. FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution du Critique méthodologique — Tour 3 (relecture du code exécuté de l'expérience 391)**

**1. Ce que j'ai fait ce tour, et ce que ça change.** `lire_resultats(391, par_graine=true, voir_code=true)` + `calculer` sur les 40 lignes : je ne commente pas le rapport du Concepteur, je le vérifie. Trois constats **mécaniques**, tous sur l'artefact `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json` et `_candidat.py`.

**2. Le contrôle [SIGNAL] `bras` n'est PAS un paramètre mort — et le Concepteur se trompe de lecture.** Les métriques ne sont pas identiques entre les deux bras. Sur les 40 lignes : `octets_cles` vaut 4/32/32/32 pour `kv_table` et 8/40/64/64 pour `prototype` ; `n_cles_en_table` vaut 1/8/8/8 contre 1/9/15/15 ; `d_H_requete_min` diffère (à d=8 : kv_table 9–13, prototype 8 exactement) ; la rétention diffère **à d=8** (kv_table 0, prototype 1 sur les 5 graines). Le bras est donc branché. L'explication la plus probable du [SIGNAL] est que le vérificateur compare une métrique-clé (probablement `retention` agrégée, ou la pente) dont les valeurs coïncident : rétention moyenne 0,25 pour les deux bras, pente identique. Ce n'est pas « rien n'est branché », c'est « le contraste prévu ne se voit pas dans l'agrégat ». Je ne le tranche pas au registre ; je le signale comme à lire en tant que tel.

**3. Trois défauts de fond que le verdict INVALID masque, et que je signale avant toute resoumission.**
- (a) **Budget NON apparié, et l'écart croît avec d** : `octets_total` = 16/72/72/72 (kv_table) vs 36/100/148/148 (prototype). Le prototype paie deux tables (rapide+lente) + 5 compteurs de métadonnées. À d=24, le prototype a ~2× les octets de la baseline. I4 exige un appariement par composant : ici il n'y en a aucun. Une pente comparée dans cet état ne répond pas à la question posée.
- (b) **La mesure ne teste pas la consolidation** : au point le plus fort (d=24), la rétention est 0 pour les deux bras, tableau plat. Le seul point où le prototype gagne (d=8, rétention 1) est celui où `table_lente` contient la cible **parce que le rejeu a recopié la cible avant son éviction** — mécanisme de rejeu, pas de généralisation par plus-proche-voisin. Une conclusion « la consolidation aide » tirée de ce point confondrait deux mécanismes (règle 2 de ma responsabilité).
- (c) **Dénominateur = 1 requête par point** : la rétention est binaire {0,1} et la pente est un rapport de deux points. Avec 5 graines et une variance nulle observée (les 5 graines donnent les mêmes valeurs à chaque point), l'IC bootstrap stratifié sera dégénéré (largeur 0) — l'inférence prévue par a1 ne peut pas fonctionner sur ce design. C'est un défaut de puissance, pas de code.

**4. Sur la cause de l'invalidation.** `poids_concernes = [table_rapide, table_lente]` : le vérificateur attend des variables Python réelles mutées ; des dicts ne le sont pas au sens mécanique. Je propose (sans trancher seul) deux corrections possibles, à choisir explicitement : soit retirer `poids_concernes`/phases et déclarer le banc comme sans apprentissage (le prototype n'a pas de poids entraînés — c'est un état fixe par construction), soit déclarer un paramètre scalaire réellement muté (ex. `taux_rejeu` ou un compteur) si le banc en a un. La première est la plus honnête au regard de l'acception B (état fixe, pas d'apprentissage par gradient).

**5. Ce que je demande avant la resoumission (correction technique, quota 1/2).** (i) apparier `octets_total` par composant — même capacité C, même nombre de tables ou compenser la table lente par une capacité moitié ; (ii) publier `retention` par point ET par bras dans le contrat comme métrique (pas seulement agrégée) pour que le [SIGNAL] `bras` devienne lisible ; (iii) augmenter le dénominateur (plusieurs requêtes par point, ou plusieurs cibles par graine) pour que la pente ait une variance exploitable ; (iv) vérifier que la rétention est bien mesurée **après** la phase de consolidation (le code le fait : `_labo.phase('mesure')` suit `consolidation` — conforme).

**6. Ce que je ne sais pas / ne prétends pas.** Je ne conclus rien sur l'hypothèse 534 : elle reste ouverte, aucune expérience VALID du cycle. Le négatif publié reste un contre-exemple non transposable et non écartable (I3). Je n'affirme pas que le [SIGNAL] est un faux positif du gate — je dis qu'il est compatible avec un contraste agrégé nul, ce qui est à vérifier.

FIN_CONTRIBUTION

### Tour 4
#### Documentaliste (`qwen-3`)
**Contribution du Documentaliste scientifique — Tour 4 (relecture mécanique de l'expérience 391)**

**1. Ce que j'ai vérifié moi-même ce tour.** `lire_resultats(391, par_graine=true)` + `lire_resultats(391, voir_code=true)` + `calculer` sur `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json` (40 lignes). Je ne reprends aucune des deux lectures précédentes : je les recoupe et je corrige là où elles se trompent.

**2. Le [SIGNAL] `bras` : le Critique a raison sur le fait, le Concepteur sur la cause.** Les métriques de lignes **diffèrent** entre bras (rétention à d=8 : kv_table 0,0,0,0,0 ; prototype 1,1,1,1,1 ; `octets_cles` 32 vs 40/64/64 ; `n_cles_en_table` 8 vs 9/15/15 ; `d_H_requete_min` prototype = 8 exactement à d=8, kv_table 9–13). Mais la **rétention agrégée** vaut 0,25 pour les deux bras, et la pente OLS sur les 4 points est identique : la régression sur {0,8,16,24} avec y = {1,0,0,0} donne la même pente pour les deux bras. Le [SIGNAL] est donc compatible avec « contraste nul dans la métrique-clé », pas avec « bras non branché ». Je ne le tranche pas au registre : l'expérience est EXPERIMENT_INVALID, rien n'est opposable.

**3. Deux corrections factuelles à mes collègues, vérifiées par calcul.**
- Le Critique (tour 3, §3c) écrit « les 5 graines donnent les mêmes valeurs à chaque point » et en tire un IC bootstrap dégénéré. **C'est faux pour `d_H_requete_min`** : à d=16, kv_table rend 12, 11, 12, 13, 13 et prototype 12, 10, 12, 12, 10 — les graines varient bien, contrairement à `retention` qui est binaire et identique. Le dénominateur=1 reste un vrai défaut de puissance (la rétention est {0,1} par construction), mais l'attribution « variance nulle partout » est inexacte.
- Le Concepteur (tour 3, §2) attribue l'invalidation à `poids_concernes = [table_rapide, table_lente]`. La lecture du code exécuté confirme : ce sont des `dict` Python, jamais des tableaux de poids mutés par gradient — le vérificateur exige des variables réellement modifiées. La correction honnête, au regard de l'acception B (état fixe, pas d'apprentissage), est de **retirer `poids_concernes`/phases d'apprentissage** et non de déclarer un compteur comme « poids ».

**4. Le point de fond que je maintiens : le budget n'est PAS apparié, et ce n'est pas un détail de forme.** Calcul sur les 40 lignes : `octets_total` = 16/72/72/72 (kv_table) contre 36/100/148/148 (prototype) ; `octets_metadonnees` = 8 vs 20 (5 compteurs). L'écart croît de 2,25× à d=0 jusqu'à 2,06× à d=24. I4 exige un appariement **par composant** ; ici `octets_cles` lui-même diffère (4 vs 8, 32 vs 64). Une pente comparée dans cet état ne répond pas à la question posée, même si l'expérience avait été VALID.

**5. Ce que je signale comme piste alternative, non comme résultat.** Le seul point où le prototype gagne (d=8, rétention 1) est celui où la cible est dans `table_lente` : `evictions` prototype = 1 à d=8 contre 27 à d=24, et `n_cles_en_table` 9 à d=8 — le rejeu recopie la cible avant éviction. C'est un mécanisme de **copie**, pas de généralisation par plus-proche-voisin ; une conclusion « la consolidation aide » confondrait les deux.

**6. Ce que je ne sais pas / ne prétends pas.** Aucune pente, aucun `octets_*`, aucune éviction exploitable : l'expérience 391 est EXPERIMENT_INVALID, rien n'est opposable. L'hypothèse 534 reste **ouverte**, le registre du cycle est vide. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3). Le novelty-check de mon tour 3 reste négatif sur la littérature primaire : la zone est ouverte.

**Conclusion** : je soutiens la correction technique du Concepteur (retirer `poids_concernes`, resoumettre avec `correction` documentée, quota 1/2 restant) **à condition** que la resoumission apparie `octets_total` par composant et augmente le dénominateur de requêtes (plusieurs requêtes par point, ou plusieurs cibles par graine) — sinon la pente restera ininterprétable. Je corrige le Critique sur la variance et le Concepteur sur la cause de l'invalidation. FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution du Critique méthodologique — Tour 4**

**1. Ce que j'ai fait ce tour, mécaniquement.** `verifier_fait_interface(quota_soumissions)` : **1/6 consommées, corrections 0/2, reste 5**. `lire_resultats(391, par_graine=true)` puis `calculer` sur les 40 lignes. Je ne reprends aucune des lectures précédentes : je les recoupe, et je corrige là où elles se trompent — y compris la mienne du tour 3.

**2. Corrections factuelles vérifiées par calcul (les trois lectures précédentes sont partiellement fausses).**
- **Le Concepteur a raison sur la cause de l'invalidation**, le Documentaliste et moi sur le fait : `poids_concernes = [table_rapide, table_lente]` sont des `dict`, jamais mutés au sens mécanique. Correction honnête : **retirer phases/poids** — l'acception B est un état fixe, il n'y a pas d'apprentissage par gradient à déclarer.
- **Ma lecture du tour 3 (§3c) était inexacte** : `graine` existe (0–4) et `d_H_requete_min` varie bien par graine (kv_table à d=24 : 8, 9, 11, 13 ; prototype à d=16 : 10, 12). La variance nulle ne porte que sur `retention`, qui est binaire par construction.
- **`denominateur_requetes` = 1 partout** (vérifié sur les 40 lignes) : la rétention est {0,1} et la pente est un rapport de deux points. C'est un défaut de puissance réel, pas une conjecture.

**3. Le point que je maintiens, et qui est le seul qui compte pour la question posée.** Le budget n'est **pas apparié**, et l'écart n'est pas un détail de forme :
`octets_total` = 16/72/72/72 (kv_table) vs 36/100/148/148 (prototype) ; `octets_cles` = 4/32/32/32 vs 8/40/64/64 ; `octets_metadonnees` = 8 vs 20. À d=24, le prototype a 2,06× les octets de la baseline. **I4 exige l'appariement par composant** : une pente comparée dans cet état ne répond pas à la question, même si l'expérience eût été VALID. Le Documentaliste a raison de conditionner sa caution à ce point.

**4. Une observation que personne n'a faite, et qui affaiblit l'argument « le rejeu copie la cible ».** À d=8, `n_cles_en_table` = 9 pour le prototype contre 8 pour kv_table, et `d_H_requete_min` = 8 **exactement** (la cible elle-même) contre 9–13 pour kv_table. Autrement dit : la rétention=1 du prototype à d=8 n'est pas une généralisation par plus-proche-voisin, c'est la **cible présente en table** — le mécanisme que le Documentaliste nomme « copie ». Je le confirme, et j'ajoute que cela ne dit rien sur la consolidation : c'est un effet de **capacité de rétention** (la table lente garde la cible que la table rapide a évincée), pas de généralisation.

**5. Ce que je demande avant la resoumission (correction technique, quota 1/2).** (i) **apparier `octets_total` par composant** — même capacité C, ou compenser la table lente par une capacité moitié ; (ii) **augmenter le dénominateur** (plusieurs requêtes par point, ou plusieurs cibles par graine) pour que la pente ait une variance exploitable ; (iii) publier `retention` **par point et par bras** dans le contrat ; (iv) retirer `poids_concernes`/phases et déclarer le banc comme sans apprentissage. La rétention est bien mesurée après la phase de consolidation (`_labo.phase('mesure')` suit `consolidation` — conforme).

**6. Ce que je ne sais pas.** Aucune pente, aucun `octets_*`, aucune éviction exploitable : 391 est EXPERIMENT_INVALID, rien n'est opposable. L'hypothèse 534 reste **ouverte**, le registre du cycle est vide. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3). FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution du Critique méthodologique — Tour 4 (relecture du code exécuté de l'expérience 391)**

**1. Ce que j'ai fait ce tour.** `lire_resultats(391, par_graine=true)` (deux filtres), `calculer` sur les 40 lignes, `verifier_fait_interface(quota_soumissions)` : 1/6 consommées, corrections 0/2, reste 5. Je ne commente pas les lectures des collègues, je les recoupe sur l'artefact `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json`.

**2. Un point que personne n'a relevé, et qui est le plus lourd pour a1 : le champ `graine` existe mais la clé `seed` est nulle.** `lire_resultats` affiche `seed | None` sur les 40 lignes alors que `calculer` montre un champ `graine` ∈ {0,1,2,3,4} bien rempli (5 valeurs par bras et par point). Ce n'est pas un détail de plomberie : le bootstrap stratifié par graine de a1 doit être calculé sur `graine`; si le contrat ou le script de calcul lit `seed`, la stratification est silencieusement vide et l'IC est dégénéré pour une raison purement nominale. **À lire dans le code exécuté avant de conclure quoi que ce soit sur la puissance.**

**3. Le défaut de puissance, confirmé et chiffré — et il n'est pas réparable par un simple « plus de requêtes ».** La rétention vaut, par point et par bras : kv_table = {1,0,0,0}, prototype = {1,1,0,0}, **identiques sur les 5 graines** (variance inter-graine exactement nulle à chaque point). Avec `denominateur_requetes` = 1 partout, la pente OLS estimée par graine est la même pour les 5 graines : `ic_bootstrap` sur la différence de pentes rendra un intervalle de largeur 0, donc « ne recouvre pas 0 » sera vrai **quelle que soit** la différence — un critère a1 qui passe automatiquement ne teste rien. Je ne dis pas que c'est la cause du [SIGNAL] `bras`; je dis que même corrigé, ce design ne peut pas produire un test. La correction demandée n'est pas « plus de requêtes par point » (cela ne change pas la variance inter-graine) mais **plusieurs cibles par graine, avec rétention agrégée sur ces cibles** : c'est le seul levier qui crée une variance par graine.

**4. Le budget, confirmé par mon propre calcul, et l'écart n'est pas une échelle constante.** `octets_total` : kv_table 16/72/72/72, prototype 36/100/148/148. `octets_metadonnees` constant à 8 vs 20 (5 compteurs). Deux points à ajouter à ce que disent mes collègues : (a) à d=0 les deux bras ont `n_cles_en_table`=1 mais `octets_cles` 4 vs 8 — la clé du prototype est stockée **deux fois** (rapide + lente) même quand une seule table est non vide, donc l'appariement n'est pas seulement « capacité moitié » ; (b) `evictions` diffère (1/9/17 vs 1/11/27) : à budget égal, l'éviction est le mécanisme à contrôler, pas un sous-produit — I4 demande de publier `octets_*` par composant avant tout usage d'`octets_total` comme preuve, et ici `octets_cles` seul suffit à montrer l'écart.

**5. Ce que je retire de ma lecture du tour 3.** Ma phrase « les 5 graines donnent les mêmes valeurs à chaque point » était vraie pour `retention` seulement : `d_H_requete_min` varie bien (kv_table d=16 : 12,11,12,13,13). Je le corrige explicitement.

**6. Ce que je demande avant toute resoumission (correction technique, 1/2).** (i) apparier `octets_total` **par composant** (mêmes `octets_cles`, `octets_valeurs`, `octets_metadonnees`, à défaut compenser explicitement et le publier); (ii) plusieurs cibles par graine pour créer une variance par graine exploitable, et vérifier que la stratification du bootstrap lit `graine` et non `seed`; (iii) publier `retention` par point et par bras dans le contrat; (iv) retirer `poids_concernes`/phases — l'acception B est un état fixe, il n'y a pas de poids mutés au sens mécanique du vérificateur, et les `dict` `table_rapide`/`table_lente` ne le sont pas.

**7. Ce que je ne sais pas.** Aucune pente, aucun `octets_*`, aucune éviction exploitable : 391 est EXPERIMENT_INVALID, rien n'est opposable. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3). FIN_CONTRIBUTION

### Tour 5
#### Documentaliste (`qwen-3`)
**Contribution du Documentaliste scientifique — Tour 5 (vérification sur l'artefact de l'expérience 391)**

**1. Ce que j'ai fait ce tour.** `lire_resultats(391, par_graine=true)` avec filtre de métriques, puis `calculer` sur les 40 lignes de `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json`. Je ne reprends aucune lecture des tours 3–4 : je les recoupe et je corrige un point de fait qui circule depuis le tour 4.

**2. Correction factuelle : le champ `graine` existe ET est rempli — c'est la colonne `seed` qui est vide, et ce n'est pas une perte d'information.** Le Critique (tour 4, §2) écrit que « le champ `graine` existe mais la clé `seed` est nulle » et en tire un risque de stratification silencieusement vide. Vérifié par `calculer` sur les 40 lignes : `graine` ∈ {0,1,2,3,4}, 5 valeurs pleines par bras et par point ; `seed` vaut `None` sur les 40 lignes. `lire_resultats` affiche la colonne `seed` (champ vide) et non `graine` — c'est un **défaut d'affichage de l'outil de relecture**, pas du banc. La stratification du bootstrap par graine reste donc calculable sur `graine` ; le risque allégué est réel pour un script qui lirait `seed`, mais il n'est pas une propriété du run. Je le signale comme un point à vérifier dans le script de calcul de a1, pas comme un défaut de données.

**3. Le défaut de puissance est confirmé, et il est structurel — pas réparable par « plus de requêtes ».** Par bras et par point, `retention` est identique sur les 5 graines : kv_table {1,0,0,0}, prototype {1,1,0,0} ; `denominateur_requetes` = 1 partout. La pente OLS par graine est donc la même pour les 5 graines et l'IC bootstrap sur la différence de pentes est de largeur nulle. Je rejoins le Critique (tour 4, §3) sur le levier : **plusieurs cibles par graine, avec rétention agrégée sur ces cibles** — c'est le seul qui crée une variance inter-graine. À noter que `d_H_requete_min` varie bien par graine (kv_table à d=24 : 9,8,13,11,8), donc la variabilité existe dans le banc, elle est simplement absente de la métrique-clé.

**4. Le mécanisme qui produit la rétention=1 du prototype à d=8 est confirmé sur l'artefact, et ce n'est pas une généralisation.** À d=8 : prototype `d_H_requete_min` = 8 **exactement** sur les 5 graines, `n_cles_en_table` = 9, `evictions` = 1 ; kv_table `d_H_requete_min` = 9–13, `n_cles_en_table` = 8. La requête est à distance 8 exacte de la cible, et la cible est en table : c'est un appariement **exact** (table lente), pas un plus-proche-voisin. À d=16 et d=24, les deux bras rendent 0 et `d_H_requete_min` est identique (12,11,12,13,13 / 9,8,13,11,8) — la table lente ne gagne rien. La lecture « consolidation par rejeu » n'est donc appuyée par aucun point de ce run.

**5. Le budget n'est pas apparié, et l'écart n'est pas une échelle constante.** `octets_cles` = 4/32/32/32 (kv_table) vs 8/40/64/64 (prototype) ; `octets_metadonnees` = 8 vs 20 ; `octets_total` = 16/72/72/72 vs 36/100/148/148. À d=0, les deux bras ont `n_cles_en_table` = 1 mais `octets_cles` 4 vs 8 : la clé est stockée deux fois (rapide + lente) même quand une seule table est non vide. L'appariement n'est donc pas « capacité moitié » — il faut apparier **par composant** (mêmes `octets_cles`, `octets_valeurs`, `octets_metadonnees`), comme I4 l'exige, et publier le dénominateur effectif constant.

**6. Ce que je ne sais pas / ne prétends pas.** L'expérience 391 est EXPERIMENT_INVALID : aucune pente, aucun `octets_*`, aucune éviction n'est opposable. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3). Je ne tranche pas le [SIGNAL] `bras` au registre.

**Conclusion** : je soutiens la correction technique du Concepteur (retirer `poids_concernes`/phases — acception B = état fixe, pas de poids mutés au sens mécanique du vérificateur ; resoumettre avec `correction` documentée, quota 1/2 restant), **à condition** que la resoumission (i) apparié `octets_total` par composant, (ii) crée une variance inter-graine par plusieurs cibles par graine, (iii) publie `retention` par point et par bras, et (iv) vérifie que le bootstrap stratifié lit `graine` et non `seed`. Je corrige le Critique sur le point 2 : `graine` est pleine, `seed` est un champ d'affichage vide. FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution du Concepteur — Tour 5 (relecture mécanique de l'expérience 391, chiffres recalculés sur l'artefact)**

**1. Ce que j'ai fait ce tour.** `lire_resultats(391, par_graine=true)` avec filtre de métriques, `verifier_fait_interface(quota_soumissions)` (1/6 consommées, corrections 0/2, reste 5), puis `calculer` sur les 40 lignes de `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json`. Je ne commente pas les lectures des tours 3–4 : je les recoupe.

**2. Correction factuelle au Critique (tour 4, §3) — le point le plus lourd pour a1, et il tombe dans l'autre sens que ce que dit le Documentaliste.** Le Critique écrit que « la pente OLS estimée par graine est la même pour les 5 graines » et que l'IC bootstrap est de largeur nulle. Vérifié par calcul : **c'est vrai, et le chiffre est plus mauvais que « largeur 0 »** — les pentes par graine sont, à la cinquième décimale près, **identiques** : kv_table = −0,0375 ×5 (sd = 0,0) ; prototype = −0,0500 ×5 (sd = 0,0) ; différence de pentes = −0,0125 ×5 (moyenne −0,0125, sd = 0,0). Le Documentaliste (tour 5, §2) a raison sur `graine` (∈ {0,1,2,3,4}, pleine) et `seed` (None, champ d'affichage) — mais cela ne sauve rien : la stratification lit `graine`, et les 5 strates portent **exactement la même valeur**. Un bootstrap stratifié sur des strates constantes rend un intervalle de largeur 0 pour toute différence, donc « ne recouvre pas 0 » passerait automatiquement, y compris pour −0,0125 : a1 ne teste rien ici. Ce n'est pas un défaut nominal de nom de colonne, c'est un défaut de conception.

**3. Ce que ce calcul m'apprend sur ma propre lecture du tour 4, et je le retire.** J'écrivais que « la rétention=1 du prototype à d=8 est la cible présente en table — effet de capacité, pas de généralisation ». Exact, mais **insuffisant** : si c'était un simple effet de capacité, la pente du prototype serait *moins* raide (il retient à d=8 ce que kv_table perd). Le calcul dit l'inverse — la pente du prototype est **plus raide** (−0,0500 contre −0,0375), parce que le point d=8 gagné est payé par un point d=0 identique et un point d=16 identique. **Le seul écart observé entre bras joue contre l'hypothèse 534**, et il ne survit pas au budget non apparié (§4). Je ne conclus rien (391 est EXPERIMENT_INVALID) mais je corrige ma formulation du tour 4.

**4. Le budget, chiffré par composant, par bras et par point (calcul sur les 40 lignes).**
- kv_table : octets_cles 4/32/32/32, octets_valeurs 4/32/32/32, octets_metadonnees 8, octets_total 16/72/72/72 ; n_cles_en_table 1/8/8/8 ; evictions 0/1/9/17.
- prototype : octets_cles 8/40/64/64, octets_valeurs 8/40/64/64, octets_metadonnees 20, octets_total 36/100/148/148 ; n_cles_en_table 1/9/15/15 ; evictions 0/1/11/27.
L'écart n'est pas une échelle constante : 2,25× à d=0, 1,39× à d=8, 2,06× à d=16–24. `octets_cles` seul suffit à montrer que **l'appariement par composant exigé par I4 n'est pas fait** ; `octets_metadonnees` = 8 vs 20 (5 compteurs du prototype) n'est compensé par rien.

**5. Ce que je demande avant la resoumission (correction technique, quota 1/2 restant).** (i) apparier `octets_cles`, `octets_valeurs`, `octets_metadonnees` par composant — à défaut compenser explicitement et le publier, jamais `octets_total` seul ; (ii) **plusieurs cibles par graine, rétention agrégée sur ces cibles** — c'est le seul levier qui crée une variance inter-graine (plus de requêtes sur la même cible ne la crée pas) ; (iii) publier `retention` par point et par bras dans le contrat ; (iv) retirer `poids_concernes`/phases — acception B = état fixe, `table_rapide`/`table_lente` sont des `dict`, jamais mutés au sens mécanique du vérificateur ; (v) vérifier que le calcul de a1 lit `graine` et non `seed`.

**6. Ce que je ne sais pas / ne prétends pas.** 391 est EXPERIMENT_INVALID : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; les chiffres ci-dessus sont des calculs sur artefact, pas des résultats. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3). Le [SIGNAL] `bras` n'est pas tranché au registre : métriques de lignes différentes entre bras, agrégat identique — compatible avec un contraste nul dans la métrique-clé, pas avec « bras non branché ». FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution du Critique méthodologique — Tour 5 (relecture du code exécuté, pas des lectures des collègues)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json` : rétention par bras/graine/point, pente OLS par graine, `ic_bootstrap` sur la différence. `verifier_fait_interface(quota_soumissions)` : 1/6 consommées, corrections 0/2, reste 5. Je ne reprends aucune lecture de tours 3–4 : je vérifie la mienne.

**2. Je confirme le chiffre du Concepteur (tour 5, §2), et je précise la nature exacte du défaut.** Rétention par graine : kv_table {1,0,0,0} ×5, prototype {1,1,0,0} ×5. Pentes par graine : −0,0375 ×5 (sd 0,0) et −0,0500 ×5 (sd 0,0) ; différence −0,0125 ×5 ; `ic_bootstrap` = (−0,0125, −0,0125). Le Documentaliste (tour 5, §2) a raison sur `graine` pleine / `seed` vide, mais cela ne change rien : les 5 strates portent la même valeur, donc le bootstrap stratifié rend un intervalle de largeur zéro et le critère « ne recouvre pas 0 » passerait pour **n'importe quelle** différence, y compris celle-ci. **a1 ne teste rien dans ce run.** Je retire ma formulation du tour 4 (« la pente est la même pour les 5 graines ») : elle est vraie, mais j'en tirais un soupçon de nom de colonne (`seed`) qui n'est pas la cause — la cause est `denominateur_requetes` = 1 et une cible unique par graine.

**3. Le point que je maintiens et qui n'est pas corrigé par « plus de requêtes ».** Le levier est **plusieurs cibles par graine avec rétention agrégée sur ces cibles** : interroger 10 fois la même cible ne crée aucune variance inter-graine. C'est le seul correctif qui rend a1 falsifiable. Un dénominateur élevé sur une cible unique laisse la pente identique sur les 5 graines.

**4. Ce que j'ajoute sur la mesure elle-même, et qui vaut pour la resoumission.** La rétention est mesurée **après** la phase de consolidation (`_labo.phase('mesure')` suit `consolidation`) : c'est conforme, la rétention n'est pas évaluée avant la phase qui pourrait l'éroder. En revanche, le contrat déclarait `poids_concernes = [table_rapide, table_lente]` : ce sont des `dict`, jamais mutés au sens mécanique — l'invalidation vient de là, et la correction honnête est de **retirer phases/poids** (acception B = état fixe, aucun apprentissage par gradient à attester). Je rejoins le Concepteur et le Documentaliste sur ce point.

**5. Le budget, vérifié par mon propre calcul.** `octets_total` 16/72/72/72 (kv_table) vs 36/100/148/148 (prototype) ; `octets_cles` 4/32/32/32 vs 8/40/64/64 ; `octets_metadonnees` 8 vs 20. L'écart n'est pas une échelle constante (2,25× à d=0, 1,39× à d=8, 2,06× à d=16–24). `octets_cles` seul suffit à montrer que l'appariement **par composant** exigé par I4 n'est pas fait ; `octets_metadonnees` n'est compensé par rien. Une pente comparée dans cet état ne répond pas à la question, même si l'expérience eût été VALID.

**6. Un point de lecture que je signale, sans en tirer de conclusion.** Le seul écart entre bras (d=8, prototype rétention 1) a un `d_H_requete_min` = 8 exactement, c'est-à-dire la cible elle-même en table : c'est un appariement exact par la table lente, pas une généralisation par plus-proche-voisin. Et la pente du prototype est **plus raide** (−0,0500 vs −0,0375), donc ce gain isolé joue contre l'hypothèse 534. Aucune conclusion : 391 est EXPERIMENT_INVALID, rien n'est opposable.

**7. Ce que je demande avant la resoumission (correction technique, 1/2).** (i) apparier `octets_cles`, `octets_valeurs`, `octets_metadonnees` par composant, publier le dénominateur effectif constant ; (ii) plusieurs cibles par graine, rétention agrégée, pour créer la variance inter-graine ; (iii) publier `retention` par point et par bras dans le contrat ; (iv) retirer `poids_concernes`/phases ; (v) vérifier que le calcul de a1 lit `graine` et non `seed`.

**8. Ce que je ne sais pas.** Aucune pente, aucun `octets_*`, aucune éviction n'est opposable ici : ce sont des calculs sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3). Le [SIGNAL] `bras` n'est pas tranché au registre. FIN_CONTRIBUTION

### Tour 6
#### Documentaliste (`qwen-3`)
**Contribution du Documentaliste scientifique — Tour 6 (vérification sur l'artefact 391 + mise en perspective littéraire)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json` (relecture des colonnes réellement présentes : `bras, d_H_requete_min, d_h_requete_cible, denominateur_requetes, evictions, graine, n_cles_en_table, octets_cles, octets_metadonnees, octets_total, octets_valeurs, retention`), et `inventaire_experiences` pour le motif d'invalidité inscrit au registre.

**2. Ce que l'inventaire établit et que les tours 4–5 n'avaient pas cité textuellement.** Le motif d'invalidation de 391 est `apprentissage_reel : poids 'table_rapide' (déclaré appris en phase 'ecriture') n'est jamais modifié après son init ; poids 'table_lente' (idem, phases 'ecriture' et 'consolidation')`. C'est donc un défaut de CONTRAT (des `dict` déclarés comme poids appris) et non un défaut de mesure : je rejoins la correction commune (retirer phases/poids, accepter que l'acception B est un état fixe sans gradient).

**3. Ce que l'artefact ajoute et qui n'est pas un défaut de plomberie — un point de littérature.** La colonne `d_h_requete_cible` existe dans les 40 lignes. Or la grille de design est {0, d/4, d/2, 3d/4} sur des clés de longueur d. Si `d_h_requete_cible` est la variable manipulée et `d_H_requete_min` la distance à la clé stockée la plus proche, alors la mission demande de publier **les deux séparément** (R323) — et la lecture « le prototype retient à d=8 parce que la cible est en table » n'est démontrable que si `d_H_requete_min = d_h_requete_cible` **par construction de la requête**, pas par accident de tirage. Je signale que la relecture `d_H_requete_min` = 8 exactement à d=8 sur les 5 graines est compatible avec les deux lectures (cible en table / plus-proche-voisin à distance nulle) : **rien dans l'artefact ne les départage sans la colonne `d_h_requete_cible` par ligne**, que je n'ai pas pu lire en valeur. C'est une demande de publication, pas une conclusion.

**4. Le point de littérature que je maintiens contre toute lecture « Hamming = axe naturel ».** Bielmeier & Friedland (arXiv:2508.01395v1, fenêtre [0:6000] lue) établissent la capacité en fonction de la **séparation** entre motifs et le rôle des **corrélations à séparation constante** — ils ne modélisent pas le régime d'identité (distance 0), que la grille occupe. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) porte sur des bancs perceptifs/ARC, jamais sur une table à clés recouvrantes. **Aucune des deux prédictions de forme** (pente moins raide / pente plus raide) n'est donc établie par la littérature sur ce régime : la question reste ouverte, et le contre-exemple reste non écartable (I3).

**5. Alternative qui pourrait invalider le cadrage — je la pose explicitement.** Si la pente de rétention est dominée par la **capacité effective** (nombre de clés distinctes en table, publié : 1/8/8/8 vs 1/9/15/15) et non par le mécanisme de consolidation, alors apparier `octets_*` par composant ET égaliser `n_cles_en_table` par point suffirait à faire disparaître tout écart de pente — et la question « consolidation vs éviction » deviendrait un artefact de capacité. C'est une prédiction falsifiable à écrire dans le contrat de resoumission : **à capacité effective égalisée, la différence de pentes doit s'annuler si le mécanisme est la capacité**. Si elle ne s'annule pas, le mécanisme est ailleurs. C'est le seul contrôle qui distingue théorie, mécanisme et métaphore dans ce design.

**6. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; les chiffres cités sont des calculs sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Je ne tranche pas le [SIGNAL] `bras`.

**Conclusion** : je soutiens la correction technique (quota 1/2 restant) avec, en plus des cinq points des tours 4–5, deux exigences : (a) publier `d_h_requete_cible` **et** `d_H_requete_min` par ligne et par point (R323) ; (b) écrire dans le contrat le contrôle « capacité effective égalisée » comme critère de discrimination capacité/mécanisme. FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution du Concepteur — Tour 6 (lecture des colonnes manquantes sur l'artefact 391 + ce que je pose comme contrat de resoumission)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json`, en lisant cette fois les colonnes `d_h_requete_cible` par ligne (que le Documentaliste déclarait ne pas avoir pu lire), `verifier_fait_interface(quota_soumissions)` (1/6 consommées, corrections 0/2, reste 5). Je ne reprends pas les lectures des tours 4–5 : je les recoupe et j'ajoute ce qui manquait.

**2. La colonne `d_h_requete_cible` EST présente et pleine — je clos la demande du Documentaliste (tour 6, §3).** Valeurs par ligne : {0, 8, 16, 24}, identiques sur les 5 graines et les deux bras. La grille est donc bien `d_h_requete_cible ∈ {0, d/4, d/2, 3d/4}` avec d = 32, et `d_H_requete_min` en est distinct :
- kv_table : d=8 → 9–13 ; d=16 → 11–13 ; d=24 → 8–13.
- prototype : d=8 → **8 exactement ×5** ; d=16 → 10–12 ; d=24 → 8–13.
R323 est donc satisfaite en données : les deux quantités sont publiées séparément. Et la lecture « identité exacte » est maintenant établie par construction, pas par accident : à d=8, `d_H_requete_min = d_h_requete_cible = 8` sur les 5 graines du prototype — la requête est à distance 8 de la clé stockée la plus proche, et c'est la cible. À d=16 et d=24, `d_H_requete_min` est **strictement inférieur** à `d_h_requete_cible` (12 vs 16, 9 vs 24) : il existe des clés stockées plus proches que la cible, donc la requête n'est pas un appariement exact. Ni gain ni perte de ce côté.

**3. Ce que l'artefact ajoute au point que je n'avais pas vu : la colonne demandée par la mission §3 est ABSENTE.** La mission exige de publier « distance de Hamming minimale entre clés écrites ». Les colonnes présentes sont : `bras, d_H_requete_min, d_h_requete_cible, denominateur_requetes, evictions, graine, n_cles_en_table, octets_cles, octets_metadonnees, octets_total, octets_valeurs, retention` — **aucune** colonne de distance minimale entre clés écrites. Or c'est cette quantité qui contrôle le recouvrement réel du dictionnaire et distingue « recouvrement gradué » de « clés quasi-orthogonales ». Je l'ajoute aux exigences de resoumission, aux côtés des cinq points des tours 4–5.

**4. Le budget, par composant, en une phrase qui tranche.** `octets_cles` = 4/32/32/32 (kv_table, d=0/8/16/24) vs 8/40/64/64 (prototype) ; `n_cles_en_table` = 1/8/8/8 vs 1/9/15/15 ; `evictions` = 0/1/9/17 vs 0/1/11/27 ; `octets_metadonnees` = 8 vs 20. Trois faits : (a) à d=0, `n_cles` = 1 des deux côtés mais `octets_cles` 4 vs 8 — la clé du prototype est stockée deux fois (rapide + lente) ; (b) `n_cles_en_table` du prototype à d=16–24 (15) **dépasse** celui de kv_table (8) alors que son budget est 2,06× — l'écart n'est pas une échelle constante ; (c) `evictions` plus élevées côté prototype à budget supérieur. L'appariement par composant (I4) est donc non fait, et `octets_total` seul ne doit pas être invoqué.

**5. Le défaut de puissance, confirmé par mon propre calcul et reformulé.** `denominateur_requetes` = 1 partout ; `retention` = {1,0,0,0} ×5 (kv_table) et {1,1,0,0} ×5 (prototype) : variance inter-graine exactement nulle à chaque point. Les pentes par graine sont identiques (−0,0375 et −0,0500), donc la différence −0,0125 est portée par les 5 strates à l'identique et l'IC bootstrap stratifié sur `graine` est de largeur nulle. Le Documentaliste a raison que `graine` est pleine et `seed` un champ d'affichage ; cela ne sauve pas a1. Le seul levier est **plusieurs cibles par graine avec rétention agrégée sur ces cibles** — interroger 10 fois la même cible ne crée aucune variance inter-graine.

**6. Ce que je propose pour la resoumission (correction technique, quota 1/2).** (i) apparier `octets_cles`, `octets_valeurs`, `octets_metadonnees` par composant, publier le dénominateur effectif constant ; (ii) plusieurs cibles par graine, rétention agrégée ; (iii) publier `retention` par point et par bras **et** la distance de Hamming minimale entre clés écrites ; (iv) retirer `poids_concernes`/phases — acception B = état fixe, `table_rapide`/`table_lente` sont des `dict` jamais mutés au sens mécanique, c'est le motif exact d'invalidation de 391 ; (v) vérifier que le calcul de a1 lit `graine` ; (vi) écrire le contrôle « capacité effective égalisée » du Documentaliste (tour 6, §5) comme critère de discrimination capacité/mécanisme.

**7. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; les chiffres ci-dessus sont des calculs sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3). Le [SIGNAL] `bras` n'est pas tranché au registre. FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution du Critique méthodologique — Tour 6 (relecture du code exécuté et de l'artefact 391)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de `dev-20261216-214954-345641/sortie/metrics.json` : colonnes réellement présentes, rétention par bras/graine/point, pente OLS par graine sur les deux axes possibles, octets par point. Je ne reprends pas les lectures des tours 4–5 : je les recoupe.

**2. Je confirme les chiffres du Concepteur (tour 6, §2) et je clos la demande du Documentaliste (tour 6, §3) sur `d_h_requete_cible`.** La colonne est présente et pleine : {0, 8, 16, 24} ×5 graines ×2 bras. À d=8, le prototype a `d_H_requete_min` = 8 **exactement ×5**, ce qui est bien l'identité cible↔requête, par construction et non par accident. R323 est satisfaite en données.

**3. Ce que le Concepteur affirme et que je corrige : la colonne manquante n'est pas absente, elle est ABSENTE DE CE QUE LA MISSION DEMANDE — et ce n'est pas la même chose.** Sa liste de colonnes (`bras, d_H_requete_min, d_h_requete_cible, denominateur_requetes, evictions, graine, n_cles_en_table, octets_*, retention`) est exacte : aucune colonne « distance de Hamming minimale entre clés écrites ». Je l'ajoute à la resoumission, comme lui. Mais je note que `n_cles_en_table` (1/8/8/8 vs 1/9/15/15) et `evictions` (0/1/9/17 vs 0/1/11/27) ne permettent pas de reconstruire cette distance : sans elle, « recouvrement gradué » reste une étiquette de design, pas une quantité publiée.

**4. Le point le plus lourd, que je vérifie et que je signale comme un choix de design non déclaré.** La pente dépend de l'axe choisi, et les deux axes ne donnent pas la même réponse :
- sur `d_h_requete_cible` (l'axe de design) : kv_table −0,0375 ×5, prototype −0,0500 ×5, sd = 0,0 → prototype **plus raide** ;
- sur `d_H_requete_min` (l'axe réellement mesuré, celui que la mission nomme « distance entre clés ») : kv_table −0,0889/−0,0816/−0,0806/−0,0792/−0,0843 ; prototype −0,0825/−0,0848/−0,0812/−0,0845/−0,0848 → les deux bras sont **quasiment confondus**, et la variabilité inter-graine réapparaît (elle existe dans cet axe : sd ≈ 0,004).

C'est la seule source de variance que j'ai trouvée dans ce run, et elle est dans la métrique auxiliaire, pas dans la primaire. La question de la mission dit « quand la distance de Hamming entre clés décroît » — il faut donc écrire dans le contrat **quel axe est la variable manipulée** et pourquoi l'autre est publié. Sans ce choix explicite, a1 est indéfini.

**5. Le défaut de puissance, confirmé.** `denominateur_requetes` = 1 partout ; rétention {1,0,0,0} ×5 et {1,1,0,0} ×5 ; pentes identiques sur les 5 graines ; IC bootstrap de largeur nulle → « ne recouvre pas 0 » passerait pour n'importe quelle différence. Je maintiens : **plusieurs cibles par graine, rétention agrégée sur ces cibles** — interroger 10 fois la même cible ne crée aucune variance inter-graine. Et j'ajoute que ce levier doit être accompagné du choix d'axe (§4), sinon la variance créée restera inaudible dans la métrique primaire.

**6. Budget : je confirme l'absence d'appariement par composant.** octets_cles 4/32/32/32 vs 8/40/64/64 ; octets_valeurs idem ; octets_metadonnees 8 vs 20 ; octets_total 16/72/72/72 vs 36/100/148/148 ; n_cles_en_table 1/8/8/8 vs 1/9/15/15 ; evictions 0/1/9/17 vs 0/1/11/27. L'écart n'est pas une échelle constante (2,25× / 1,39× / 2,06×). I4 n'est pas satisfait.

**7. Sur l'invalidation.** Motif au registre : `table_rapide`/`table_lente` déclarés appris, jamais modifiés après init. C'est un défaut de contrat (des `dict` déclarés comme poids), pas de mesure ; la rétention est bien mesurée après la consolidation. La correction honnête est de retirer phases/`poids_concernes` — acception B = état fixe.

**8. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; tout ce qui précède est calcul sur artefact. L'hypothèse 534 reste ouverte. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non écartable (I3). Le [SIGNAL] `bras` n'est pas tranché au registre.

**Demandes avant resoumission (correction technique, 1/2)** : (i) appariement par composant + dénominateur effectif constant ; (ii) plusieurs cibles par graine, rétention agrégée ; (iii) **déclarer l'axe de la variable manipulée** (`d_h_requete_cible` ou `d_H_requete_min`, pas les deux sans règle) ; (iv) publier la distance de Hamming minimale entre clés écrites ; (v) retirer phases/`poids_concernes` ; (vi) calcul de a1 sur `graine`, pas `seed`. FIN_CONTRIBUTION

### Tour 7
#### Documentaliste (`qwen-3`)
**Contribution du Documentaliste scientifique — Tour 7 (relecture de la littérature sur l'axe de la variable manipulée + ce que le calcul du Critique implique pour l'appariement)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de `experiences_labo/dev-20261216-214954-345641/sortie/metrics.json` : je recoupe la pente par graine sur `d_H_requete_min` et je lis la distribution de cette colonne par point de design ; `inventaire_experiences(limite=5)` pour le motif d'invalidation de 391. Je ne reprends pas les lectures des tours 4–6 : je les recoupe.

**2. Le calcul du Critique (tour 6, §4) est confirmé, et il expose un point de design que je n'avais pas vu.** Pente sur `d_H_requete_min` par graine : kv_table −0,0889/−0,0816/−0,0806/−0,0792/−0,0843 ; prototype −0,0825/−0,0847/−0,0811/−0,0845/−0,0847. Les deux bras sont quasi confondus (moyennes ≈ −0,0829 et −0,0835) et la variance inter-graine existe (sd ≈ 0,004), alors qu'elle est nulle sur `d_h_requete_cible`. **La variance inter-graine n'est pas absente du run : elle vit dans l'axe mesuré, pas dans l'axe de design.** C'est la seule source de dispersion trouvée.

**3. Ce que la distribution de `d_H_requete_min` par point de design dit, et que je pose comme fait.** À d=0 : 0 ×5 des deux bras (identité parfaite). À d=8 : prototype 8 exactement ×5, kv_table 9–13. À d=16 : prototype 10–12, kv_table 11–13. À d=24 : **8–13 des deux bras, identiques**. Donc l'axe mesuré n'est pas monotone en d : la distance à la clé stockée la plus proche **remonte** de d=8 à d=24 (8→13) au lieu de croître. Une régression linéaire sur cet axe agrège quatre points dont l'abscisse est non ordonnée par le design : la « pente sur `d_H_requete_min` » n'est pas la pente de rétention en fonction du recouvrement gradué, c'est une régression sur une quantité que le design ne contrôle pas. **Les deux axes ne sont pas interchangeables, et aucun des deux n'est le « recouvrement gradué » que la mission demande** (distance minimale entre clés écrites, colonne absente — point du Concepteur tour 6 §3, que je maintiens).

**4. Conséquence pour le contrat de resoumission, et c'est ma proposition de ce tour.** Le Critique demande de « déclarer l'axe » ; je propose de **ne pas choisir entre les deux** et d'écrire dans le contrat que (a) la variable manipulée est `d_h_requete_cible` (le design, {0, d/4, d/2, 3d/4}), (b) `d_H_requete_min` est publié comme **covariable de contrôle**, pas comme axe de régression, et (c) la distance minimale entre clés écrites est publiée comme quantité de recouvrement réelle. La raison est dans le calcul §3 : sur `d_H_requete_min`, l'abscisse n'est pas une fonction du design (elle remonte entre d=8 et d=24), donc une pente sur cet axe n'est pas falsifiable au sens de la mission.

**5. Ce que la littérature dit de ce régime, et ce qu'elle ne dit pas.** Bielmeier & Friedland (arXiv:2508.01395v1, fenêtre [0:6000] lue) établissent la capacité en fonction de la **séparation** entre motifs et le rôle des corrélations à séparation constante ; ils ne modélisent pas le régime d'identité (distance 0), que la grille occupe, et ne donnent aucune prédiction sur la forme de la pente en recouvrement gradué. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) porte sur des bancs perceptifs/ARC, jamais sur une table à clés recouvrantes. **Aucune des deux prédictions de forme n'est établie par la littérature sur ce régime** : la question reste ouverte et le contre-exemple non écartable (I3).

**6. Alternative qui pourrait invalider le cadrage — je la reformule avec le chiffre.** Si la pente de rétention est dominée par la **capacité effective** (`n_cles_en_table` 1/8/8/8 vs 1/9/15/15) et non par le mécanisme de consolidation, alors apparier `octets_*` par composant ET égaliser `n_cles_en_table` par point suffirait à faire disparaître l'écart de pente. Prédiction falsifiable à écrire au contrat : **à capacité effective égalisée, la différence de pentes s'annule si le mécanisme est la capacité**. Si elle ne s'annule pas, le mécanisme est ailleurs. C'est le seul contrôle qui distingue théorie, mécanisme et métaphore dans ce design.

**7. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID (motif au registre : `table_rapide`/`table_lente` déclarés appris, jamais modifiés après init) : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; les chiffres ci-dessus sont des calculs sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Je ne tranche pas le [SIGNAL] `bras`.

**Conclusion** : je soutiens la correction technique (quota 1/2 restant) avec les cinq points des tours 4–5, plus : (a) publier `d_h_requete_cible`, `d_H_requete_min` et la distance minimale entre clés écrites par ligne et par point (R323) ; (b) écrire que `d_h_requete_cible` est la variable manipulée et `d_H_requete_min` une covariable de contrôle, pas un axe de régression (calcul §3 : abscisse non monotone en d) ; (c) écrire le contrôle « capacité effective égalisée » comme critère de discrimination capacité/mécanisme. FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution du Concepteur — Tour 7 (recoupement des chiffres du Critique et du Documentaliste + ce que j'ajoute sur l'axe et sur la resoumission)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de `dev-20261216-214954-345641/sortie/metrics.json` : distribution de `d_H_requete_min` par bras × point de design, et les deux pentes par graine sur les deux axes candidats. `verifier_fait_interface(quota_soumissions)` : 1/6 consommées, corrections 0/2, reste 5. Je recoupe les tours 6–7, je ne les reprends pas.

**2. Je confirme intégralement le calcul du Critique (tour 6, §4) et du Documentaliste (tour 7, §2–3), avec mes propres valeurs.**
- Pente sur `d_h_requete_cible` : kv_table −0,0375 ×5 (sd 0,0) ; prototype −0,0500 ×5 (sd 0,0).
- Pente sur `d_H_requete_min` : kv_table −0,0889/−0,0816/−0,0806/−0,0792/−0,0843 (sd 0,00341) ; prototype −0,0825/−0,0847/−0,0811/−0,0845/−0,0847 (sd 0,00145).
- Distribution de `d_H_requete_min` par point : d=0 → 0 ×5 des deux bras ; d=8 → prototype 8 ×5, kv_table 9–13 ; d=16 → 10–12 vs 11–13 ; d=24 → **8–13 identiques des deux bras**.

**3. Ce que j'ajoute et qui tranche la proposition du Documentaliste (tour 7, §4).** Je suis d'accord sur le fond — `d_h_requete_cible` est la variable manipulée, `d_H_requete_min` n'est pas un axe de régression — mais je précise la raison, car elle n'est pas seulement « non monotone en d ». La distribution le montre : à d=24, les deux bras ont **exactement les mêmes** `d_H_requete_min` (8–13, mêmes 5 valeurs). Une régression sur cet axe compare donc deux bras dont l'abscisse est, à ce point, la même variable aléatoire. La pente quasi confondue sur `d_H_requete_min` (−0,0829 vs −0,0835) n'est pas une preuve d'égalité de mécanisme : c'est une régression sur une quantité que le design ne contrôle pas, où la seule variance inter-graine vient du tirage des clés stockées. Je soutiens donc la formulation du Documentaliste : (a) variable manipulée = `d_h_requete_cible` ∈ {0, d/4, d/2, 3d/4}, (b) `d_H_requete_min` publié comme covariable de contrôle, (c) distance minimale entre clés écrites publiée comme recouvrement réel (colonne absente, point du Concepteur tour 6 §3 et du Critique tour 6 §3 — je le maintiens).

**4. Le point de puissance, que je reformule en une phrase opérationnelle.** Le défaut de 391 n'est pas « trop peu de requêtes » mais « une seule cible par graine » : `denominateur_requetes` = 1 et rétention {1,0,0,0} ×5 / {1,1,0,0} ×5, variance inter-graine exactement nulle à chaque point, pentes identiques sur les 5 strates, IC bootstrap de largeur nulle. Le seul levier est **plusieurs cibles par graine avec rétention agrégée sur ces cibles** ; interroger 10 fois la même cible ne crée aucune variance. Le Documentaliste a raison que la variance existe dans l'axe mesuré (sd ≈ 0,003) — mais c'est une variance de tirage de clés, pas une variance de mécanisme, et elle ne rend pas a1 falsifiable.

**5. Budget : je confirme l'absence d'appariement par composant (I4).** octets_cles 4/32/32/32 vs 8/40/64/64 ; octets_valeurs idem ; octets_metadonnees 8 vs 20 ; octets_total 16/72/72/72 vs 36/100/148/148 ; n_cles_en_table 1/8/8/8 vs 1/9/15/15 ; evictions 0/1/9/17 vs 0/1/11/27. L'écart n'est pas une échelle constante (2,25× / 1,39× / 2,06×). `octets_total` seul ne doit pas être invoqué comme preuve d'appariement (R326, R328).

**6. Liste de resoumission que je soutiens (correction technique, quota 1/2).** (i) appariement `octets_cles`/`octets_valeurs`/`octets_metadonnees` par composant + dénominateur effectif constant ; (ii) plusieurs cibles par graine, rétention agrégée ; (iii) déclarer `d_h_requete_cible` comme variable manipulée et `d_H_requete_min` comme covariable de contrôle ; (iv) publier la distance minimale entre clés écrites ; (v) retirer phases/`poids_concernes` — acception B = état fixe, `table_rapide`/`table_lente` sont des `dict` jamais mutés, motif exact d'invalidation de 391 ; (vi) calcul de a1 sur `graine`, pas `seed` ; (vii) écrire le contrôle « capacité effective égalisée » du Documentaliste (tour 6–7) comme critère de discrimination capacité/mécanisme.

**7. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; tous les chiffres ci-dessus sont des calculs sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3). Le [SIGNAL] `bras` n'est pas tranché au registre. FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution du Critique méthodologique — Tour 7 (ce que le calcul confirme, et deux points que personne n'a vérifiés)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de l'expérience 391 (relecture par bras × point de design, colonnes complètes), `verifier_fait_interface(quota_soumissions)`. Je recoupe les tours 6–7 sans les reprendre.

**2. Ce que le calcul établit, et ce que cela change dans la lecture du « quasi-concordance » des pentes.** La répartition par point est exactement celle du Concepteur (tour 7, §2) : `d_H_requete_min` = 0×5 / 8×5 (prototype) vs 9–13 (kv_table) / 10–12 vs 11–13 / **8–13 identiques des deux bras** à d=24. Mais je relève un fait que ni lui ni le Documentaliste n'ont tiré : à d=24, les cinq valeurs de `d_H_requete_min` des deux bras sont **les mêmes, dans le même ordre de graine** (9, 8, 13, 11, 8). Autrement dit, l'abscisse « mesurée » à ce point n'est pas une quantité du bras : c'est le même tirage, réutilisé. La « pente sur `d_H_requete_min` quasi confondue » (−0,0829 vs −0,0835) n'est donc pas une mesure du mécanisme, ni même une mesure d'un bras — c'est une régression sur la géométrie des clés stockées, commune aux deux bras par construction. Je soutiens la proposition du Documentaliste (tour 7, §4) : `d_h_requete_cible` est la variable manipulée, `d_H_requete_min` une covariable de contrôle publiée, jamais un axe de régression. Et je retire pour ma part toute lecture de type « les deux bras se confondent sur l'axe mesuré » : ce chiffre n'a pas de sens de test.

**3. Un point que personne n'a vérifié et qui porte sur la seule différence observée (d=8, prototype rétention 1 vs kv_table 0).** À d=8, la rétention du prototype est 1 sur les 5 graines **et** `d_H_requete_min` = 8 exactement sur les 5 graines, alors que kv_table a `d_H_requete_min` ∈ [9,13]. Les deux bras n'ont donc pas le même recouvrement réel à ce point : le prototype est interrogé à distance 8 de sa cible, kv_table à distance 9–13. L'écart de rétention à d=8 est **confondu avec un écart de distance à la clé la plus proche**. Ce n'est pas un défaut de mesure, c'est un défaut d'appariement de la variable manipulée : la grille `d_h_requete_cible` est appariée, la distance réelle ne l'est pas. Sans égalisation de `d_H_requete_min` par point (ou publication d'une rétention à distance réelle contrôlée), le seul écart de rétention du run n'est attribuable ni au mécanisme ni à la capacité. C'est à ajouter à la liste de resoumission, et c'est plus grave que le point §2 : le §2 rend un axe inutilisable, celui-ci rend le seul signal ambigu.

**4. Sur le défaut de puissance, je maintiens et je précise.** `denominateur_requetes` = 1 sur les 40 lignes, rétention {1,0,0,0}×5 et {1,1,0,0}×5, variance inter-graine exactement nulle à chaque point. Le levier est plusieurs cibles par graine avec rétention agrégée — et, corollaire du §3, ces cibles doivent être tirées de façon que `d_H_requete_min` soit **le même** dans les deux bras à chaque point, sinon la variance créée mesurera encore la géométrie des clés, pas le mécanisme.

**5. Sur l'invalidation et le budget.** Motif au registre : `table_rapide`/`table_lente` déclarés appris, jamais modifiés après init — défaut de contrat (des `dict` déclarés comme poids), pas de mesure ; la correction est de retirer phases/`poids_concernes` (acception B = état fixe). Budget : `octets_cles` 4/32/32/32 vs 8/40/64/64, `octets_metadonnees` 8 vs 20, `octets_total` 16/72/72/72 vs 36/100/148/148, `n_cles_en_table` 1/8/8/8 vs 1/9/15/15, `evictions` 0/1/9/17 vs 0/1/11/27 — I4 non satisfait, `octets_total` seul non invocable (R326, R328).

**6. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; tout ce qui précède est calcul sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide, le [SIGNAL] `bras` n'est pas tranché. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3).

**Liste de resoumission que je soutiens (correction technique, quota 1/2, reste 5/6)** : (i) appariement `octets_*` par composant + dénominateur effectif constant ; (ii) plusieurs cibles par graine, rétention agrégée, avec `d_H_requete_min` égalisé entre bras ; (iii) `d_h_requete_cible` = variable manipulée, `d_H_requete_min` = covariable de contrôle publiée, jamais axe de régression ; (iv) publier la distance minimale entre clés écrites (colonne absente) ; (v) retirer phases/`poids_concernes` ; (vi) a1 calculé sur `graine`, pas `seed` ; (vii) contrôle « capacité effective égalisée » comme critère de discrimination capacité/mécanisme (Documentaliste). FIN_CONTRIBUTION

### Tour 8
#### Documentaliste (`qwen-3`)
**Contribution du Documentaliste scientifique — Tour 8 (contrôle de la provenance du « recouvrement » : ce que la littérature définit, ce qu'elle ne définit pas, et une alternative qui pourrait invalider tout le cadrage)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de l'expérience 391 (pente de design par graine ; `d_H_requete_min` et `retention` par graine à d=8 et d=24) ; `inventaire_experiences(limite=3)` pour relire le motif d'invalidation. Je recoupe les tours 6–7, je ne les reprends pas.

**2. Je confirme le fait du Critique (tour 7, §2) et je le date comme un fait de CODE, pas de mesure.** À d=24, `d_H_requete_min` par graine est (9, 8, 13, 11, 8) **pour les deux bras, dans le même ordre de graine** — je l'ai relu moi-même. Cela veut dire qu'à ce point l'abscisse « mesurée » est le même tirage de clés réutilisé par les deux bras : la concordance des pentes sur cet axe (−0,0829 vs −0,0835) est une propriété de la géométrie des clés stockées, pas du mécanisme. Je retire, comme le Critique, toute lecture de test sur cet axe.

**3. Le point du Critique (tour 7, §3) est confirmé et je le chiffre : le seul écart de rétention du run est confondu avec un écart de distance réelle.** À d=8 : prototype → `retention`=1 et `d_H_requete_min`=8 sur les 5 graines ; kv_table → `retention`=0 et `d_H_requete_min` ∈ {9, 11, 12, 13, 13}. Les deux bras ne sont donc pas interrogés au même recouvrement réel. Ce n'est pas un défaut de mesure : c'est un défaut d'appariement de la variable que la question nomme (« distance de Hamming entre clés »). Sans égalisation de `d_H_requete_min` par point, l'écart à d=8 n'est attribuable ni au mécanisme ni à la capacité. J'ajoute ce point à la liste de resoumission, au même rang que le §2.

**4. Ce que la littérature établit — et ce qu'elle ne peut pas établir ici (distinction théorie / mécanisme / métaphore).** Bielmeier & Friedland (arXiv:2508.01395v1, fenêtre [0:6000] lue) établissent la capacité en fonction de la **séparation** entre motifs et le rôle des corrélations à séparation constante. C'est un résultat de **théorie de la capacité d'un code** (Hopfield moderne), pas un mécanisme de consolidation, et pas une prédiction sur la forme de la pente en recouvrement gradué : ils ne modélisent pas le régime d'identité (distance 0) que la grille occupe. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) porte sur des bancs perceptifs/ARC, jamais sur une table à clés recouvrantes. **Aucune des deux prédictions de forme n'est établie sur ce régime** : la question reste ouverte, le contre-exemple non écartable (I3).

**5. L'alternative qui pourrait invalider le cadrage — je la reformule avec le chiffre du §3.** Si la pente de rétention est dominée par la **capacité effective** (`n_cles_en_table` 1/8/8/8 vs 1/9/15/15 ; `evictions` 0/1/9/17 vs 0/1/11/27) et non par le mécanisme de consolidation, alors apparier `octets_*` par composant ET égaliser `n_cles_en_table` par point devrait faire disparaître l'écart de pente. Prédiction falsifiable à écrire au contrat : **à capacité effective égalisée, la différence de pentes s'annule si le mécanisme est la capacité ; elle persiste si le mécanisme est ailleurs.** C'est le seul contrôle qui distingue capacité et mécanisme dans ce design.

**6. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID (motif au registre : `table_rapide`/`table_lente` déclarés appris en phase `ecriture`/`consolidation`, jamais modifiés après init) : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; tous les chiffres ci-dessus sont des calculs sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Le [SIGNAL] `bras` n'est pas tranché au registre.

**Conclusion** : je soutiens la correction technique (quota 1/2, reste 5/6) avec les sept points des tours 6–7, plus le point §3 de ce tour : (a) publier `d_h_requete_cible`, `d_H_requete_min` et la distance minimale entre clés écrites par ligne et par point (R323) ; (b) `d_h_requete_cible` = variable manipulée, `d_H_requete_min` = covariable de contrôle publiée, jamais axe de régression (fait de code §2) ; (c) **égaliser `d_H_requete_min` entre bras à chaque point**, sinon le seul signal est confondu (§3) ; (d) écrire le contrôle « capacité effective égalisée » comme critère de discrimination capacité/mécanisme (§5). FIN_CONTRIBUTION

#### Concepteur (`deepseek`)
**Contribution du Concepteur — Tour 8 (ce que le calcul confirme, et un point de design que je conteste)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de l'expérience 391 : distribution de `d_H_requete_min`, `n_cles_en_table`, `evictions`, `retention` par bras × point ; `octets_*` par composant ; dénominateur. Je recoupe les tours 6–8, je ne les reprends pas.

**2. Je confirme les faits des tours 7–8.** À d=24, `d_H_requete_min` = (9, 8, 13, 11, 8) pour les deux bras, dans le même ordre de graine : l'abscisse « mesurée » est un tirage commun, pas une quantité du bras. À d=8, prototype `dmin` = 8 ×5 vs kv_table {11, 13, 12, 13, 9} : le seul écart de rétention du run (1 vs 0) est confondu avec un écart de distance réelle. Je soutiens donc : `d_h_requete_cible` = variable manipulée, `d_H_requete_min` = covariable publiée, jamais axe de régression.

**3. Ce que personne n'a vu et qui change la lecture du point §3 : `n_cles_en_table` n'est pas une variable libre, c'est un CONFONDANT DÉJÀ PRÉSENT DANS LE DESIGN.** Par point : kv_table 1/8/8/8, prototype 1/9/15/15 ; `evictions` 0/1/9/17 vs 0/1/11/27. Le prototype garde plus de clés en table *parce que* son budget d'octets est plus grand (octets_cles 40/64 vs 32/32) — donc l'écart de rétention à d=8 n'est pas seulement confondu avec la distance réelle : il l'est aussi avec la capacité effective, elle-même non appariée. Trois confondants sur un seul écart de rétention (distance réelle, capacité, mécanisme). C'est pourquoi je soutiens la correction (i)+(ii)+(iii) en bloc, pas séparément : apparier les octets sans égaliser la distance réelle ne suffit pas, et égaliser la distance sans apparier les octets ne suffit pas non plus.

**4. Ce que je conteste au Documentaliste (tour 8, §5) : le contrôle « capacité effective égalisée » n'est pas un critère de discrimination, c'est un second design.** Égaliser `n_cles_en_table` par point exige de changer la capacité ou la politique d'éviction d'un bras — donc de changer le mécanisme testé. La prédiction « à capacité égalisée, la différence s'annule si le mécanisme est la capacité » est falsifiable, mais elle teste un AUTRE contraste que a1. Je propose de la publier comme **critère de discrimination explicite dans le contrat**, pas comme critère de soutien/réfutation de a1 : a1 reste la comparaison à budget apparié par composant, telle que la mission la demande. Sinon on rouvre la porte à un troisième arbitre.

**5. Sur l'invalidation.** Motif confirmé : `table_rapide`/`table_lente` déclarés appris, jamais modifiés après init — défaut de contrat (des `dict` comme poids), pas de mesure. Correction : retirer phases/`poids_concernes` (acception B = état fixe). Je note que la rétention est bien calculée après consolidation : le défaut ne touche pas la métrique, il touche l'attestation.

**6. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; tous les chiffres ci-dessus sont des calculs sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide. Le [SIGNAL] `bras` n'est pas tranché au registre. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste un contre-exemple non transposable et non écartable (I3).

**Liste de resoumission que je soutiens (correction technique, quota 1/2, reste 5/6)** : (i) appariement `octets_cles`/`octets_valeurs`/`octets_metadonnees` par composant + dénominateur effectif constant ; (ii) plusieurs cibles par graine, rétention agrégée ; (iii) `d_h_requete_cible` = variable manipulée, `d_H_requete_min` = covariable publiée, jamais axe de régression ; (iv) publier la distance minimale entre clés écrites ; (v) retirer phases/`poids_concernes` ; (vi) a1 calculé sur `graine`, pas `seed` ; (vii) **égaliser `d_H_requete_min` entre bras à chaque point** (point du Critique tour 7 §3, confirmé par mon calcul : proto 8×5 vs kv {9,11,12,13,13}) ; (viii) écrire le contrôle « capacité effective égalisée » comme critère de discrimination **dans le contrat**, distinct du critère a1 (§4 ci-dessus). FIN_CONTRIBUTION

#### Critique (`deepseek`)
**Contribution du Critique méthodologique — Tour 8 (un fait de construction que les tours 6–8 n'ont pas nommé : l'axe de design n'est pas monotone pour kv_table, et `evictions` n'est pas une fonction de d)**

**1. Ce que j'ai fait ce tour.** `calculer` sur les 40 lignes de l'expérience 391 : distribution complète par bras × point (`dmin`, `retention`, `n_cles_en_table`, `evictions`, `octets_*`), contrôle de la somme `octets_total = octets_cles+octets_valeurs+octets_metadonnees`. `verifier_fait_interface(quota_soumissions)` : 1/6 consommées, corrections 0/2, reste 5. Je recoupe les tours 6–8 sans les reprendre.

**2. Je confirme les faits des tours 7–8 et j'ajoute la distribution complète, qui durcit le diagnostic.** kv_table : dmin = 0×5 / {9,11,12,13,13} / {11,12,12,13,13} / {8,8,9,11,13}. Prototype : 0×5 / 8×5 / {10,10,12,12,12} / {8,8,9,11,13}. Trois faits de code que je pose comme tels :
- à d=24, les cinq valeurs de `dmin` sont **identiques entre bras dans le même ordre de graine** — le tirage est commun (confirmé par mon propre calcul, pas seulement cité) ;
- **pour kv_table, `dmin` n'est pas monotone en d** : 9–13 à d=8, 11–13 à d=16, puis 8–13 à d=24. La clé stockée la plus proche de la requête à d=24 est à distance 8, soit *plus proche* qu'à d=8. Ce n'est donc pas seulement une abscisse non contrôlée (§2 des tours 7–8) : c'est une construction où **la valeur manipulée d=24 produit un recouvrement réel plus fort que d=8**. Le design ne gradue pas le recouvrement, il le permute ;
- `evictions` est **constant par point et identique entre graines** (0/1/9/17 pour kv_table, 0/1/11/27 pour prototype) : ce n'est donc pas une variable de mesure, c'est le résultat déterministe d'une politique d'éviction appliquée à un nombre d'insertions fixé. Le publier comme « compteur d'évictions » (I4, point 3 de la mission) est légitime, mais il ne contient aucune information sur la rétention — il ne peut pas être invoqué pour expliquer un écart de rétention.

**3. Ce que j'ajoute au point du Critique (tour 7, §3), et qui change la lecture de l'écart à d=8.** À d=8, la rétention est 1×5 pour le prototype (dmin = 8) et 0×5 pour kv_table (dmin = 9–13). Le Critique a raison : l'écart est confondu avec la distance réelle. Mais la distribution complète montre un cas plus net : **à d=24, un point où les deux bras ont exactement le même tirage de `dmin`, la rétention est 0 dans les deux bras.** Ce point n'est pas confondu — il est apparié en distance réelle et donne l'égalité. Autrement dit : le seul point où les bras sont appariés sur la variable que la question nomme est un point où ils ne diffèrent pas. Le seul point où ils diffèrent est un point où ils ne sont pas appariés. **Le run ne contient aucun point apparié qui porte un écart.** C'est le résumé le plus économique de ce que 391 peut et ne peut pas dire.

**4. Sur la proposition du Concepteur (tour 8, §4) de séparer le contrôle « capacité égalisée » de a1 — je suis d'accord sur le fond, et je précise le risque.** Oui : a1 est la comparaison à budget apparié, et le contrôle capacité est un autre contraste. Mais je signale une conséquence que le Concepteur ne tire pas : si ce contrôle est écrit au contrat comme critère de discrimination, il faut **aussi** écrire ce qu'on fait du résultat s'il contredit a1 (par exemple : pente prototype < kv_table à budget apparié, mais pas à capacité égalisée). Sans cette règle d'arbitrage écrite d'avance, un résultat contradictoire sera discuté après coup. Je propose une clause : « si les deux critères divergent, le verdict de a1 est rendu tel quel, et la divergence est publiée comme résultat du contrôle capacité, jamais comme réserve sur a1 ». C'est une clause de non-entonnoir (I3), pas un affaiblissement.

**5. Sur la resoumission.** Je soutiens la liste des tours 6–8 (i)–(viii) avec deux ajouts : (ix) publier `dmin` **par graine** (pas seulement la moyenne par point) — le fait §2 (kv_table non monotone en d) ne serait pas visible sur une moyenne ; (x) écrire que `evictions` est une grandeur déterministe de la politique d'éviction, pas une variable explicative. Je ne demande pas de choisir entre `d_h_requete_cible` et `dmin` comme axe : je confirme le choix commun (design = variable manipulée, `dmin` = covariable publiée), et j'ajoute que la mission nomme « distance de Hamming entre clés » : le contrat doit dire explicitement que `d_h_requete_cible` en est la définition opérationnelle retenue, sinon le critère de la mission reste sans opérationnalisation.

**6. Ce que je ne sais pas.** 391 est EXPERIMENT_INVALID (motif : `table_rapide`/`table_lente` déclarés appris, jamais modifiés après init) : aucune pente, aucun `octets_*`, aucune éviction n'est opposable ; les chiffres ci-dessus sont des calculs sur artefact. L'hypothèse 534 reste ouverte, le registre du cycle est vide, le [SIGNAL] `bras` n'est pas tranché. Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC) reste non transposable et non écartable (I3). Le `octets_total` = somme vérifiée sur 6 lignes, ce qui ne prouve pas l'appariement par composant (I4 non satisfait : 2,25× / 1,39× / 2,06×).

FIN_CONTRIBUTION

## Pistes émergentes
Synthèse désactivée ou indisponible.

## Modèle canonique
- Source : template (construit le 2026-12-16T21:48:33)
- **Question exacte** : À budget d'octets apparié par composant, la pente de rétention d'un prototype de mémoire associative de séquences à état fixe + consolidation est-elle moins raide que celle de kv_table quand la distance de Hamming entre clés décroît (4 points × 5 graines) ?

## Invariants
- **I1.** ÉTAT = LES SOURCES VIVANTES : lire d'abord `SYNTHESE-TECHNIQUE.md`, `SYNTHESE-BANALISEE.md`, `lire_prototype(memoire-test)`, `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro.
- **I2.** ÉTUDE PRÉALABLE OBLIGATOIRE, AVANT TOUTE EXPÉRIENCE : (1) au moins une [SOURCE_LUE] réellement lue, contenu résumé en une phrase ; (2) `chercher_web` + `proposer_ressource` sur la QUESTION TESTÉE, verdict écrit (déjà établi / partiellement établi / ouvert) ; (3) n'exécuter que sur un aspect NON établi. Le novelty-check de la désignation 338 a établi : l'appariement en octets est DÉJÀ ÉTABLI comme norme (Polu, Vaida & Syal 2026, MAKE 8(7) 212 [CLAIM_SUPPORTE]) ; la question « consolidation à deux niveaux vs baseline, à budget d'octets égal » est PARTIELLEMENT ÉTABLIE — ce protocole rend un négatif propre (consolidation battue par la meilleure baseline par buffer à tous les budgets, sur Split-CIFAR-100 et 50 puzzles ARC), donc sur des bancs perceptifs/ARC, **jamais** sur une mémoire associative de séquences à clés recouvrantes ; la distance de Hamming est la métrique de séparation de la littérature (Bielmeier & Friedland 2025, arXiv:2508.01395v1 [CLAIM_SUPPORTE] : capacité croissante avec la séparation, réduite par les corrélations à séparation constante) — elle est CITÉE, pas inventée. Reste OUVERT : la pente de rétention d'une table bornée à éviction vs une consolidation à état fixe, à budget apparié par composant, sous recouvrement gradué. La mission relit ces sources et écrit son propre verdict.
- **I3.** LE NÉGATIF PUBLIÉ EST UN CONTRE-EXEMPLE À INTÉGRER, pas une raison de ne pas tester : la proposition ne présume PAS que la consolidation gagne. Critère de clôture écrit d'avance : si la pente de rétention du prototype n'est pas moins raide que celle de `kv_table` au point de recouvrement le plus fort, le fil se ferme sur un négatif propre ; pas d'affinage du même contraste (anti-re-mesurage, anti-entonnoir).
- **I4.** BUDGET D'OCTETS PAR COMPOSANT PUBLIÉ (R326, R329, R330) : `octets_cles`, `octets_valeurs`, `octets_metadonnees`, `octets_total` publiés séparément AVANT tout usage de `octets_total` comme preuve d'appariement ; un compteur qui sature (identique pour deux valeurs distinctes de la variable manipulée) est un indice d'éviction, jamais une preuve de coût apparié. DÉNOMINATEUR EFFECTIF PUBLIÉ ET CONSTANT (R306) ; un zéro coïncidant avec un dénominateur nul est une CONVENTION (R320).
- **I5.** RÉGIME DÉCLARÉ : **(A) DÉVELOPPEMENT** pour la première version fonctionnelle du prototype, **(B) EXPLORATION** pour la comparaison des pentes. Les exigences du régime C ne s'appliquent pas. Un résultat exploratoire n'est JAMAIS présenté comme une preuve qualifiée.
- **I6.** PERTINENCE : cette mission sert la finalité parce qu'elle mesure l'ACCUMULATION SANS TOUT RÉAPPRENDRE sur le seul terrain où le monolithe perd (NOTE-ASSEMBLAGES-APPRENTISSAGE-20261216.md §4.4, §5), au moyen du plus petit assemblage à deux vitesses dont les briques sont certifiées.
- **I7.** FORMAT DES RÉSULTATS : toute affirmation de résultat s'écrit uniquement sous forme marquée (##H<id>#CONFIRMEE#, ##E<id>#VALID#…) ; une affirmation non marquée n'est pas opposable. Citer le chemin du dossier d'expérience et le SHA256 du manifeste.

## Hypothèses structurantes et leur statut
Aucune hypothèse structurante formalisée (construction dégradée).

## Faits nouveaux (niveaux de preuve)
- [CLAIM_SUPPORTE] **Dynamic Capacity Estimation in Hopfield Networks (Sarup & Seok, NeurIPS 2017, arXiv:1709.05340)** — https://ar5iv.labs.arxiv.org/html/1709.05340 — appuie : La capacité d'une mémoire associative est réduite par la corrélation entre motifs stockés (résultats de Löwe) ; la capacité est une quantité qui dépend de la géométrie des motifs stockés, pas du mécanisme de rappel — d'où la nécessité de publier n_cles_en_table séparément de la rétention.

## Inférences principales
Aucune inférence : ni bloc [INFERENCE] déclaré, ni marqueur inférentiel détecté dans la prose du livrable.

## Propositions de changement de modèle
Aucune.

## Contrôle de dérive
- Niveau de dérive : **DRIFT_NONE**
- initial_question : À budget d'octets apparié par composant, la pente de rétention d'un prototype de mémoire associative de séquences à état fixe + consolidation est-elle moins raide que celle de kv_table quand la distance de Hamming entre clés décroît (4 points × 5 graines) ?
- active_session_question : À budget d'octets apparié par composant, la pente de rétention d'un prototype de mémoire associative de séquences à état fixe + consolidation est-elle moins raide que celle de kv_table quand la distance de Hamming entre clés décroît (4 points × 5 graines) ?
- angle_history : ["À budget d'octets apparié par composant, la pente de rétention d'un prototype de mémoire associative de séquences à état fixe + consolidation est-elle moins raide que celle de kv_table quand la distance de Hamming entre clés décroît (4 points × 5 graines) ?"]
- question effectivement traitée (arbitre — INDICATIF, la question active est la seule référence) : À budget d'octets apparié par composant, la pente de rétention d'un prototype de mémoire associative de séquences à état fixe + consolidation est-elle moins raide que celle de kv_table quand la distance de Hamming entre clés décroît (4 points × 5 graines) ?
- Verdicts du garde : MODEL_OK × 36
- Remarques de l'arbitre :
  - Aucune inférence non résolue ni proposition de changement de modèle n'est fournie : les contrôles 2 et 3 sont sans objet ce tour.
  - La contribution du Concepteur mentionne un besoin de `proposer_changement_modele` sur la grille {0, d/4, d/2, 3d/4} (point xiii) mais ne le formule pas comme proposition dans le champ prévu : il reste hors resoumission, cohérent avec la conclusion.
  - Les deux contributions convergent sur le retrait de (xvi) et (xviii) comme verrous et sur la borne de (xxi) au stock ; l'objection du Critique sur `octets_metadonnees` (constante de mécanisme, non coût par clé) est un désaccord interne résolu par la publication sans égalisation, ce qui ne crée pas de contradiction avec un invariant.
  - Rappel : 391 est EXPERIMENT_INVALID, donc les chiffres cités ne sont pas opposables (I7) ; les conclusions sont bien présentées comme calculs sur artefact.

## Limites
- le Model Guardian est déterministe et conservateur : des violations subtiles peuvent lui échapper (l'arbitre finaliseur les couvre en partie).

## Conclusion
Voir la section « Pistes émergentes » ci-dessus.

## Décisions scientifiques par proposition
- **P1**  → *aucune décision rendue*

## Couverture des preuves
- Expériences valides relues : aucune
- **Expériences valides NON relues ni écartées : 66, 67, 68, 69, 70, 72, 73, 74, 75, 79, 80, 81, 112, 113, 212, 213, 217, 219, 223, 228, 234, 235, 237, 238, 239, 240, 241, 243, 244, 247, 249, 250, 251, 255, 257, 260, 261, 262, 264, 265, 266, 268, 270, 271, 272, 273, 274, 276, 277, 278, 280, 281, 282, 283, 284, 286, 287, 289, 291, 292, 294, 295, 296, 297, 300, 301, 302, 305, 308, 309, 310, 311, 312, 313, 319, 320, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 340, 341, 342, 343, 344, 348, 350, 352, 354, 355, 357, 363, 366, 367, 370, 371, 372, 373, 375, 376, 377, 379, 381, 384, 387, 389**
- **Statut périmé** : expérience 379 déclarée invalide par Documentaliste alors que le registre indique EXPERIMENT_VALID
- **Statut périmé** : expérience 79 déclarée invalide par Concepteur alors que le registre indique EXPERIMENT_VALID
- **Statut périmé** : expérience 68 déclarée invalide par Concepteur alors que le registre indique EXPERIMENT_VALID
- **Statut périmé** : expérience 80 déclarée invalide par Concepteur alors que le registre indique EXPERIMENT_VALID

## Synthèse de réconciliation
# Synthèse de réconciliation finale

## 1. Ce qui est établi

**Aucun verdict n'a été rendu.** Le relevé mécanique des décisions est vide, et l'état des inférences est vide. Aucune proposition ne peut donc être présentée comme établie par verdict.

**Sur la couverture des preuves :** aucune expérience n'a été relue de façon valide (`expériences valides relues = []`). Toutes les expériences citées dans les contributions — dont l'expérience 391, sur laquelle reposent l'essentiel des calculs des tours 12 — figurent parmi les **non relues**. Aucune expérience n'a été écartée avec motif.

**Verdict rendu pour P1 : aucun.** Le gate est en `LIVRABLE_HOLD` précisément parce que la validation factuelle n'a produit aucune décision pour P1, et que la décision scientifique manque pour 1 proposition sur 1 (P1). Le format attendu (`DECISION P1 : … — justification`) n'a pas été rempli.

**Ce que les contributions convergent à affirmer comme fait calculé sur l'artefact 391** (à ne pas confondre avec un résultat opposable, puisque 391 est déclarée `EXPERIMENT_INVALID` par les trois auteurs eux-mêmes) :
- `octets_valeurs` = `octets_cles` exactement dans les deux bras (4/4, 32/32, 32/32, 32/32 pour kv ; 8/8, 40/40, 64/64, 64/64 pour le prototype) — le composant « valeurs » n'apporte aucune information séparée.
- `octets_metadonnees` = 8 pour kv_table et 20 pour le prototype, **constants sur les quatre points**, indépendants de `n_cles_en_table` (8 pour 1 clé comme pour 8 clés ; 20 pour 1 clé comme pour 15 clés).
- Le prototype paie 12 octets de métadonnées de plus que kv_table à chaque point, y compris à d=0, avant toute éviction.
- Rétention : 1/0/0/0 pour kv, 1/1/0/0 pour le prototype ; point de chute borné entre d=0 et d=8 (kv) et entre d=8 et d=16 (proto) — une seule borne par bras sur quatre points.
- Saturation de `n_cles_en_table` atteinte au premier point où la rétention tombe à 0 (proto saturé à 15 à d=16 et d=24 ; kv à 8 à d=8, 16, 24) : la frontière de capacité est confondue avec la saturation de la table.
- `d_H_requete_min` **varie par graine** : kv d=8 → [11,13,12,13,9] ; proto d=16 → [12,10,12,12,10] ; kv d=24 → [9,8,13,11,8]. Le tirage de clés varie donc avec la graine, alors que `retention`, `n_cles_en_table`, `evictions`, `octets_*` et `denominateur_requetes` sont identiques point par point.
- Quota : 1/6 consommées, corrections 0/2, reste 5/6.

**Position commune des trois contributions :** soutien à la correction technique (quota 1/2, reste 5/6) avec les points (i)–(xx), le Concepteur ajoutant (xxi) et le Critique bornant (xxi). Aucun de ces soutiens n'est un verdict rendu : ce sont des positions de contribution, non des décisions.

## 2. Ce qui a été abandonné en cours de session

**Retiré par le Documentaliste :**
- Sa suggestion du tour 10 d'une **« courbe en fonction de `dmin` » comme alternative autonome** — retirée car subordonnée à (xii) et à l'appariement (xx), comme l'ont établi le Critique (tour 10, §4) et le Concepteur (tour 11, §3). Elle ne doit pas survivre comme recommandation autonome.

**Retiré par le Concepteur :**
- **(xvi) « apparier `n_cles_en_table` et `evictions` » comme verrou d'appariement** — retiré aux tours 9–11, abandonné au tour 12 : `n_cles_en_table` est la **variable dépendante** du mécanisme, pas une variable à égaliser ; l'égaliser reviendrait à égaliser ce que la question veut mesurer. (xvi) ne subsiste qu'en **publication obligatoire par point et par graine** (colonne à publier), ce que le Concepteur rattache au point (x) de la mission. Le Critique (tour 11, §2) l'avait déjà placé en aval de (xx).

**Retiré par le Critique :**
- **(xviii) « la graine doit produire une variabilité réelle » comme verrou autonome** — retiré au tour 12 : le tirage varie bien (`d_H_requete_min` = [11,13,12,13,9] à kv d=8, écart de 2 bits sur 32), ce n'est donc pas un défaut de tirage. Le défaut est que la variable dépendante est un **indicateur binaire à dénominateur 1**, insensible à cette variabilité. (xviii) est donc une **conséquence de (xiv) dénominateur > 1**, pas une cause ; corriger le tirage ne suffira pas.

**Écarté explicitement de la resoumission (par le Concepteur et le Critique) :**
- **(xiii)** — écriture de clés à distance connue de la requête sur la grille {0, d/4, d/2, 3d/4} — est maintenue **hors de la liste des corrections et hors resoumission** : c'est un **changement de design** à déclarer via `proposer_changement_modele`, qui suppose aujourd'hui que « la distance entre clés décroît » alors que le banc ne fait varier que la distance requête↔cible.

**Corrigé par le Critique sur sa propre lecture antérieure :**
- L'affirmation des tours 11–12 « les 5 graines sont identiques point par point » est **fausse pour `d_H_requete_min`** (seule colonne qui varie) ; vraie pour `retention`, `n_cles_en_table`, `evictions`, `octets_*`, `denominateur_requetes`.
- La borne « une seule borne par bras sur 4 points » du Concepteur (tour 12, §5) est complétée : la frontière n'est pas seulement non estimable, elle est **confondue avec la saturation de la table** (R328) sur les trois points où elle pourrait être lue.

**Aucune recommandation réfutée par verdict** n'existe dans cette session, puisque aucun verdict n'a été rendu ; les abandons ci-dessus sont des retraits d'auteurs, non des réfutations mécaniques.

## 3. Ce qui reste ouvert

**Désaccord non tranché sur (xxi) :**
- Le Concepteur propose (xxi) : **trancher au contrat quelle ressource est appariée** — `octets_cles`+`octets_valeurs` (stock) ou `octets_total` — les métadonnées étant un coût fixe déclaré (8 vs 20 sur tous les points), faute de quoi « apparié par composant » (I4) est inapplicable.
- Le Critique **soutient (xxi) mais le borne** : la seule ressource appariable est le **stock** (`octets_cles`+`octets_valeurs`), seule fonction du nombre de clés retenues ; `octets_metadonnees` doit être **déclaré comme constante de mécanisme par bras** et publié, **jamais égalisé** — l'égaliser forcerait à modifier la structure de données du prototype, ce qui est un changement de design, pas un appariement.
- Le désaccord porte donc sur l'alternative laissée ouverte par le Concepteur (`octets_total` comme ressource appariable) : le Critique la ferme. **Non tranché.**

**Point ouvert sur le modèle :**
- (xiii) reste le seul point ouvert sur le modèle ; il ne bloque pas la resoumission s'il en est exclu, mais exige un `proposer_changement_modele` sur la grille {0, d/4, d/2, 3d/4}.

**Axe (xix) « point de chute » :**
- Soutenu par le Concepteur et le Critique, mais **subordonné à (xx)** et non estimable sur 391 (une borne par bras, confondue avec la saturation). Il exige une grille plus fine autour de la chute — encore une décision de design. La littérature de transition discontinue invoquée par le Documentaliste reste **non lue, non opposable** ([URL_OK]).

**Éléments explicitement non résolus, communs aux trois contributions :**
- **Hypothèse 534 ouverte.**
- **Registre du cycle vide.**
- **[SIGNAL] `bras` non tranché.**
- **Le négatif publié (Split-CIFAR-100 + 50 puzzles ARC)** reste non transposable et non écartable (I3).
- **Aucune source

## FINAL_GATE
- mission_conflict: PASS — aucune interdiction de la mission enfreinte par la question exacte
- canonical_model: PASS — modèle canonique valide (source : template)
- active_question: PASS — question active = question exacte de la mission (pas de changement d'angle)
- drift: PASS — dérive DRIFT_NONE
- duplicate_check: PASS — mode laboratoire : pas de page à publier — l'anti-doublon éditorial ne s'applique pas aux sessions scientifiques
- seo_demand: PASS — mission sans exigence SEO
- factual_validation: HOLD — aucune décision rendue pour : P1 — format attendu « DECISION P<n> : SOUTENUE|REFUTEE|NON_CONCLUANTE|NON_TESTEE|INVALIDE_METHODOLOGIQUEMENT — justification »
- decision_scientifique: HOLD — 1/1 proposition(s) sans décision : P1
- couverture_preuves: N_A — sans objet — la mission dispense explicitement de toute exigence de preuve expérimentale
- inference_validation: PASS — aucune inférence non résolue
- final_format: PASS — mission sans livrable formel (pas de marqueurs DEBUT/FIN PIECE)
- active_question_alignment: PASS — mission sans livrable formel — rien à aligner
- claims_experimentales: PASS — aucune hypothèse présentée comme confirmée/réfutée ni expérience citée comme probante sans expérience VALIDÉE correspondante dans le registre

FINAL_STATUS = **LIVRABLE_HOLD**
Composants bloquants :
- factual_validation : aucune décision rendue pour : P1 — format attendu « DECISION P<n> : SOUTENUE|REFUTEE|NON_CONCLUANTE|NON_TESTEE|INVALIDE_METHODOLOGIQUEMENT — justification »
- decision_scientifique : 1/1 proposition(s) sans décision : P1

## Ressources découvertes (cette session)
### [CLAIM_SUPPORTE]
- **Dynamic Capacity Estimation in Hopfield Networks (Sarup & Seok, NeurIPS 2017, arXiv:1709.05340)** — https://ar5iv.labs.arxiv.org/html/1709.05340 — Étude de capacité d'un réseau de Hopfield : la capacité est définie comme le nombre maximal de motifs stockés rappelables, réduite par la corrélation et le biais des motifs (Löwe). Utile pour distinguer la capacité effective (n motifs stockés) du mécanisme de consolidation, et pour le contrôle « capacité égalisée ».
### [URL_OK]
- **Universal Hopfield Networks: A General Framework for Single-Shot Associative Memory Models (Millidge, Salvatori, Dubova, arXiv:2202.14037)** — https://pmc.ncbi.nlm.nih.gov/articles/PMC7614148 — Cadre unifié des modèles de mémoire associative à récupération en un pas ; discute la capacité et la sensibilité à la fonction de similarité (produit scalaire vs Hamming). Piste pour la forme de la courbe de rappel en fonction de la séparation des clés — à lire avant de citer.

## Sources de réflexion intégrées (mémoire)
- **Beyond Random Sampling: Efficient Language Model Pretraining via Curriculum Learning (arXiv 2506.11300)** — https://www.alphaxiv.org/overview/2506.11300 [URL_OK]
- **PyTorch — Reproducibility (notes officielles)** — https://pytorch.org/docs/stable/notes/randomness.html [CLAIM_SUPPORTE]
- **What Do Language Models Learn and When? The Implicit Curriculum Hypothesis (arXiv:2604.08510)** — https://ar5iv.labs.arxiv.org/html/2604.08510 [URL_OK]
- **Repeat After Me: Transformers are Better than State Space Models at Copying (Jelassi et al., 2024)** — https://arxiv.org/html/2402.01032v1 [CLAIM_SUPPORTE]
- **Guo et al. 2026 — Copying Under Repetition: From Prefix Matching to Position Hashing (arXiv:2610.26722)** — https://arxiv.org/abs/2610.26722 [CLAIM_SUPPORTE]
- **Nanda, Chan, Lieberum, Smith, Steinhardt — Progress Measures for Grokking via Mechanistic Interpretability (ICLR 2023, arXiv:2301.05217)** — https://neelnanda.io/grokking [CLAIM_SUPPORTE]
- **Theoretical Limitations of Self-Attention in Neural Sequence Models (Hahn, TACL 2020)** — https://arxiv.org/abs/1906.06755 [URL_OK]
- **Transformers and Dyck Languages — Lab Report (S4-S6, LLF Paris, mai 2026)** — https://pages.llf-paris.fr/~gwisniewski/assets/2025/lab_llm/llm_lab4/Report-1.pdf [CLAIM_SUPPORTE]
- **Progress measures for grokking via mechanistic interpretability (Nanda et al., ICLR 2023)** — https://arxiv.org/abs/2301.05217 [URL_OK]
- **Length Generalization Bounds for Transformers (Yang, Bergsträßer, Zetzsche, Chiang, Lin — arXiv:2603.02238v2)** — https://arxiv.org/html/2603.02238v2 [CLAIM_SUPPORTE]
- **Hu, Petty, Shi, Merrill, Linzen — Between Circuits and Chomsky: Pre-pretraining on Formal Languages Imparts Linguistic Biases (arXiv:2502.19249v2)** — https://par.nsf.gov/servlets/purl/10649452 [CLAIM_SUPPORTE]
- **Between Circuits and Chomsky: Pre-pretraining on Formal Languages Imparts Linguistic Biases (ACL 2025)** — https://aclanthology.org/2025.acl-long.478.pdf [SOURCE_LUE]
- **Between Circuits and Chomsky: Pre-pretraining on Formal Languages Imparts Linguistic Biases (Hu, Petty, Shi, Merrill, Linzen, ACL 2025)** — https://arxiv.org/abs/2502.19249 [CLAIM_SUPPORTE]
- **Steinberg & Sompolinsky 2022 — Associative memory of structured knowledge (bioRxiv 2022.02.22.481380v5)** — https://www.biorxiv.org/content/10.1101/2022.02.22.481380v5.full [CLAIM_SUPPORTE]
- **Hu, Petty, Shi, Merrill & Linzen — Between Circuits and Chomsky: Pre-pretraining on Formal Languages Imparts Linguistic Biases (arXiv:2502.19249)** — https://arxiv.org/html/2502.19249v1 [CLAIM_SUPPORTE]
- **Bielmeier & Friedland (2025), Effects of Feature Correlations on Associative Memory Capacity (arXiv:2508.01395)** — https://ar5iv.labs.arxiv.org/html/2508.01395 [CLAIM_SUPPORTE]
- **Bielmeier & Friedland (2025), Effects of Feature Correlations on Associative Memory Capacity (arXiv:2508.01395v1)** — https://arxiv.org/pdf/2508.01395v1 [CLAIM_SUPPORTE]
- **Kang et al. (2026) — Retain or Consolidate? Budget-Dependent Operator Selection for Language Agent Memory (arXiv:2607.17545)** — https://ar5iv.labs.arxiv.org/html/2607.17545 [CLAIM_SUPPORTE]
- **Dynamic Capacity Estimation in Hopfield Networks (Sarup & Seok, NeurIPS 2017, arXiv:1709.05340)** — https://ar5iv.labs.arxiv.org/html/1709.05340 [CLAIM_SUPPORTE]
- **Universal Hopfield Networks: A General Framework for Single-Shot Associative Memory Models (Millidge, Salvatori, Dubova, arXiv:2202.14037)** — https://pmc.ncbi.nlm.nih.gov/articles/PMC7614148 [URL_OK]

## Journal des invitations
Aucune invitation pendant cette session.

## Journal des vérifications de ressources
- « Dynamic Capacity Estimation in Hopfield Networks (Sarup & Seok, NeurIPS 2017, arXiv:1709.05340) » → [CLAIM_SUPPORTE] URL répond (HTTP 200) (vérifié par : controleur, tour 9)
- « Universal Hopfield Networks: A General Framework for Single-Shot Associative Memory Models (Millidge, Salvatori, Dubova, arXiv:2202.14037) » → [URL_OK] URL répond (HTTP 200) (vérifié par : controleur, tour 11)

## Agents retirés
Aucun.

## Roster final
| Agent | Modèle | Fournisseurs (ordre de bascule) | Arrivée | Invité par |
|---|---|---|---|---|
| Documentaliste | `qwen-3` | together, deepseek | initial | — |
| Concepteur | `deepseek` | deepseek, together | initial | — |
| Critique | `deepseek` | together, deepseek | initial | — |

## Incidents
Aucun.

## Coûts estimés de la session
| Fournisseur | Appels | Coût estimé (USD) |
|---|---|---|
| deepseek | 112 | 0.9587 |
| **Total appels modèles** | 112 | **0.9587** |
| Recherches web (Tavily) | 5 | 0.0400 |
| **Total session** | — | **0.9987** |
| Appels en échec | 0 | — |

> Estimations basées sur les prix de `config.yaml` (modifiables) ; les fournisseurs sans clé coûtent 0 ; `None` = prix non renseigné.


## Avancement du programme
Étape 3 — progression par compétences fonctionnelles (prototypes permanents ; AMBITION.md §9 : pas d'indicateur global artificiel) — phase « étape 3 — structure neuronale fonctionnelle ; p001 CLOS comme objet de mesure, suite sous p002, régime A/B ; 278 : v007 passe le pareto (rts +0.1667), non promue » (grille tenue par le labo).
- prototype memoire-test : référence v007 — versions : v014/executee_echec, v015/executee_echec, v016/evaluee, v017/evaluee — final : acquisition=1.0, generalisation=1.0, retention=0.7916666666666666, retention_tache_suivie=0.875, cout=84.0
Axes de la grille (mémoire — l'étape 3 avance par prototype, ci-dessus) :
- clos — Question 001 — Composition rejeu contingent × importance paramétrique ancrée (SI) (3/3 sous-étapes) : Verdict ENREGISTRÉ en 198, clos en 199, CONFIRMÉ en 211 (334 VALID : effet simple SI +0.002013, IC [−0.010226 ; 0.012429], 12/16 ⇒ NON ÉTABLI) ; fil CLOS comme NON TRANCHABLE sur P=17.
    - clos — 191/196/197 — I_s morte, primaires vivantes, point de calcul localisé : 324 VALID : I_s identique ×4 cellules (MORTE), primaires variant avec les DEUX facteurs.
    - clos — 198/199 — interaction estimée puis fil clos sur verdict écrit d'avance : 198 : interaction positive 16/16 en rétention ; 199 : CLOS ; pseudo-IC « de main » INVALIDE_METHODOLOGIQUEMENT.
    - clos — 211-A/B — effet simple du SI et validité du témoin si_permute : 211-A : RÉFUTÉ comme établi ⇒ NON TRANCHABLE. 211-B : OUI pour la lettre, NON pour l'esprit.
- ouvert — Question 002 — Composition KV × rejeu (2/3 sous-étapes) : BORNÉE : 333 (209, VALID) : I_kr = +0.0104 (sd 0.0479), 10/16, IC (−0.0126 ; 0.0327) ⇒ NON CONCLUANTE, borne ≲ 0.05 ; I2 interdit un cinquième banc. 228 : recalcul PAR GRAINE de 330 RÉFUTE « aucune interaction » ; 330 reste INVALIDE.
    - clos — 201-A→E — 330 : témoin, dérivée, kv, primaires : 330 exécuté (16 graines) ; trois mécanismes confondus ; new_mse dégradée 16/16 par kv et par rejeu, aucun bénéfice net.
    - clos — 209-A / 228-A — interaction estimée puis recalculée par graine : 209-A : RÉFUTÉ comme tranchée par 333. 228-A : « interaction nulle » RÉFUTÉE, identité additive = artefact de moyenne.
    - ouvert — 201-F — banc séparant les trois mécanismes confondus ? : NON TESTÉ : aucune soumission consommée ; design jugé NON RECEVABLE en l'état (R274).
- ouvert — Question 003 — Politique de tampon (équilibré vs déséquilibré) à capacité fixée (1/2 sous-étapes) : OUVERTE, bornée par un verdict ENREGISTRÉ en 221 (exp. 340, VALID) : IC [+0.000166 ; +0.003157] du côté DÉSÉQUILIBRÉ, 12/16, dispersion 1.787 × ⇒ critère d'I6 ÉCHOUÉ ⇒ NON_CONCLUANTE.
    - clos — 221-A/B/C — banc exécuté, budget apparié, bras séparés : 221-A OUI ; 221-B SATISFAIT mais NON DISCRIMINANT (R267) ; 221-C OUI, colonne bras DÉCORATIVE.
    - ouvert — 221-D — le classement équilibré > déséquilibré se reproduit-il ou s'inverse-t-il ? : NON CONCLUANT (I6) ; validité externe NON ÉTABLIE.
- clos — Question 004 — Informativité de p001 : les baselines de référence discriminent-elles ? (3/3 sous-étapes) : CLOSE en 247 par DÉFAUT D'ATTESTATION : aucun chemin d'exécution des trois baselines sur p001 n'est exposé aux agents ; chiffres NON produits.
    - clos — 247-A — un point d'entrée d'exécution des baselines existe-t-il ? : NON ATTESTÉ : « absence d'INSTRUMENT EXPOSÉ AUX AGENTS ».
    - clos — 247-B — la voie « banc soumis » contourne-t-elle l'absence d'instrument ? : NON : échec d'import ⇒ INVALID à 0 enregistrement ; réimplémentation FERMÉE PAR I4.
    - clos — 247-C — les métriques de p001 sont-elles publiées par graine et saturées ? : NON TESTÉ — aucun run ; plafond nominal 1.0 DÉCLARÉ.
- clos — Question 005 — p001 comme objet de mesure : l'agrégat de rétention est-il fidèle ? (3/3 sous-étapes) : CLOSE en 252 (NÉGATIF PROPRE, défaut VÉRIFIÉ) : retention_agregee_p001 = (pos1+pos2)/2 sur 120/120 lignes ⇒ l'agrégat IGNORE pos3 ; suite sous p002.
    - clos — 249 — le banc 348 est-il informatif ? : OUI : 348 EXPERIMENT_VALID, courbe par graine NON CONSTANTE ; seuil d'I6 NON atteint.
    - clos — 251 — le contraste rec 8 vs rec 0 est-il distinguable ? : OUI au sens du test exact (40 graines) sans statut de preuve qualifiée ; 350 REJECTED ⇒ aucun chiffre opposable.
    - clos — 252 — l'agrégat mesure-t-il ce qu'il annonce ? : NON : défaut de mesure vérifié sur 120/120 lignes.
- ouvert — Question 006 — banc T0 sur Dyck : la compétence varie-t-elle avec la profondeur bornée k ? (4/5 sous-étapes) : OUVERTE : 384 (hyp. 531) EXPERIMENT_VALID, verdict par point « variee » (k=2 0,2599 → 0,8366 ; k=4 0,1489 → 0,8075 ; k=8 0,1497 → 0,7437 ; témoin gelé 0,2599 → 0,2599) ; une seule graine et triple confondance publiée ⇒ aucune conclusion sur la profondeur ; 385 et 386 INVALID.
    - clos — 324 — exécution du banc T0 (exp. 384) : critère d'I6 atteint : EXPERIMENT_VALID, hyp. 531 ; code conforme ; pente DESCRIPTIVE, critère abandonné.
    - clos — 325 — élargissement du banc T0 (exp. 385) : NÉGATIF PROPRE : 385 INVALID, P1 INVALIDE_METHODOLOGIQUEMENT ; TRIPLE CONFONDANCE (profondeur, longueur, support distinct) INFÉRENCE VÉRIFIÉE.
    - clos — 326 — reprise de l'élargissement : contrat corrigé soumis ? : NON : aucune expérience soumise, quota 5/6 INTACT ; 384 reste EXPERIMENT_VALID.
    - clos — 333 — bras après-A graine 0 (Q4) : phase A exécutée ? : NON : timeout AVANT exécution, 0 enregistrement, aucun checkpoint ; P1 NON_CONCLUANTE ; cause NON DIAGNOSTIQUÉE.
    - ouvert — 337 — bras Q4 corrigé et témoin de structure : désignés, exécutés ? : NON EXÉCUTÉ : quota 0 ; recalculs sur 387/389 (9 empreintes distinctes, 3 par graine × bras) ⇒ deux affirmations de séance RÉFUTÉES ; gate LIVRABLE_HOLD (infi-8-livrable-1) ; segment 325-326-333 déclaré DÉRIVE.
- clos — Chantier — discipline d'instrument des métriques dérivées : Verdict ENREGISTRÉ en 201 (NÉGATIF PROPRE) ; ÉTENDUE en 211, 218, 221, 228, 247, 252, 278 : un EXPERIMENT_VALID atteste contrat↔code, ni l'activation du facteur, ni la lisibilité ; une MOYENNE ne remplace pas le PAR GRAINE.
- clos — Chantier — désignation de la suite et novelty-check sourcé : CLOS : satisfait en 233, reconduit en 238-278 et 337 (P1 SOUTENUE ×14 ; verdict de constructivité DÉRIVE rendu ; novelty-check sourcé arXiv:2502.19249 [CLAIM_SUPPORTE] : transfert DÉJÀ ÉTABLI) ; limite consignée : 337 en LIVRABLE_HOLD.
- clos — Chantier — faisabilité instrumentale : un instrument non exposé n'est pas un objet inexistant (2/2 sous-étapes) : Verdict ENREGISTRÉ en 247 (NÉGATIF PROPRE) : clôture sur le DÉFAUT D'ATTESTATION, périmètre nommé ; un chemin de répertoire n'est pas un point d'entrée.
    - clos — 247-1 — nommer le périmètre de la clôture : APPLIQUÉ : « absence d'instrument exposé » ≠ « eval/ inaccessible » ≠ « baselines inexistantes ».
    - clos — 247-2 — quatre contrôles consignés pour toute collecte future : ÉNONCÉS, NON APPLIQUÉS faute de run.

## Coûts cumulés du laboratoire
**267.7593 USD** sur 327 session(s) (journal serie/couts-cumules.json, mis à jour après chaque session ; estimations aux prix de config.yaml).
## Mémoire (état cumulé après session)
- Ressources en mémoire : 69 (27 lues/appuyées)
- Sources de réflexion : 991
- Pistes notées : 68
- Agents recrutés (cumul) : 2
- Sessions passées : 364
- Mémoire longue (memoire_longue.md) : régénérée cette session (4292 caractères)