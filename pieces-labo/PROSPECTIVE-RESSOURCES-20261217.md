# Prospective des besoins en ressources du laboratoire — 17/12/2026

Document vivant, rédigé par l'opérateur à la demande de Christophe. Méthode : on
prévoit l'ENVELOPPE DE RESSOURCES d'un objet donné (calculable), pas la découverte
scientifique (imprévisible — 2 hypothèses tranchées en 4 mois ne permettent aucune
extrapolation de rythme). L'estimation se fait par constantes MESURÉES + scénarios
par palier + seuils de bascule, et se réactualise à chaque jalon franchi.

## 1. Constantes mesurées (17/12/2026 — VM Comfort 4-8-80 : 4 vCPU, 8 Go, torch 4 threads)

| Mesure | Valeur |
|---|---|
| matmul 1024² | 282 GFLOP/s |
| Transformer 0,36 M params (batch 32, seq 65) | 33 ms/pas → 1500 pas = 49 s |
| Transformer 1,4 M params (même forme) | 109 ms/pas → 10 000 pas = 18 min |
| Débit d'entraînement équivalent | ≈ 19 000 tokens/s |
| Bac à sable | timeout 900 s, mémoire 2048 Mo |
| Coût d'une mission recherche | 0,25 à 1,00 $ (mesuré sur 334-341) |
| Coût d'une mission formation | ≈ 2,5 € |
| Burn rate du labo (4 mois) | ≈ 65 $/mois (267,76 $ tracés + ~22 $ de décembre non tracés — bug `noter_cout` en mode `--une-seule`, à corriger) |

## 2. Formule de demande de calcul (premier ordre)

`t_pas(P) ≈ 109 ms × P / 1,4 M` (batch et longueur de séquence fixés) →
`t_run = t_pas × nombre_de_pas`.

Attention : linéaire en params est un PREMIER ORDRE valable à séquence fixe (l'attention
est quadratique en séquence, la bande passante mémoire peut dominer à grande taille).
Ré-étalonner à chaque point de taille franchi (10 M, 50 M, 100 M) avec le même
benchmark (`bench_vm.py`).

## 3. Scénarios par palier de l'ambition

| Scénario | Objet | Calcul (4 vCPU) | Coût calcul | Coût API (ordre) | Hébergement |
|---|---|---|---|---|---|
| **A. Étape 3 telle quelle** (p003, tables KV, N=6 versions) | 64 clés / 1,5 ko | secondes par run | 0 | ~30 $ (≈25 missions) | VM actuelle suffit |
| **B. Prototype + petit transformer** | 1-10 M params, 10 k pas, campagne 9 runs | 18 min → ~2 h/run, ≈ 18 h séquentiel | 0 (nuits) | ~50-100 $ | VM actuelle, à surveiller |
| **C. Apprentissage continu sur langage naturel** (échelle BabyLM) | 25-125 M params, ~50 k pas | ~5 h → ~27 h/run ; campagnes = jours | GPU à l'heure ≈ 0,4 $/h → 20-50 $/campagne | ~100-200 $ | VM pour l'orchestration + GPU loué |
| **D. Apprentissage long « vrai »** (runs de jours, dizaines de M de tokens) | ≥ 100 M params | — | GPU 24/7 : 200-500 $/mois | ~200-400 $ | GPU loué ou dédié |

Point de bascule GPU : ce n'est pas le CPU aujourd'hui, c'est la TAILLE DE L'OBJET.
≤ 10 M params : CPU la nuit suffit. ~100 M : le GPU devient rentable. ≥ 1 B :
le GPU devient obligatoire. (Tarifs GPU à revérifier au moment de louer — ils bougent.)

## 4. Seuils de bascule (écrits d'avance, mesurables)

- un run > ~6-8 h sur CPU → louer un GPU à l'heure ;
- campagne (nb_runs × t_run) > ~48 h séquentiel → GPU ;
- RAM dispo < 15 % / swap > 50 % / disque > 85 % / charge > 2×nproc → déjà mécanisé
  (alertes `RESSOURCES` du watchdog-labo, règle R337) ;
- coût API/mission doublé par rapport à la référence → revoir les fournisseurs ;
- objet ≥ 1 B params → GPU obligatoire, budget mensuel dédié à décider avec Christophe.

## 5. Réactualisation

À CHAQUE jalon franchi (N=6 versions de l'étape 3, passage > 10 M params, première
tâche de langage naturel, premier run GPU) : re-mesurer `bench_vm.py`, mettre à jour
les constantes, comparer le réel au prévu dans ce document, et corriger la formule si
l'écart est > 30 %. La prospective est un instrument comme les autres : on la juge
sur ses écarts mesurés, pas sur son élégance.
