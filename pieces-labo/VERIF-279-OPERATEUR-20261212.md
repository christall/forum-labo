# Vérification v007 par l'opérateur — mission 279 renvoyée, I6 POSITIF (12/12/2026)

**Contexte.** La mission 279 (vérification de v007 sur dénominateur 12) s'est
arrêtée en CLOS_NON_TESTABLE : le banc des agents ne chargeait pas
`historique/v007/` — trois noms de module inventés (`code_proto_v007`, `v007`,
`v007_code`) alors que le fichier réel est `historique/v007/code.py`, et le
sandbox n'expose pas ce chemin. L'invariant I6 de la 279 renvoie ce cas à
l'opérateur. Le présent document est la reprise opérateur, hors sandbox.

**Méthode.** `prototypes/memoire-test/verif-279-operateur/banc_verif_279.py`
réplique fidèlement la boucle d'entraînement de `eval/runner.py` (source de
vérité p002 : génération déterministe des 5 tâches, rejeu planifié de la tâche
1 aux étapes 2-3, capacité 12) et mesure `retention_t1_fixe` sur **12 essais
fixes** : 4 motifs de la tâche 1 × 3 bruitages fixes distincts (positions
(0,1), (2,3), (4,5), `bruit_bits=2`), après chaque étape et en final, graines
0/1/2.

**Validation interne de fidélité.** La réplication reproduit exactement les
`resultats.json` historiques sur les 3 graines : `retention_tache_suivie`
0.75 (v002) et 0.875 (v007), `cout` 84 — la boucle répliquée est celle qui a
produit les chiffres du registre.

**Échelon 0 (I3).** Interface canonique complète et fonctionnelle pour v002
et v007 (creer/apprendre/repondre/etat_vers/etat_depuis, roundtrip d'état OK).

**Témoin (I4).** Table vide → `repondre` = vecteur nul pour les deux versions
→ hasard calculé = 0/12 ; `sans_memoire` mesuré = 0/12 pour les deux. Écart
0 ≤ 1/12 : le banc n'est pas cassé.

**Résultats (final, 12 essais fixes).**

| Graine | v002 | v007 |
|---|---|---|
| 0 | 0/12 | 6/12 |
| 1 | 0/12 | 6/12 |
| 2 | 0/12 | 6/12 |

Moyenne : v002 = 0.000, v007 = 0.500, **delta = +0.500** (seuil I6 : +1/12).
Pas de censure (v002 = 0 < 11/12, I5 non déclenché).

**Interprétation mécanique.** En fin de parcours (20 écritures, capacité 12),
le LRU de v002 a entièrement évincé la tâche 1 (0/12) ; l'hybride
fréquence-récence de v007 en protège la moitié (6/12). L'écart +0.1667 du
registre n'était donc **pas un artefact de quantification** : la métrique du
runner (`retention_tache_suivie`, moyenne par étape) le DILUE en incluant les
étapes où le rejeu vient de rafraîchir la tâche 1 — mesurée en état final sur
dénominateur 12, la supériorité de v007 est de +6 essais sur 12.

**Verdict I6 : POSITIF** — la rétention de v007 est établie hors runner ;
l'axe « éviction sous p002 » est tranché avec verdict (le fil 275-277-279 est
clos par preuve, l'anti-entonnoir est satisfait).

**Action.** v007 promue `reference` (chemin opérateur, motif consigné dans
versions.json) ; v002 marquée `remplacee_par=v007` ; append-only préservé.
Artifacts : `verif-279-operateur/metrics.json` (essais, courbes, témoins,
verdict) + `banc_verif_279.py`.

**Leçon d'outillage.** Un banc d'agents ne peut charger un code de version
que si le chemin réel (`historique/<v>/code.py`) lui est fourni via les
`fichiers` de la soumission ou monté dans le sandbox — ne jamais laisser
deviner un nom de module (défaut d'échelon 0 de la 279).
