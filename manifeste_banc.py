"""manifeste_banc.py — vérité vérifiée sur les scripts de recherche-ia/banc/,
pour l'outil decrire_experience (ajouté le 18/11/2026 après que les agents
de la session réelle mission006 ont inventé des paramètres n'existant pas
dans les scripts réels — ex. `eta`/`epochs_task2`/`batch`/`mask_path` pour
plasticite.py, qui n'accepte RÉELLEMENT que `--out`).

Deux sources de vérité distinctes, jamais une interprétation libre d'un
modèle en session :
1. `extraire_signature_argparse()` — MÉCANIQUE, recalculée à chaque appel
   depuis le code source actuel (ast.parse). Ne peut jamais être périmée :
   si un script change, la signature change avec lui sans toucher ce fichier.
2. `MANIFESTE` — écrit à la main après lecture complète de chaque script
   (objectif, signification exacte des métriques, conditions comparées,
   limitations, dépendances) — ce que l'analyse statique seule ne peut pas
   extraire (le SENS d'une colonne de résultat, pas sa seule présence)."""

import ast
import json
import pathlib


def extraire_signature_argparse(code):
    """Paramètres argparse réels d'un script, par analyse statique du code
    source actuel — jamais une supposition. Renvoie {} si aucun
    ArgumentParser.add_argument() trouvé (scripts à chemins codés en dur)."""
    try:
        arbre = ast.parse(code)
    except SyntaxError:
        return {}
    parametres = {}
    for noeud in ast.walk(arbre):
        if not (isinstance(noeud, ast.Call) and isinstance(noeud.func, ast.Attribute)
                and noeud.func.attr == "add_argument"):
            continue
        if not noeud.args:
            continue
        premier = noeud.args[0]
        nom = premier.value if isinstance(premier, ast.Constant) else None
        if not isinstance(nom, str):
            continue
        info = {"type": None, "requis": False, "defaut": None}
        for kw in noeud.keywords:
            if kw.arg == "type":
                info["type"] = getattr(kw.value, "id", None) or getattr(kw.value, "attr", None)
            elif kw.arg == "required":
                info["requis"] = bool(getattr(kw.value, "value", False))
            elif kw.arg == "default":
                info["defaut"] = getattr(kw.value, "value", None)
            elif kw.arg == "choices" and isinstance(kw.value, (ast.List, ast.Tuple)):
                info["choix"] = [getattr(e, "value", None) for e in kw.value.elts]
            elif kw.arg == "help":
                info["description"] = getattr(kw.value, "value", None)
        parametres[nom] = info
    return parametres


# ---------------------------------------------------------------------------
# Manifeste écrit à la main — un script lu entièrement par Claude le
# 17-18/11/2026, jamais généré en session par un appel LLM. À mettre à jour
# manuellement si un script change de comportement (pas auto-régénéré).
# ---------------------------------------------------------------------------

