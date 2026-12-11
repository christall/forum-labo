# Mission 157 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (157)

### MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> À budget d'état compté des deux côtés dans le code (k scalaires par bras) et à n fixé d'avance par la taille d'effet détectable, la cascade d'états multi-états et la trace exponentielle simple produisent-elles des erreurs de rétention de la tâche 1 distinguables sur un banc contrôlé à deux tâches, une fois la précondition d'acquisition vérifiée contre un témoin M-nul écrit dans le code ?

**Invariants** :
I1. ÉTAT = SOURCES VIVANTES : lire SYNTHESE-TECHNIQUE.md (ch. 7, 10, 12) puis SYNTHESE-BANALISEE.md, puis inventaire_experiences ; ne pas ré-établir l'état depuis zéro.
I1bis. HÉRITAGE RÉEL, DÉCLARÉ : 300 est EXPERIMENT_VALID mais **0 enregistrement** et ses métriques bootstrap sont illisibles ; 298 (INVALID, **25 enreg.**) et 299 (INVALID, **0 enreg.**) ont pour cause commune le **nommage paramétré au CONTRAT** (`retention_t1__<forme>`, `n_scalaires_etat__<bras>`) — le code de 298 a bien substitué (`retention_t1__expo` lisible) ; 296/297 (VALID, 40 enreg.) sont des bancs de **trace exponentielle** (`n_scalaires_etat__expo`=2, `integral_reponse__expo`=1.75) et 297 montre une dispersion inter-graines de `retention_t1__expo` de 0.0098 à 0.4634 (5 graines) — n=5 n'y tranche rien. La 157 écrit son code, en dérivant de 298/300 (mêmes noms de poids).
I2. CONSTAT NON BLOQUANT : noter en une ligne que `lire_archives` s'arrête à `rapport_056` (24/11) alors que le registre va au 06/12, donc que l'exécution de la proposition 153 n'est **pas** documentable par archive ; le registre ne contient aucune expérience d'hypothèse 153+ distincte de 296/297/298/299/300. **Passer immédiatement à l'exécution** — aucune dépense de quota sur la traçabilité.
I3. PRÉCONDITION ACQUISITION, avant toute comparaison de rétention : (a) appariement `abs(acq_c − acq_n) < 0.05 × mse_paire` (seuil du code de 300, repris tel quel) ; (b) le signal appris doit dépasser un bras `M_nul_acquisition` **écrit dans le code** (M à zéro AVANT acquisition seulement, puis apprentissage et interférence normaux), avec règle d'inférence écrite d'avance : IC bootstrap 95 % de `acq[témoin] − acq[cascade]` excluant 0. **Aucun seuil en pourcentage** calibré sur l'écart observé. Un bras `M_nul_total` (zéro aux deux phases) est exécuté comme plancher arithmétique documenté, hors détente (b).
I4. n FIXÉ D'AVANCE par la taille d'effet détectable ; le contrat écrit le calcul de n et l'IC visé. Justification empirique : la dispersion de 297 (0.01→0.46) interdit n=5.
I5. VERROU D'ÉMISSION (R180) : chaque métrique déclarée doit être LISIBLE dans metrics.json avant toute conclusion ; une métrique émise mais non relisible est déclarée telle, jamais citée.
I5bis. VERROU DE NOMMAGE (cause réelle de 298/299) : le **contrat** déclare les noms **substitués, un par bras** (`retention_t1__cascade`, `retention_t1__expo`, …) et **aucune clé de contrat ne contient `<` ou `>`**. Une clé paramétrée invalide la mesure avant lecture.
I6. DÉFINITIONS EXACTES AU CONTRAT (R184) : `acquisition_t2` = erreur de reconstruction de la tâche 1 au point de mesure après acquisition ; `retention_t1` = erreur absolue post-interférence sur la tâche 1 (plus petit = meilleure rétention). Aucune métrique reprise sans définition vérifiée dans le code exécuté.
I7. DEUX PHRASES DE CLÔTURE ÉCRITES D'AVANCE (R185) : (i) précondition échouée → « fil clos sur banc insuffisant — non testé à cette conception » ; le rouvrir exige une modification de banc documentée, pas une mission d'affinage ; (ii) précondition passée et écart non distinguable de la variance → « écart non détectable à la résolution employée ». Un verdict est produit dans TOUS les cas.
I8. BUDGET D'ÉTAT COMPTÉ DES DEUX CÔTÉS, vérifié dans le code (nombre de scalaires d'état par bras), pas déclaré ; si les deux bras ne diffèrent pas par la structure d'état, la mission le déclare et le verdict porte sur ce constat.

**Hors périmètre** : nouvelle architecture neuronale, audit d'instrumentation du laboratoire, relecture seule de 300, dépenses externes, toute hypothèse non enregistrée.

**Ce que vous avez à faire** : (1) lire les synthèses et l'inventaire (I1, I1bis) ; (2) consigner le constat I2 en une ligne ; (3) écrire le contrat en 10 points avec n calculé, définitions exactes, règle d'inférence de la détente (b), noms exacts substitués par bras (I5bis) ; (4) écrire et soumettre le développement dérivé de 298/300, avec `M_nul_acquisition` et `M_nul_total` réellement implémentés ; (5) après exécution, vérifier I5bis puis I5 puis I3 AVANT toute lecture de rétention ; (6) produire le verdict de clôture (I7) avec la phrase appropriée.

**Contraintes** : quota de développement standard de la session (3 soumissions par défaut, consultable via verifier_fait_interface(quota_soumissions)) ; aucune nouvelle hypothèse hors registre ; le rapport contient le verdict de clôture dans tous les cas.

**Cette mission sert la finalité parce qu'elle tranche, positivement ou négativement, une hypothèse de mécanisme de crédit synaptique (axe crédit du PROGRAMME.md) et non un instrument du laboratoire.**
