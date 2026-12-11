# Pilote B v5 — rapport de qualification

**Périmètre.** Lot de réglage seulement : F1-T00 à T07 (4 stationnaires avec pseudo-bascule, 4 avec changement). Aucun monde d’estimation ni lot réservé n’a été généré ou ouvert. SHA-256 vérifié avant lancement et après exécution : `c7d58c91bc982bcea321a92cfe5493d2c3a7c3d293cb2ee25c9453f0dc465b96`.

## Résultat

Les six bras ont terminé les huit mondes; les 48 fenêtres principales sont complètes. Le contraste de réglage `B_o − B_u` vaut en moyenne **+0,0270 NMSE** (les différences appariées changent de signe entre mondes). Sur ce petit lot de réglage, il ne montre donc pas d’avantage descriptif de la sélection orientée. Ce n’est ni un test confirmatoire ni une estimation d’effet généralisable.

| Bras | NMSE moyen de réparation | Opérations moyennes / monde (transfert inclus) | Maximum observé | Pic mémoire logique |
|---|---:|---:|---:|---:|
| B_o | 0,8833 | 41,36 M | 41,84 M | 31 412 o |
| B_u | 0,8563 | 41,28 M | 41,59 M | 31 412 o |
| B_a | 1,0271 | 28,85 M | 29,22 M | 21 556 o |
| B_c | 1,0715 | 57,29 M | 58,03 M | 24 076 o |
| F | 1,0873 | 41,01 M | 41,39 M | 31 412 o |
| R | 0,0286 | 12,10 M | 12,46 M | 4 996 o |

Ces moyennes portent sur les huit mondes de réglage; R est le témoin lisant l’historique complet. Le R faible rappelle qu’un projecteur rang 8 perd beaucoup d’information pour les cibles F1 tirées ici; il ne constitue pas un résultat sur l’efficacité de B_o.

Sur les 400 blocs adaptatifs, 255 propositions ont été acceptées, 145 refusées et aucune n’était absente. Les taux par bras figurent dans `resultats-reglage/metrics.csv`; F accepte en ombre mais installe toujours P. Les tests unitaires couvrent séparément les absences de candidat.

Les huit certificats de collision ont passé la construction et le rejeu. Les écarts analytiques Δ vont de 0,4284 à 0,4870; les erreurs absolues maximales observées sont inférieures à `1e−10` pour la reconstruction et l’égalité des codes. `D_info` va de 0,8393 à 0,9333 : sur ces sondes indépendantes, les deux lecteurs OLS ajustés sur h sont presque exacts, tandis que ceux ajustés sur Ph perdent une grande part de la variance cible. Ce diagnostic établit une perte pour le projecteur et les générateurs de ce pilote, pas la fréquence de collisions naturelles.

Le coût agent total enregistré est **1,775 G opérations** sur 48 bras-mondes, inférieur au plafond de réglage de 4,8 G. Le maximum par bras-monde est 58,03 M, transfert inclus sous 100 M; le transfert utilise au plus 343 329 opérations, sous son sous-plafond de 2 M. Le temps de calcul mesuré pour le lot final est 173,2 s. Les diagnostics évaluateur sont séparés : 3,21 M opérations de certification et 38,15 M pour D_info.

## Contrôles effectués

- Sept tests passent : SHA du préenregistrement, PCA déterministe/orthonormale, ordre des événements à `a_k`, acceptation/refus/absence/F, appariement des observations, retours et délais, certification, D_info, plafonds et transfert.
- L’audit indépendant `audit_results.py` régénère les huit mondes, vérifie les empreintes, les 4 096 émissions et retours par bras, les délais appariés (`due=i+1+d`), les fenêtres et scores préquentiels; résultat : **PASS**.
- Au pas `a_k`, le test impose un retour du bloc et un retour ordinaire à la même échéance et vérifie l’ordre bloc → installation → retour ordinaire → émission. Le score utilise la prédiction effectivement émise; la mise à jour ordinaire utilise le projecteur installé. Les retours sont intégrés une fois au plus.
- Les cibles ne sont pas dans l’objet remis aux bras. Elles restent côté évaluateur jusqu’à leur échéance. Les bras reçoivent les six canaux présents et construisent leur historique avec leur fenêtre locale.
- Le transfert réinitialise tête et état, hérite uniquement du projecteur compact, forme son historique depuis les observations de contexte, prédit avant d’utiliser les retours échus et censure ceux non reçus à la 128e émission.

## Écarts et limites à résoudre avant l’estimation

1. **Mémoire.** Le compteur de 31 412 octets mesure le contenu numérique canonique supposé stocké en float32 et les états comptabilisés par le code; il exclut les conteneurs et l’interpréteur Python. Or les projecteurs et têtes sont exécutés comme listes Python de flottants. Le pilote respecte donc le plafond sous ce modèle logique, mais ne démontre pas que l’empreinte mémoire réelle de l’implémentation reste sous 32 Kio. Cette convention n’est pas explicitée dans la v5 gelée. Il faut soit confirmer que le plafond porte sur le payload logique, soit compacter et mesurer les états réels avant d’ouvrir l’estimation.
2. **Tâche de transfert.** La v5 dit « tâche neuve » sans fixer sa distribution complète. Le choix d’implémentation a tiré de nouveaux coefficients normalisés dans le même sous-espace des quatre directions F1, avec nouvelles observations et nouveau bruit. Le transfert mesuré est donc une recombinaison de coefficients dans F1, pas une généralisation à une nouvelle famille ni à un nouveau sous-espace. Confirmer que cette opérationnalisation correspond à l’intention avant les 24 mondes.
3. **Portée des réglages.** Le contraste primaire est complet, mais huit mondes servent à la qualification; ils ne permettent pas de choisir ni de valider une hypothèse d’efficacité. Les résultats de réglage ne doivent pas servir à retoucher les bras avant l’estimation.

Le lecteur auxiliaire est une passe déterministe de LMS normalisé (η=1) sur les 32 retours récents, avec codes mis en cache et reprojetés seulement si P change. Le cache conserve les mêmes codes que leur recalcul sous P; l’ordre de retours et les poids sont inchangés. La PCA de B_c est calculée exactement via la matrice de Gram en espace-échantillons, algébriquement équivalente à la covariance 54×54, pour réduire le workspace.

Le premier essai incomplet, dû à une reprojection redondante du lecteur auxiliaire et à des défauts d’ordonnancement/censure ensuite corrigés, est conservé dans `incidents/`. Il n’entre pas dans les résultats ci-dessus. Les paramètres, graines, sources, empreintes, flux, retours, blocs et diagnostics du passage final sont archivés dans `resultats-reglage/`.

## Reproduction

Depuis un environnement Python 3.11, sans dépendance tierce :

```bash
cd forum/recherche-ia/b_pilote
python3 -m unittest -v
python3 experience.py
python3 refresh_diagnostics.py
python3 audit_results.py
```

`experience.py` crée `resultats-reglage/` et refuse de l’écraser; pour une nouvelle exécution, archiver d’abord ce dossier sous un nouveau nom. Le script ne contient aucune génération du lot d’estimation.

## Décision

**Ne pas ouvrir les 24 mondes d’estimation tout de suite.** Le flux causal, les collisions, le transfert et les plafonds du compteur logique sont techniquement qualifiés sur les huit mondes. Avant l’estimation, il reste à décider si le plafond mémoire est un budget de représentation logique ou de mémoire réelle, et à confirmer que le transfert par nouveaux coefficients dans le même sous-espace est l’opérationnalisation voulue. Aucun changement n’a été apporté au préenregistrement gelé.