MANIFESTE = {
    "plasticite.py": {
        "disponible": True,
        "objectif": (
            "Étalon d'association locale imposée : met à jour une matrice de poids C "
            "(2x2) par une règle hebbienne à décroissance (C <- clip((1-lambda)*C + "
            "eta*outer(B,A), 0, 1)) sur trois programmes de présentation (associe/"
            "inverse/non_contingent), puis sonde la lecture par un intégrateur à fuite "
            "(alpha=.25, 12 pas), poids figés pendant la sonde. Aucun apprentissage "
            "autonome ni architecture générale (supervision forte, cibles imposées)."),
        "parametres": {},  # extraction mécanique le confirmera : seul --out existe
        "chemins_codes_en_dur": [],
        "metriques": {
            "sortie_B1 / sortie_B2": "Activation finale (après 12 pas de sonde) sur les deux unités de sortie, pour une entrée-sonde donnée (ligne 132).",
            "marge_lecture_fixe": "sortie[bonne_unité] - sortie[mauvaise_unité] après la sonde, avec une lecture FIXE (association 0->0, 1->1) même pour la condition 'inverse' — une marge négative en 'inverse' est donc attendue par construction, pas une anomalie (ligne 130-132).",
            "plastique_pendant_sonde": "Toujours False dans ce script — les poids sont figés pendant toute la sonde (ligne 59-61, pas de mise à jour de C).",
            "resume.json": "Pour chaque condition (nom de cas, ex. 'associe_reset_etat'), moyenne de marge_lecture_fixe sur les 2 cues (ligne 153) — PAS une accuracy ni un MSE.",
        },
        "conditions_comparees": {
            "associe": "A et B identiques (0->0, 1->1) sur 100 présentations.",
            "inverse": "A et B inversés (0->1, 1->0) sur 100 présentations.",
            "non_contingent": "A et B indépendants (les 4 combinaisons, 25 fois chacune) — pas d'association apprenable.",
            "gele_*": "Poids jamais mis à jour (plastic=False) — condition de contrôle 'sans apprentissage'.",
            "*_reset_etat / *_reset_poids_et_etat": "Variantes de condition initiale de la sonde (état remis à zéro, poids remis à zéro, ou les deux) — testent la sensibilité de la lecture à l'état de départ, pas une nouvelle expérience de plasticité.",
        },
        "limitations": [
            "ETA (0.02), LAMBDA (0.01), ALPHA (0.25), STEPS (100), PROBE_STEPS (12) sont des CONSTANTES EN TÊTE DE FICHIER, non paramétrables en ligne de commande — un agent ne peut PAS demander un autre eta/alpha/nombre de pas sans modifier le code (donc via soumettre_developpement, pas demander_experience).",
            "Aucune tâche 'nouvelle' (phase 2) dans ce script — il ne mesure PAS old_mse/new_mse (voir protection_apprise.py pour ça) ; il mesure seulement la lecture d'une association unique déjà apprise.",
            "'comparaison' au sens du fichier de config utilise lambda=0 (pas LAMBDA=.01) pour neutraliser le vieillissement — la décroissance n'est vérifiée que dans un contrôle analytique séparé, pas dans train().",
        ],
        "dependances": ["numpy"],
    },
    "banc_factoriel_composition.py": {
        "disponible": True,
        "objectif": (
            "Banc factoriel de COMPOSITION (opérateur, 08/12/2026) — plan 2x2 "
            "des mécanismes certifiés sur tanh 6->2, deux tâches séquentielles "
            "A puis B (cibles ±1, 8 exemplaires identiques par tâche). SIX bras, "
            "UN banc pour toute la matrice de la feuille 173 : nul (plancher), "
            "rejeu (rejeu contingent de A dans les poids), si (importance SI, "
            "gradients² accumulés sur A), kv (table KV fusionnée à la sortie, "
            "lambda), rejeu_si (composition 1), rejeu_kv (composition 2). "
            "Budget d'état compté par bras (n_scalaires_etat : rejeu = lectures "
            "du tampon, si = nombre de paramètres, kv = entrées de table) — le "
            "contraste à budget ÉGAL entre bras est le sujet du contrat, le banc "
            "le rend possible. Signature causale : norme_terme_importance > 0 "
            "ssi le canal SI a agi pendant B."),
        "parametres": {},
        "chemins_codes_en_dur": [],
        "metriques": {
            "old_mse_brut": "Erreur sur A dans les POIDS, après B, AVANT fusion — la rétention réelle (jamais old_mse_fusionne).",
            "old_mse_fusionne": "Erreur sur A après fusion KV (bras kv/rejeu_kv) — ce que le système affiche, PAS la rétention.",
            "new_mse_brut": "Erreur sur B après B — l'acquisition (mesurer les deux, rétention ET acquisition).",
            "conv_phase1": "Erreur finale sur A en fin de phase A — contrôle de convergence, jamais une rétention.",
            "norme_terme_importance": "Somme des |terme SI| ajoutés à la mise à jour pendant B (bras si/rejeu_si) — signature causale du canal.",
            "n_scalaires_etat": "Budget d'état compté du bras (lectures du tampon + paramètres SI + entrées KV).",
            "kv_active": "1 si la fusion KV est active (lambda > 0), absent sinon.",
        },
        "conditions_comparees": {
            "nul": "Aucun mécanisme pendant B (témoin plancher).",
            "rejeu": "Rejeu contingent de A dans les poids, tampon de taille_tampon exemplaires par pas.",
            "si": "Terme SI seul (importance ∝ gradients² de A, appliquée aux écarts de poids depuis la fin de A).",
            "kv": "Table KV seule, fusion lambda à la sortie (les poids restent non protégés).",
            "rejeu_si": "Composition 1 : rejeu (poids) + SI (poids) simultanés.",
            "rejeu_kv": "Composition 2 : rejeu (poids) + KV (sortie) simultanés.",
        },
        "limitations": [
            "Le contraste à budget ÉGAL entre bras est laissé au contrat : le banc compte n_scalaires_etat mais n'impose pas l'égalité (taille_tampon/taille_table se règlent par contrat).",
            "SI est calculé par une seconde passe sur A (coût 2x l'apprentissage) — assumé, documenté.",
            "8 exemplaires IDENTIQUES par tâche : le rejeu est une direction constante par tâche (leçon 164) — non transposable à un rejeu stochastique.",
            "Réseau jouet 6->2 (14 paramètres) : portée architecturale limitée, assumée pour la première composition.",
        ],
        "dependances": ["numpy"],
    },
    "protection_apprise.py": {
        "disponible": True,
        "objectif": (
            "Teste si une protection ESTIMÉE (sur statistique d'activité, pas sur les "
            "cibles) préserve une association déjà apprise (phase 1, 'ancienne') pendant "
            "l'acquisition d'une nouvelle association (phase 2, 'nouvelle'), sous 13 bases "
            "orthogonales (changements de repère) et 7 stratégies de protection — compare "
            "aussi à un oracle (vraies directions) et des témoins aléatoires/uniformes."),
        "parametres": {},
        "chemins_codes_en_dur": [],
        "metriques": {
            "old_mse": "MSE entre la sortie de la sonde sur les 2 PREMIERS indices de z (cues de la tâche 1/'ancienne') et leur cible targs[:2] — mesure la DÉGRADATION de l'ancienne association après la phase 2 (ligne 49 : np.mean((z[:2]-targs[:2])**2)). Plus bas = mieux préservé.",
            "new_mse": "Même calcul sur les indices [2:] (cues de la tâche 2/'nouvelle') — mesure la qualité de L'ACQUISITION NOUVELLE (ligne 49 : np.mean((z[2:]-targs[2:])**2)). Plus bas = mieux appris.",
            "old_margin / new_margin": "Marge de classification (sortie correcte - sortie incorrecte) moyennée sur les cues anciens/nouveaux respectivement (ligne 49).",
            "old_prediction_change": "Norme du changement de prédiction sur les entrées ORIGINALES non tournées (c-initial)@old.T — mesure la dérive dans l'espace d'origine, indépendante de la rotation r (ligne 43, 49).",
            "max_abs_weight": "Valeur absolue maximale atteinte par les poids pendant toute la phase 2 — PAS de clipping dans ce script (volontaire, cf. config).",
            "resume.json": "Liste par 'condition' (transform) de median_old_mse/median_new_mse/min_old_mse/max_old_mse — calculés UNIQUEMENT sur les graines seed 1-12 (seed!=0, qui est le témoin identité) ET a==.75 (ligne 74) — PAS une moyenne sur toutes les conditions testées, un sous-ensemble précis.",
        },
        "conditions_comparees": {
            "baseline": "Aucune protection — toutes les directions apprennent librement.",
            "axes_fournis": "Protection des 2 axes EXACTS fournis par le concepteur (oracle partiel, pas appris) — transform = I - diag([1,1,0,0]).",
            "diag_activite": "Protection des 2 axes à PLUS FORTE variance individuelle (diagonale de la covariance), pas la vraie base.",
            "cov_activite": "Protection par projecteur sur le sous-espace propre dominant de la covariance NON CENTRÉE des 1000 anciennes entrées — méthode 'estimée', ne consulte jamais les anciennes cibles.",
            "oracle_tourne": "Le VRAI sous-espace ancien (après rotation r) — plafond théorique de performance, pas une méthode réaliste.",
            "aleatoire_fixe": "Projecteur sur un sous-espace aléatoire de même rang (2) — témoin négatif.",
            "uniforme_02": "Réduction uniforme du taux d'apprentissage de 20% sur toutes les directions (pas sélectif par axe) — témoin de 'protection non ciblée'.",
        },
        "limitations": [
            "ETA=.05 constante en tête de fichier, non paramétrable en ligne de commande.",
            "'cov_activite' utilise un SECOND MOMENT NON CENTRÉ (stream.T@stream), pas une covariance centrée — la version centrée serait de rang 1 sur ces données et manquerait la moyenne (commentaire ligne 1, config 'learning_protection').",
            "Aucun clipping des poids (volontaire — les bornes par coefficient ne sont pas invariantes sous rotation, cf. config 'clipping').",
            "Protection estimée par statistique/covariance GLOBALE, pas une règle synaptique locale (config 'locality').",
            "Diagnostic de bruit (sigma .001/.01/.1) ajouté SEULEMENT aux observations utilisées pour calculer la statistique de protection — PAS un test du système complet appris sous bruit (config 'noise_limit').",
        ],
        "dependances": ["numpy", "interference_partage.py (cues_for, probes — doit être dans le même dossier)"],
    },

    # Les 12 entrées suivantes ont été extraites par une lecture complète de
    # chaque script (fork du 18/11/2026) — mêmes règles : rien d'inventé,
    # citations de ligne pour vérification. ATTENTION signalée par cette
    # lecture : old_mse/new_mse ont le MÊME sens dans interference_partage.py,
    # protection_apprise.py et protection.py (tous importent cues_for/probes
    # du même endroit), mais interference.py (SANS underscore) a un
    # old_preactivation_mse DIFFÉRENT (comparaison directe à l'identité, pas
    # à une cible de sonde) — distinction exacte qui a fait défaut en
    # mission006, à ne jamais confondre.

    "banc.py": {
        "disponible": True,
        "objectif": ("Dynamique à poids fixes après une impulsion initiale, sans "
                    "apprentissage ni géométrie — compare 4 câblages (déconnecté/A→B/"
                    "bidirectionnel/redistribué) sur la propagation du signal."),
        "parametres": {},
        "metriques": {
            "area_distance": "Somme sur le temps de distance(trajectoire)/amplitude (ligne 81, 85) — aire sous la courbe de décroissance du signal.",
            "last_above_1e_3 / last_above_0.01 / last_above_0.0001": "Dernier indice de pas où la distance normalisée dépasse le seuil, -1 si jamais atteint (ligne 84-85).",
            "censored": "1 si la distance finale est encore au-dessus du seuil (censure à droite, ligne 85).",
            "peak_B_normalized": "max(norme(trajectoire partition B))/amplitude — propagation maximale vers B (ligne 85).",
            "distance_final": "distance(trajectoire finale)/amplitude.",
            "contrastes_stimuli.csv (area_distance/peak_normalized)": "Mêmes définitions mais sur la DIFFÉRENCE entre trajectoires issues de 2 sites de stimulation distincts (ligne 98-102), régions A/B/ensemble séparées.",
        },
        "conditions_comparees": {
            "deconnecte": "Blocs A et B sans aucune connexion (ligne 49).",
            "A_vers_B": "Couplage unidirectionnel A→B ajouté, poids .35*c (ligne 50).",
            "bidirectionnel": "Couplage bidirectionnel A↔B ajouté (ligne 51).",
            "repartition": "Témoin : mêmes valeurs non nulles exactes que 'deconnecte', redistribuées sur d'autres positions de connexion au hasard (ligne 52-56) — même budget de poids, pas de structure A/B.",
        },
        "limitations": [
            "ALPHA=.25, N=8 (unités par module), steps=160, seeds=20 : constantes codées en dur, non exposées en ligne de commande.",
            "Facteur d'échelle commun aux 4 matrices d'une graine (norme opérateur ≤.8) — ne pas comparer à une famille de matrices générée séparément sans ce facteur (ligne 58-60).",
            "'repartition' n'est pas un graphe aléatoire uniforme, juste une permutation des valeurs non nulles.",
        ],
        "dependances": ["numpy", "matplotlib (Agg)"],
    },

    "geometrie.py": {
        "disponible": True,
        "objectif": ("Compare une topologie de voisinage géométrique (k plus proches "
                    "voisins, k=3) à un témoin rebranché à degrés conservés, pour 4 "
                    "dimensions de plongement (1,2,4,8), sur la distance de propagation "
                    "entre 2 sites stimulés."),
        "parametres": {},
        "metriques": {
            "area_distance / peak_distance": "Aire sous la courbe / pic de distance(trajectoire) selon le contraste choisi (ligne 93-95).",
            "contrast=site0_vs_silence / site1_vs_silence": "Distance entre trajectoire stimulée au site 0 (ou 1) et silence pur.",
            "contrast=site0_vs_site1": "Distance normalisée par racine(2) entre les trajectoires issues des 2 sites (ligne 94).",
            "last_above_0.01/0.001/0.0001, censored": "Mêmes définitions que banc.py.",
            "mean_edge_distance_rms (matrices.csv)": "Moyenne des distances géométriques des arêtes, normalisée par racine(dimension) (ligne 78).",
            "edge_overlap_local": "Fraction des arêtes du graphe rebranché encore présentes dans le graphe de voisinage original (ligne 79).",
        },
        "conditions_comparees": {
            "voisinage": "Arêtes = 3 plus proches voisins dans l'espace à `dim` coordonnées (fonction nearest(), ligne 25-29).",
            "rebranche": "4000 tentatives d'échange double d'arêtes préservant EXACTEMENT les degrés entrant/sortant de chaque nœud (ligne 31-40) — pas un graphe aléatoire uniforme (commentaire ligne 117 : 'pas de garantie de mélange uniforme').",
        },
        "limitations": [
            "Cité dans le code même (lignes 115-117) : étudie une règle « dimension + voisinage », pas un effet pur de dimension ; la division par racine(d) fixe l'unité RMS mais n'égalise pas les distributions ; le facteur d'échelle commun maintient la contraction sans égaliser les normes opérateur par condition.",
            "N=16, K=3, STEPS=160, SEEDS=20 codés en dur.",
        ],
        "dependances": ["numpy", "matplotlib (Agg)"],
    },

    "interference.py": {
        "disponible": True,
        "objectif": ("8 conditions d'interférence d'associations imposées (règles "
                    "hebb/delta, avec/sans décroissance), mesure de préservation "
                    "ancienne vs acquisition nouvelle par sonde."),
        "parametres": {},
        "metriques": {
            "old_mean / old_margin_0 / old_margin_1": "Marge moyenne de sortie de sonde pour les 2 cues ORIGINAUX (ligne 92 : y[j,-1,j]-y[j,-1,1-j]) — une marge de lecture, PAS un MSE.",
            "new_mean / new_margin_0 / new_margin_1": "Marge sur les cues NOUVEAUX de phase2, cible dépendant de la condition (inversée ou indices distincts, ligne 93-94).",
            "weights_changed_frob": "Norme de Frobenius du changement de poids vs fin de phase1 (ligne 96).",
            "old_preactivation_mse": ("MSE entre les 2 PREMIÈRES colonnes de poids C et la "
                "matrice identité (ligne 96). ATTENTION : DIFFÉRENT du old_mse de "
                "interference_partage.py/protection_apprise.py/protection.py, qui compare "
                "à une cible de SONDE, pas à l'identité — ne jamais traiter ces deux "
                "métriques comme équivalentes malgré le nom proche."),
        },
        "conditions_comparees": {
            "repetition": "cue=target à chaque présentation (ligne 29).",
            "inversion": "target=1-cue — la cible est systématiquement inversée.",
            "nouveaux_indices": "cues 2,3 (jamais vus en phase1) avec cible=t%2.",
            "non_contingent": "4 combinaisons cue/cible cycliques, aucune règle déterministe unique (ligne 22).",
            "silence": "Aucune entrée (continue, ligne 21).",
            "rejeu_4_1": "4 présentations nouvelles pour 1 ancienne rejouée tous les 5 pas (ligne 23-27).",
            "inversion_4_silence_1": "Identique mais la 5e présentation est un SILENCE au lieu d'un rejeu ancien — placebo du précédent.",
            "inversion_gelee": "Poids entièrement figés (frozen=True, ligne 33-34) — témoin « zéro mise à jour ».",
        },
        "limitations": [
            "Explicite dans le config du script (ligne 109) : pour non_contingent, 'new_mean' n'a pas de cible déterministe unique et ne vaut pas un score d'acquisition.",
            "La décroissance s'applique à TOUS les poids à chaque présentation, y compris le silence — sauf la condition gelée qui bloque tout.",
            "La règle delta cible l'erreur sur la PRÉACTIVATION, pas la sortie tanh.",
        ],
        "dependances": ["numpy", "matplotlib (Agg)"],
    },

    "interference_partage.py": {
        "disponible": True,
        "objectif": ("Représentations/cibles partagées imposées, recouvrement variable "
                    "`a` entre codes anciens et nouveaux, compare rejeu vs placebo vs "
                    "mélange vs gel sur la préservation."),
        "parametres": {},
        "metriques": {
            "mse_preactivation": "MSE entre préactivation (z=cues@C.T) et la cible exacte, pour UN cue donné à un instant donné (ligne 101).",
            "marge_preactivation / marge_sortie": "Préactivation ou sortie au bon indice de cible moins au mauvais indice (ligne 101).",
            "mse_sortie_contre_cible_sonde": "MSE entre sortie de sonde et la cible théorique de sonde (1-.75**12)*tanh(cible) — PAS la cible brute (ligne 101).",
            "role=ancien / nouveau": "ancien = cues index 0-1 (recouvrement nul avec les nouveaux), nouveau = cues index 2-3 (mélangés à hauteur de `a` avec les anciens, fonction cues_for() ligne 14-21).",
        },
        "conditions_comparees": {
            "nouveaux_seuls": "2000 présentations des cues nouveaux UNIQUEMENT, aucun rejeu ancien (ligne 36-37).",
            "replay_4_1": "4 nouvelles présentations pour 1 ancienne rejouée (ligne 39-40).",
            "placebo_4_silence": "Identique au rythme près mais la présentation '1' est un SILENCE, pas un rejeu (ligne 47-48) — contrôle du simple effet de calendrier.",
            "mix_equilibre": "1000 nouvelles + 1000 anciennes entrelacées à parts égales (ligne 41).",
            "gele": "Aucune mise à jour de poids du tout — condition de référence pure sonde (ligne 105).",
        },
        "limitations": [
            "Déclaré dans le config (ligne 134) : aucun tirage aléatoire dans l'entraînement principal, pas de répétitions statistiques.",
            "Fonctions partagées cues_for() et probes() importées par protection.py ET protection_apprise.py — les old_mse/new_mse de ces deux scripts viennent de la MÊME construction que celle-ci.",
        ],
        "dependances": ["numpy (pas de matplotlib — vérifié absent des imports)"],
    },

    "regimes.py": {
        "disponible": True,
        "objectif": ("4 régimes de gain (.8/1.2/2/4) appliqués à une matrice fixe, mesure "
                    "stabilité locale du point zéro et sensibilité à des perturbations "
                    "minuscules à 2 sites distincts."),
        "parametres": {},
        "metriques": {
            "zero_linear_radius / zero_locally_unstable": "Rayon spectral de la linéarisation autour de 0 ; instable si >1+1e-10 (ligne 33, 41).",
            "norm_end / norm_max": "Norme de l'état au pas final (600) / norme max sur toute la trajectoire.",
            "tail_step_rms": "RMS des différences successives sur les 101 derniers pas — mesure si la trajectoire s'est stabilisée (ligne 41).",
            "tail_temporal_rms": "RMS de l'écart à la moyenne temporelle sur la même fenêtre finale.",
            "distance_tiny_sites_end": "Distance entre états finaux issus de 2 perturbations MINUSCULES (1e-6) à des sites différents — sensibilité au site initial (ligne 42-43).",
        },
        "conditions_comparees": {
            "gain=.8": "Linéarisation contractante (rayon spectral <1).",
            "gain=1.2/2/4": "Linéarisation de plus en plus instable autour de 0 ; la non-linéarité tanh borne quand même l'état (|état|≤1 vérifié ligne 38).",
        },
        "limitations": [
            "Commentaire du code (ligne 62) : 'observations finies, pas identification d'attracteurs'.",
            "ALPHA, steps=600, seeds=20 codés en dur ; dépend de banc.matrices()/simulate()/ALPHA.",
        ],
        "dependances": ["numpy", "matplotlib (Agg)", "banc.py (import local : matrices, simulate, ALPHA)"],
    },

    "sequences.py": {
        "disponible": True,
        "objectif": ("Teste la sensibilité à l'ORDRE temporel (A-puis-B vs B-puis-A) et "
                    "l'interaction non linéaire entre deux impulsions séquentielles, à "
                    "différents écarts temporels et amplitudes, avec sonde commune "
                    "optionnelle."),
        "parametres": {},
        "metriques": {
            "linear_interaction_max": "Max de |interaction| en régime LINÉAIRE — doit être ~0 par construction (vérifié par assert ligne 53) ; contrôle, pas un résultat.",
            "interaction": "pieces[1,1]-pieces[1,0]-pieces[0,1]+pieces[0,0] (ligne 50) — contraste d'interaction du second ordre (type ANOVA 2x2), nul si la dynamique est linéaire.",
            "order_at_common_probe / order_delay_1/8/32/64": "Distance normalisée entre trajectoire ordre AB et ordre BA, à l'instant de la sonde commune / à des délais fixes après.",
            "old_event_at_probe": "Résidu de l'effet du PREMIER événement au moment de la sonde (ligne 63).",
            "interaction_at_probe / interaction_peak_post / interaction_delay_*": "Norme de l'interaction non linéaire normalisée par l'amplitude, au moment de la sonde / pic après / délais fixes.",
        },
        "conditions_comparees": {
            "AB vs BA": "Ordre de présentation des 2 impulsions (ligne 44).",
            "masks 00/10/01/11": "Présence/absence de chaque impulsion — sert à calculer le contraste d'interaction du second ordre.",
        },
        "limitations": [
            "Dépend de banc.matrices()/ALPHA pour les 4 câblages testés.",
            "post_duration=80 pas après la sonde, gaps testés = (4,16) uniquement.",
        ],
        "dependances": ["numpy", "matplotlib (Agg)", "banc.py (import local : matrices, ALPHA)"],
    },

    "analyser_sonde.py": {
        "disponible": False,
        "objectif": ("Calcule un contraste de réponse à la sonde (différence de "
                    "différences AB/BA, avec/sans sonde) à partir de trajectoires DÉJÀ "
                    "archivées par sequences.py — aucune nouvelle simulation."),
        "parametres": {},
        "chemins_codes_en_dur": [
            "Lecture : resultats-sequences-001/trajectoires-seed-{00..11}.npz (ligne 5, 8) — nom de dossier EXACT codé en dur, doit déjà exister.",
            "Écriture : resultats-sequences-001/reponse_sonde.csv et .../analyse_sonde.json (ligne 22, 29-30) — dans le MÊME dossier que la lecture.",
        ],
        "metriques": {
            "formule (dans analyse_sonde.json même)": "D=(x_AB,sonde-x_AB,sans)-(x_BA,sonde-x_BA,sans), normalisé par l'amplitude des événements AB (ligne 14-15, cité littéralement dans le JSON de sortie).",
            "at_probe / peak_after_probe / delay_1/8/32/64": "Même contraste D, à l'instant de sonde / pic après / délais fixes.",
        },
        "conditions_comparees": {},
        "limitations": [
            "Plante (FileNotFoundError) dans un bac à sable neuf : exige un run PRÉALABLE de sequences.py dont le dossier de sortie a été renommé exactement resultats-sequences-001.",
            "Aucun argument en ligne de commande du tout — le nom du dossier source/destination est un littéral Python, pas une option.",
        ],
        "dependances": ["numpy"],
    },

    "audit_importance.py": {
        "disponible": False,
        "objectif": ("Audit de SIGNE d'une règle de descente de gradient (vérifie que "
                    "gradient·delta ≤ 0 partout, propriété de descente standard) — "
                    "explicitement PAS une implémentation de Synaptic Intelligence "
                    "(docstring ligne 1)."),
        "parametres": {},
        "chemins_codes_en_dur": [
            "Écriture : audit-forum005/resultat.json (ligne 5) — dossier créé frais "
            "(mkdir exist_ok=False), échoue s'il existe déjà, mais ne dépend d'AUCUNE "
            "donnée préalable pour s'exécuter (auto-contenu, contrairement aux autres "
            "scripts « sans argparse »).",
        ],
        "metriques": {
            "sum_gradient_delta / positive_part / credit_negative_gradient_delta": "Somme par poids de gradient×delta (doit être ≤0 partout, assert ligne 12) ; positive_part doit être tout nul (ligne 13) ; credit = -signed, le « crédit d'importance » à signe explicitement corrigé.",
        },
        "conditions_comparees": {},
        "limitations": [
            "Le JSON de sortie contient lui-même l'avertissement (ligne 14) : « Si g signifie "
            "direction de descente au lieu de gradient de perte, le signe doit être redéfini "
            "explicitement. Ce test ne reproduit pas la méthode SI. » — c'est exactement "
            "l'ambiguïté de signe que mission006 demandait de vérifier AVANT tout essai "
            "d'importance.",
            "eta=.05 et steps=1000 codés en dur, aucun paramètre CLI.",
        ],
        "dependances": ["numpy"],
    },

    "audit_spectral.py": {
        "disponible": False,
        "objectif": ("Vérification indépendante des trajectoires de banc.py par "
                    "reconstruction directe (puissances matricielles de J=.75I+.25W), "
                    "recoupée avec les métriques de durée déjà archivées."),
        "parametres": {},
        "chemins_codes_en_dur": [
            "Lecture : resultats-001/trajectoires.npz et resultats-001/mesures.csv (ligne 7-8) — nom EXACT, sortie historique de banc.py renommée ainsi.",
            "Écriture : audit-forum003/matrices.csv et .../comparaisons.csv (ligne 6-7).",
        ],
        "metriques": {
            "rho_J": "Rayon spectral de J=.75*I+.25*W (ligne 14).",
            "commutateur_JtJ_JJt": "norme(J^T J - J J^T) — mesure de non-normalité de J (ligne 16).",
            "asymetrie_J_Jt": "norme(J - J^T).",
            "duree_tanh": "Valeur last_above_1e_3 RECOPIÉE depuis mesures.csv de banc.py (ligne 23), pas recalculée.",
            "linear_reconstruction_error": "Écart entre reconstruction par puissances matricielles directes et la trajectoire simulée itérativement stockée — contrôle de cohérence, pas un résultat scientifique (ligne 19-21).",
        },
        "conditions_comparees": {},
        "limitations": [
            "Commentaire du code (ligne 30) : démontre explicitement qu'« asymétrie n'est pas non-normalité » via un contre-exemple (matrice de rotation).",
            "Plante sans un run préalable de banc.py renommé exactement resultats-001.",
        ],
        "dependances": ["numpy"],
    },

    "graphique_partage.py": {
        "disponible": False,
        "objectif": ("Trace deux graphiques (marge ancienne vs recouvrement a ; MSE "
                    "préactivation vs présentations) depuis un resume.csv déjà calculé "
                    "— AUCUN calcul nouveau, AUCUNE vérification."),
        "parametres": {},
        "chemins_codes_en_dur": [
            "Lecture : resultats-partage-001/resume.csv (ligne 8-9) — sortie d'interference_partage.py renommée exactement ainsi.",
            "Écriture : resultats-partage-001/observations.png (ligne 20, même dossier).",
        ],
        "metriques": {},
        "conditions_comparees": {},
        "limitations": [
            "Purement cosmétique : zéro assert, zéro contrôle. Un résultat visuellement présenté ici n'a subi aucune validation par ce script.",
            "Dépendance totale aux noms de colonnes marge_sortie_moyenne/mse_preactivation et au nom de dossier exact.",
        ],
        "dependances": ["numpy", "matplotlib (Agg)"],
    },

    "graphique_protection_apprise.py": {
        "disponible": False,
        "objectif": ("Trace old_mse/new_mse par condition de protection (baseline/"
                    "axes_fournis/diag_activite/cov_activite/oracle_tourne) à "
                    "recouvrement a=.75 — pure visualisation, aucun calcul."),
        "parametres": {},
        "chemins_codes_en_dur": [
            "Lecture : resultats-protection-apprise-001/mesures.csv (ligne 7-8) — sortie de protection_apprise.py renommée exactement ainsi.",
            "Écriture : .../observations.png (ligne 20).",
        ],
        "metriques": {},
        "conditions_comparees": {},
        "limitations": [
            "Ce script trace les mêmes old_mse/new_mse que protection_apprise.py produit — confirme que ces deux noms viennent de protection_apprise.py.",
            "Zéro calcul, zéro contrôle — pure lecture+trace depuis un CSV déjà produit.",
        ],
        "dependances": ["numpy", "matplotlib (Agg)"],
    },

    "protection.py": {
        "disponible": False,
        "objectif": ("Teste des masques de protection EXPLICITEMENT DÉCLARÉS (pas "
                    "appris) sur des colonnes de poids pendant l'apprentissage de "
                    "nouvelles associations — 3 masques globaux + 6 gels exhaustifs de "
                    "2 colonnes sur 4."),
        "parametres": {},
        "chemins_codes_en_dur": [
            "Écriture : resultats-protection-001/ (ligne 7, créé frais) — ne lit AUCUNE donnée préalable (auto-contenu).",
        ],
        "metriques": {
            "old_mse / new_mse": "MÊME définition que protection_apprise.py et interference_partage.py : MSE entre préactivation de sonde (z=cues@C.T) et cible, sur les cues anciens (indices 0-1) / nouveaux (indices 2-3) respectivement (ligne 23, via probes() importé d'interference_partage.py).",
            "old_margin / new_margin": "Marge de sortie de sonde correspondante (ligne 23).",
            "clipping": "Nombre de fois où la mise à jour de poids a dépassé les bornes [-1,1] (ligne 19-20).",
        },
        "conditions_comparees": {
            "baseline": "Masque tout à 1 — aucune protection (ligne 9).",
            "differentiel_02": "Taux réduit (.2) sur les 2 premières colonnes, taux plein (1) sur les 2 autres (ligne 9).",
            "uniforme_02": "Taux réduit (.2) UNIFORMÉMENT sur les 4 colonnes (ligne 9).",
            "gele_XY (6 combinaisons)": "Gel total (masque=0) de EXACTEMENT 2 colonnes sur 4, toutes les paires possibles (ligne 10-11).",
        },
        "limitations": [
            "Masques « fournis par concepteur, pas appris » — déclaré explicitement dans le config (ligne 41).",
            "Pour gele_01 spécifiquement : vérifié que les colonnes 0-1 restent EXACTEMENT inchangées ET que new_mse<1e-14 (ligne 25-28) — cas illustratif, pas une propriété générale démontrée pour les autres gels.",
        ],
        "dependances": ["numpy", "interference_partage.py (import local : cues_for, train_initial, probes)"],
    },
    "neuro_assemblee.py": {
        "disponible": True,
        "objectif": (
            "Banc neuro-inspiré MINIMAL (21/11/2026, mandat Christophe) : 64 "
            "neurones LIF (leaky integrate-and-fire) discrets, plasticité à "
            "éligibilité pré-synaptique bornée, signal de modulation global "
            "(le 'neuromodulateur' M), et une mémoire externe clé-valeur en "
            "témoin d'assemblage. Deux tâches séquentielles (A puis B, chacune "
            "2 patterns de 12 canaux, cibles de taux ±1). La question cible : "
            "l'ASSEMBLAGE éligibilité + modulation + mémoire apporte-t-il une "
            "fonction que ses composants séparés n'ont pas ? Ce n'est PAS un "
            "modèle de cerveau (pas de conductance, pas d'homéostasie, pas de "
            "topologie corticale) — revendications bornées au banc."),
        "parametres": {},
        "chemins_codes_en_dur": [],
        "metriques": {
            "conv_phase1": "RENOMMÉE le 23/11/2026 (audit 031) : MSE de la lecture sur la tâche A juste après la phase 1 — CONTRÔLE DE CONVERGENCE, jamais une mesure de rétention (identique entre témoins par construction : la phase 1 précède la table).",
            "old_mse_brut": "MSE BRUTE (PRÉ-fusion) de la lecture sur la tâche A après la phase 2, AVANT la fusion KV (ajoutée le 23/11/2026, leçon 024bis) — la SEULE métrique qui sépare « retenir dans les poids » de « relire une table » ; old_mse post-fusion est confondu par construction.",
            "old_mse": "MSE post-fusion sur la tâche A après la phase 2 (la fusion KV s'applique seulement au témoin memoire_externe, λ=0.5) — mesure la rétention APPARENTE.",
            "new_mse": "MSE post-fusion sur la tâche B — mesure l'acquisition.",
            "predictions / predictions_anciens": "Séries _labo_series.jsonl : sorties fusionnées par pattern avec cibles — identité des prédictions testable (lire_resultats series=...).",
        },
        "conditions_comparees": {
            "modulation_fixe": "M = 0.5 constant, pas de mémoire (λ=0).",
            "modulation_apprise": "M choisi par validation sur la phase 1 (grille 0.1-2.0), pas de mémoire.",
            "sans_eligibilite": "M = 0 : aucune plasticité récurrente — le témoin négatif de l'éligibilité.",
            "memoire_externe": "M = 0.5 fixe + fusion KV (λ=0.5) sur les clés de la tâche A — l'assemblage complet.",
        },
        "limitations": [
            "23/11/2026 (audit 031) : le témoin sans_memoire a été RETIRÉ — c'était un alias exact de modulation_fixe (3 métriques identiques aux 5 graines) ; le contraste mémoire se lit sur memoire_externe vs modulation_fixe.",
            "Petit réseau (64 neurones), 2 patterns par tâche : la variabilité inter-graines est réelle (MSE 0,5-3) — comparer à graine appariée, jamais en moyennes brutes.",
            "La modulation_apprise valide sur la phase 1 seulement : c'est une validation simple, pas un méta-apprentissage.",
            "--graine_debut EXPOSÉ depuis l'audit 031 (23/11/2026) : la première graine est paramétrable, l'appariement devient VÉRIFIABLE (la documentation antérieure « non paramétrable » était périmée — contradiction relevée par le labo en 032).",
        ],
        "dependances": ["numpy"],
    },
    "neuro_meta.py": {
        "disponible": True,
        "objectif": (
            "Banc AXE B (23/11/2026, série 025-027) : coefficient de plasticité "
            "APPRIS par méta-gradient (différences finies, moyenné sur 2 "
            "sous-graines) vs coefficient RÉGLÉ, à budget égal par construction "
            "(B_EXTRA = 3200 pas dans chaque bras). Même réservoir LIF que "
            "neuro_assemblee, coefficient global m. Trois bras : meta_coeff "
            "(K=20 méta-pas), grille_iso (validation sur 5 candidats, budget "
            "égal), fixe_iso (m=0,5 fixe, budget reporté sur la phase 1). "
            "Positionné contre Miconi et al. 2018 (differentiable plasticity) "
            "et Miconi et al. 2021/2022 (méta-méta-apprentissage) — version "
            "très appauvrie, contribution attendue négative et méthodologique."),
        "parametres": {},
        "chemins_codes_en_dur": [],
        "metriques": {
            "m_final": "Coefficient de plasticité final du bras (méta-appris, choisi par grille, ou fixé) — lire la convergence du méta-gradient.",
            "conv_phase1": "RENOMMÉE le 23/11/2026 (audit 031) : contrôle de convergence, jamais une mesure de rétention.",
            "old_mse / new_mse": "23/11/2026 (audit 031) : PAS de fusion dans ce banc — les suffixes « brut » ont été retirés (les deux colonnes étaient des doublons exacts aux 5 graines). old_mse = rétention réelle, new_mse = acquisition.",
            "predictions / predictions_anciens": "Séries _labo_series.jsonl avec cibles.",
        },
        "conditions_comparees": {
            "meta_coeff": "m méta-appris par différences finies (K=20 pas, B_EXTRA dépensé en rollouts méta).",
            "grille_iso": "m choisi par validation sur grille {0.1, 0.25, 0.5, 1.0, 2.0} (B_EXTRA dépensé en validation) — le « réglé » appris sans gradient.",
            "fixe_iso": "m=0,5 fixe, B_EXTRA reportés sur la phase 1 (même budget total de plasticité).",
        },
        "limitations": [
            "Méta-gradient par DIFFÉRENCES FINIES, pas par rétropropagation — c'est un test de la version la plus simple, pas de Miconi 2018 complet.",
            "Le budget égal porte sur les pas de plasticité, pas sur le temps de calcul : meta_coeff coûte plus de temps machine par pas utile (assumé et documenté).",
            "La variabilité inter-graines est grande (fixe_iso old_brut ≈ 10-17 sur 3 graines de test) : comparer par graine appariée, jamais en moyennes brutes.",
            "--graine_debut EXPOSÉ depuis l'audit 031 (23/11/2026) : la première graine est paramétrable, l'appariement devient VÉRIFIABLE (la documentation antérieure « non paramétrable » était périmée — contradiction relevée par le labo en 032).",
        ],
        "dependances": ["numpy"],
    },
    "protection_kv_durci.py": {
        "disponible": True,
        "objectif": (
            "Design 65/68 DURCI (20/11/2026, reprise 017-SC) : mémoire clé-valeur "
            "+ fusion lambda pendant l'apprentissage séquentiel de deux tâches, sur "
            "un réseau NON linéaire y=tanh(W@u) (6 entrées -> 2 sorties, 12 "
            "paramètres), SIX exemples anciens non orthogonaux, cibles ±1. Les "
            "durcissements visent les deux défauts réels du design linéaire : la "
            "saturation de tanh rend l'erreur nulle exactement INATTEIGNABLE "
            "(old_mse_phase1 > 0 par construction — le « plancher » de l'expérience "
            "69, qui rendait le seuil absolu inapplicable, disparaît) et le témoin "
            "supplémentaire memoire_seule (lambda=1, table vraie) isole la fusion "
            "du contenu (lambda=0 est sans_memoire). Archive les PRÉDICTIONS PAR "
            "EXEMPLE (_labo.serie) — la lacune d'archivage des expériences 66-69 "
            "est comblée, l'identité des prédictions devient testable."),
        "parametres": {},
        "chemins_codes_en_dur": [],
        "metriques": {
            "conv_phase1": "RENOMMÉE le 23/11/2026 (audit 031) : MSE sur les 6 anciens juste après phase1 (avant la table) — TOUJOURS > 0 par saturation de tanh : CONTRÔLE DE CONVERGENCE, jamais une mesure de rétention (identique entre témoins par construction).",
            "old_mse_brut / new_mse_brut": "AJOUTÉES le 23/11/2026 (035 P2 — « réparer la mesure de rétention ») : sortie du réseau SEUL, SANS fusion (lam=0) — la rétention RÉELLE dans les poids. Le labo a démontré que old_mse post-fusion est indistinguable du contrôle de phase 1 : seule la mesure PRÉ-fusion sépare « retenir » de « relire une table ». Mesure opérateur : identiques entre témoins à table différente (les poids ne dépendent pas de la table) pendant que old_mse post-fusion varie fortement.",
            "old_mse": "MSE sur les 6 anciens APRÈS phase2, sortie FUSIONNÉE y=(1-lam)*tanh(W@u)+lam*m — mesure la rétention effective sous fusion.",
            "new_mse": "MSE sur les 2 nouveaux APRÈS phase2, sortie FUSIONNÉE — mesure l'acquisition effective sous fusion.",
            "predictions / predictions_anciens": "Séries _labo_series.jsonl : sorties fusionnées PAR EXEMPLE avec cibles (nouveaux / anciens) — permettent de tester l'identité des prédictions, pas seulement les MSE.",
        },
        "conditions_comparees": {
            "vraie": "Table clé->valeur des 6 anciens, sigma sélectif (0.1), lambda=0.5.",
            "sans_memoire": "Table vide, lambda_eff=0 : le réseau seul (oublie, apprend).",
            "memoire_seule": "Table vraie, lambda_eff=1 : lecture mémoire pure (retient, n'apprend rien de nouveau).",
            "permutee": "Table vraie aux valeurs permutées (roll de 2), sigma sélectif, lambda=0.5.",
            "non_selective": "Table vraie, sigma=1e6 : softmax quasi uniforme, lecture ≈ moyenne des valeurs.",
            "table_zeros": "Ajouté le 23/11/2026 (mission 028) : mêmes clefs que vraie, valeurs NULLES, même fusion — le témoin qui sépare la PRÉSENCE de la table de son CONTENU (le facteur de confusion identifié par le Critique en 023). Contraste clé : vraie vs table_zeros à présence égale = effet du contenu seul.",
            "parametre_sigma_mem": "EXPOSÉ le 23/11/2026 (audit 031) : --sigma_mem (0.1 / 1e6) croisable à témoin FIXÉ. Mesuré localement : sur les cues d'apprentissage (old_mse), σ est SANS EFFET à témoin vraie (le contenu est retrouvé quel que soit σ) — l'effet de σ vit sur les cues NOUVEAUX (new_mse) ou sur permutee ; le vérifier en session avant d'en conclure quoi que ce soit.",
            "parametre_graine_debut": "EXPOSÉ le 23/11/2026 (audit 031) : --graine_debut rend l'appariement VÉRIFIABLE (avant, seule la longueur était paramétrable).",
            "nouveaux": "Table construite sur les NOUVEAUX cues (dépend de a), sigma sélectif, lambda=0.5.",
        },
        "limitations": [
            "La variabilité de convergence phase1 entre graines est RÉELLE (SGD sur tanh : old_mse_phase1 ∈ ~[0.006, 0.27] sur 12 graines) — les comparaisons doivent être appariées par graine, jamais sur des moyennes brutes.",
            "À a=0, les nouveaux cues sont orthogonaux aux clefs anciennes : la lecture mémoire ne peut RIEN apporter sur eux par construction (memoire_seule new_mse ≈ mean(T2^2)) — attendu, pas une anomalie.",
            "--graine_debut EXPOSÉ depuis l'audit 031 (23/11/2026) : la première graine est paramétrable, l'appariement devient VÉRIFIABLE (la documentation antérieure « non paramétrable » était périmée — contradiction relevée par le labo en 032).",
        ],
        "dependances": ["numpy"],
    },
}


