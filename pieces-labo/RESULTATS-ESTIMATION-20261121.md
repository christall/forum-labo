# Estimation principale B v5 — 24 mondes (21/11/2026, instruction Christophe)

Exécutée avec `estimation.py` (nouveau lanceur, conforme au préenregistrement
gelé — SHA c7d58c91… vérifié avant exécution). Dossier `resultats-estimation/` :
manifeste, metrics.csv (144 lignes), analyse-principale.json, diagnostics,
certificats, blocks, memory, flux compressé, hashes.

## Résultats

| Grandeur | Valeur |
|---|---|
| Statut | **completed** — 24/24 mondes (F1-E00..E23, tous avec changement), 0 censure |
| Plafonds | ops max 58,2 M/100 M ; transfert 343 K/2 M ; mémoire 27,6 Ko/32 Kio — respectés partout |
| Durée / pic mémoire | 520 s / 285 Mo RSS |
| **Contraste primaire B_o − B_u** | **−0,0271** (moyenne descriptive, négatif = B_o favorisé) |
| **Intervalle descriptif 97,5 %** (bootstrap 2 000, lignées entières) | **[−0,1050, +0,0373]** — recouvre 0 |
| B_u − F (protocole de révision commun) | −0,1438 |
| R (historique complet, référence de capacité) | 0,0686 |
| B_a (direction aléatoire) | 1,1245 |
| B_c (1re composante principale) | 1,1692 |
| Transfert de P seul (B_o, MSE 128) | 1,0673 |

## Lecture conforme au protocole

- **Le contraste primaire est IMPRÉCIS et reste INDÉTERMINÉ** : la moyenne
  descriptive (−0,027) favorise légèrement la sélection orientée, mais
  l'intervalle à 97,5 % recouvre zéro — le préenregistrement le prévoit
  explicitement (« un résultat imprécis sur les 24 mondes reste
  indéterminé »). Aucune conclusion d'avantage n'est tirée.
- **Le protocole de révision commun, lui, a un effet net** : B_u − F =
  −0,144 — réviser le projecteur réduit l'erreur normalisée d'environ 0,14
  par rapport au projecteur fixe. C'est le signal le plus clair du lot.
- **R domine tous les bras compacts** (0,069) : la perte d'information du
  projecteur est réelle (borne Δ²/4), la révision la répare partiellement,
  la sélection orientée des souvenirs n'ajoute rien de mesurable sur ces
  24 mondes.
- Les certificats de collision et D_info sont archivés par monde
  (`collisions-index.jsonl`, `diagnostics.jsonl`).

## Décisions actées au manifeste (préenregistrement non modifié)

1. Plafond mémoire = convention logique du lot de réglage (float32
   canonique), identique à l'implémentation qualifiée.
2. Transfert = P seul hérité, tête neuve, tampon vide — l'opérationnalisation
   qualifiée sur les 8 mondes de réglage.

Reproduction : `python3 estimation.py` (le dossier `resultats-estimation/`
doit être archivé au préalable, `exist_ok=False`).
