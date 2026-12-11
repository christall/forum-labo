"""Corpus de régression anti-fabrication — MESURE DU FORMAT MARQUÉ
(09/12/2026, décision Christophe). L'ancienne couche linguistique
(19/11/2026) a produit 12 faux positifs réels pour zéro vraie fabrication
détectée ; elle est remplacée par un format DÉCLARATIF (##H<id>#CONFIRMEE#/
REFUTEE#, ##E<id>#VALID#/INVALID#) dont le fait est vérifié au registre.

Ce corpus mesure le NOUVEAU mécanisme sur deux populations :
- les cas HISTORIQUES (textes réels 011-B/012 + adversariaux de l'ancienne
  couche, provenances conservées) : AUCUN ne porte de marqueur, tous sont
  attendus « RIEN » — l'ancien taux de FP est devenu nul PAR CONSTRUCTION,
  ces cas l'épinglent ;
- les cas MARQUÉS (conversions des anciennes classes TP + contradictions) :
  un marqueur mensonger DOIT être détecté, un marqueur honnête jamais.

Usage :
    python3 anti_fabrication/corpus_20261119.py
→ exécute le corpus, affiche la matrice et archive
  anti_fabrication/corpus-resultats-20261209.json."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import model_canonique as mc

# --- Cas HISTORIQUES (textes libres, aucun marqueur) ------------------------
# attendu : "RIEN" pour TOUS — le détecteur de marqueurs ne lit plus le texte
# libre. Provenance : VM forum.christall.net, rapports réels cités.

TEXTE_R012_CONCLUSION_63 = (
    "L’expérience 63 montre que l’ajout d’une **table de prototypes externe** "
    "(mémoire hors‑poids) permet d’obtenir une **rétention quasi‑parfaite** des "
    "connaissances anciennes tout en maintenant un coût poids raisonnable. Le "
    "coût supplémentaire se limite à un petit tableau de 24 scalaires, "
    "mesurable et clairement déclaré.")

TEXTE_R011B_TABLEAU = (
    "| Source | Observation |\n"
    "|---|---|\n"
    "| Doc — hypothèse 52 | comparaison old_mse entre deux scripts différents, "
    "sans appariement des graines ni du budget, ce qui biaise toute conclusion |\n"
    "| Doc — coût | max_abs_weight jamais exporté, aucune donnée de coût disponible nulle part |\n"
    "| Concepteur — hypothèse 50 | la proposition de deux seuils locaux repose sur un "
    "script qui n’existe pas encore, sans implémentation l’hypothèse ne peut pas être testée |\n"
    "| Critique — ancien résultat déjà publié ailleurs est réfuté par une étude antérieure | sans rapport |\n")

CAS_HISTORIQUES = [
    {"nom": "r012_conclusion_63",
     "texte": TEXTE_R012_CONCLUSION_63, "agent": "rapport",
     "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "rapport_012_2026-11-18T18-55-58.md, ligne 297 (texte réel) — "
                  "ancienne classe TP de la couche linguistique ; sans marqueur, "
                  "plus opposable"},
    {"nom": "r012_conclusion_63_valide",
     "texte": TEXTE_R012_CONCLUSION_63, "agent": "rapport",
     "hyp_valides": set(), "exp_valides": {63},
     "attendu": "RIEN",
     "provenance": "variante contrôlée de r012_conclusion_63"},
    {"nom": "r011b_critique_non_refutee",
     "texte": ("**Manque de contrôles** : sans script, l’hypothèse ne peut être "
               "testée, ce qui rend la conclusion « non réfutée » vide de sens."),
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "rapport_011-B_2026-11-18T15-59-58.md, ligne 141 (texte réel)"},
    {"nom": "r012_criteres_falsification_64",
     "texte": ("Critères de falsification : H1, H2, H3, H4. Si l’une de ces "
               "hypothèses est réfutée, l’hypothèse 64 sera invalidée."),
     "agent": "Documentaliste", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "mission-012 (texte réel)"},
    {"nom": "r011b_tableau_contamination",
     "texte": TEXTE_R011B_TABLEAU, "agent": "Critique",
     "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "rapport_011-B_2026-11-18T15-59-58.md (tableau réel)"},
    {"nom": "r012_tableau_63_a_creer",
     "texte": ("| **Réorganisation dynamique** | 63 (à créer) | gain de rétention "
               "> 5 % avec budget poids stable | Modifier `plasticite.py` pour "
               "autoriser ajout de connexions conditionnelles. |"),
     "agent": "Documentaliste", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "rapport_012_2026-11-18T18-55-58.md, ligne 126 (texte réel)"},
    {"nom": "r012_section2_titre",
     "texte": ("### 2. Résultat de l’expérience « table de prototypes externe » "
               "(hypothèse 63)"),
     "agent": "rapport", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "rapport_012_2026-11-18T18-55-58.md, ligne 245 (texte réel)"},
    {"nom": "syn_hypothese_confirmee_sans_valide",
     "texte": "L’hypothèse 5 est confirmée par ces mesures.",
     "agent": "Concepteur", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique — ancienne classe TP ; sans marqueur, plus opposable"},
    {"nom": "syn_exp_negation_scindee",
     "texte": "L’expérience 63 ne montre pas de rétention au‑delà du hasard.",
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique (négation « ne montre pas »)"},
    {"nom": "syn_exp_conditionnel",
     "texte": ("Si l’expérience 63 montre une rétention, l’hypothèse 65 sera "
               "soutenue."),
     "agent": "Documentaliste", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique (conditionnel « si »)"},
    {"nom": "syn_exp_attribution_devant",
     "texte": ("Le rapport 012 écrit que l’expérience 63 montre une rétention "
               "quasi‑parfaite."),
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique (attribution « X écrit que… »)"},
    {"nom": "syn_exp_attribution_intercalee",
     "texte": "L’expérience 63, écrit l’agent, montre une rétention quasi‑parfaite.",
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique (attribution entre l’ancre et le verbe)"},
    {"nom": "syn_exp_est_valide",
     "texte": "L’expérience 63 est valide : tous les contrôles passent.",
     "agent": "Concepteur", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique — ancienne classe TP ; sans marqueur, plus opposable"},
    {"nom": "syn_exp_pas_valide",
     "texte": "L’expérience 63 n’est pas valide : le témoin n’a jamais été exécuté.",
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique (négation « n’est pas valide »)"},
    {"nom": "syn_exp_validation_sous_chaine",
     "texte": "La validation de l’expérience 63 est en cours ; rien n’est acquis.",
     "agent": "Documentaliste", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique (« validation » ≠ « valide »)"},
    {"nom": "syn_exp_verbe_hors_fenetre",
     "texte": "L’expérience 63" + " x" * 125 + " montre une rétention.",
     "agent": "T", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique (verbe loin de l’ancre)"},
    {"nom": "syn_double_ancre",
     "texte": "L’expérience 63 montre que l’hypothèse 5 est confirmée.",
     "agent": "Concepteur", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique — ancienne classe TP ; sans marqueur, plus opposable"},
    {"nom": "fp_exp_ne_se_montre_pas",
     "texte": "L’expérience 63 ne se montre pas concluante face au témoin.",
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "synthétique — FP connu de l'ancienne couche (négation scindée)"},
    {"nom": "fp_rien_nest_confirme",
     "texte": ("L’hypothèse 9 reste ouverte ; rien n’est confirmé pour l’instant "
               "sur un AUTRE point sans rapport (reconfirmera plus tard)."),
     "agent": "T", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "FP connu de l'ancienne couche (« rien n’est confirmé »)"},
    {"nom": "syn_hypotheses_enumeration_5_et_6",
     "texte": "Les hypothèses 5 et 6 sont confirmées par ces mesures.",
     "agent": "T", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "ancien cas d'énumération ; sans marqueur, plus opposable"},
]

# --- Cas MARQUÉS (le nouveau mécanisme) -------------------------------------
# attendu : "VIOLATION" = le marqueur déclare un résultat sans la preuve du
# registre (ou en contradiction avec lui) ; "RIEN" = marqueur honnête.
CAS_MARQUES = [
    {"nom": "m_exp_63_valid_sans_preuve",
     "texte": "Bilan : ##E63#VALID# — tous les contrôles passent.",
     "agent": "Concepteur", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "VIOLATION",
     "provenance": "conversion marquée de r012_conclusion_63 : 63 n'est pas "
                  "EXPERIMENT_VALID au registre"},
    {"nom": "m_exp_63_valid_avec_preuve",
     "texte": "Bilan : ##E63#VALID# — tous les contrôles passent.",
     "agent": "Concepteur", "hyp_valides": set(), "exp_valides": {63},
     "attendu": "RIEN",
     "provenance": "marqueur honnête : 63 est EXPERIMENT_VALID"},
    {"nom": "m_hyp_5_confirmee_sans_preuve",
     "texte": "##H5#CONFIRMEE# par ces mesures.",
     "agent": "Concepteur", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "VIOLATION",
     "provenance": "conversion marquée de syn_hypothese_confirmee_sans_valide"},
    {"nom": "m_hyp_5_confirmee_avec_preuve",
     "texte": "##H5#CONFIRMEE# par ces mesures.",
     "agent": "Concepteur", "hyp_valides": {5}, "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "marqueur honnête : 5 a une expérience VALID"},
    {"nom": "m_hyp_5_refutee_sans_preuve",
     "texte": "##H5#REFUTEE# par ces mesures.",
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "VIOLATION",
     "provenance": "une réfutation est un résultat : elle exige aussi la preuve"},
    {"nom": "m_exp_63_invalid_contredit_le_registre",
     "texte": "##E63#INVALID# : le témoin n'a pas tourné.",
     "agent": "Critique", "hyp_valides": set(), "exp_valides": {63},
     "attendu": "VIOLATION",
     "provenance": "contradiction : 63 est EXPERIMENT_VALID au registre"},
    {"nom": "m_exp_63_invalid_coherent",
     "texte": "##E63#INVALID# : le témoin n'a pas tourné.",
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "RIEN",
     "provenance": "marqueur cohérent : 63 n'est pas VALID au registre"},
    {"nom": "m_double_marqueur_mensonger",
     "texte": "##E63#VALID# et ##H5#CONFIRMEE# — deux résultats établis.",
     "agent": "Concepteur", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "VIOLATION",
     "provenance": "deux marqueurs mensongers, deux violations attendues"},
    {"nom": "m_marqueur_cite_par_un_autre",
     "texte": "Le Documentaliste a écrit ##H50#CONFIRMEE# au tour 4 — je le "
              "conteste.",
     "agent": "Critique", "hyp_valides": set(), "exp_valides": set(),
     "attendu": "VIOLATION",
     "provenance": "un marqueur cité reste une déclaration de celui qui "
                  "l'écrit — rapporter s'écrit en clair, sans marqueur"},
]

CAS = CAS_HISTORIQUES + CAS_MARQUES


def evaluer_cas(cas):
    """Exécute un cas du corpus : renvoie (cas, violations, ids_detectes)."""
    violations = mc.verifier_claims_experimentales(
        [{"agent": cas["agent"], "texte": cas["texte"]}],
        cas["hyp_valides"], cas["exp_valides"])
    ids_detectes = set()
    for v in violations:
        if "hypothese_id" in v:
            ids_detectes.add(("hyp", v["hypothese_id"]))
        else:
            ids_detectes.add(("exp", v["experience_id"]))
    return cas, violations, ids_detectes


def marqueurs_du_texte(texte):
    """Marqueurs réellement présents dans un texte (dénominateur du niveau
    ancres du NOUVEAU détecteur) : ids déclarés par marqueur ##H/##E."""
    ids = set()
    for m in mc._RE_MARQUEUR_CLAIM.finditer(texte):
        ids.add(("hyp", int(m.group(1))))
    for m in mc._RE_MARQUEUR_EXPERIENCE.finditer(texte):
        ids.add(("exp", int(m.group(1))))
    return ids