def charger_ajouts(chemin):
    """25/11/2026 : registre d'AJOUTS — les scripts créés par corriger_banc
    (le labo corrige/crée ses bancs) ne sont pas dans le MANIFESTE écrit à
    la main ; ce sidecar JSON les enregistre à la création."""
    if chemin is None:
        return {}
    try:
        donnees = json.loads(pathlib.Path(chemin).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return donnees if isinstance(donnees, dict) else {}


def enregistrer(nom_script, description, chemin):
    """Ajoute (ou remplace) une entrée du sidecar — appelé par
    corriger_banc à la création d'un fichier neuf."""
    ajouts = charger_ajouts(chemin)
    ajouts[nom_script] = {"disponible": True, "objectif": description,
                          "origine": "corriger_banc"}
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(ajouts, ensure_ascii=False, indent=2),
                      encoding="utf-8")


def decrire(nom_script, code_source, chemin_ajouts=None):
    """Combine le manifeste écrit à la main (+ le sidecar des ajouts) avec
    la signature argparse extraite EN DIRECT du code source fourni
    (toujours synchronisée)."""
    entree = MANIFESTE.get(nom_script) or charger_ajouts(chemin_ajouts).get(nom_script)
    if entree is None:
        return {"disponible": False,
                "raison_indisponible": "script non répertorié dans le manifeste — "
                                       "à faire relire avant tout usage par decrire_experience"}
    resultat = dict(entree)
    resultat["parametres_reels_extraits_du_code"] = extraire_signature_argparse(code_source)
    return resultat


def scripts_disponibles(chemin_ajouts=None):
    ajouts = charger_ajouts(chemin_ajouts)
    noms = set(MANIFESTE) | set(ajouts)
    return sorted(nom for nom in noms
                  if (MANIFESTE.get(nom) or ajouts.get(nom) or {}).get("disponible"))


def scripts_non_disponibles(chemin_ajouts=None):
    ajouts = charger_ajouts(chemin_ajouts)
    noms = set(MANIFESTE) | set(ajouts)
    return sorted(nom for nom in noms
                  if not (MANIFESTE.get(nom) or ajouts.get(nom) or {}).get("disponible"))
