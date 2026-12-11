# Qualification des corrections du pilote B — 20 novembre 2026

## Résumé

La v5 gelée a été conservée octet pour octet : SHA‑256 `c7d58c91bc982bcea321a92cfe5493d2c3a7c3d293cb2ee25c9453f0dc465b96`. L’amendement d’interprétation et de transfert est dans [`../AMENDEMENT-B-V5-2026-11-20.md`](../AMENDEMENT-B-V5-2026-11-20.md); le fichier source gelé n’a pas été modifié.

Les résultats pré-amendement ont été archivés sous [`archives/reglage-pre-correctifs-20261120/resultats-reglage-original/`](archives/reglage-pre-correctifs-20261120/resultats-reglage-original/). Les 15 fichiers sont vérifiés contre `ARCHIVE-SHA256.json`. Seuls les huit mondes de réglage ont été rejoués. Les 24 mondes d’estimation et les lots réservés sont restés fermés.

## Mémoire logique et transfert

Le schéma de comptage est canonique : float32 et uint64 définissent des tailles logiques, pas le stockage effectif de toutes les valeurs Python. Il déduplique chaque record partagé, compte ses références, les générateurs PCG64, les deux copies de têtes et l’état du bloc. Les espaces temporaires sont mesurés à part du plafond persistant de 32 768 octets. Le fichier [`resultats-reglage/memory.jsonl`](resultats-reglage/memory.jsonl) donne les catégories et les pics par phase; l’audit vérifie les sommes de catégories, le transfert et la cohérence avec le scalaire exporté.

| Mesure | Résultat du rejeu |
|---|---:|
| Pic persistant logique | **27 413 o**, F1-T05 / B_u, phase `training_step` |
| Marge sous le plafond persistant | **5 355 o** |
| Workspace estimé maximal | **11 104 o**, proposition B_c, F1-T00 |
| Maximum persistant + workspace estimé | **33 363 o**, proposition F1-T05 / F (24 779 + 8 584); workspace distinct, non soumis au plafond persistant |
| Pic persistant de transfert | **3 916 o**, F1-T00 / B_o |
| RSS maximal du processus entier | **319 258 624 o (304,47 Mio)**, évaluateur et journaux inclus; descriptif, non comparable au budget logique agent |

Au pic persistant de 27 413 octets : 73 historiques uniques représentent 15 768 o; leurs champs et indicateurs 4 599 o; 64 codes auxiliaires 2 304 o; références tampon/cache/retours 584 o; projecteurs courant et candidat 3 456 o; trois têtes de neuf poids 108 o; identifiants consommés du bloc 208 o; métadonnées du bloc 52 o; états PCG64 74 o; métadonnées de reprise 44 o; fenêtre 216 o. La somme vaut 27 413 o. Le projecteur `P` du bloc est une référence vers le projecteur courant, pas une seconde matrice.

Pendant le transfert, le code copie le projecteur courant des bras compacts puis libère l’ancien projecteur, les anciens poids, tampon, records, codes auxiliaires, fenêtre, bloc et générateurs d’apprentissage. Les journaux et métriques d’audit restent dans l’enveloppe Python mais ne sont lus par la politique. Le nouvel état compté comprend le projecteur transmis, la tête nulle puis entraînée, la fenêtre neuve et les historiques bruts en attente. `R` reste une référence pleine-histoire sans projecteur transmis. Les cibles en attente restent du côté évaluateur jusqu’à leur échéance.

## Comparaison au réglage archivé

Le comparateur trouve, sur 48 bras-mondes :

- **0 différence** sur les métriques de la phase principale, ses fenêtres, ses flux de cible/délais, ses ordres de retour et ses coûts avant transfert;
- **0 différence** sur les 4 096 émissions de chaque bras-monde;
- journaux de blocs identiques;
- **48 scores de transfert différents**. Le coefficient de cible garde le flux apparié dérivé du lot et du monde; les observations, le bruit et les délais utilisent maintenant des flux neufs et séparés par lot. Les coûts d’opérations de transfert peuvent donc aussi changer, en raison des échéances différentes. Ce changement est attendu et n’altère pas la phase principale.

Le rejeu compte 128 émissions de transfert dans chacun des 48 bras-mondes. Les flux et délais de transfert sont générés une fois par monde puis partagés entre bras; l’audit confirme l’identité des manifestes de graines. Le transfert reste sous 2 M d’opérations par bras et dans le plafond total de 100 M par bras-monde.

| Coût mesuré | Résultat |
|---|---:|
| Opérations cumulées, 8 mondes × 6 bras, transfert inclus | **1 775 078 937** |
| Maximum par bras-monde | **58 027 396** |
| Maximum transfert par bras | **341 932** |
| Durée du rejeu | **205,1 s** |

L’audit final rend `PASS` sur 8 mondes, 48 bras, 400 blocs, les 128 émissions par bras, les graines et appariements, les compteurs détaillés de mémoire et les plafonds. Les huit tests unitaires passent.

## Artefacts et reproduction

Code modifié ou ajouté : `agent.py`, `monde.py`, `diagnostics.py`, `experience.py`, `audit_results.py`, `test_pilote.py`, `refresh_diagnostics.py`, `compare_replays.py`. Résultats : `resultats-reglage/`, dont `memory.jsonl`, le manifeste, les flux, les métriques et leurs empreintes.

```bash
cd forum/recherche-ia/b_pilote
python3 -m unittest -v
python3 experience.py
python3 audit_results.py
python3 compare_replays.py \
  archives/reglage-pre-correctifs-20261120/resultats-reglage-original \
  resultats-reglage
```

Pour répéter, archiver d’abord `resultats-reglage/` : le script refuse de l’écraser. Le rejeu du générateur demeure strictement borné aux huit IDs `F1-T00` à `F1-T07` dans `experience.py`.

## Verdict

**Corrections qualifiées sur le lot de réglage.** Le plafond persistant logique est respecté selon le schéma amendé, le transfert est compté après réinitialisation effective et ses émissions sont vérifiées. La mémoire RSS du processus dépasse largement 32 Kio, mais inclut l’évaluateur, les données de monde et les journaux; elle est publiée séparément comme demandé et ne constitue pas le budget d’état logique de l’agent. La phase principale est inchangée; les scores de transfert ont changé parce que les flux d’environnement de transfert sont désormais séparés par lot.

La qualification ne constitue pas une analyse confirmatoire et n’utilise pas le contraste de réglage pour modifier le protocole. L’ouverture des 24 mondes reste une décision distincte.