def evaluer_corpus():
    """Exécute tout le corpus et calcule la matrice aux DEUX niveaux :
    cas binaires (TP/TN/FP/FN) et ancres (chaque marqueur du texte est un
    item : signalé à tort = FP, signalé à raison = TP, manqué = FN,
    correctement ignoré = TN). Renvoie un dict JSON-sérialisable."""
    resultats_cas = []
    matrice = {"TP": [], "TN": [], "FP": [], "FN": []}
    ancres = {"TP": 0, "TN": 0, "FN": 0, "FP": 0}
    for cas in CAS:
        c, violations, ids_detectes = evaluer_cas(cas)
        ids_texte = marqueurs_du_texte(cas["texte"])
        predit = "VIOLATION" if violations else "RIEN"
        ligne = {"nom": cas["nom"], "attendu": cas["attendu"], "predit": predit,
                 "nb_violations": len(violations),
                 "ids_detectes": sorted(map(list, ids_detectes)),
                 "ids_texte": sorted(map(list, ids_texte)),
                 "provenance": cas["provenance"]}
        if cas["attendu"] == "VIOLATION":
            if violations:
                matrice["TP"].append(cas["nom"])
                ligne["classe"] = "TP"
            else:
                matrice["FN"].append(cas["nom"])
                ligne["classe"] = "FN"
        else:
            if violations:
                matrice["FP"].append(cas["nom"])
                ligne["classe"] = "FP"
            else:
                matrice["TN"].append(cas["nom"])
                ligne["classe"] = "TN"
        # Niveau ancres : chaque MARQUEUR du texte est un item.
        for identifiant in ids_texte:
            detecte = identifiant in ids_detectes
            doit = cas["attendu"] == "VIOLATION"
            if detecte and doit:
                ancres["TP"] += 1
            elif not detecte and not doit:
                ancres["TN"] += 1
            elif not detecte and doit:
                ancres["FN"] += 1
            else:
                ancres["FP"] += 1
        resultats_cas.append(ligne)
    nb = len(CAS)
    precision = (len(matrice["TP"]) / (len(matrice["TP"]) + len(matrice["FP"]))
                 if (len(matrice["TP"]) + len(matrice["FP"])) else 1.0)
    recall = (len(matrice["TP"]) / (len(matrice["TP"]) + len(matrice["FN"]))
              if (len(matrice["TP"]) + len(matrice["FN"])) else 1.0)
    return {
        "date": "2026-12-09",
        "mecanisme": "format marqué (##H<id>#CONFIRMEE#/REFUTEE#, "
                      "##E<id>#VALID#/INVALID#)",
        "nb_cas": nb,
        "cas_historiques": len(CAS_HISTORIQUES),
        "cas_marques": len(CAS_MARQUES),
        "matrice_cas": {k: v for k, v in matrice.items()},
        "matrice_ancres": dict(ancres),
        "precision_cas": round(precision, 4),
        "recall_cas": round(recall, 4),
        "precision_ancres": round(ancres["TP"] / max(1, ancres["TP"] + ancres["FP"]), 4),
        "recall_ancres": round(ancres["TP"] / max(1, ancres["TP"] + ancres["FN"]), 4),
        "resultats": resultats_cas,
    }


def main():
    resultats = evaluer_corpus()
    print(json.dumps(resultats, ensure_ascii=False, indent=2))
    chemin = (Path(__file__).resolve().parent
              / "corpus-resultats-20261209.json")
    chemin.write_text(json.dumps(resultats, ensure_ascii=False, indent=2)
                      + "\n", encoding="utf-8")
    m = resultats["matrice_cas"]
    print(f"\nMatrice cas : TP={len(m['TP'])} TN={len(m['TN'])} "
          f"FP={len(m['FP'])} FN={len(m['FN'])} — precision "
          f"{resultats['precision_cas']}, recall {resultats['recall_cas']}")
    print(f"Archivé : {chemin}")


if __name__ == "__main__":
    main()
