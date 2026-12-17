#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""model_canonique.py — intégrité du modèle du problème (forum multi-agents).

Décision du 23/10/2026 (incident FactiFlow : la « PA du destinataire » a
silencieusement remplacé la « PA choisie par chaque entreprise utilisatrice »
et a contaminé ICP, shortlist, scoring et recommandations).

Ce module implémente l'état CANONICAL MISSION MODEL et ses contrôles :

  - le modèle canonique du problème (question, acteurs, relations, flux,
    invariants, hypothèses structurantes, définitions terminologiques) ;
  - le Model Guardian : contrôle DÉTERMINISTE de chaque contribution
    (MODEL_OK / MODEL_WARNING / MODEL_CONFLICT / MISSION_DRIFT) — aucun
    appel LLM ici, le forum reste dans son budget ;
  - la validation des inférences (INFERENCE_PROPOSED / VALIDATED / REJECTED /
    UNRESOLVED), séparée du système de vérification des sources
    (URL_OK / SOURCE_LUE / CLAIM_SUPPORTE, qui lui ne bouge pas) ;
  - la détection de pseudo-convergence (DEPENDENT_REASONING) ;
  - les changements de modèle explicitement proposés puis approuvés
    (MODEL_CHANGE_PROPOSAL → APPROVED_MODEL_CHANGE) ;
  - la détection de dérive de mission (DRIFT_NONE / MINOR / MAJOR / CRITICAL).

Aucune entrée/sortie fichier, aucun réseau : fonctions pures, testables sans
clé API. L'orchestrateur (forum.py) est le seul à appeler ce module.
"""

import datetime
import json
import re

# ------------------------------------------------------------- constantes

# Verbes de transmission : un invariant « X transmet … vers Y » est violé si
# une contribution fait transmettre X « vers Z » (Z ≠ Y) sans contester
# explicitement l'invariant.
VERBES_TRANSMISSION = (
    "transmet", "transmettent", "transmette", "transmission",
    "envoie", "envoient", "envoi", "depose", "dépose", "route",
    "pousse", "transfere", "transfère", "raccorde", "connecte", "relie",
)

# Marqueurs de pivot : une contribution qui propose de construire un nouvel
# objet hors mission (produit, service, cabinet…) est un PIVOT_PROPOSAL, pas
# une réponse à la mission. (re.I : les contributions capitalisent souvent
# leur premier mot — « Nous devons… ».)
MOTIFS_PIVOT = (
    re.compile(r"nous devons\s+(?:construire|créer|lancer|monter|devenir|ouvrir|fonder)\s+(.+)",
               re.I),
    re.compile(r"il faut\s+(?:construire|créer|lancer|monter)\s+(.+)", re.I),
    re.compile(r"\b(?:pivot|pivoter|pivotons)\b", re.I),
    re.compile(r"nouveau produit\s*:?\s*(.+)", re.I),
    re.compile(r"nouvelle mission\s*:?\s*(.+)", re.I),
)

# Noms de produit : l'objet d'un pivot qui contient un de ces noms sans aucun
# mot-clé commun avec la question de la mission → DRIFT_CRITICAL.
NOMS_PRODUIT = (
    "cabinet", "service", "plateforme", "application", "entreprise",
    "societe", "société", "agence", "logiciel", "produit", "place de marche",
)

# Marqueurs d'affirmation de fait : une hypothèse structurante reformulée avec
# un de ces marqueurs (et sans source) est une escalade d'évidence.
MARQUEURS_FAIT = (
    "tous", "toutes", "chaque", "toujours", "jamais", "en réalité",
    "en realite", "avéré", "avere", "[fait]", "est un fait", "on sait que",
    "il est établi", "il est etabli",
)

# Termes susceptibles de désigner plusieurs acteurs — détection des
# ambiguïtés lexicales (étape 6 de la décision). Ils ne déclenchent un
# avertissement que si le modèle de la mission les bannit explicitement
# (forbidden_ambiguities) : une mission sans vocabulaire imposé n'est pas
# pénalisée pour un « client » parfaitement clair.
TERMES_AMBIGUS = (
    "client", "client final", "utilisateur", "utilisateur final",
    "fournisseur", "plateforme", "plateforme du client", "opérateur",
    "operateur", "destinataire", "partenaire",
)

MOTS_VIDES = {
    "avec", "dans", "pour", "par", "que", "qui", "sur", "tout", "tous", "une",
    "des", "les", "aux", "est", "sont", "leur", "leurs", "nous", "vous", "cela",
    "cette", "ces", "ceci", "plus", "moins", "bien", "etre", "être", "avoir",
    "fait", "faire", "peut", "peuvent", "doit", "doivent", "comme", "mais",
    "alors", "ainsi", "aussi", "entre", "sans", "sous", "meme", "même",
    "chaque", "autres", "autre", "avant", "apres", "après", "cote", "côté",
    "ont", "pas", "pas", "vers", "elle", "elles", "celle", "celui", "ce",
    "cet", "serait", "seront", "peu", "très", "tres",
}

_ACCENTS = str.maketrans("àâäéèêëîïôöùûüçœ", "aaaeeeeiioouuuco")
# mots vides translittérés (mots_cles normalise les accents avant comparaison)
MOTS_VIDES_NORM = {t.translate(_ACCENTS) for t in MOTS_VIDES}

STATUTS_INFERENCE = ("INFERENCE_PROPOSED", "INFERENCE_VALIDATED",
                     "INFERENCE_REJECTED", "INFERENCE_UNRESOLVED",
                     "INFERENCE_REFORMULEE",
                     # 20/11/2026 (mission 015 §4.3) : une inférence dont la
                     # correction est établie doit cesser de bloquer la
                     # session sans disparaître du rapport.
                     "INFERENCE_RETIREE", "INFERENCE_REMPLACEE")
VERDICTS_GARDE = ("MODEL_OK", "MODEL_WARNING", "MODEL_CONFLICT", "MISSION_DRIFT")
NIVEAUX_DRIFT = ("DRIFT_NONE", "DRIFT_MINOR", "DRIFT_MAJOR", "DRIFT_CRITICAL")

# Impacts d'une inférence non résolue sur la publication (16/11/2026) :
# chaque UNRESOLVED doit porter un impact structuré, consommé par le gate
# final. Classification déterministe et CONSERVATRICE : le doute va vers
# OPERATIONAL (HOLD) plutôt que vers EDITORIAL_MINOR (OK) — une inférence
# mal classée « mineure » ferait passer une pièce non publiable.
IMPACTS_INFERENCE = ("EDITORIAL_MINOR", "OPERATIONAL", "PRODUCT", "STRUCTURAL",
                     "LEGAL_REGULATORY")
# Bloquant si UNRESOLVED avec cet impact : (composant gate, statut)
BLOCAGE_IMPACT = {
    "LEGAL_REGULATORY": "REJECTED",
    "STRUCTURAL": "REJECTED",
    "PRODUCT": "REJECTED",
    "OPERATIONAL": "HOLD",
    "EDITORIAL_MINOR": "CONFIG",
}
MOTS_LEGAL_REGULATORY = (
    "obligation légale", "obligation reglementaire", "décret", "decret",
    "réglementaire", "reglementaire", "réglementation", "reglementation",
    "amende", "sanction", "illégal", "illegal", "conformité légale",
    "conformite legale", "juridique", "exigence légale", "texte de loi",
    "au sens de la loi", "prévu par la loi", "prevu par la loi",
    # 01/12/2026 (086) : le mot « loi » NU a été RETIRÉ — il classait
    # LEGAL_REGULATORY des inférences scientifiques (« une loi
    # dose→protection », « famille de lois ») et a rejeté toute une session
    # au gate. Les mentions juridiques restent couvertes par les expressions
    # complètes ci-dessus ET par le patron « loi + verbe juridique » de
    # qualifier_impact_inference (la loi impose/exige/oblige/interdit/…).
    "la loi impose", "la loi exige", "la loi oblige", "la loi interdit",
    "la loi requiert", "la loi prévoit", "la loi prevoyt", "la loi prevot")
MOTS_RECHERCHE_LIMITATION = (
    # une limitation de recherche décrit l'état de la recherche, elle ne
    # prétend RIEN sur le droit (16/11/2026, run PM : « aucun délai n'est
    # fixé à notre connaissance » était une affirmation juridique déguisée ;
    # « les sources consultées ne nous ont pas permis d'établir… » est une
    # limitation honnête — non bloquante).
    "aucune source", "source consultee ne permet", "sources consultees ne permettent",
    "ne permet pas d etablir", "ne permettent pas d etablir",
    "n ont pas permis d etablir", "n a pas permis d etablir",
    "ne nous ont pas permis d etablir", "pas pu etablir",
    "doit etre verifie", "reste a verifier", "a verifier avant",
    "non etabli", "n a pas ete etabli", "ne permet pas de conclure",
    "aucun element ne permet", "pas d element permettant")
# Verdicts structurés de l'anti-doublon d'angle (16/11/2026, run PM) : le
# déterministe raisonne sur l'intention (famille de requête), l'arbitre
# finaliseur peut trancher l'incertain (verdict sémantique). Ordre de gravité
# croissant : UNIQUE < UNCERTAIN < OVERLAP < DUPLICATE.
ANGLE_UNIQUE = "ANGLE_UNIQUE"
ANGLE_OVERLAP = "ANGLE_OVERLAP"
ANGLE_DUPLICATE = "ANGLE_DUPLICATE"
ANGLE_UNCERTAIN = "ANGLE_UNCERTAIN"
VERDICTS_ANGLE = (ANGLE_UNIQUE, ANGLE_OVERLAP, ANGLE_DUPLICATE, ANGLE_UNCERTAIN)
_GRAVITE_ANGLE = {ANGLE_UNIQUE: 0, ANGLE_UNCERTAIN: 1, ANGLE_OVERLAP: 2, ANGLE_DUPLICATE: 3}
# Statuts de l'alignement question active / pièce finale (16/11/2026, run PM).
ALIGN_ALIGNED = "ALIGNED"
ALIGN_PARTIAL = "PARTIAL"
ALIGN_MISALIGNED = "MISALIGNED"
ALIGN_NA = "N_A"  # 04/12/2026 : méta-question de désignation — sans objet
STATUTS_ALIGNEMENT = (ALIGN_ALIGNED, ALIGN_PARTIAL, ALIGN_MISALIGNED, ALIGN_NA)
MOTS_PRODUIT_INFERENCE = (
    "relaiflow", "factiflow", "notre produit", "la solution relaiflow",
    "fonctionnalité", "fonctionnalite", "module", "connecteur", "api",
    "intégration technique", "integration technique", "catalogue produit")
MOTS_EDITORIAL_MINOR = (
    "formulation", "longueur", "ton", "titre", "structure du texte",
    "ordre des sections", "style", "répétition", "repetition")

# Statuts structurés de la demande SEO (16/11/2026) : une mission qui vise
# une requête SEO doit produire une preuve de validation de cette requête.
# Le gate consomme ce champ — la prose des agents (« requête non validée »)
# ne suffit plus.
SEO_VALIDATED = "VALIDATED"
SEO_PLAUSIBLE = "PLAUSIBLE"
SEO_UNVERIFIED = "UNVERIFIED"
SEO_WRONG_PERSONA = "WRONG_PERSONA"
STATUTS_SEO = (SEO_VALIDATED, SEO_PLAUSIBLE, SEO_UNVERIFIED, SEO_WRONG_PERSONA)

# Statuts du gate final (16/11/2026) : agrégés MÉCANIQUEMENT, jamais par le
# finaliseur LLM (il commente, il ne décide pas).
GATE_OK = "LIVRABLE_OK"
GATE_HOLD = "LIVRABLE_HOLD"
GATE_REJECTED = "LIVRABLE_REJECTED"
STATUTS_GATE = (GATE_OK, GATE_HOLD, GATE_REJECTED)

# Clauses d'interdiction de la mission : une expression entre guillemets
# (« … ») associée à INTERDIT/INTERDITE/CONSOMMÉE — avant OU après la
# citation. Ce sont les règles « X est interdit » que la question exacte ne
# doit pas enfreindre (défaut vécu le 16/11/2026 : la question visait
# « mon client m'impose sa PA », que la mission déclare ENTIÈREMENT
# CONSOMMÉE — INTERDITE).
MOTIF_INTERDICTION_APRES = re.compile(
    r"[«“\"]([^»”\"]{5,200})[»”\"]"
    r"(?:(?![\n.]).){0,200}?(INTERDIT|INTERDITE|CONSOMMÉE|CONSOMMEE|PROSCRIT)",
    re.I | re.S)
MOTIF_INTERDICTION_AVANT = re.compile(
    r"(?:INTERDITS?\s*:?|INTERDITE\s*:?|PROSCRITS?\s*:?)\s*[^«“\"]{0,120}?"
    r"[«“\"]([^»”\"]{5,200})[»”\"]", re.I | re.S)

# Marqueurs de livrable formel : une mission qui les exige déclenche le
# contrôle mécanique de fin de session (P0-2 du 26/10/2026 — la pièce doit
# être produite en UN SEUL exemplaire, fermée proprement, notes complètes).
MARQUEUR_DEBUT_PIECE = "<!-- DEBUT PIECE -->"
MARQUEUR_FIN_PIECE = "<!-- FIN PIECE -->"
MARQUEUR_FIN_PUBLIABLE = "<!-- FIN PUBLIABLE -->"

# Mots qui ne peuvent PAS être des acteurs d'un modèle de problème : mots
# fonctionnels capitalisés en tête de phrase et mots du format de livrable.
# Le parseur dégradé les remontait comme acteurs (« Aucun », « Chaque »,
# « Les », « Markdown », « Notes », « Factur »… — session contenu du
# 26/10/2026) : un tel modèle est CANONICAL_MODEL_INVALID, pas un modèle.
MOTS_BRUIT_ACTEURS = {
    "aucun", "aucune", "chaque", "les", "des", "cette", "ces", "tout", "toute",
    "tous", "toutes", "autre", "autres", "note", "notes", "debut", "fin",
    "piece", "pieces", "markdown", "livrable", "livrables", "brouillon",
    "brouillons", "correction", "corrections", "verification", "verifie",
    "verif", "hypothese", "hypotheses", "fait", "faits", "publiable",
    "obligatoire", "obligatoires", "interdit", "interdits", "format", "exemple",
    "exemples", "contraire", "conclusion", "conclusions", "objectif",
    "objectifs", "regle", "regles", "attention", "question", "questions",
    "reponse", "reponses", "mission", "contexte", "session", "angle", "titre",
    "mots", "indication", "indications", "cas", "droit", "devoir",
    "fichier", "fichiers", "partie", "parties", "section", "sections",
    "structure", "contenu", "texte", "ton", "langue", "redaction", "nombre",
    "client", "fournisseur", "destinataire", "plateforme", "utilisateur",
    "factur",  # préfixe de « Factur-X » capturé par le parseur dégradé
}
MOTS_BRUIT_ACTEURS_NORM = {t.translate(_ACCENTS) for t in MOTS_BRUIT_ACTEURS}

# Marqueurs inférentiels de la prose française : une phrase qui en porte un
# est une inférence implicite (P1 du 26/10/2026) — elle doit passer dans
# l'audit logique avant publication, même sans bloc [INFERENCE] déclaré.
# Conservateur : pas de « conséquence » nu (les titres de section du type
# « conséquences multi-plateformes » ne sont PAS des inférences).
MOTIFS_INFERENCE_IMPLICITE = (
    ("donc", re.compile(r"\bdonc\b", re.I)),
    ("par_consequent", re.compile(r"\bpar\s+conséquent\b", re.I)),
    ("en_consequence", re.compile(r"\ben\s+conséquence\b", re.I)),
    ("voie_de_consequence", re.compile(r"\bpar\s+voie\s+de\s+conséquence\b", re.I)),
    ("il_s_ensuit", re.compile(r"\bil\s+s['’]ensuit\b", re.I)),
    ("implique", re.compile(r"\b(?:cela|ceci|ce qui)\s+implique\b|\bimplique\s+que\b", re.I)),
    ("si_alors", re.compile(r"\bsi\b.{0,140}?\balors\b", re.I)),
    ("autrement_que", re.compile(r"\bne\s+\S+\s+pas\b.{0,80}?\bautrement\s+qu['’]\b", re.I)),
    ("ne_peut_que", re.compile(r"\bne\s+peut\s+que\b", re.I)),
    ("d_ou", re.compile(r"\bd['’]où\b", re.I)),
)


# ------------------------------------------------------------- utilitaires


def normaliser(texte):
    """Minuscules, accents translittérés, ponctuation remplacée par des
    espaces, espaces multiples réduits — pour comparer des textes français
    sans faux négatifs d'accentuation/casse."""
    texte = str(texte or "").lower().translate(_ACCENTS)
    texte = re.sub(r"[^a-z0-9]+", " ", texte)
    return re.sub(r"\s+", " ", texte).strip()


def _normaliser_relations(texte):
    """Variante de normaliser() qui CONSERVE les opérateurs de relation
    (« = », « -> », « → ») — normaliser() les remplace par des espaces, ce
    qui ferait disparaître l'égalité d'une conclusion « SMS = email »."""
    return re.sub(r"\s+", " ", str(texte or "").lower().translate(_ACCENTS)).strip()


def mots_cles(texte):
    """Mots significatifs : ≥ 4 caractères, mots vides exclus, accents
    translittérés (un « éditeur » et un « editeur » comptent pour le même
    mot — sans ça, les recouvrements échouent dès que l'accentuation
    diffère)."""
    texte = str(texte or "").lower().translate(_ACCENTS)
    return {t for t in re.findall(r"[a-z][a-z'-]{3,}", texte)
            if t not in MOTS_VIDES_NORM}


def phrases(texte):
    """Découpe un texte en phrases (point, point d'exclamation/interrogation,
    retour à la ligne) en conservant les phrases non vides."""
    morceaux = re.split(r"(?<=[.!?])\s+|\n+", str(texte or ""))
    return [m.strip() for m in morceaux if m.strip()]


# ------------------------------------------------------------- modèle canonique


def modele_vide(mission=""):
    """CanonicalMissionModel — état séparé de la mémoire conversationnelle,
    construit avant le premier tour et jamais modifié implicitement."""
    return {
        "mission_question": str(mission or "").strip(),
        # mission brute (clé interne : sert à defauts_modele pour détecter une
        # question jamais extraite — mission_question vaut alors la mission
        # entière ; absente de json_modele)
        "_mission_brute": str(mission or "").strip(),
        "actors": [],           # {"id", "nom", "definition", "role", "relations": []}
        "entities": [],         # objets non humains (produit, norme, registre…)
        "relationships": [],    # lignes texte du graphe
        "flow": [],             # {"de", "vers", "etiquette"}
        "invariants": [],       # {"id", "texte"}
        "structural_hypotheses": [],  # {"id", "texte"}
        "definitions": [],      # définitions terminologiques brutes
        "forbidden_ambiguities": {},  # terme banni -> [vocabulaire qualifié]
        "approved_model_changes": [],  # {"ancien", "nouveau", "raison", "preuve", "impact"}
        "hors_perimetre": [],
        "source": "degrade",    # "template" | "degrade" | "llm"
        "construit_le": "",
    }


def _sections_markdown(texte):
    """Découpe un markdown en {titre_normalisé: lignes} pour les en-têtes
    « ## ». Les en-têtes « ### » (sous-blocs du template : acteurs, flux,
    invariants…) restent DANS la section « ## » parente — c'est
    _sous_sections() qui les séparera ensuite."""
    sections, courant = {}, None
    for ligne in str(texte or "").split("\n"):
        m = re.match(r"^##\s+(.+?)\s*$", ligne)
        if m:
            courant = normaliser(m.group(1))
            sections.setdefault(courant, []).append(m.group(1))
        elif courant:
            sections[courant].append(ligne)
    return sections


def _sous_sections(sections, nom_parent, prefixes):
    """Dans les sections markdown, repère le bloc dont le titre contient le
    parent (ex. « modele canonique ») puis ses sous-blocs « ### … »."""
    parent = None
    for titre in sections:
        if any(p in titre for p in prefixes):
            parent = titre
            break
    if parent is None:
        return {}
    contenu = sections[parent]
    sous, courant = {}, None
    for ligne in contenu:
        m = re.match(r"^###\s+(.+?)\s*$", ligne)
        if m:
            courant = normaliser(m.group(1))
            sous.setdefault(courant, []).append(m.group(1))
        elif courant:
            sous[courant].append(ligne)
    return sous


def _extraire_acteurs(lignes):
    """Acteurs au format « - **Nom** : définition (rôle). »"""
    acteurs = []
    for i, ligne in enumerate(lignes):
        m = re.match(r"^\s*[-*]\s+\*\*(.+?)\*\*\s*:\s*(.+)", ligne)
        if m:
            nom, definition = m.group(1).strip(), m.group(2).strip()
            acteurs.append({"id": "a" + str(len(acteurs) + 1), "nom": nom,
                            "definition": definition, "role": definition,
                            "relations": []})
    return acteurs


def _extraire_invariants(lignes):
    """Invariants « I1. texte » (le texte peut se poursuivre sur des lignes
    indentées, comme I4 du template FactiFlow)."""
    invariants, courant = [], None
    for ligne in lignes:
        m = re.match(r"^\s*(I\d+)[.)]\s+(.+)", ligne)
        if m:
            courant = {"id": m.group(1), "texte": m.group(2).strip()}
            invariants.append(courant)
        elif courant and re.match(r"^\s{2,}\S", ligne) and ligne.strip():
            courant["texte"] += " " + ligne.strip()
    return invariants


def _extraire_hypotheses(lignes):
    """Hypothèses « - H1 : texte » ou « H1. texte » (les suites indentées
    sont rattachées au même titre — même traitement que les invariants)."""
    hypotheses, courant = [], None
    for ligne in lignes:
        m = re.match(r"^\s*[-*]?\s*(H\d+)\s*[.):]\s*(.+)", ligne)
        if m:
            courant = {"id": m.group(1), "texte": m.group(2).strip()}
            hypotheses.append(courant)
        elif courant and re.match(r"^\s{2,}\S", ligne) and ligne.strip() \
                and not re.match(r"^\s*[-*]?\s*H\d+", ligne):
            courant["texte"] += " " + ligne.strip()
    return hypotheses


def _extraire_flux(texte):
    """Arêtes de flux : « A -> B » et flèches unicode « A ──x──▶ B » du
    template FactiFlow. Renvoie [{"de", "vers", "etiquette"}]."""
    flux, relations = [], []
    for ligne in str(texte or "").split("\n"):
        m = re.search(r"(.+?)\s*─+([^─▶]*?)─*▶\s*(.+)", ligne)
        if m:
            de, etiquette, vers = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            flux.append({"de": de, "vers": vers, "etiquette": etiquette})
            relations.append(f"{de} -> {vers}")
            continue
        m = re.search(r"(.+?)\s*->\s*(.+)", ligne)
        if m and not ligne.strip().startswith("-"):
            flux.append({"de": m.group(1).strip(), "vers": m.group(2).strip(),
                         "etiquette": ""})
            relations.append(f"{m.group(1).strip()} -> {m.group(2).strip()}")
    return flux, relations


def _extraire_definitions(sous):
    """forbidden_ambiguities depuis la section « Définitions terminologiques »
    du template : « Bannis seuls : a, b, c. » et « Toujours utiliser : … ».
    Les listes peuvent être repliées sur plusieurs lignes : aplatir les
    retours à la ligne avant d'extraire (« . » ne les traverse pas)."""
    definitions = sous.get("definitions terminologiques", []) + sous.get("vocabulaire", [])
    bannies, remplacements = [], []
    texte = re.sub(r"\s+", " ", "\n".join(definitions))
    m_bannis = re.search(r"bannis?\s+(?:seuls?\s*)?:\s*(.+?)\.", texte, re.I)
    if m_bannis:
        bannies = [t.strip(" `") for t in re.split(r"[,;]", m_bannis.group(1)) if t.strip(" `")]
    m_rempl = re.search(r"toujours\s+utiliser\s*:\s*(.+?)\.", texte, re.I)
    if m_rempl:
        remplacements = [t.strip(" `") for t in re.split(r"[,;]", m_rempl.group(1)) if t.strip(" `")]
    ambiguites = {}
    for terme in bannies:
        ambiguites[terme] = list(remplacements)
    return definitions, ambiguites


def _extraire_question(sous):
    """Question exacte : citation « > … » de la section dédiée (le titre de
    la sous-section peut être « question exacte à résoudre »), sinon la
    mission elle-même."""
    lignes = []
    for cle, contenu in sous.items():
        if "question" in cle:
            lignes += contenu
    citations = [l.strip().lstrip(">").strip() for l in lignes if l.strip().startswith(">")]
    if citations:
        return " ".join(citations)
    for l in lignes:
        m = re.match(r"^QUESTION\s*:\s*(.+)", l, re.I)
        if m:
            return m.group(1).strip()
    return ""


def construire_modele(mission):
    """PHASE MODEL_BUILD (partie déterministe) : extrait de la mission le
    modèle canonique. Deux chemins :

    - « template » : la mission contient un bloc « ## MODÈLE CANONIQUE »
      (template FactiFlow — acteurs, relations, flux, invariants I1-I9,
      hypothèses H1-H4, définitions, question) : tout est extrait ;
    - « degrade » : mission en prose libre — question = mission, acteurs et
      hypothèses extraits des marqueurs évidents ([HYPOTHESE], noms propres,
      « raccorde/connecte X à Y ») ; les invariants restent vides (le garde
      est alors moins puissant mais inoffensif, la complétion LLM de
      forum.py peut enrichir ce modèle).

    Jamais bloquant : renvoie toujours un modèle utilisable."""
    modele = modele_vide(mission)
    sections = _sections_markdown(mission)
    sous = _sous_sections(sections, "modele canonique", ("modele canonique",))
    if sous:
        modele["source"] = "template"
        modele["actors"] = _extraire_acteurs(sous.get("acteurs", []))
        modele["invariants"] = _extraire_invariants(sous.get("invariants", []))
        modele["structural_hypotheses"] = _extraire_hypotheses(
            sous.get("hypotheses structurantes", []) + sous.get("hypotheses", []))
        flux, relations = _extraire_flux("\n".join(sous.get("relations", []))
                                         + "\n" + "\n".join(sous.get("flux", [])))
        modele["flow"], modele["relationships"] = flux, relations
        modele["definitions"], modele["forbidden_ambiguities"] = _extraire_definitions(sous)
        modele["hors_perimetre"] = [l.strip("- ") for l in sous.get("hors perimetre", [])
                                    if l.strip() and not l.strip().startswith("###")]
        question = _extraire_question(sous)
        if question:
            modele["mission_question"] = question
    else:
        modele = _construire_degrade(modele, mission)
    modele["construit_le"] = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    return modele


def _construire_degrade(modele, mission):
    """Construction dégradée (mission sans bloc MODÈLE CANONIQUE)."""
    # hypothèses : marqueurs [HYPOTHESE] / « HYPOTHESE : … »
    hypotheses = []
    for i, m in enumerate(re.finditer(
            r"\[HYPOTHESE[^\]]*\]\s*[:—–-]?\s*([^\.\[\]]+\.)", mission, re.I)):
        hypotheses.append({"id": "H" + str(len(hypotheses) + 1), "texte": m.group(1).strip()})
    for m in re.finditer(r"(?im)^\s*(?:hypothese|hypothèse)\s*[:—–-]\s*(.+)", mission):
        hypotheses.append({"id": "H" + str(len(hypotheses) + 1), "texte": m.group(1).strip()})
    modele["structural_hypotheses"] = hypotheses

    # acteurs : noms propres capitalisés (FactiFlow, B2Brouter…) + sigles.
    # Filtre anti-bruit : un nom n'est retenu que s'il apparaît au moins deux
    # fois (les mots en tête de phrase — « Toute », « Dans »… — ne sont pas
    # des acteurs), et les titres tout-majuscules (OBJECTIF, RÈGLES
    # FONDAMENTALES…) sont ignorés. Best-effort : le chemin « template » n'a
    # pas besoin de tout ça.
    propres, sigles, noms = {}, {}, set()
    for m in re.finditer(r"\b([A-ZÀ-Ÿ][A-Za-zÀ-ÿ]{2,}(?:[ -][A-ZÀ-Ÿ][A-Za-zÀ-ÿ]{2,})*)\b",
                         mission):
        nom = m.group(1).strip()
        if nom.upper() == nom:
            continue  # tout-majuscules = titre de section, pas un acteur
        propres[nom] = propres.get(nom, 0) + 1
    for m in re.finditer(r"\b([A-ZÀ-Ÿ]{2,5})\b", mission):
        sigles[m.group(1)] = sigles.get(m.group(1), 0) + 1
    for nom, occurrences in propres.items():
        if occurrences >= 2:
            noms.add(nom)
    for sigle, occurrences in sigles.items():
        if occurrences >= 2:
            noms.add(sigle)
    for nom in sorted(noms)[:12]:
        if any(a["nom"] == nom for a in modele["actors"]):
            continue
        modele["actors"].append({"id": "a" + str(len(modele["actors"]) + 1),
                                 "nom": nom, "definition": "acteur de la mission",
                                 "role": "à préciser", "relations": []})

    # flux : patron « X raccorde/connecte/relie … à Y » → une relation + un
    # invariant de transmission dérivé (c'est le cas de l'incident FactiFlow).
    for m in re.finditer(
            r"\b([A-ZÀ-Ÿ][A-Za-zÀ-ÿ]{2,})\b.{0,120}?(raccorde|connecte|relie)"
            r".{0,80}?à\s+(.{3,160}?)(?:\.|$)", mission):
        sujet, cible = m.group(1), m.group(3).strip().rstrip(".")
        modele["relationships"].append(f"{sujet} -> {cible}")
        modele["flow"].append({"de": sujet, "vers": cible, "etiquette": "transmet vers"})
        if not any(i["texte"].startswith(sujet + " transmet") for i in modele["invariants"]):
            modele["invariants"].append({
                "id": "I" + str(len(modele["invariants"]) + 1),
                "texte": f"{sujet} transmet vers {cible}."})
    return modele


# ------------------------------------------------------------- validation du modèle


def _acteurs_bruit(modele):
    """Noms d'acteurs non plausibles (bruit de parsing) : mots vides, mots du
    format de livrable (« Markdown », « Notes », « DEBUT »…), noms trop
    courts, sigles tout-majuscules sans définition. Pour un modèle
    « template », seuls les mots vides/bruit sont filtrés (un acteur court
    comme « PA » y est légitime s'il est déclaré avec une définition) —
    c'est le chemin dégradé qui produit les sigles orphelins."""
    noms = []
    for a in modele["actors"]:
        nom, norm = a["nom"], normaliser(a["nom"])
        definition = (a.get("definition") or "").strip()
        if not norm or norm in MOTS_VIDES_NORM or norm in MOTS_BRUIT_ACTEURS_NORM:
            noms.append(a["nom"])
        elif norm.upper() == norm and not definition:
            noms.append(a["nom"])  # sigle orphelin (DEBUT, FIN, API…)
        elif modele["source"] != "template" and len(norm) < 4:
            noms.append(a["nom"])  # dégradé : « PA », « B2C » sans définition
    return noms


def defauts_modele(modele):
    """Défauts structurels du modèle canonique (déterministe, 0 appel LLM).
    Un modèle porteur de défauts est CANONICAL_MODEL_INVALID : l'orchestrateur
    doit le RECONSTRUIRE (complétion LLM), pas continuer en mode dégradé.
    Renvoie une liste de dicts {code, detail} (vide = modèle valide)."""
    defauts = []
    acteurs = _acteurs_bruit(modele)
    if acteurs:
        defauts.append({
            "code": "acteurs_bruit",
            "detail": "acteurs non plausibles (bruit de parsing) : " + ", ".join(acteurs)})
    if modele["source"] == "template":
        # la mission porte un bloc MODÈLE CANONIQUE : rien d'extrait = parsing raté
        if not modele["actors"] and not modele["invariants"] \
                and not modele["structural_hypotheses"]:
            defauts.append({
                "code": "template_parse_echoue",
                "detail": "la mission porte un bloc MODÈLE CANONIQUE mais rien n'a été "
                          "extrait (acteurs, invariants et hypothèses vides)"})
        question = modele["mission_question"]
        if not question or question == modele.get("_mission_brute", ""):
            defauts.append({
                "code": "question_absente",
                "detail": "question exacte non extraite du bloc MODÈLE CANONIQUE"})
        elif len(question) > 400:
            # 07/12/2026 (proposition 179 refusée pour 401 caractères) : le
            # défaut était mal nommé « question_absente » alors que la
            # question EST extraite — juste trop longue. Code et message
            # distincts : le labo doit savoir quoi corriger.
            defauts.append({
                "code": "question_trop_longue",
                "detail": f"question exacte de {len(question)} caractères "
                          "> 400 — la raccourcir (la borne vient de la "
                          "consigne de désignation)"})
    elif not modele["mission_question"]:
        # dégradé : mission_question = mission brute, mais jamais vide
        defauts.append({
            "code": "question_absente",
            "detail": "mission vide — aucun modèle constructible"})
    return defauts


def nettoyer_modele(modele):
    """Retire les acteurs non plausibles d'un modèle dégradé (le garde reste
    peu puissant mais cesse d'injecter du bruit dans les prompts). Renvoie le
    nombre d'acteurs retirés. Le modèle « template » n'est jamais nettoyé :
    ses acteurs sont déclarés, le seul remède est la reconstruction."""
    if modele["source"] == "template":
        return 0
    noms_bruit = set(normaliser(n) for n in _acteurs_bruit(modele))
    avant = len(modele["actors"])
    modele["actors"] = [a for a in modele["actors"]
                        if normaliser(a["nom"]) not in noms_bruit]
    return avant - len(modele["actors"])


def clauses_interdites(mission):
    """Extrait de la mission brute les clauses « X est interdit » : une
    expression citée entre guillemets associée à INTERDIT/INTERDITE/
    CONSOMMÉE/PROSCRIT (mot-clé avant ou après la citation). Chaque clause
    est découpée en alternatives sur « / » (ex. « mon client m'impose sa PA
    / sa plateforme agréée » → deux alternatives) — une seule alternative
    présente dans un texte suffit à déclencher. Renvoie une liste de
    {expression, alternatives, extrait}."""
    clauses = []
    for motif in (MOTIF_INTERDICTION_APRES, MOTIF_INTERDICTION_AVANT):
        for m in motif.finditer(str(mission or "")):
            expression = m.group(1).strip().strip(".,;:")
            alternatives = [a.strip().strip(".,;:") for a in re.split(r"\s*/\s*", expression)
                            if a.strip().strip(".,;:")]
            alternatives = [a for a in alternatives if len(normaliser(a)) >= 4]
            if not alternatives:
                continue
            clauses.append({
                "expression": expression,
                "alternatives": alternatives,
                "extrait": " ".join(m.group(0).split())[:160],
            })
    # dédoublonnage par expression (les deux motifs peuvent capturer la même)
    uniques, vues = [], set()
    for c in clauses:
        cle = normaliser(c["expression"])
        if cle not in vues:
            vues.add(cle)
            uniques.append(c)
    return uniques


def conflits_question(modele):
    """Contrôle de cohérence mission/question (16/11/2026) : la question
    exacte du modèle canonique enfreint-elle une interdiction de la mission
    elle-même ? (« mon client m'impose sa PA » comme question, alors que la
    mission déclare cette requête ENTIÈREMENT CONSOMMÉE — INTERDITE.)
    Renvoie la liste des clauses enfreintes (chaque entrée porte
    l'alternative qui matche). Vide = pas de conflit."""
    question = normaliser(modele.get("mission_question", ""))
    if len(question) < 4:
        return []
    conflits = []
    for clause in clauses_interdites(modele.get("_mission_brute", "")):
        touchees = [a for a in clause["alternatives"] if normaliser(a) in question]
        if touchees:
            conflits.append({
                "expression": clause["expression"],
                "alternatives": touchees,
                "extrait": clause["extrait"],
            })
    return conflits


def mission_seo(modele):
    """La mission exige-t-elle une requête SEO validée ? Déterminé sur les
    marqueurs « requête SEO » / « requete SEO » de la mission brute ou de la
    question exacte. Une mission SEO sans statut structuré = UNVERIFIED par
    défaut (le gate la tient en HOLD tant qu'une validation n'existe pas)."""
    texte = normaliser((modele.get("_mission_brute", "")) + " " +
                       modele.get("mission_question", ""))
    return "requete seo" in texte or "requetes seo" in texte


def pages_publiees(mission):
    """Slugs des pages « déjà publiées » citées dans la mission. La liste
    réelle est écrite en backticks (`` `/mon-client-m-impose-sa-plateforme-
    agreee` ``) — le motif /slug/ seul ne l'extrayait PAS (constaté le
    16/11/2026, run PM : l'anti-doublon de pages était aveugle sur la
    mission réelle). Accepte les deux délimitations : /slug/ et /slug`."""
    slugs = []
    for m in re.finditer(r"/([a-z0-9][a-z0-9-]{3,})(?:/|`)", str(mission or "")):
        slug = m.group(1)
        if slug not in slugs:
            slugs.append(slug)
    return slugs


def _jetons_angle(texte):
    """Mots-clés d'une requête d'angle : normalisés, mots vides exclus,
    longueur ≥ 4 (les sigles « pa », « seo » passent à 2-3 caractères —
    acceptés explicitement)."""
    jetons = []
    for mot in re.split(r"[^a-z0-9à-ÿ]+", normaliser(str(texte or ""))):
        if not mot or mot in MOTS_VIDES_NORM:
            continue
        if len(mot) >= 4 or mot in ("pa", "seo", "crm", "api"):
            jetons.append(mot)
    return jetons


def _apparier(a, b):
    """Deux jetons normalisés parlent-ils du même mot ? Égalité exacte, ou
    préfixe commun ≥ 5 caractères (impose/imposée/imposer, entreprise/
    entreprises, utilisatrice/utilisateur). « pa » matche en exact
    seulement (2 caractères, un préfixe serait faux-positif partout)."""
    if a == b:
        return True
    return min(len(a), len(b)) >= 5 and (a.startswith(b) or b.startswith(a))


def _pire_verdict(a, b):
    return a if _GRAVITE_ANGLE.get(a, 0) >= _GRAVITE_ANGLE.get(b, 0) else b


def _partage(jetons, famille):
    """Nombre de jetons de la FAMILLE appariés par au moins un jeton du
    candidat (chaque jeton de famille compte une fois)."""
    n = 0
    for f in famille:
        if any(_apparier(c, f) for c in jetons):
            n += 1
    return n


def _contient(jetons, famille):
    """Le candidat contient-il TOUS les jetons de la famille (≥ 2) ?
    Contenance par appariement de préfixe — « plateforme agréée imposée par
    mon client » contient {client, impose, plateforme, agréée}."""
    return len(famille) >= 2 and all(
        any(_apparier(c, f) for c in jetons) for f in famille)


def _famille_pattern(jetons):
    """Patron sémantique « une entreprise utilisatrice impose/désigne sa PA
    à l'éditeur » : un acteur client + un verbe d'imposition/choix + un
    jeton plateforme/PA. C'est ce patron qui définit la famille de requêtes
    consommée par « mon client m'impose sa PA » (16/11/2026, run PM)."""
    acteur = any(t.startswith("client") or t.startswith("entreprise")
                 or t.startswith("utilisat") for t in jetons)
    verbe = any(any(t.startswith(v) for v in ("impos", "design", "chois",
                                              "exig", "veu", "souhait"))
                for t in jetons)
    pa = any(t == "pa" or t.startswith("plateform") for t in jetons)
    return acteur and verbe and pa


def _verdict_famille(jetons, famille, patron_famille, code, detail):
    """Verdict déterministe d'un candidat contre UNE famille (clause
    interdite ou page publiée) : DUPLICATE quand le patron d'intention est
    présent des deux côtés avec ≥ 2 jetons partagés, ou quand le candidat
    contient toute la famille ; OVERLAP pour un patron partagé sans
    chevauchement lexical ou ≥ 2 jetons partagés ; UNCERTAIN pour 1 jeton
    partagé. Renvoie (verdict, defaut ou None)."""
    partage = _partage(jetons, famille)
    patron_c = _famille_pattern(jetons)
    if patron_c and patron_famille and partage >= 2:
        return ANGLE_DUPLICATE, {"code": code,
                                 "detail": detail + " (famille de requête "
                                 "« l'entreprise utilisatrice impose/désigne sa PA »)"}
    if _contient(jetons, famille):
        return ANGLE_DUPLICATE, {"code": code, "detail": detail}
    if patron_c and patron_famille:
        return ANGLE_OVERLAP, {"code": code + "_proche",
                               "detail": detail + " (même intention, "
                               "formulation différente)"}
    if partage >= 2:
        return ANGLE_OVERLAP, {"code": code + "_proche",
                               "detail": detail + " (mots-clés partagés)"}
    if partage == 1:
        return ANGLE_UNCERTAIN, None
    return ANGLE_UNIQUE, None


def anti_doublon_angle(modele, question):
    """Anti-doublon SÉMANTIQUE d'un angle proposé (16/11/2026, run PM) :
    raisonne sur l'INTENTION (famille de requête), plus seulement sur le
    texte littéral. Compare le candidat aux clauses d'interdiction de la
    mission ET aux pages déjà publiées (slugs). Verdict structuré :
    ANGLE_UNIQUE / ANGLE_OVERLAP / ANGLE_DUPLICATE / ANGLE_UNCERTAIN — le
    déterministe tranche le sûr (verbatim, famille d'intention complète,
    contenance), le reste (OVERLAP/UNCERTAIN) part à l'arbitre finaliseur
    qui peut trancher sémantiquement (duplicate_angle_status). Renvoie
    {verdict, defauts[], details[], raison}."""
    defauts, details = [], []
    verdict = ANGLE_UNIQUE
    question_norm = normaliser(question)
    jetons = _jetons_angle(question)
    for clause in clauses_interdites(modele.get("_mission_brute", "")):
        touchees = [a for a in clause["alternatives"] if normaliser(a) in question_norm]
        if touchees:
            defauts.append({
                "code": "question_interdite",
                "detail": (f"la question vise « {clause['expression']} » — interdite "
                           f"par la mission ({clause['extrait']})"),
                "alternatives": touchees})
            details.append(defauts[-1]["detail"])
            verdict = _pire_verdict(verdict, ANGLE_DUPLICATE)
            continue
        famille = sorted({j for a in clause["alternatives"]
                          for j in _jetons_angle(a)})
        v, d = _verdict_famille(
            jetons, famille, _famille_pattern(famille), "famille_interdite",
            f"même famille de requête que « {clause['expression']} » — interdite "
            f"par la mission ({clause['extrait']})")
        if d and d["code"] not in {x["code"] for x in defauts}:
            defauts.append(d)
            details.append(d["detail"])
        verdict = _pire_verdict(verdict, v)
    for slug in pages_publiees(modele.get("_mission_brute", "")):
        famille = sorted({normaliser(t) for t in slug.split("-")
                          if len(normaliser(t)) >= 2 and normaliser(t) not in MOTS_VIDES_NORM})
        if len(famille) < 2:
            continue
        v, d = _verdict_famille(
            jetons, famille, _famille_pattern(famille), "doublon_page_publiee",
            f"même intention que la page déjà publiée /{slug} — reformulation, "
            f"pas un nouvel angle")
        if d and d["code"] not in {x["code"] for x in defauts}:
            defauts.append(d)
            details.append(d["detail"])
        verdict = _pire_verdict(verdict, v)
    raisons = {ANGLE_DUPLICATE: "doublon ou famille interdite détecté mécaniquement",
               ANGLE_OVERLAP: "chevauchement sémantique avec une interdiction ou une "
                              "page publiée — arbitre requis",
               ANGLE_UNCERTAIN: "chevauchement lexical partiel — arbitre requis",
               ANGLE_UNIQUE: "aucun chevauchement avec les interdictions ni les pages publiées"}
    return {"verdict": verdict, "defauts": defauts, "details": details,
            "raison": raisons[verdict]}


def angles_a_arbitrer(propositions):
    """Les propositions d'angle que l'arbitre finaliseur doit revoir en fin de
    session (16/11/2026, relance) : celles restées en attente ET l'angle
    accepté mécaniquement en début de session (MISSION_CONFLICT) — l'anti-
    doublon mécanique ne refuse que le verbatim, une paraphrase de clause
    interdite doit pouvoir être invalidée (fail closed : question active
    retirée par l'arbitre). Renvoie la liste filtrée dans l'ordre d'origine ;
    les index du JSON « angles » de l'arbitre suivent ce filtre."""
    return [p for p in propositions
            if p.get("statut") in ("EN_ATTENTE_ARBITRE", "ACCEPTEE_MECANIQUEMENT")]


def requete_seo_piece(texte_piece):
    """Requête SEO que la pièce déclare viser (« Requête SEO visée : « … » »).
    C'est ce que la pièce cible réellement, indépendamment de la question
    active — l'anti-doublon du gate la compare aux pages publiées
    (16/11/2026, req. 4 : la pièce PM déclarait « plateforme agréée imposée
    par mon client », famille déjà consommée). Renvoie la requête ou None."""
    m = re.search(r"requ[eê]te\s*SEO\s*vis[eé]e\s*:\s*[«\"']\s*([^»\"'\n]+?)\s*[»\"']",
                  str(texte_piece or ""), re.IGNORECASE)
    if not m:
        m = re.search(r"requ[eê]te\s*SEO\s*vis[eé]e\s*:\s*([^\n]+)",
                      str(texte_piece or ""), re.IGNORECASE)
    return m.group(1).strip() if m else None


def _jetons_sujet(question):
    """Jetons SUJET d'une question active : les jetons AVANT le premier jeton
    du patron de famille (acteur client + verbe d'imposition/choix + jeton
    plateforme/PA). La famille « mon client m'impose sa PA » n'est pas le
    sujet de la question — c'est le contexte consommé ; le sujet est ce qui
    en reste (ex. run PM : « vérification de la durée de validité et du
    renouvellement »). Si la coupe laisse moins de 2 jetons, tous les jetons
    font office de sujet."""
    jetons = _jetons_angle(question or "")
    for i, t in enumerate(jetons):
        if (t.startswith("client") or t.startswith("entreprise")
                or t.startswith("utilisat")
                or any(t.startswith(v) for v in ("impos", "design", "chois",
                                                 "exig", "veu", "souhait"))
                or t == "pa" or t.startswith("plateform")):
            if i >= 2:
                return jetons[:i]
            break
    return jetons


def alignement_question_piece(question, texte_piece, modele):
    """Alignement question active ↔ livrable final (16/11/2026, req. 5) :
    les jetons SUJET de la question active doivent apparaître dans le titre,
    la requête SEO et les 1500 premiers caractères de la pièce. Déterministe,
    zéro LLM. ALIGNED ≥ 0,6 ; PARTIAL [0,3 ; 0,6) ; MISALIGNED < 0,3.

    04/12/2026 (142, 3e MISALIGNED structurel) : pour une méta-question de
    désignation (« Le laboratoire désigne-t-il sa question successeur... et
    produit-il une proposition N complète »), la pièce EST la proposition —
    les jetons de la méta-question sont des jetons de PROCESSUS (désigne,
    novelty-check, bilan, registre...) que la proposition n'a aucune raison
    de contenir. Vérifié sur la 142 : taux 0,1 → MISALIGNED alors que la
    proposition était SOUTENUE. Le composant est sans objet pour ces
    questions → N_A (jamais un rejet)."""
    jetons_q = _jetons_angle(question or "")
    if ("designe" in jetons_q and "successeur" in jetons_q
            and "proposition" in jetons_q):
        return ALIGN_NA
    sujet = _jetons_sujet(question)
    if not sujet:
        return ALIGN_MISALIGNED
    titre = ""
    m = re.search(r"^#\s*(.+)$", str(texte_piece or ""), re.MULTILINE)
    if m:
        titre = m.group(1)
    cible = normaliser((titre + " " + (requete_seo_piece(texte_piece) or "")
                        + " " + str(texte_piece or "")[:1500]))
    jetons_cible = set(_jetons_angle(cible))
    touches = [t for t in sujet if any(_apparier(t, c) for c in jetons_cible)]
    taux = len(touches) / len(sujet)
    if taux >= 0.6:
        return ALIGN_ALIGNED
    if taux >= 0.3:
        return ALIGN_PARTIAL
    return ALIGN_MISALIGNED


def appliquer_angle_accepte(etat, question, mode="mecanique"):
    """Chemin UNIQUE de validation d'un angle (16/11/2026, req. 2) : pose la
    question active (une seule vérité), ajoute à l'historique des angles
    acceptés, et calcule le verdict anti-doublon déterministe de la nouvelle
    question (l'arbitre finaliseur pourra le surcharger sémantiquement via
    duplicate_angle_status). Renvoie le verdict structuré."""
    etat["question_active"] = question
    historique = list(etat.get("angle_history") or [])
    if not historique or historique[-1] != question:
        historique.append(question)
    etat["angle_history"] = historique
    verdict = anti_doublon_angle(etat.get("modele_canonique") or modele_vide(),
                                 question)
    etat["duplicate_angle_status"] = verdict["verdict"]
    etat["duplicate_angle_raison"] = verdict["raison"]
    return verdict


def verdicts_verificateur(textes):
    """Verdict factuel final de la revue croisée : relit les contributions
    de l'agent « Vérificateur factuel » (nom contenant vérificateur/
    verificateur) et retient la DERNIÈRE mention explicite d'un verdict.
    Les formulations conditionnelles (« je pourrai rendre un verdict final
    SUPPORTE » — vu le 16/11/2026) ne comptent PAS : un verdict n'est final
    que s'il est rendu, pas promis. Renvoie
    {final: "SUPPORTE"|"NE_SUPPORTE_PAS"|"INCERTAIN"|None, mentions: int}."""
    final, mentions = None, 0
    for c in textes:
        texte = c["texte"] if isinstance(c, dict) else str(c)
        agent = c.get("agent", "") if isinstance(c, dict) else ""
        if not re.search(r"v[ée]rificateur", agent, re.I):
            continue
        for m in re.finditer(
                r"(.{0,24})(verdict\s*(?:factuel\s*)?(?:final)?)"
                r"\s*:?\s*\**\s*"
                r"(SUPPORTE|NE[_\s]SUPPORTE[_\s]PAS|INCERTAIN|VERIFIE|HYPOTHESE)",
                texte, re.I | re.S):
            prefixe = m.group(1)
            if re.search(r"pourrai|pourra|pourrait|serai\s+en\s+mesure|conditionnel",
                         prefixe, re.I):
                continue  # verdict promis, pas rendu (16/11/2026)
            mentions += 1
            brut = m.group(3).upper()
            if "SUPPORTE" in brut and "PAS" not in brut:
                final = "SUPPORTE"
            elif "PAS" in brut:
                final = "NE_SUPPORTE_PAS"
            elif "INCERTAIN" in brut:
                final = "INCERTAIN"
    return {"final": final, "mentions": mentions}


def modele_depuis_json(donnees, mission=""):
    """Valide/coerce un modèle produit par un LLM (PHASE MODEL_BUILD) vers la
    structure canonique. Les champs inconnus sont ignorés, les champs connus
    forcés au bon type — un LLM ne peut pas casser la structure."""
    modele = modele_vide(mission)
    if not isinstance(donnees, dict):
        return modele
    if isinstance(donnees.get("mission_question"), str):
        modele["mission_question"] = donnees["mission_question"].strip()
    for champ, entree in (("actors", "nom"), ("entities", "nom")):
        for a in donnees.get(champ) or []:
            if isinstance(a, dict) and isinstance(a.get(entree), str):
                modele[champ].append({
                    "id": str(a.get("id") or (champ + str(len(modele[champ]) + 1))),
                    "nom": a[entree],
                    "definition": str(a.get("definition") or ""),
                    "role": str(a.get("role") or a.get("definition") or ""),
                    "relations": [str(r) for r in a.get("relations") or [] if isinstance(r, str)]})
    for l in donnees.get("relationships") or []:
        if isinstance(l, str):
            modele["relationships"].append(l)
    for e in donnees.get("flow") or []:
        if isinstance(e, dict) and isinstance(e.get("de"), str) and isinstance(e.get("vers"), str):
            modele["flow"].append({"de": e["de"], "vers": e["vers"],
                                   "etiquette": str(e.get("etiquette") or "")})
    for champ in ("invariants", "structural_hypotheses"):
        for i in donnees.get(champ) or []:
            if isinstance(i, dict) and isinstance(i.get("texte"), str) and i["texte"].strip():
                modele[champ].append({"id": str(i.get("id") or champ[:1].upper() + str(len(modele[champ]) + 1)),
                                      "texte": i["texte"].strip()})
    for d in donnees.get("definitions") or []:
        if isinstance(d, str):
            modele["definitions"].append(d)
    for terme, remp in (donnees.get("forbidden_ambiguities") or {}).items():
        if isinstance(terme, str) and isinstance(remp, list):
            modele["forbidden_ambiguities"][terme] = [str(r) for r in remp if isinstance(r, str)]
    for l in donnees.get("hors_perimetre") or []:
        if isinstance(l, str):
            modele["hors_perimetre"].append(l)
    modele["source"] = "llm"
    return modele


def json_modele(modele):
    """Représentation JSON sérialisable du modèle (aller-retour LLM)."""
    return {k: modele[k] for k in (
        "mission_question", "actors", "entities", "relationships", "flow",
        "invariants", "structural_hypotheses", "definitions",
        "forbidden_ambiguities", "hors_perimetre")}


# ------------------------------------------------------------- garde (contrôle)


def _acteurs_cibles_autorises(modele, cible_norm):
    """Acteurs dont le nom apparaît dans la cible de l'invariant, OU dont la
    définition recouvre la cible. Exemple : l'invariant I4 du template
    FactiFlow fixe « la PA choisie par cette entreprise utilisatrice » — la
    définition de l'acteur « PA de l'émetteur » (« plateforme agréée choisie
    par l'entreprise utilisatrice ») recouvre cette cible, donc « FactiFlow
    transmet vers la PA de l'émetteur » est CONFORME, tandis que « vers la PA
    du destinataire » (aucun recouvrement) est un conflit.

    Piège corrigé : les mots présents dans le NOM d'un autre acteur
    (« entreprise », « utilisatrice »…) sont référentiels, pas distinctifs —
    sans ce filtre, la définition du « Destinataire de la facture »
    (« l'entreprise cliente de l'entreprise utilisatrice ») recouvrirait la
    cible de I4 et légitimerait le flux faux de l'incident."""
    autorises = set()
    noms_acteurs = {normaliser(a["nom"]) for a in modele["actors"]}
    mots_cible = mots_cles(cible_norm)
    distinctifs = {m for m in mots_cible
                   if not any(m in nom for nom in noms_acteurs if nom)}
    for a in modele["actors"]:
        nom = normaliser(a["nom"])
        if nom and len(nom) >= 4 and nom in cible_norm:
            autorises.add(nom)
            continue
        definition = normaliser(a["definition"])
        if not definition or not distinctifs:
            continue  # sans mots distinctifs, pas d'autorisation par définition
        mots_def = mots_cles(definition)
        communs = mots_def & mots_cible
        communs_distinctifs = mots_def & distinctifs
        if len(communs_distinctifs) >= 1 and len(communs) >= 2:
            autorises.add(nom)
    return autorises


def _verdicts_sur_transmission(modele, texte):
    """Invariants de forme « X transmet … vers Y » : toute phrase où X est le
    sujet d'un verbe de transmission vers une cible qui nomme un AUTRE acteur
    du modèle (non autorisé par l'invariant) est un changement de relation
    (MODEL_CONFLICT) — c'est exactement la dérive de l'incident (« FactiFlow
    transmet directement vers la PA du destinataire »). Reste conservateur :
    une cible sans nom d'acteur, une phrase négative (« ne transmet PAS vers
    Z ») ou un autre sujet de transmission ne déclenchent rien."""
    violations = []
    for invariant in modele["invariants"]:
        # invariants multi-lignes (ex. I4 du template : la suite indentée est
        # rattachée) : aplatir les retours à la ligne avant le patron, « . »
        # ne les traverse pas.
        inv_texte = re.sub(r"\s+", " ", invariant["texte"]).strip()
        m = re.search(r"([A-Za-zÀ-ÿ][\wà-ÿ' -]*?)\s+(?:transmet|transmettent)"
                      r".{0,80}?vers\s+(.+?)\s*[.;]?$", inv_texte, re.I)
        if not m:
            continue
        sujet, cible = m.group(1).strip(), m.group(2).strip()
        sujet_norm = normaliser(sujet)
        autorises = _acteurs_cibles_autorises(modele, normaliser(cible))
        for phrase in phrases(texte):
            p = normaliser(phrase)
            if sujet_norm not in p:
                continue
            for verbe in ("transmet", "transmettent", "transmission directe",
                          "envoie", "envoient", "depose", "dépose", "route",
                          "pousse", "transfere", "transfère"):
                pos = p.find(sujet_norm)
                idx = p.find(" " + verbe + " ", pos)
                if idx < 0:
                    continue
                # phrase négative (« ne transmet PAS vers Z ») : pas un conflit
                negations = [n for n in re.finditer(r"\bne\s+\w+\s+pas\b", p)
                             if n.start() <= idx <= n.end()]
                if negations:
                    continue
                m_cible = re.search(r"(?:vers|à la|au|chez)\s+(.{4,80}?)(?:\.|$)", p[idx:])
                if not m_cible:
                    continue
                cible_phrase = normaliser(m_cible.group(1))
                acteur_nomme = next((nom for nom in autorises if nom in cible_phrase), None)
                if acteur_nomme:
                    continue  # cible conforme : un acteur autorisé est nommé
                autre_acteur = next((a["nom"] for a in modele["actors"]
                                     if normaliser(a["nom"])
                                     and len(normaliser(a["nom"])) >= 4
                                     and normaliser(a["nom"]) in cible_phrase), None)
                if not autre_acteur:
                    continue  # cible sans acteur nommé : hors patron, conservateur
                violations.append({
                    "type": "relation_changee",
                    "invariant": invariant["id"],
                    "extrait": phrase.strip()[:300],
                    "detail": (f"« {sujet} » transmet vers « {autre_acteur} » alors que "
                               f"l'invariant {invariant['id']} fixe « {cible} »"),
                })
    return violations


def _verdicts_sur_negation(modele, texte):
    """Invariants négatifs (« X n'est pas Y », « X ne génère pas Y ») : une
    phrase qui affirme la forme positive de l'invariant (sans négation à
    proximité) contredit l'invariant."""
    violations = []
    for invariant in modele["invariants"]:
        for patron in (r"n['’]?est pas", r"n['’]?est ni", r"ne\s+\w+\s+pas"):
            m = re.search(r"^(.+?)\s+" + patron + r"\s+(.+)$", invariant["texte"], re.I)
            if not m:
                continue
            avant, apres = normaliser(m.group(1)), normaliser(m.group(2))
            # forme affirmative correspondante
            affirmative = re.sub(patron, lambda mo: mo.group(0).replace("n'est pas", "est")
                                 .replace("ne ", "").replace(" pas", ""),
                                 invariant["texte"], flags=re.I)
            aff_norm = normaliser(re.sub(r"\s+", " ", affirmative))
            if not aff_norm:
                continue
            for phrase in phrases(texte):
                p = normaliser(phrase)
                if aff_norm in p:
                    violations.append({
                        "type": "contredit_invariant",
                        "invariant": invariant["id"],
                        "extrait": phrase.strip()[:300],
                        "detail": f"contredit l'invariant {invariant['id']} (« {invariant['texte']} »)",
                    })
    return violations


def _avertissements_vocabulaire(modele, texte):
    """Termes bannis utilisés seuls, sans le vocabulaire qualifié imposé par
    le modèle → MODEL_WARNING (ambiguïté lexicale). « Qualifié » = un terme
    de remplacement apparaît dans la même phrase que le terme banni."""
    avertissements = []
    for terme, remplacements in modele["forbidden_ambiguities"].items():
        t = normaliser(terme)
        if not t:
            continue
        for phrase in phrases(texte):
            p = normaliser(phrase)
            if not re.search(r"\b" + re.escape(t) + r"\b", p):
                continue
            qualifie = any(normaliser(r) in p for r in remplacements)
            if qualifie:
                continue
            avertissements.append({
                "type": "ambiguite_lexicale",
                "extrait": phrase.strip()[:300],
                "detail": (f"terme ambigu « {terme} » utilisé sans vocabulaire "
                           f"qualifié dans la même phrase — utiliser : " +
                           ", ".join(remplacements)),
            })
    return avertissements


def _avertissements_escalade(modele, texte):
    """Une hypothèse structurante reformulée comme un fait (quantificateur
    universel / marqueur d'affirmation, sans source) → escalade d'évidence."""
    avertissements = []
    for hypothese in modele["structural_hypotheses"]:
        cles = mots_cles(hypothese["texte"])
        if len(cles) < 2:
            continue
        for phrase in phrases(texte):
            p = normaliser(phrase)
            cles_phrase = mots_cles(p)
            recouvrement = cles & cles_phrase
            if len(recouvrement) < max(2, len(cles) * 0.6):
                continue
            affirmation = any(normaliser(marqueur) in p for marqueur in MARQUEURS_FAIT)
            source = ("claim_supporte" in normaliser(texte)
                      or "source_lue" in normaliser(texte)
                      or "http" in normaliser(texte))
            if affirmation and not source:
                avertissements.append({
                    "type": "EVIDENCE_ESCALATION_WARNING",
                    "hypothese": hypothese["id"],
                    "extrait": phrase.strip()[:300],
                    "detail": (f"l'hypothèse {hypothese['id']} (« {hypothese['texte']} ») est "
                               f"affirmée comme un fait sans source — elle reste une hypothèse "
                               f"tant qu'aucune source [CLAIM_SUPPORTE] ne l'appuie"),
                })
    return avertissements


def _pivots(texte, modele, question=None):
    """Repère les propositions de pivot (nouveau produit/objectif) et les
    compare à la question ACTIVE de la session (16/11/2026) : après un
    changement d'angle accepté, c'est la nouvelle question qui fait
    référence — la question initiale reste conservée pour historique. Sans
    question active, repli sur la question exacte de la mission."""
    pivots = []
    cles_mission = mots_cles(question or modele["mission_question"])
    for motif in MOTIFS_PIVOT:
        for m in motif.finditer(texte):
            objet = (m.group(1).strip() if m.lastindex else "")[:120]
            if not objet:
                # 07/12/2026 : motif sans groupe de capture (ex. \bpivot\b) ou
                # groupe vide — anomalie de parsing, pas un pivot réel. Le
                # comptabiliser fabriquait des « propositions de pivot « » »
                # de niveau MAJOR (7 signaux parasites sur le run du 07/12, la
                # mention du mot « pivot » par un agent en créait un nouveau :
                # boucle auto-entretenue). On ignore, la détection des pivots
                # authentiques (motifs avec objet capturé) reste intacte.
                continue
            cles_objet = mots_cles(objet)
            recouvrement = cles_mission & cles_objet
            nom_produit = any(n in normaliser(objet) for n in NOMS_PRODUIT)
            niveau = ("CRITICAL" if (not recouvrement and nom_produit)
                      else "MAJOR" if not recouvrement else "MINOR")
            pivots.append({
                "type": "PIVOT_PROPOSAL",
                "objet": objet,
                "niveau": niveau,
                "extrait": texte[max(0, m.start() - 60):m.end() + 60][:300],
                "detail": (f"proposition de pivot « {objet} » hors de la question de la "
                           f"mission — conservée comme PIVOT_PROPOSAL, elle ne remplace "
                           f"pas la mission"),
            })
    return pivots


def controler_contribution(modele, texte, journal, agent="?", tour=0, question=None):
    """Model Guardian (déterministe) : contrôle une contribution contre le
    modèle canonique. Le modèle n'est JAMAIS modifié ici. Ajoute une entrée
    au journal (liste de dicts) et renvoie le verdict :

      MODEL_OK / MODEL_WARNING / MODEL_CONFLICT / MISSION_DRIFT

    avec les listes violations[] / avertissements[] / escalations[] / pivots[].

    question : question ACTIVE de la session (angle accepté) — les contrôles
    de dérive éditoriale (pivots) la prennent pour référence ; sans elle,
    repli sur la question exacte du modèle (16/11/2026)."""
    entree = {"date": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
              "agent": agent, "tour": tour, "verdict": "MODEL_OK",
              "violations": [], "avertissements": [], "escalations": [],
              "pivots": [], "extrait": str(texte or "")[:200]}

    violations = (_verdicts_sur_transmission(modele, texte)
                  + _verdicts_sur_negation(modele, texte))
    pivots = _pivots(texte, modele, question)
    escalations = _avertissements_escalade(modele, texte)
    avertissements = _avertissements_vocabulaire(modele, texte)

    entree["violations"], entree["pivots"] = violations, pivots
    entree["escalations"], entree["avertissements"] = escalations, avertissements

    if pivots and any(p["niveau"] in ("CRITICAL", "MAJOR") for p in pivots):
        entree["verdict"] = "MISSION_DRIFT"
    elif violations:
        entree["verdict"] = "MODEL_CONFLICT"
    elif escalations or avertissements:
        entree["verdict"] = "MODEL_WARNING"

    journal.append(entree)
    return entree


# ------------------------------------------------------------- livrable formel


def controler_livrable(textes, mission=""):
    """Contrôle MÉCANIQUE du livrable de session (P0-2 du 26/10/2026, ajusté
    le 27/10), déterministe : le livrable est la DERNIÈRE contribution
    portant un marqueur — l'assemblage final de l'Éditeur final (ou de
    l'Assembleur du livrable). C'est sur elle seule que porte le comptage
    strict : 1 DEBUT PIECE, 1 FIN PIECE, ordre, notes de vérification
    complètes, aucun en-tête d'agent dans la pièce. Les marqueurs produits
    par les autres contributions pendant les tours sont des parasites
    (constaté les 26-27/10 : les agents en génèrent malgré la mission) :
    défaut signalé, retirés par nettoyer_marqueurs_parasites.

    textes : liste de dicts {"agent", "texte"} (contributions de session,
    dans l'ordre). Renvoie :
      {"statut": "LIVRABLE_OK" | "DELIVERABLE_INVALID" | "LIVRABLE_ABSENT",
       "defauts": [{"code", "detail"}], "piece": str, "debut": int, "fin": int}

    LIVRABLE_ABSENT = aucun marqueur produit (rien à publier, pas même une
    pièce à réparer) ; DELIVERABLE_INVALID = pièce finale mal formée
    (l'assemblage doit être refait)."""
    defauts = []
    occurrences = []  # (index_texte, position, "DEBUT"|"FIN")
    for i, c in enumerate(textes):
        texte = c["texte"] if isinstance(c, dict) else str(c)
        for m in re.finditer(re.escape(MARQUEUR_DEBUT_PIECE), texte):
            occurrences.append((i, m.start(), "DEBUT"))
        for m in re.finditer(re.escape(MARQUEUR_FIN_PIECE), texte):
            occurrences.append((i, m.start(), "FIN"))
    if not occurrences:
        return {"statut": "LIVRABLE_ABSENT",
                "defauts": [{"code": "aucun_marqueur",
                             "detail": "aucun marqueur DEBUT PIECE / FIN PIECE produit "
                                       "pendant la session"}],
                "piece": "", "debut": 0, "fin": 0}
    finale = occurrences[-1][0]  # dernière contribution portant un marqueur
    debuts = [o for o in occurrences if o[2] == "DEBUT" and o[0] == finale]
    fins = [o for o in occurrences if o[2] == "FIN" and o[0] == finale]
    parasites = [o for o in occurrences if o[0] != finale]
    if parasites:
        defauts.append({"code": "marqueurs_parasites",
                        "detail": (f"{sum(1 for o in parasites if o[2] == 'DEBUT')} DEBUT et "
                                   f"{sum(1 for o in parasites if o[2] == 'FIN')} FIN hors "
                                   "de l'assemblage final (marqueurs produits pendant les "
                                   "tours) — à retirer, un seul livrable par session")})
    if len(debuts) > 1:
        defauts.append({"code": "multiples_debuts",
                        "detail": f"{len(debuts)} marqueur(s) DEBUT PIECE dans l'assemblage "
                                  "final au lieu d'un seul"})
    if len(fins) > 1:
        defauts.append({"code": "multiples_fins",
                        "detail": f"{len(fins)} marqueur(s) FIN PIECE dans l'assemblage "
                                  "final au lieu d'un seul"})
    if not debuts:
        defauts.append({"code": "debut_absent",
                        "detail": "aucun marqueur DEBUT PIECE dans l'assemblage final"})
    if not fins:
        defauts.append({"code": "fin_absent",
                        "detail": "aucun marqueur FIN PIECE — la pièce n'est pas fermée"})
    piece = ""
    if len(debuts) == 1 and len(fins) == 1:
        debut, fin = debuts[0], fins[0]
        if (fin[1]) < (debut[1]):
            defauts.append({"code": "ordre_inverse",
                            "detail": "FIN PIECE apparaît avant DEBUT PIECE"})
        else:
            texte = textes[finale]["texte"] if isinstance(textes[finale], dict) \
                else str(textes[finale])
            piece = texte[debut[1] + len(MARQUEUR_DEBUT_PIECE):fin[1]].strip()
    elif len(debuts) == 1 and len(fins) == 0:
        texte = textes[finale]["texte"] if isinstance(textes[finale], dict) \
            else str(textes[finale])
        piece = texte[debuts[0][1] + len(MARQUEUR_DEBUT_PIECE):].strip()
    if piece:
        # aucune contribution d'agent entre DEBUT et FIN : l'en-tête de tour
        # (« [Tour N — Agent] ») ne doit jamais apparaître dans la pièce.
        if re.search(r"\[Tour\s+\d+\s*[—-]", piece, re.I):
            defauts.append({"code": "contribution_intercalee",
                            "detail": "un en-tête de contribution d'agent apparaît dans "
                                      "la pièce"})
        # notes de vérification complètes (non vides)
        m_notes = re.search(r"^#{1,4}\s*notes?\s+de\s+v[ée]rification\s*$",
                            piece, re.I | re.M)
        if not m_notes:
            defauts.append({"code": "notes_absentes",
                            "detail": "aucune section « Notes de vérification » dans la pièce"})
        else:
            suite = piece[m_notes.end():].strip()
            if not re.search(r"\S", suite):
                defauts.append({"code": "notes_vides",
                                "detail": "la section « Notes de vérification » est vide"})
    return {"statut": ("LIVRABLE_OK" if not defauts else "DELIVERABLE_INVALID"),
            "defauts": defauts, "piece": piece,
            "debut": len(debuts), "fin": len(fins)}


def nettoyer_marqueurs_parasites(textes):
    """Retire les marqueurs DEBUT/FIN PIECE de toutes les contributions SAUF
    la dernière qui en porte un (l'assemblage final). Les agents en génèrent
    pendant les tours malgré la mission (constaté les 26-27/10/2026) — la
    session ne doit garder qu'UN livrable. Renvoie le nombre de marqueurs
    retirés."""
    indices = [i for i, c in enumerate(textes)
               if MARQUEUR_DEBUT_PIECE in c["texte"] or MARQUEUR_FIN_PIECE in c["texte"]]
    if not indices:
        return 0
    finale = indices[-1]
    retires = 0
    for i in indices[:-1]:
        texte = textes[i]["texte"]
        avant = texte.count(MARQUEUR_DEBUT_PIECE) + texte.count(MARQUEUR_FIN_PIECE)
        texte = texte.replace(MARQUEUR_DEBUT_PIECE, "").replace(MARQUEUR_FIN_PIECE, "")
        retires += avant
        textes[i]["texte"] = texte
    return retires


def partie_publiable(piece):
    """Partie publiable d'une pièce : le texte avant FIN PUBLIABLE s'il
    existe, sinon la pièce entière. C'est la prose qui part en publication —
    seule elle est scannée pour les inférences implicites (les notes de
    vérification sont factuelles, pas du raisonnement)."""
    if MARQUEUR_FIN_PUBLIABLE in piece:
        piece = piece.split(MARQUEUR_FIN_PUBLIABLE, 1)[0]
    return piece.strip()


# ------------------------------------------------------------- inférences


def extraire_inferences(texte):
    """Extrait les inférences déclarées d'une contribution. Format attendu
    (imposé par les règles communes) :

      [INFERENCE]
      Prémisses : P1 ; P2.
      Conclusion : C.

    Les prémisses peuvent être des arêtes « A -> B » (comparables) ou du
    texte libre. Renvoie une liste de dicts {premises[], conclusion,
    assumptions[], source_url}. Une conclusion sans prémisses est enregistrée
    quand même — elle sera UNRESOLVED, pas validée."""
    inferences, bloc, en_cours = [], None, None
    for ligne in str(texte or "").split("\n"):
        if re.search(r"\[INFERENCE\]", ligne, re.I):
            en_cours = {"premises": [], "conclusion": "", "assumptions": [], "source_url": ""}
            inferences.append(en_cours)
            continue
        if en_cours is None:
            continue
        m = re.match(r"\s*(?:premisse|prémisse|premisses|prémisses|premise)\s*[:\-–]\s*(.+)",
                     ligne, re.I)
        if m:
            for morceau in re.split(r"\s*[;•]\s*|\s+et\s+", m.group(1)):
                if morceau.strip():
                    en_cours["premises"].append(morceau.strip().rstrip("."))
            continue
        m = re.match(r"\s*conclusion\s*[:\-–]\s*(.+)", ligne, re.I)
        if m:
            en_cours["conclusion"] = m.group(1).strip()
            continue
        m = re.match(r"\s*(?:hypothese|hypothèse|hypotheses|hypothèses|assumption)\s*[:\-–]\s*(.+)",
                     ligne, re.I)
        if m:
            en_cours["assumptions"].append(m.group(1).strip())
            continue
        m = re.search(r"https?://\S+", ligne)
        if m:
            en_cours["source_url"] = m.group(0).rstrip(".,;)")
    return [i for i in inferences if i["conclusion"] or i["premises"]]


def _cle_dedup(inf):
    """Signature logique d'une inférence (16/11/2026) : conclusion normalisée
    + ensemble de prémisses normalisées. Deux inférences de même signature
    sont UN seul raisonnement — quelle que soit la formulation ou l'agent."""
    conclusion = normaliser(inf.get("conclusion", ""))[:160]
    premisses = tuple(sorted(normaliser(p)[:100] for p in inf.get("premises", [])))
    return (conclusion, premisses)


def _fusionner_observation(existant, agent, tour):
    """Ajoute une observation à une inférence déjà connue (même raisonnement
    répété par un autre agent) : un objet logique, plusieurs observed_by."""
    observee = {"agent": agent, "tour": tour}
    if observee not in existant.setdefault("observed_by", []):
        existant["observed_by"].append(observee)


def enregistrer_inference(registre, texte, agent, tour):
    """Enregistre les inférences d'une contribution dans le registre de
    session (INFERENCE_PROPOSED). DÉDUPLIQUE (16/11/2026) : une inférence
    dont la conclusion normalisée ET l'ensemble de prémisses existent déjà
    n'est pas recréée — une observation est ajoutée à l'objet existant
    (observed_by). Renvoie les entrées créées (les fusions ne créent rien)."""
    creees = []
    connues = {_cle_dedup(e): e for e in registre}
    for i, inf in enumerate(extraire_inferences(texte)):
        cle = _cle_dedup({"conclusion": inf["conclusion"],
                          "premises": inf["premises"]})
        existante = connues.get(cle)
        if existante is not None:
            _fusionner_observation(existante, agent, tour)
            continue
        entree = {"id": f"inf-{tour}-{agent}-{i + 1}",
                  "agent": agent, "tour": tour,
                  "premises": inf["premises"], "conclusion": inf["conclusion"],
                  "assumptions": inf["assumptions"], "source_url": inf["source_url"],
                  "conflicts_with_invariants": [],
                  "statut": "INFERENCE_PROPOSED",
                  "review_reason": "", "convergence": "INDEPENDANT",
                  "groupe_convergence": None,
                  "observed_by": [{"agent": agent, "tour": tour}]}
        registre.append(entree)
        connues[cle] = entree
        creees.append(entree)
    return creees


def extraire_inferences_implicites(texte):
    """Extrait les inférences IMPLICITES de la prose (P1 du 26/10/2026) : les
    phrases porteuses d'un marqueur inférentiel (« donc », « par
    conséquent », « si… alors… », « ne peut que », « ne peut pas… autrement
    qu'en… », « d'où »…) sont des conclusions qui doivent passer dans l'audit
    logique AVANT publication — même quand l'agent n'a pas déclaré de bloc
    [INFERENCE]. Le rapport ne peut plus annoncer « aucune inférence » en
    ignorant ces phrases.

    Renvoie une liste de dicts {conclusion, marqueurs[]} — une entrée par
    phrase, même si elle porte plusieurs marqueurs. Les phrases portant déjà
    un marqueur déclaré ([INFERENCE]/[FAIT]/[HYPOTHESE]) et les questions
    sont exclues."""
    implicites = []
    for phrase in phrases(texte):
        p = str(phrase).strip()
        if len(p) < 20 or p.endswith("?") or p.endswith("?»") \
                or re.search(r"\[(?:INFERENCE|FAIT|HYPOTHESE)", p, re.I) \
                or re.search(r"^(?:premisse|prémisse|premisses|prémisses|conclusion)\s*[:—-]",
                             p, re.I):
            continue
        marqueurs = [nom for nom, motif in MOTIFS_INFERENCE_IMPLICITE if motif.search(p)]
        if marqueurs:
            implicites.append({"conclusion": p, "marqueurs": marqueurs})
    return implicites


def enregistrer_inferences_implicites(registre, texte, agent, tour):
    """Enregistre les inférences implicites d'un texte dans le registre de
    session (INFERENCE_PROPOSED, champ implicite=True). Sans prémisses
    déclarées, elles seront UNRESOLVED par la validation déterministe (sauf
    contradiction d'invariant → REJECTED) puis tranchées par l'arbitre
    finaliseur : c'est exactement l'audit logique avant publication."""
    creees = []
    connues = {_cle_dedup(e): e for e in registre}
    for i, inf in enumerate(extraire_inferences_implicites(texte)):
        cle = _cle_dedup({"conclusion": inf["conclusion"], "premises": []})
        existante = connues.get(cle)
        if existante is not None:
            # même conclusion sans prémisses déjà au registre (ou l'inverse) :
            # UN objet logique, les marqueurs implicites s'ajoutent à l'existant
            _fusionner_observation(existante, agent, tour)
            existante.setdefault("implicite", True)
            for m in inf["marqueurs"]:
                if m not in existante.setdefault("marqueurs", []):
                    existante["marqueurs"].append(m)
            continue
        entree = {"id": f"infi-{tour}-{agent}-{i + 1}",
                  "agent": agent, "tour": tour,
                  "premises": [], "conclusion": inf["conclusion"],
                  "assumptions": [], "source_url": "",
                  "conflicts_with_invariants": [],
                  "statut": "INFERENCE_PROPOSED",
                  "review_reason": "", "convergence": "INDEPENDANT",
                  "groupe_convergence": None,
                  "observed_by": [{"agent": agent, "tour": tour}],
                  "implicite": True, "marqueurs": inf["marqueurs"]}
        registre.append(entree)
        connues[cle] = entree
        creees.append(entree)
    return creees


def _arete(texte):
    """« A -> B » → (A, B) normalisés, sinon None."""
    m = re.match(r"^\s*([A-Za-zÀ-ÿ][\wà-ÿ' ]*?)\s*(?:->|→|=>|⇒)\s*(.+?)\s*$", str(texte))
    if not m:
        return None
    return normaliser(m.group(1)), normaliser(m.group(2))


def valider_inferences(modele, registre):
    """Passe de validation DÉTERMINISTE des inférences proposées. Deux rejets
    mécaniques (le reste attend l'arbitre finaliseur) :

    - la conclusion contredit un invariant du modèle → REJECTED ;
    - identité fallacieuse : prémisses « A -> B » et « C -> B », conclusion
      « A = C » (ou équivalents) — un conséquent commun n'identifie pas les
      causes → REJECTED ;
    - prémisses ou conclusion absentes → UNRESOLVED (inférence non validable,
      pas forcément fausse).

    La vérification des faits (URL_OK/SOURCE_LUE/CLAIM_SUPPORTE) reste un
    processus SÉPARÉ : on ne juge ici que le raisonnement."""
    for inf in registre:
        if inf["statut"] != "INFERENCE_PROPOSED":
            continue
        conclusion = normaliser(inf["conclusion"])
        if not conclusion:
            inf["statut"], inf["review_reason"] = "INFERENCE_UNRESOLVED", \
                "conclusion absente — inférence non validable"
            continue
        # contradiction avec un invariant négatif (« X n'est pas Y »)
        for invariant in modele["invariants"]:
            m = re.search(r"^(.+?)\s+n['’]?est pas\s+(.+)$", invariant["texte"], re.I)
            if not m:
                continue
            aff_norm = normaliser(f"{m.group(1)} est {m.group(2)}")
            if aff_norm and aff_norm in conclusion:
                inf["statut"], inf["review_reason"] = "INFERENCE_REJECTED", \
                    f"la conclusion contredit l'invariant {invariant['id']}"
                inf["conflicts_with_invariants"].append(invariant["id"])
        if inf["statut"] == "INFERENCE_REJECTED":
            continue
        # identité fallacieuse : A -> B et C -> B ⇒ A = C
        aretes = [a for a in (_arete(p) for p in inf["premises"]) if a]
        droites = {}
        for de, vers in aretes:
            droites.setdefault(vers, []).append(de)
        communs = [causes for causes in droites.values() if len(causes) >= 2]
        identite = re.match(r"^(.{1,40})\s*(?:=|est identique à|est la même chose que|"
                            r"n'est rien d'autre que|est en réalité|correspond à)\s*(.{1,40})$",
                            _normaliser_relations(inf["conclusion"]))
        if communs and identite:
            a, c = normaliser(identite.group(1)), normaliser(identite.group(2))
            for causes in communs:
                if a in causes and c in causes:
                    inf["statut"], inf["review_reason"] = "INFERENCE_REJECTED", (
                        "identité affirmée à partir d'un conséquent commun : "
                        "« A -> B » et « C -> B » n'impliquent pas « A = C »")
                    break
        if inf["statut"] == "INFERENCE_REJECTED":
            continue
        if not inf["premises"]:
            inf["statut"], inf["review_reason"] = "INFERENCE_UNRESOLVED", \
                "prémisses absentes — la conclusion ne peut pas être validée"
    return registre


def _cle_convergence(inf):
    """Signature d'une inférence : prémisses normalisées + source. Deux
    signatures identiques = un seul raisonnement, quelle que soit la
    formulation (mêmes prémisses, même source ou même chaîne logique)."""
    premisses = tuple(sorted(normaliser(p)[:80] for p in inf["premises"]))
    return (premisses, inf["source_url"])


def detecter_pseudo_convergence(registre):
    """Plusieurs agents répétant la même inférence ne produisent PAS plusieurs
    validations indépendantes. Si deux inférences partagent les mêmes
    prémisses OU la même source (ou la même chaîne logique), elles sont
    marquées DEPENDENT_REASONING et comptent pour une seule confirmation.
    Une convergence forte exige des sources indépendantes ou un raisonnement
    indépendant ou une méthodologie différente."""
    groupes = {}
    for inf in registre:
        groupes.setdefault(normaliser(inf["conclusion"])[:120], []).append(inf)
    confirmations, groupes_marques = 0, []
    for conclusion, membres in groupes.items():
        signatures = {}
        for inf in membres:
            signatures.setdefault(_cle_convergence(inf), []).append(inf)
        independants = 0
        for signature, liste in signatures.items():
            independants += 1
            # 16/11/2026 : une inférence dédupliquée porte observed_by — sa
            # répétition par plusieurs agents est UN raisonnement (mêmes
            # prémisses/conclusion), jamais plusieurs confirmations.
            repete = (len(liste) > 1
                      or any(len(i.get("observed_by", [])) > 1 for i in liste))
            marque = "DEPENDENT_REASONING" if repete else "INDEPENDANT"
            for inf in liste:
                inf["convergence"] = marque
                inf["groupe_convergence"] = conclusion[:40]
        confirmations += independants
        # « contributions » = observations réelles : les entrées du registre
        # PLUS les observed_by des inférences dédupliquées (16/11/2026).
        observations = (len(membres)
                        + sum(len(i.get("observed_by", [])) - 1 for i in membres
                              if len(i.get("observed_by", [])) > 1))
        if len(membres) > 1 or observations > len(membres):
            groupes_marques.append({
                "conclusion": conclusion,
                "contributions": observations,
                "confirmations_independantes": independants,
                "detail": ("répétitions de la même inférence — DEPENDENT_REASONING : "
                           "pas des validations indépendantes")})
    return {"confirmations_independantes": confirmations, "groupes": groupes_marques}


# ------------------------------------------------------------- changements de modèle


def proposer_changement(modele, changements, invariant_id, proposition,
                        justification, sources, agent, tour):
    """Un agent propose de modifier un invariant. La proposition est CONSERVÉE
    (MODEL_CHANGE_PROPOSAL, statut UNRESOLVED) mais le modèle canonique n'est
    PAS modifié : tous les agents continuent de raisonner avec lui tant que
    le changement n'est pas approuvé."""
    invariant = next((i for i in modele["invariants"] if i["id"] == invariant_id), None)
    if invariant is None and invariant_id.lower() != "nouveau":
        return {"statut": "ERREUR",
                "detail": f"invariant inconnu « {invariant_id} » — lister l'invariant existant "
                          f"ou « nouveau » pour un ajout"}
    entree = {"id": f"chg-{tour}-{slug_agent(agent)}-{len(changements) + 1}",
              "type": "MODEL_CHANGE_PROPOSAL",
              "invariant": invariant_id,
              "ancien": invariant["texte"] if invariant else None,
              "proposition": str(proposition or "").strip(),
              "justification": str(justification or "").strip(),
              "sources": [str(s) for s in (sources or []) if str(s).strip()],
              "statut": "UNRESOLVED",
              "agent": agent, "tour": tour,
              "date": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
    if not entree["proposition"]:
        return {"statut": "ERREUR", "detail": "la proposition est vide"}
    changements.append(entree)
    return {"statut": "UNRESOLVED", "id": entree["id"], "detail":
            f"proposition conservée ({entree['id']}) — le modèle canonique reste en vigueur "
            f"jusqu'à approbation par l'arbitre"}


def slug_agent(agent):
    """Identifiant court pour les ids de proposition."""
    return re.sub(r"[^a-z0-9]+", "-", normaliser(agent))[:20].strip("-") or "agent"


def approuver_changement(modele, changements, proposition_id, preuve, raison, impact=""):
    """Arbitrage : approuve un MODEL_CHANGE_PROPOSAL avec preuve. C'est le
    SEUL chemin qui modifie le modèle canonique. Enregistre l'ancien et le
    nouveau modèle dans approved_model_changes (traçabilité du rapport)."""
    proposition = next((c for c in changements if c["id"] == proposition_id), None)
    if proposition is None:
        return {"statut": "ERREUR", "detail": f"proposition inconnue « {proposition_id} »"}
    if not str(preuve or "").strip():
        return {"statut": "ERREUR", "detail": "preuve requise pour approuver un changement de modèle"}
    if proposition["invariant"] != "nouveau":
        invariant = next((i for i in modele["invariants"]
                          if i["id"] == proposition["invariant"]), None)
        if invariant:
            ancien = invariant["texte"]
            if proposition["proposition"].strip().lower() in ("supprimer", "retirer"):
                modele["invariants"].remove(invariant)
                nouveau = "(invariant supprimé)"
            else:
                invariant["texte"] = proposition["proposition"].strip()
                nouveau = invariant["texte"]
        else:
            ancien, nouveau = None, "(invariant déjà absent)"
    else:
        ancien, nouveau = None, proposition["proposition"].strip()
        modele["invariants"].append({"id": "I" + str(len(modele["invariants"]) + 1),
                                     "texte": nouveau})
    modele["approved_model_changes"].append({
        "ancien": ancien, "nouveau": nouveau, "raison": str(raison or "").strip(),
        "preuve": str(preuve).strip(), "impact": str(impact or "").strip(),
        "proposition": proposition_id,
        "date": datetime.datetime.now().astimezone().isoformat(timespec="seconds")})
    proposition["statut"] = "APPROVED_MODEL_CHANGE"
    return {"statut": "APPROVED_MODEL_CHANGE", "id": proposition_id,
            "ancien": ancien, "nouveau": nouveau}


def rejeter_changement(changements, proposition_id, raison=""):
    """Arbitrage : rejette une proposition (le modèle canonique reste tel quel)."""
    proposition = next((c for c in changements if c["id"] == proposition_id), None)
    if proposition is None:
        return {"statut": "ERREUR", "detail": f"proposition inconnue « {proposition_id} »"}
    proposition["statut"] = "REJETEE"
    proposition["raison_rejet"] = str(raison or "").strip()
    return {"statut": "REJETEE", "id": proposition_id}


# ------------------------------------------------------------- dérive de mission


def niveau_derive(modele, journal):
    """Niveau de dérive déterministe (repli si l'arbitre LLM est indisponible,
    et entrée du prompt de l'arbitre sinon). Comptabilise les verdicts du
    garde de la session :

    - CRITICAL : un PIVOT_PROPOSAL de niveau CRITICAL (objet produit sans
      aucun mot-clé commun avec la question de la mission) ;
    - MAJOR    : pivot MAJOR, ou ≥ 3 MODEL_CONFLICT ;
    - MINOR    : au moins 1 MODEL_CONFLICT, ou ≥ 3 avertissements/escalades ;
    - NONE     : sinon.
    """
    conflits = sum(1 for e in journal if e["verdict"] == "MODEL_CONFLICT")
    drift = [e for e in journal if e["verdict"] == "MISSION_DRIFT"]
    pivots = [p for e in drift for p in e.get("pivots", [])]
    avertissements = sum(len(e.get("avertissements", [])) + len(e.get("escalations", []))
                         for e in journal)
    if any(p.get("niveau") == "CRITICAL" for p in pivots):
        return "DRIFT_CRITICAL"
    if any(p.get("niveau") == "MAJOR" for p in pivots) or conflits >= 3:
        return "DRIFT_MAJOR"
    if conflits >= 1 or avertissements >= 3:
        return "DRIFT_MINOR"
    return "DRIFT_NONE"


def conclusion_autorisee(modele, journal, niveau, changements):
    """La conclusion opérationnelle n'est autorisée que si la dérive n'est
    pas CRITICAL et qu'aucun MODEL_CONFLICT critique n'est encore non résolu.
    Un conflit est « critique » s'il est RÉPÉTÉ (≥ 2 contributions contredisent
    le même invariant) et non couvert par un changement approuvé — c'est le
    signal de l'incident FactiFlow (le faux flux réaffirmé tour après tour).
    Un conflit isolé (possible faux positif du garde) est signalé au rapport
    mais ne bloque pas la conclusion. Renvoie (autorisee, raison)."""
    if niveau == "DRIFT_CRITICAL":
        return False, ("CONCLUSION_BLOCKED : DRIFT_CRITICAL — la question effectivement "
                       "traitée n'est plus celle de la mission ; arbitrage requis avant "
                       "toute conclusion opérationnelle.")
    approuves = {c["invariant"] for c in changements if c["statut"] == "APPROVED_MODEL_CHANGE"}
    compteur = {}
    for e in journal:
        if e.get("verdict") != "MODEL_CONFLICT":
            continue
        for v in e.get("violations", []):
            if v.get("invariant"):
                compteur[v["invariant"]] = compteur.get(v["invariant"], 0) + 1
    critiques = sorted(i for i, n in compteur.items()
                       if n >= 2 and i not in approuves)
    if critiques:
        return False, ("CONCLUSION_BLOCKED : MODEL_CONFLICT répété et non résolu sur " +
                       ", ".join(critiques) +
                       " — le modèle canonique reste en vigueur ; résoudre par "
                       "MODEL_CHANGE_PROPOSAL puis arbitrage, ou corriger le raisonnement.")
    return True, ""


# ------------------------------------------------------------- gate final mécanique


def _contient_mot_cle(texte_norm, mots_cles):
    """Teste si l'un de mots_cles apparaît comme MOT (ou PHRASE) ENTIER dans
    texte_norm (déjà normalisé) — jamais comme sous-chaîne à l'intérieur d'un
    autre mot. Défaut trouvé le 18/11/2026 (mission-007-B, verdict
    LIVRABLE_REJECTED injustifié) : l'ancien test `t in texte` faisait
    matcher "loi" dans "exploitable" (exp-loi-table), "acteur" dans
    "facteur", "flux" dans "influx"/"reflux", "ton" dans "monotone" — tous
    des faux positifs plausibles dans un texte scientifique. mots_cles peut
    contenir des accents : normalisés ici, donc plus besoin de doublons
    accentué/non-accentué (qui s'oubliaient — "obligation légale" et
    "exigence légale" ne matchaient jamais avant ce correctif, faute de
    variante sans accent)."""
    bornes = f" {texte_norm} "
    return any(f" {normaliser(mot)} " in bornes for mot in mots_cles)


IMPACTS_VALIDES = ("LEGAL_REGULATORY", "STRUCTURAL", "PRODUCT", "OPERATIONAL",
                   "EDITORIAL_MINOR", "RESEARCH_LIMITATION")


def qualifier_impact_inference(inf):
    """Qualification D'IMPACT d'une inférence non résolue (16/11/2026) —
    séparée de la détection et de la décision de gate. Déterministe et
    CONSERVATRICE : le doute classe en OPERATIONAL (HOLD), jamais en
    EDITORIAL_MINOR (une inférence mal classée « mineure » ferait passer
    une pièce non publiable). STRUCTURAL couvre les conclusions qui
    contestent le modèle canonique lui-même. Renvoie l'impact et le stocke
    dans inf["impact"]. 01/12/2026 (086) : une requalification TRACÉE de
    l'arbitre finaliseur (impact_requalifie) est RESPECTÉE — le gate est
    recalculé après l'arbitrage, la re-dérivation par mots-clés ne doit pas
    écraser le jugement sémantique consigné."""
    if inf.get("impact_requalifie"):
        impact = inf["impact_requalifie"]["impact"]
        inf["impact"] = impact
        return impact
    texte = normaliser(inf.get("conclusion", ""))
    contestation = ("modele canonique", "invariant", "acteur", "flux",
                    "definition", "hypothese structurante")
    verbes_contestation = ("faux", "incorrect", "inexact", "a revoir",
                           "doit etre modifie", "ne tient pas", "est depasse",
                           "doit changer", "remettre en cause")
    # 16/11/2026 (req. 6) : la formulation honnête « les sources consultées ne
    # nous ont pas permis d'établir… » est une LIMITE DE RECHERCHE, pas une
    # inférence juridique — elle doit être reconnue AVANT les mots légaux
    # (elle les contient souvent : « délai réglementaire »).
    if _contient_mot_cle(texte, MOTS_RECHERCHE_LIMITATION):
        impact = "RESEARCH_LIMITATION"
    elif _contient_mot_cle(texte, MOTS_LEGAL_REGULATORY):
        impact = "LEGAL_REGULATORY"
    elif _contient_mot_cle(texte, MOTS_PRODUIT_INFERENCE):
        impact = "PRODUCT"
    elif _contient_mot_cle(texte, contestation) and _contient_mot_cle(texte, verbes_contestation):
        impact = "STRUCTURAL"
    elif _contient_mot_cle(texte, MOTS_EDITORIAL_MINOR):
        impact = "EDITORIAL_MINOR"
    else:
        impact = "OPERATIONAL"
    inf["impact"] = impact
    return impact


def _inferences_bloquantes(arbitrage, registre):
    """Inférences non résolues après arbitrage (UNRESOLVED, plus PROPOSED
    jamais validées — fail-safe), chacune qualifiée d'un impact."""
    inferences = arbitrage.get("inferences", registre)
    bloquantes = []
    for inf in inferences:
        if inf.get("statut") in ("INFERENCE_UNRESOLVED", "INFERENCE_PROPOSED"):
            qualifier_impact_inference(inf)
            bloquantes.append(inf)
    return bloquantes


# 09/12/2026 (décision Christophe) : l'anti-fabrication ne lit PLUS le texte
# libre (fenêtres, négations, attributions — 12 faux positifs vécus depuis le
# 18/11, zéro vraie fabrication détectée). Les affirmations de résultat sont
# désormais DÉCLARÉES par les agents sous un format non ambigu, et le gate
# vérifie le FAIT dans le registre (SQL, côté appelant) :
#   ##H<id>#CONFIRMEE# / ##H<id>#REFUTEE#   hypothèse confirmée/réfutée
#   ##E<id>#VALID# / ##E<id>#INVALID#       expérience valide/invalide
# Un marqueur est une déclaration de l'agent qui l'écrit, où qu'il soit dans
# le texte ; sans marqueur, une affirmation n'est pas opposable (ni vérifiée
# ni punie). Rapporter la déclaration d'un autre s'écrit en clair, sans
# marqueur. Le contrôle porte sur le FAIT contrôlable, jamais sur
# l'interprétation scientifique — même frontière qu'avant.
_RE_MARQUEUR_CLAIM = re.compile(r"##[Hh](\d+)#(CONFIRMEE|REFUTEE)#")
_RE_MARQUEUR_EXPERIENCE = re.compile(r"##[Ee](\d+)#(VALID|INVALID)#")
# 11/12/2026 (rejet de la 277) : marqueur des VERSIONS du prototype — la
# preuve d'un résultat sur une version est versions.json (statut evaluee
# ou reference), pas le registre des expériences. « ##V007#EVALUEE# »
# déclare « la version 007 est évaluée (comparaison mécanique calculée) ».
_RE_MARQUEUR_VERSION = re.compile(r"##[Vv](\d+)#EVALUEE#")
_RE_EXPERIENCE_ID = re.compile(
    r"\bexp[eé]riences?\s*\(?\s*(?:n[o°]\s*)?(\d+)"
    r"((?:\s*\bet\b\s*\d+)*)\)?", re.I)
# Fenêtre de proximité : partagée avec verifier_couverture_preuves (lecture
# de mentions d'expériences — un composant VALIDE, conservé tel quel).
_FENETRE_PROXIMITE_CLAIM = 120  # caractères avant/après le numéro d'hypothèse


def verifier_claims_experimentales(contributions, hypotheses_avec_experience_valide,
                                   experiences_valides=None,
                                   versions_evaluees=None):
    """Anti-fabrication par FORMAT MARQUÉ (09/12/2026, décision Christophe) :
    une affirmation de résultat n'est lue par le gate QUE sous sa forme
    déclarée — ##H<id>#CONFIRMEE#/REFUTEE# ou ##E<id>#VALID#/INVALID# (cf.
    _RE_MARQUEUR_*). Le fait contrôlable est vérifié par l'appelant (sets
    d'ids issus du registre) : un marqueur dont l'id n'a pas la preuve
    requise est une violation avec son extrait. Zéro interprétation
    linguistique : plus de fenêtres, de négations, d'attributions — les
    12 faux positifs de l'ancienne couche (18/11 → 09/12) sont impossibles
    par construction. L'interprétation scientifique (le résultat soutient-il
    la conclusion ?) reste hors champ, comme avant : revue critique, méta,
    opérateur.

    hypotheses_avec_experience_valide : set d'ids d'hypothèses ayant ≥1
    experiences.validite='EXPERIMENT_VALID' dans le registre — calculé par
    forum.py (I/O réel), jamais ici : cette fonction reste pure et
    déterministe. experiences_valides : set d'ids d'expériences
    EXPERIMENT_VALID. Renvoie une liste de violations
    {agent, hypothese_id|experience_id, extrait} — vide si rien à signaler."""
    hypotheses_valides = hypotheses_avec_experience_valide or set()
    experiences_valides = experiences_valides or set()
    versions_evaluees = versions_evaluees or set()
    violations = []
    for c in contributions or []:
        texte = c["texte"] if isinstance(c, dict) else str(c)
        agent = c.get("agent", "?") if isinstance(c, dict) else "?"
        for m in _RE_MARQUEUR_CLAIM.finditer(texte):
            hid = int(m.group(1))
            # CONFIRMEE comme REFUTEE exigent une preuve expérimentale
            # (une réfutation propre est un résultat, pas une opinion).
            if hid in hypotheses_valides:
                continue
            extrait = texte[max(0, m.start() - 60):m.end() + 60].strip()
            violations.append({"agent": agent, "hypothese_id": hid,
                               "extrait": extrait[:200]})
        for m in _RE_MARQUEUR_EXPERIENCE.finditer(texte):
            eid = int(m.group(1))
            verdict = m.group(2)
            # VALID exige eid ∈ experiences_valides ; INVALID exige
            # eid ∉ experiences_valides (déclarer invalide une expérience
            # VALID au registre est une contradiction avec le fait).
            coherent = (eid in experiences_valides) if verdict == "VALID" \
                else (eid not in experiences_valides)
            if coherent:
                continue
            extrait = texte[max(0, m.start() - 60):m.end() + 60].strip()
            violations.append({"agent": agent, "experience_id": eid,
                               "extrait": extrait[:200]})
        for m in _RE_MARQUEUR_VERSION.finditer(texte):
            vid = int(m.group(1))
            # ##V<id>#EVALUEE# exige que la version existe avec le statut
            # evaluee ou reference dans versions.json (le fait vérifié par
            # l'appelant) — une déclaration sans version évaluée est une
            # violation, comme pour H et E.
            if vid in versions_evaluees:
                continue
            extrait = texte[max(0, m.start() - 60):m.end() + 60].strip()
            violations.append({"agent": agent, "version_id": vid,
                               "extrait": extrait[:200]})
    return violations


def rejouer_soupcon_gate(composant, extrait, hypotheses_valides=None,
                         experiences_valides=None, versions_evaluees=None):
    """05/12/2026 (demande Christophe : « le labo pourrait-il repérer un
    défaut de ce genre et suspendre son travail en indiquant un soupçon ? ») :
    rejeu DÉTERMINISTE d'un composant du gate sur un extrait contesté par un
    agent (outil signaler_soupcon_gate). Zéro LLM, zéro I/O : les sets
    valides viennent de l'appelant. Renvoie ("confirme", detail) |
    ("non_reproduit", detail) | ("non_rejouable", detail).

    Le verdict du gate n'est JAMAIS modifié ici (fail closed) : le rejeu
    éclaire le soupçon, la décision reste au gate + à l'opérateur. Un
    « non_reproduit » sur l'extrait seul est un signal de faux positif
    plausible — le gate juge la session ENTIÈRE, l'extrait peut manquer
    de contexte ; mais quand l'extrait ne déclenche rien et que le gate a
    rejeté, c'est exactement la signature des 7 faux positifs vécus
    (fenêtre qui englobe un autre sujet)."""
    composant = str(composant or "").strip()
    if composant == "claims_experimentales":
        violations = verifier_claims_experimentales(
            [{"agent": "extrait", "texte": str(extrait or "")}],
            hypotheses_avec_experience_valide=set(hypotheses_valides or ()),
            experiences_valides=set(experiences_valides or ()),
            versions_evaluees=set(versions_evaluees or ()))
        if violations:
            ids = [v.get("hypothese_id") or v.get("experience_id")
                   or v.get("version_id") for v in violations]
            return ("confirme", "l'extrait déclenche une violation sur "
                    f"{ids} — le signalement du gate semble correct sur "
                    "cet extrait ; le soupçon reste consigné pour "
                    "l'opérateur")
        return ("non_reproduit", "l'extrait seul ne déclenche aucune "
                "violation — soupçon de faux positif PLAUSIBLE (depuis le "
                "09/12/2026, la détection ne lit QUE les marqueurs "
                "##H<id>#CONFIRMEE#/REFUTEE# et ##E<id>#VALID#/INVALID# : "
                "un extrait sans marqueur ne peut plus violer le composant "
                "par construction). Consigné pour l'opérateur : le verdict "
                "du gate n'est pas modifié automatiquement.")
    if composant == "final_format":
        controle = controler_livrable([{"agent": "extrait",
                                        "texte": str(extrait or "")}])
        if controle["statut"] == "LIVRABLE_OK":
            return ("non_reproduit", "la pièce fournie passe le contrôle "
                    "de forme — soupçon plausible (le contrôle porte sur "
                    "la DERNIÈRE contribution à marqueurs, pas sur cet "
                    "extrait seul). Consigné pour l'opérateur.")
        return ("confirme", "la pièce fournie échoue le contrôle de "
                "forme : " + "; ".join(d["code"] for d in
                                       controle["defauts"]))
    return ("non_rejouable", "le composant « " + composant + " » n'est "
            "pas rejouable mécaniquement sur un extrait seul — le soupçon "
            "est consigné pour l'opérateur (vérification humaine).")


# ----------------------------------------------------------------------
# Mission 015 — décision scientifique explicite, couverture des preuves,
# états des inférences. Tout est pur et déterministe (zéro LLM, zéro I/O) :
# les faits viennent de l'appelant (registre, événements de lecture).
# ----------------------------------------------------------------------

# §4.2 — vocabulaire des décisions autorisées. Un résultat négatif
# (REFUTEE) et une absence de conclusion (NON_CONCLUANTE) sont des
# décisions RECEVABLES : le gate vérifie qu'une décision est rendue et
# justifiée, JAMAIS qu'elle est positive. Une incertitude ne devient
# jamais un soutien.
DECISIONS_SCIENTIFIQUES = ("SOUTENUE", "REFUTEE", "NON_CONCLUANTE",
                           "NON_TESTEE", "INVALIDE_METHODOLOGIQUEMENT")
# Littéral volontairement DUPLIQUÉ depuis sandbox_experience (où il est la
# source de vérité) : ce module reste pur — aucun import du bac à sable, de
# sqlite ou du système de fichiers, c'est ce qui permet de le tester sans
# environnement. Si la valeur changeait là-bas, ce test de cohérence le
# dirait : tests/test_decision_collective.py compare les deux.
STATUT_EXPERIENCE_VALIDE = "EXPERIMENT_VALID"
# Format imposé aux agents, mécaniquement lisible et non ambigu :
#   DECISION P3 : REFUTEE — <justification>
# 23/11/2026 (autonomie d'arrêt) : DECISION ARRET est une décision
# RECEVABLE au même titre que les verdicts — elle ne tranche pas une
# proposition, elle met fin à la session/série avec un motif.
_RE_DECISION_ARRET = re.compile(
    r"\bDECISION\s+ARRET\s*[:=–—]\s*(.{0,200})", re.I)


def extraire_decision_arret(contributions):
    """Dernière décision d'ARRÊT rendue dans la session, avec son motif
    (ou None). La DERNIÈRE compte, comme pour les verdicts — le débat peut
    d'abord proposer un arrêt puis le retirer."""
    derniere = None
    for c in contributions or []:
        m = _RE_DECISION_ARRET.search(c.get("texte") or "")
        if m:
            derniere = m.group(1).strip(" -:—")
    return derniere


_RE_DECISION_SCIENTIFIQUE = re.compile(
    r"\bDECISION\s+(P\d{1,2})\s*[:=\-–]\s*(" + "|".join(DECISIONS_SCIENTIFIQUES) + r")\b",
    re.I)


def extraire_decisions_scientifiques(contributions, propositions=None):
    """Décisions explicites par proposition scientifique (§4.1/§4.2).

    Lit le format imposé « DECISION P<n> : <VERDICT> ». Si une proposition
    reçoit plusieurs décisions au fil de la session, la DERNIÈRE compte (le
    débat peut légitimement faire changer d'avis) — mais toutes sont
    conservées dans `historique` pour que le rapport montre le cheminement
    au lieu de le dissimuler. Renvoie
    {"decisions": {"P1": {"verdict", "agent", "extrait"}}, "historique": [...]}."""
    decisions, historique = {}, []
    attendues = {str(p).upper() for p in (propositions or [])}
    for c in contributions or []:
        texte = c["texte"] if isinstance(c, dict) else str(c)
        agent = c.get("agent", "?") if isinstance(c, dict) else "?"
        for m in _RE_DECISION_SCIENTIFIQUE.finditer(texte):
            pid, verdict = m.group(1).upper(), m.group(2).upper()
            if attendues and pid not in attendues:
                continue  # proposition inconnue de la mission : ignorée, pas inventée
            entree = {"proposition": pid, "verdict": verdict, "agent": agent,
                      "extrait": texte[max(0, m.start() - 40):m.end() + 160].strip()}
            historique.append(entree)
            decisions[pid] = entree
    return {"decisions": decisions, "historique": historique}


_MARQUEURS_ECARTEMENT = (
    "ecartee", "ecarte", "ecartees", "ecartes", "exclue", "exclu", "exclues",
    "non pertinente", "non pertinent", "hors perimetre", "non retenue",
    "non retenu", "sans objet", "non exploitable")
_MARQUEURS_RAISON = ("car", "parce que", "motif", "raison", "puisque",
                     "en effet", "faute de", "au motif")
_MARQUEURS_INVALIDITE = ("invalide", "invalides", "non valide", "non valides",
                         "experiment_invalid", "pas valide", "non valable")


def verifier_couverture_preuves(contributions, experiences_valides,
                                lectures_preuves, statuts_experiences=None,
                                preuve_requise=("agregat", "code"),
                                exhaustive=True, requise=True):
    """§3.2 (mission 015) enrichi en mission 017 — une conclusion ne doit
    pas ignorer une preuve disponible, et une lecture PARTIELLE n'est pas
    une couverture.

    Faits mécaniques, aucun jugement scientifique :
    1. COUVERTURE PAR TYPE : chaque expérience EXPERIMENT_VALID pertinente
       doit avoir été lue selon les types exigés (défaut : agrégat + code
       exécuté ; la mission peut ajouter « graine »). La preuve vient des
       appels réels à lire_resultats (lectures_preuves {id: {agregat, code,
       graine}}), jamais du texte — citer un identifiant ne coûte rien.
       Une consultation d'inventaire n'est PAS une lecture.
    2. ÉCARTEMENT JUSTIFIÉ, AVEC PORTÉE : une expérience peut être écartée
       à condition que le texte le dise ET donne une raison. Si la raison
       mentionne une ou des propositions (« pour P5 », « hors P1 »), la
       portée de l'exclusion est limitée à ces propositions — l'expérience
       reste requise pour les autres propositions rendues.
    3. STATUT PÉRIMÉ : une affirmation « l'expérience N est invalide » que
       le registre contredit est signalée (défaut exact de la mission 014).
    4. EXHAUSTIVITÉ : `exhaustive=False` (liste tronquée par une limite)
       rend le périmètre indéterminé — l'appelant doit alors HOLD, jamais
       PASS. `requise=False` dispense explicitement du contrôle (mission
       sans exigence de preuve expérimentale) → « sans objet ».

    experiences_valides : ids EXPERIMENT_VALID pertinents. lectures_preuves :
    dict {id: {agregat: n, code: n, graine: n}}. statuts_experiences :
    {id: validite} pour le contrôle 3."""
    valides = {int(e) for e in (experiences_valides or [])}
    lectures = {int(k): (v or {}) for k, v in (lectures_preuves or {}).items()}
    requis = tuple(preuve_requise or ("agregat", "code"))
    textes = []
    for c in contributions or []:
        texte = c["texte"] if isinstance(c, dict) else str(c)
        textes.append((c.get("agent", "?") if isinstance(c, dict) else "?", texte))

    def _fenetres(eid):
        for agent, texte in textes:
            for m in _RE_EXPERIENCE_ID.finditer(texte):
                if int(m.group(1)) != eid:
                    continue
                if re.match(r"\s*/\s*\d", texte[m.end():m.end() + 8]):
                    continue
                debut = max(0, m.start() - _FENETRE_PROXIMITE_CLAIM)
                fin = min(len(texte), m.end() + _FENETRE_PROXIMITE_CLAIM)
                yield agent, normaliser(texte[debut:fin]), texte[debut:fin].strip()

    couvertes, partielles, ecartees, manquantes = [], [], [], []
    for eid in sorted(valides):
        fiche = lectures.get(eid) or {}
        complet = all((fiche.get(typ) or 0) > 0 for typ in requis)
        if complet:
            couvertes.append(eid)
            continue
        partiel = any((fiche.get(typ) or 0) > 0 for typ in requis)
        justifiee = None
        for agent, fenetre_norm, extrait in _fenetres(eid):
            if any(_contient_mot_cle(fenetre_norm, [m]) for m in _MARQUEURS_ECARTEMENT) \
                    and any(_contient_mot_cle(fenetre_norm, [r]) for r in _MARQUEURS_RAISON):
                portee = sorted({f"P{int(g)}" for g in
                                 re.findall(r"P\s*(\d)", extrait)})
                justifiee = {"experience_id": eid, "agent": agent,
                             "extrait": extrait[:200],
                             "portee": portee or None}
                break
        if justifiee:
            ecartees.append(justifiee)
        elif partiel:
            partielles.append({"experience_id": eid,
                               "manquants": [typ for typ in requis
                                             if not (fiche.get(typ) or 0) > 0]})
        else:
            manquantes.append(eid)

    # STATUTS (correctif 015-B) : un statut se rattache à la CLAUSE qui le
    # porte et aux identifiants DE CETTE CLAUSE, pas à tout identifiant d'une
    # fenêtre de caractères. Faux positif constaté en 015-B : « seules 66,
    # 67, 68, 69 sont EXPERIMENT_VALID. 65 et 64 sont EXPERIMENT_INVALID »
    # avait été lu comme « 66 déclarée invalide » — la fenêtre de 120 car.
    # capturait l'INVALID qui porte sur 65/64. Deux issues distinctes :
    # - contradiction ÉTABLIE : une clause déclare invalide un identifiant
    #   que le registre dit VALID ;
    # - ambiguïté : marqueur sans identifiant rattachable dans la clause, ou
    #   clause modalisée (peut-être/semblerait) — signalée SANS être
    #   présentée comme une contradiction.
    _RE_SEGMENT = re.compile(r"[.;!?\n]+")
    _MODALISATEURS_INCERTITUDE = ("peut etre", "semble", "semblerait",
                                  "serait", "a verifier", "incertain")
    statuts_perimes, statuts_ambigus = [], []

    def _ids_du_segment(segment, avec_statut):
        ids = []
        for m in _RE_EXPERIENCE_ID.finditer(segment):
            if re.match(r"\s*/\s*\d", segment[m.end():m.end() + 8]):
                continue  # paire d'hypothèses « expérience 65/68 »
            ids.append(int(m.group(1)))
        if avec_statut:
            # Une clause qui PORTE un statut qualifie des expériences même
            # sans le mot « expérience » devant chaque nombre (« 65 et 64
            # sont EXPERIMENT_INVALID »). Nombres nus de 1-4 chiffres, ni
            # décimaux (exclut 0.25) ni paires N/M (exclut 65/68).
            for m in re.finditer(r"(?<![\d./])(\d{1,4})(?![\d./])", segment):
                ids.append(int(m.group(1)))
        # un identifiant ancré (« l'expérience 66 ») est aussi un nombre nu :
        # dédupliquer en conservant l'ordre.
        return list(dict.fromkeys(ids))

    for agent, texte in textes:
        for segment in _RE_SEGMENT.split(texte):
            seg_norm = normaliser(segment)
            if not any(_contient_mot_cle(seg_norm, [m]) for m in _MARQUEURS_INVALIDITE):
                continue
            ids_seg = _ids_du_segment(segment, avec_statut=True)
            incertain = any(_contient_mot_cle(seg_norm, [m])
                            for m in _MODALISATEURS_INCERTITUDE)
            if not ids_seg or incertain:
                statuts_ambigus.append({"agent": agent,
                                        "extrait": segment.strip()[:200]})
                continue
            for eid in ids_seg:
                validite = (statuts_experiences or {}).get(eid)
                if validite != STATUT_EXPERIENCE_VALIDE:
                    continue  # conforme : l'expérience est réellement non valide
                statuts_perimes.append({"experience_id": eid, "agent": agent,
                                        "extrait": segment.strip()[:200],
                                        "statut_registre": validite})
    return {"couvertes": couvertes, "partielles": partielles,
            "ecartees": ecartees, "manquantes": manquantes,
            "statuts_perimes": statuts_perimes,
            "statuts_ambigus": statuts_ambigus,
            "valides": sorted(valides),
            "valides_total": len(valides),
            "preuve_requise": list(requis),
            "exhaustive": bool(exhaustive),
            "requise": bool(requise)}


# §4.3 — états d'une inférence. Les trois premiers existaient déjà sous
# d'autres noms (PROPOSED/UNRESOLVED = ouverte, VALIDATED = vérifiée,
# REJECTED = réfutée) ; RETIREE et REMPLACEE sont ajoutés pour qu'une
# erreur dont la correction est établie cesse de bloquer la session sans
# pour autant disparaître du rapport.
ETATS_RESOLUTION_INFERENCE = {
    "verifiee": "INFERENCE_VALIDATED",
    "refutee": "INFERENCE_REJECTED",
    "retiree": "INFERENCE_RETIREE",
    "remplacee": "INFERENCE_REMPLACEE",
}


def _marqueurs_identite(texte):
    """Une affirmation d'identité des prédictions (mission 018) : une
    égalité de MSE AGRÉGÉES ne suffit pas à l'établir ni à la réfuter —
    seule une preuve au niveau des exemples le peut."""
    return any(_contient_mot_cle(normaliser(str(texte or "")), [m]) for m in
               ("identite", "identique", "identiques", "egale a", "egales a",
                "copie conforme", "coincide", "coincident"))


def resoudre_inference(registre, inference_id, etat_demande, raison,
                       preuves=None, preuves_contraires=None, remplace_par=None,
                       perimetre=None, niveau_preuve="agrege", agent=None):
    """Résout une inférence avec sa raison et ses preuves (§4.3, durci en
    mission 018 après le cas 015-D : une réfutation citait `nouveaux` vs
    `non_selective` alors que l'inférence portait sur `vraie`/cues anciens —
    la mauvaise condition — et le rapport final a conservé `refutee` faute
    de mécanisme de réouverture).

    Fail closed, pour que « résoudre » ne devienne pas un moyen d'obtenir un
    PASS en faisant taire une objection décisive :
    - une raison non vide est obligatoire ;
    - `refutee` exige au moins une preuve contradictoire citée ;
    - `remplacee` exige l'identifiant de l'inférence qui la remplace ;
    - pour `verifiee` ET `refutee`, un PÉRIMÈTRE déclaré est obligatoire
      (expérience, condition, population d'exemples, mesure) — la preuve
      est traçable jusqu'à l'artefact ; la CORRESPONDANCE entre ce périmètre
      et l'inférence reste un jugement scientifique, rendu explicite par la
      revue (contestation ci-dessous), jamais deviné mécaniquement ;
    - si l'énoncé de l'inférence affirme une IDENTITÉ des prédictions, une
      preuve au niveau des EXEMPLES est exigée : une égalité de MSE agrégées
      ne suffit pas ;
    - état `ouverte` (réouverture après contestation) : raison et preuves
      exigées, la résolution d'origine est conservée dans l'historique.
    Renvoie (True, entree) ou (False, motif de refus)."""
    etat_demande = (etat_demande or "").strip().lower()
    if etat_demande not in ETATS_RESOLUTION_INFERENCE and etat_demande != "ouverte":
        return False, (f"état inconnu {etat_demande!r} — valeurs acceptées : "
                       + ", ".join(sorted(ETATS_RESOLUTION_INFERENCE)
                                   + ["ouverte"]))
    if not (raison or "").strip():
        return False, "une raison non vide est obligatoire pour résoudre une inférence"
    if etat_demande == "refutee" and not (preuves_contraires or []):
        return False, ("réfuter une inférence exige au moins une preuve "
                       "contradictoire (preuves_contraires)")
    if etat_demande == "ouverte" and not ((preuves or []) or (preuves_contraires or [])):
        return False, ("rouvrir une inférence exige au moins une preuve à "
                       "l'appui de la contestation")
    if etat_demande == "remplacee" and not (remplace_par or "").strip():
        return False, ("remplacer une inférence exige l'identifiant de celle "
                       "qui la remplace (remplace_par)")
    if etat_demande in ("verifiee", "refutee") and not (perimetre or "").strip():
        return False, ("résoudre une inférence exige un périmètre déclaré "
                       "(perimetre : expérience, condition, population "
                       "d'exemples, mesure) — la preuve doit être traçable "
                       "jusqu'à l'artefact")
    if etat_demande in ("verifiee", "refutee") and niveau_preuve not in ("agrege", "exemples"):
        return False, ("niveau_preuve invalide : 'agrege' ou 'exemples'")
    cible = next((i for i in registre or [] if i.get("id") == inference_id), None)
    if cible is None:
        return False, f"inférence inconnue : {inference_id}"
    # Garde d'identité (mission 018) : une égalité de MSE agrégées ne suffit
    # pas à établir ni à réfuter une identité des prédictions.
    if (etat_demande in ("verifiee", "refutee")
            and _marqueurs_identite(cible.get("conclusion", ""))
            and niveau_preuve != "exemples"):
        return False, ("l'énoncé de l'inférence affirme une identité des "
                       "prédictions : une égalité de MSE agrégées ne suffit "
                       "pas — fournissez une preuve au niveau des exemples "
                       "(niveau_preuve='exemples')")
    historique = list(cible.get("historique_resolutions") or [])
    historique.append({"etat": etat_demande,
                       "raison": str(raison).strip(),
                       "agent": agent or "?",
                       "perimetre": perimetre or None,
                       "niveau_preuve": niveau_preuve,
                       "preuves": list(preuves or []),
                       "preuves_contraires": list(preuves_contraires or [])})
    cible["historique_resolutions"] = historique
    if etat_demande == "ouverte":
        cible["statut"] = "INFERENCE_UNRESOLVED"
        cible.pop("etat_resolution", None)
        cible.pop("resolution_raison", None)
        cible["reouvert_par"] = agent or "?"
        cible["reouverture_raison"] = str(raison).strip()
        return True, cible
    cible["statut"] = ETATS_RESOLUTION_INFERENCE[etat_demande]
    cible["etat_resolution"] = etat_demande
    cible["resolution_raison"] = str(raison).strip()
    cible["resolution_perimetre"] = str(perimetre or "").strip()
    cible["resolution_niveau_preuve"] = niveau_preuve
    if preuves:
        cible["preuves"] = list(preuves)
    if preuves_contraires:
        cible["preuves_contraires"] = list(preuves_contraires)
    if remplace_par:
        cible["remplace_par"] = str(remplace_par).strip()
    return True, cible


def etat_inference(inf):
    """État lisible d'une inférence, pour le rapport (§4.3) : ouverte,
    vérifiée, réfutée, retirée ou remplacée. Une inférence RÉOUVERTE après
    contestation repasse « ouverte » (mission 018)."""
    if inf.get("reouvert_par"):
        return "ouverte"
    if inf.get("etat_resolution"):
        return inf["etat_resolution"]
    return {"INFERENCE_VALIDATED": "verifiee",
            "INFERENCE_REJECTED": "refutee",
            "INFERENCE_RETIREE": "retiree",
            "INFERENCE_REMPLACEE": "remplacee"}.get(inf.get("statut"), "ouverte")


def composant_gate(statut, detail):
    """Un composant du gate : statut PASS/HOLD/REJECTED + explication."""
    return {"statut": statut, "detail": str(detail)}


def composants_gate(etat, contributions=None):
    """LIEU UNIQUE du calcul du statut final (16/11/2026) : agrège
    mécaniquement les composants structurés de la session vers
    LIVRABLE_OK / LIVRABLE_HOLD / LIVRABLE_REJECTED. Le finaliseur LLM peut
    commenter le résultat, jamais le décider : cette fonction est pure et
    déterministe (zéro appel LLM, zéro entrée/sortie). Renvoie
    {"composants": {cle: {statut, detail}}, "statut", "raisons": [..]}.

    etat : dict façon « etat » de forum.py (champs optionnels tolérés).
    contributions : liste de contributions (pour le verdict factuel)."""
    modele = etat.get("modele_canonique") or modele_vide()
    config = (etat.get("config") or {}).get("integrite_modele", {}) or {}
    gate_config = config.get("gate", {}) or {}
    conflits = etat.get("mission_conflit") or []
    question_active = etat.get("question_active")
    question_initiale = modele.get("mission_question", "")
    arbitrage = etat.get("arbitrage_integrite") or {}
    controle = etat.get("controle_livrable") or {}
    composants = {}

    # 1. Conflit de mission (16/11/2026) : la question exacte enfreint une
    # interdiction de la mission. Résolu par un ANGLE_CHANGE_ACCEPTED dont la
    # nouvelle question est propre ; sinon la pièce est fondée sur une
    # question interdite.
    if not conflits:
        composants["mission_conflict"] = composant_gate(
            "PASS", "aucune interdiction de la mission enfreinte par la question exacte")
    elif question_active and normaliser(question_active) != normaliser(question_initiale) \
            and not any(d.get("code") == "question_interdite"
                        for d in anti_doublon_angle(modele, question_active)["defauts"]):
        # 16/11/2026 (req. 3) : un conflit résolu par ANGLE_CHANGE_ACCEPTED
        # passe tant que la nouvelle question ne recopie pas mot pour mot la
        # clause interdite — les chevauchements de FAMILLE relèvent de
        # duplicate_check (verdict sémantique), pas d'ici.
        composants["mission_conflict"] = composant_gate(
            "PASS", "MISSION_CONFLICT au démarrage, résolu par ANGLE_CHANGE_ACCEPTED "
                    "(nouvelle question active)")
    else:
        composants["mission_conflict"] = composant_gate(
            "REJECTED", "MISSION_CONFLICT non résolu : la question de la mission "
                        "enfreint une interdiction de la mission elle-même ("
                        + "; ".join(c["expression"] for c in conflits)
                        + ") et aucune question active n'a été acceptée")

    # 2. Modèle canonique : fail-closed au démarrage — un modèle resté
    # invalide (dégradé autorisé) ne peut porter une pièce que sous réserve.
    invalide = etat.get("modele_invalide")
    if invalide and not invalide.get("degrade_autorise"):
        composants["canonical_model"] = composant_gate(
            "HOLD", "CANONICAL_MODEL_INVALID : " + invalide.get("defauts", "?"))
    else:
        detail = "modèle canonique valide (source : " + modele.get("source", "?") + ")"
        if invalide:
            detail += " — dégradé nettoyé autorisé par la config"
        composants["canonical_model"] = composant_gate("PASS", detail)

    # 3. Question active : la session doit avoir une question de référence.
    # Après MISSION_CONFLICT, seule une nouvelle question acceptée (angle)
    # fait foi — la question initiale reste conservée pour historique.
    if question_active:
        if normaliser(question_active) == normaliser(question_initiale):
            detail = "question active = question exacte de la mission (pas de changement d'angle)"
        else:
            detail = ("angle accepté (ANGLE_CHANGE_ACCEPTED) — la question initiale "
                      "reste conservée pour historique")
        composants["active_question"] = composant_gate("PASS", detail)
    else:
        composants["active_question"] = composant_gate(
            "HOLD", "aucune question active — la rédaction n'est pas autorisée "
                    "tant qu'une question n'a pas été sélectionnée")

    # 4. Dérive éditoriale : mesurée contre la question ACTIVE (le garde par
    # contribution prend la question active pour référence depuis le 16/11).
    niveau = arbitrage.get("niveau_derive", "DRIFT_NONE")
    if niveau == "DRIFT_CRITICAL":
        composants["drift"] = composant_gate(
            "REJECTED", "DRIFT_CRITICAL — la question effectivement traitée n'est "
                        "plus celle de la session")
    elif niveau == "DRIFT_MAJOR":
        composants["drift"] = composant_gate(
            "HOLD", "DRIFT_MAJOR — écart marqué à la question active")
    else:
        composants["drift"] = composant_gate("PASS", f"dérive {niveau}")

    # 5. Anti-doublon SÉMANTIQUE (16/11/2026, req. 3-4) : verdict structuré
    # ANGLE_UNIQUE/OVERLAP/DUPLICATE/UNCERTAIN sur ce que la pièce vise
    # réellement — la requête SEO DÉCLARÉE PAR LA PIÈCE (requete_seo_finale)
    # et la question active. L'arbitre finaliseur peut trancher
    # sémantiquement (etat["duplicate_angle_status"]) ; sinon verdict
    # déterministe (pire des deux). DUPLICATE interdit LIVRABLE_OK ;
    # OVERLAP/UNCERTAIN → HOLD minimum.
    verdict_dup = etat.get("duplicate_angle_status")
    defauts_dup = []
    if verdict_dup not in VERDICTS_ANGLE:
        verdict_dup = ANGLE_UNIQUE
        for candidat in (question_active, etat.get("requete_seo_finale")):
            if not candidat:
                continue
            if candidat == question_active \
                    and normaliser(question_active) == normaliser(question_initiale):
                continue  # pas de changement d'angle : la question initiale n'est pas un doublon d'elle-même
            controle_angle = anti_doublon_angle(modele, candidat)
            verdict_dup = _pire_verdict(verdict_dup, controle_angle["verdict"])
            for d in controle_angle["defauts"]:
                if d["code"] not in {x["code"] for x in defauts_dup}:
                    defauts_dup.append(d)
    if (etat.get("config") or {}).get("forum", {}).get("outils_experimentaux"):
        # Correctif 21/11 (mission 020, 3e artefact de config de ce type
        # après factual_validation) : l'anti-doublon de PAGE est un garde
        # éditorial Relaiflow — en session scientifique du laboratoire, il
        # n'y a pas de page à publier ; un angle reformulant la question en
        # séance y déclenchait un REJECTED sans objet.
        composants["duplicate_check"] = composant_gate(
            "PASS", "mode laboratoire : pas de page à publier — l'anti-doublon "
                    "éditorial ne s'applique pas aux sessions scientifiques")
    elif verdict_dup == ANGLE_DUPLICATE:
        composants["duplicate_check"] = composant_gate(
            "REJECTED", etat.get("duplicate_angle_raison")
            or "; ".join(d["detail"] for d in defauts_dup) or "angle en doublon")
    elif verdict_dup == ANGLE_OVERLAP:
        composants["duplicate_check"] = composant_gate(
            "HOLD", "chevauchement sémantique important avec une interdiction ou "
                    "une page publiée — arbitre requis avant publication")
    elif verdict_dup == ANGLE_UNCERTAIN:
        composants["duplicate_check"] = composant_gate(
            "HOLD", "chevauchement lexical partiel non tranché — arbitre requis")
    else:
        composants["duplicate_check"] = composant_gate(
            "PASS", "angle et requête SEO hors interdictions et sans doublon "
                    "de page publiée")

    # 6. Demande SEO : champ structuré seo_demand_status, consommé par le
    # gate. UNVERIFIED (défaut) → HOLD ; WRONG_PERSONA → REJECTED ; seul
    # VALIDATED (ou PLAUSIBLE si le seuil de la mission l'autorise) passe.
    if not mission_seo(modele):
        composants["seo_demand"] = composant_gate("PASS", "mission sans exigence SEO")
    else:
        seo_status = etat.get("seo_demand_status") or SEO_UNVERIFIED
        seuil = gate_config.get("seo_requis", SEO_VALIDATED)
        if seo_status == SEO_VALIDATED:
            composants["seo_demand"] = composant_gate("PASS", "requête SEO VALIDATED")
        elif seo_status == SEO_PLAUSIBLE:
            if seuil == SEO_PLAUSIBLE:
                composants["seo_demand"] = composant_gate(
                    "PASS", "requête SEO PLAUSIBLE — seuil de la mission atteint")
            else:
                composants["seo_demand"] = composant_gate(
                    "HOLD", "requête SEO PLAUSIBLE mais le seuil exigé est VALIDATED")
        elif seo_status == SEO_WRONG_PERSONA:
            composants["seo_demand"] = composant_gate(
                "REJECTED", "requête SEO WRONG_PERSONA — la pièce ne vise pas le bon public")
        else:
            composants["seo_demand"] = composant_gate(
                "HOLD", "requête SEO non validée (UNVERIFIED) — validation de la "
                        "requête exigée avant publication")
    # 16/11/2026 (req. 4) : une demande SEO réelle peut porter sur une famille
    # déjà consommée — VALIDATED ne dit RIEN de la disponibilité de l'angle.
    # SEO VALIDATED n'annule jamais ANGLE_DUPLICATE/OVERLAP.
    if verdict_dup in (ANGLE_DUPLICATE, ANGLE_OVERLAP) \
            and composants["seo_demand"]["statut"] == "PASS":
        composants["seo_demand"]["detail"] += (
            " — demande SEO réelle mais déjà couverte (page publiée ou famille "
            "consommée) : améliorer la page existante plutôt que créer une page "
            "concurrente ; SEO VALIDATED n'annule jamais ANGLE_DUPLICATE")

    # 7. Validation factuelle : verdict final de la revue croisée. Seul un
    # verdict final SUPPORTE explicite passe — un verdict promis
    # (« je pourrai rendre… ») ne compte pas (16/11/2026).
    #
    # ⚠ Correctif mission 015 §4.2 — DÉFAUT DE NIVEAU, pas de configuration :
    # `verdicts_verificateur` lit un vocabulaire ÉDITORIAL (SUPPORTE /
    # NE_SUPPORTE_PAS), conçu pour la revue croisée d'une PIÈCE Relaiflow
    # (« les affirmations de la pièce sont-elles appuyées ? »). Appliqué tel
    # quel à une session SCIENTIFIQUE, il exigeait un verdict positif là où
    # la conclusion légitime peut être une réfutation ou une non-conclusion :
    # les sessions 014g/014h/014i ont toutes affiché « pas de verdict factuel
    # final rendu (SUPPORTE attendu) » en HOLD structurel, alors qu'aucune
    # pièce n'existait et que la question portait sur une possible
    # réfutation. En mode scientifique (la mission déclare ses propositions),
    # le composant devient « une décision a-t-elle été rendue ? » — jamais
    # « est-elle positive ? ». Le vocabulaire éditorial reste inchangé pour
    # Relaiflow : NE_SUPPORTE_PAS y signale de vraies affirmations non
    # appuyées dans la pièce et doit continuer de bloquer.
    propositions_mission = [str(p).upper()
                            for p in (gate_config.get("propositions") or [])]
    mode_scientifique = bool(propositions_mission)
    extraction = extraire_decisions_scientifiques(contributions or [],
                                                  propositions_mission)
    decisions = extraction["decisions"]
    verdict = verdicts_verificateur(contributions or [])["final"]
    if mode_scientifique:
        manquantes_dec = [p for p in propositions_mission if p not in decisions]
        if not manquantes_dec:
            resume = ", ".join(f"{p}={decisions[p]['verdict']}"
                               for p in propositions_mission)
            composants["factual_validation"] = composant_gate(
                "PASS", "décision scientifique rendue pour chaque proposition "
                        f"({resume}) — le gate constate qu'une décision est "
                        "rendue et justifiée, il ne juge pas son signe")
        else:
            composants["factual_validation"] = composant_gate(
                "HOLD", "aucune décision rendue pour : "
                        + ", ".join(manquantes_dec)
                        + " — format attendu « DECISION P<n> : "
                        + "|".join(DECISIONS_SCIENTIFIQUES) + " — justification »")
    elif (etat.get("config") or {}).get("forum", {}).get("outils_experimentaux"):
        # Correctif 20/11 (après 017-SC et 018, 2e occurrence) : les missions
        # du laboratoire SANS propositions déclarées sont des cycles de
        # production de preuves — aucun verdict éditorial « SUPPORTE » n'y a
        # de sens. Sans ce mode, factual_validation HOLDait structurellement
        # chaque cycle expérimental (« pas de verdict factuel final rendu »)
        # alors que le livrable (preuves produites et relues) existait.
        # Relaiflow (outils_experimentaux absent) garde le mode éditorial.
        composants["factual_validation"] = composant_gate(
            "PASS", "mode laboratoire : le livrable est l'ensemble des "
                    "preuves produites et relues pendant la session — aucun "
                    "verdict éditorial SUPPORTE n'est attendu")
    elif verdict == "SUPPORTE":
        composants["factual_validation"] = composant_gate(
            "PASS", "revue croisée : verdict final SUPPORTE")
    elif verdict == "NE_SUPPORTE_PAS":
        composants["factual_validation"] = composant_gate(
            "HOLD", "revue croisée : NE_SUPPORTE_PAS — affirmations non appuyées "
                    "restant dans la pièce")
    else:
        composants["factual_validation"] = composant_gate(
            "HOLD", "pas de verdict factuel final rendu (SUPPORTE attendu) — "
                    "la revue croisée n'a pas conclu")

    # 7bis. Décision scientifique par proposition (§4.1/§4.2) : les cinq
    # propositions de la question ne reçoivent PAS automatiquement le même
    # statut. Une proposition peut être SOUTENUE pendant qu'une autre est
    # NON_TESTEE — c'est le but. Le composant n'existe qu'en mode
    # scientifique (mission déclarant ses propositions).
    if mode_scientifique:
        manquantes_dec = [p for p in propositions_mission if p not in decisions]
        if manquantes_dec:
            composants["decision_scientifique"] = composant_gate(
                "HOLD", f"{len(manquantes_dec)}/{len(propositions_mission)} "
                        "proposition(s) sans décision : " + ", ".join(manquantes_dec))
        else:
            verdicts = {decisions[p]["verdict"] for p in propositions_mission}
            composants["decision_scientifique"] = composant_gate(
                "PASS", "décisions rendues : "
                        + ", ".join(f"{p}={decisions[p]['verdict']}"
                                    for p in propositions_mission)
                        + (" — un résultat négatif ou indéterminé est une "
                           "décision recevable"
                           if verdicts - {"SOUTENUE"} else ""))

    # 7ter. Couverture des preuves (§3.2) : refuser une conclusion rendue en
    # ignorant une expérience valide disponible, et signaler toute
    # affirmation de statut que le registre contredit. La LECTURE est
    # prouvée par les événements de relecture, pas par la citation d'un
    # identifiant dans le texte.
    couv = etat.get("couverture_preuves")
    if couv:
        # Mission 017 : (1) dispense explicite → sans objet ; (2) périmètre
        # indéterminé ou tronqué → HOLD (jamais PASS à vide) ; (3) couverture
        # exigée PAR PROPOSITION RENDUE, en respectant la PORTÉE des
        # exclusions (une expérience écartée pour P5 reste requise pour P1).
        if couv.get("requise") is False:
            composants["couverture_preuves"] = composant_gate(
                "N_A", "sans objet — la mission dispense explicitement de "
                       "toute exigence de preuve expérimentale")
        elif not couv.get("exhaustive", True):
            composants["couverture_preuves"] = composant_gate(
                "HOLD", "périmètre de preuves TRONQUÉ (limite d'inventaire "
                        "atteinte) — la couverture ne peut pas être attestée")
        elif couv.get("valides_total", 0) == 0:
            composants["couverture_preuves"] = composant_gate(
                "HOLD", "périmètre de preuves indéterminé : aucune expérience "
                        "valide dans le registre pour cette question — la "
                        "couverture ne peut pas être attestée")
        elif couv.get("statuts_perimes"):
            composants["couverture_preuves"] = composant_gate(
                "REJECTED", "statut d'expérience contredit par le registre : "
                + "; ".join(f"exp {s['experience_id']} déclarée invalide alors "
                            f"que le registre dit {s['statut_registre']}"
                            for s in couv["statuts_perimes"][:3]))
        elif couv.get("statuts_ambigus"):
            # Correctif 015-B : une ambiguïté de rattachement n'est PAS une
            # contradiction établie — signalée en HOLD, jamais transmise
            # comme un fait confirmé à la synthèse de réconciliation.
            composants["couverture_preuves"] = composant_gate(
                "HOLD", "attribution de statut ambiguë (non confirmée) : "
                + "; ".join(f"« {s['extrait'][:90]} » ({s['agent']})"
                            for s in couv["statuts_ambigus"][:3]))
        else:
            rendues = sorted(decisions)
            valides_c = [int(e) for e in couv.get("valides") or []]
            couvertes_c = set(couv.get("couvertes") or [])
            partielles_c = {e["experience_id"] for e in couv.get("partielles") or []}
            violations = []
            for pid in rendues:
                manquantes_p, partielles_p = [], []
                for eid in valides_c:
                    if eid in couvertes_c:
                        continue
                    e = next((x for x in couv.get("ecartees") or []
                              if x["experience_id"] == eid), None)
                    if e and (e.get("portee") is None or pid in e["portee"]):
                        continue  # écartée pour CETTE proposition
                    (partielles_p if eid in partielles_c
                     else manquantes_p).append(eid)
                if manquantes_p or partielles_p:
                    violations.append((pid, manquantes_p, partielles_p))
            if violations and decisions:
                detail = "; ".join(
                    f"{pid} : manquantes {manquantes_p or '—'}, partielles "
                    f"{partielles_p or '—'}"
                    for pid, manquantes_p, partielles_p in violations)
                composants["couverture_preuves"] = composant_gate(
                    "REJECTED", "décision rendue sur couverture incomplète — "
                    + detail
                    + " (preuve requise : " + "+".join(couv.get("preuve_requise") or [])
                    + ") — appeler inventaire_experiences puis lire_resultats, "
                      "ou écarter explicitement avec un motif et sa portée")
            else:
                detail = (f"{len(couv.get('couvertes') or [])}/{couv.get('valides_total')} "
                          f"expérience(s) valide(s) relue(s) "
                          f"(preuve requise : {'+'.join(couv.get('preuve_requise') or [])})")
                if couv.get("partielles"):
                    detail += (" — partiellement lues (types manquants) : "
                               + ", ".join(f"{e['experience_id']}"
                                           for e in couv["partielles"]))
                if couv.get("manquantes"):
                    detail += (" — non relues ni écartées : "
                               + ", ".join(str(e) for e in couv["manquantes"]))
                if couv.get("ecartees"):
                    detail += (" — écartées avec motif : "
                               + ", ".join(f"{e['experience_id']}"
                                           + (f"({','.join(e.get('portee') or [])})"
                                              if e.get("portee") else "")
                                           for e in couv["ecartees"]))
                statut = "HOLD" if (couv.get("manquantes") or couv.get("partielles")) \
                    and not decisions else "PASS"
                composants["couverture_preuves"] = composant_gate(statut, detail)

    # 8. Validation des inférences : chaque inférence non résolue porte un
    # impact structuré ; l'agrégation suit BLOCAGE_IMPACT.
    bloquantes = _inferences_bloquantes(arbitrage, etat.get("registre_inferences", []))
    impacts = {}
    for inf in bloquantes:
        impacts.setdefault(inf.get("impact", "OPERATIONAL"), []).append(inf["id"])
    if any(i in ("LEGAL_REGULATORY", "STRUCTURAL") for i in impacts):
        pire = next(i for i in ("LEGAL_REGULATORY", "STRUCTURAL") if i in impacts)
        composants["inference_validation"] = composant_gate(
            "REJECTED", f"inférence non résolue d'impact {pire} : "
                        + ", ".join(impacts[pire]))
    elif "PRODUCT" in impacts:
        composants["inference_validation"] = composant_gate(
            "REJECTED", "inférence non résolue sur le produit : " + ", ".join(impacts["PRODUCT"]))
    elif "OPERATIONAL" in impacts:
        composants["inference_validation"] = composant_gate(
            "HOLD", "inférence(s) opérationnelle(s) non résolue(s) : "
                    + ", ".join(impacts["OPERATIONAL"]))
    elif "EDITORIAL_MINOR" in impacts:
        if gate_config.get("editorial_minor_ok", True):
            composants["inference_validation"] = composant_gate(
                "PASS", "inférences EDITORIAL_MINOR non résolues — autorisées par "
                        "la configuration")
        else:
            composants["inference_validation"] = composant_gate(
                "HOLD", "inférences EDITORIAL_MINOR non résolues — la configuration "
                        "les bloque")
    elif "RESEARCH_LIMITATION" in impacts:
        # 16/11/2026 (req. 6) : « les sources consultées ne permettent pas
        # d'établir… » est une limite de recherche HONNÊTE, non bloquante —
        # elle dit l'absence de preuve, pas l'absence de règle.
        composants["inference_validation"] = composant_gate(
            "PASS", "inférence(s) en limite de recherche (formulation honnête : "
                    "les sources consultées ne permettent pas d'établir…) — "
                    "non bloquante")
    else:
        composants["inference_validation"] = composant_gate(
            "PASS", "aucune inférence non résolue")

    # 9. Format du livrable : le contrôle mécanique DEBUT/FIN PIECE.
    if not controle:
        composants["final_format"] = composant_gate(
            "PASS", "mission sans livrable formel (pas de marqueurs DEBUT/FIN PIECE)")
    elif controle.get("statut") == "LIVRABLE_OK":
        composants["final_format"] = composant_gate("PASS", "pièce formellement valide")
    elif controle.get("statut") == "DELIVERABLE_INVALID":
        composants["final_format"] = composant_gate(
            "HOLD", "pièce mal formée après ré-assemblage : "
                    + "; ".join(d["code"] for d in controle.get("defauts", [])))
    else:
        composants["final_format"] = composant_gate(
            "REJECTED", "aucune pièce produite (LIVRABLE_ABSENT)")

    # 10. Alignement question active ↔ livrable final (16/11/2026, req. 5) :
    # la pièce doit traiter la DERNIÈRE question active (titre, requête SEO
    # déclarée, sujet du corps). L'arbitre peut trancher (alignment_status) ;
    # sinon calcul déterministe. MISALIGNED → jamais LIVRABLE_OK.
    if not controle:
        composants["active_question_alignment"] = composant_gate(
            "PASS", "mission sans livrable formel — rien à aligner")
    elif controle.get("piece"):
        statut_align = etat.get("alignment_status")
        if statut_align not in STATUTS_ALIGNEMENT:
            statut_align = alignement_question_piece(
                question_active or question_initiale, controle.get("piece"), modele)
        if statut_align == ALIGN_NA:
            composants["active_question_alignment"] = composant_gate(
                "N_A", "méta-question de désignation — la pièce EST la "
                       "proposition : alignement sans objet")
        elif statut_align == ALIGN_MISALIGNED:
            composants["active_question_alignment"] = composant_gate(
                "REJECTED", "MISALIGNED — la pièce finale ne traite pas la "
                            "dernière question active de la session")
        elif statut_align == ALIGN_PARTIAL:
            composants["active_question_alignment"] = composant_gate(
                "HOLD", "PARTIAL — la pièce ne traite qu'une partie du sujet "
                        "de la question active")
        else:
            composants["active_question_alignment"] = composant_gate(
                "PASS", "ALIGNED — la pièce traite la dernière question active")
    else:
        composants["active_question_alignment"] = composant_gate(
            "HOLD", "pièce non fournie à l'état — comparaison d'alignement "
                    "impossible")

    # 11. Anti-fabrication (18/11/2026, re-ancré le 19/11/2026) : une
    # hypothèse présentée comme confirmée/réfutée/démontrée doit correspondre
    # à une expérience EXPERIMENT_VALID dans le registre (vérifiée
    # mécaniquement contre son contrat — phases, paramètres, témoins,
    # métriques), et non plus à une simple « réussie » (succes=1 ne
    # signifiait que « le script est sorti avec le code 0 », cf. diagnostic
    # Étape A défauts 63/67) — sinon REJECTED, pas une nuance. Scopé aux thèmes avec
    # outils_experimentaux : ailleurs (Relaiflow etc.), « hypothèse »/« id »
    # n'a pas ce sens et le registre n'existe pas — ne pas risquer un
    # REJECTED sur une prose métier sans rapport.
    if (etat.get("config") or {}).get("forum", {}).get("outils_experimentaux"):
        claims_violations = verifier_claims_experimentales(
            contributions, etat.get("hypotheses_avec_experience_valide", set()),
            etat.get("experiences_valides", set()),
            etat.get("versions_evaluees", set()))
        if claims_violations:
            def _libelle(v):
                if "hypothese_id" in v:
                    return (f"hypothèse {v['hypothese_id']} présentée comme "
                            f"confirmée/réfutée par {v['agent']} sans expérience "
                            f"VALIDÉE enregistrée")
                return (f"expérience {v['experience_id']} citée par {v['agent']} "
                        f"comme montrant/prouvant un résultat sans être "
                        f"EXPERIMENT_VALID enregistrée")
            detail = "; ".join(_libelle(v) for v in claims_violations)
            composants["claims_experimentales"] = composant_gate("REJECTED", detail)
        else:
            composants["claims_experimentales"] = composant_gate(
                "PASS", "aucune hypothèse présentée comme confirmée/réfutée ni "
                        "expérience citée comme probante sans expérience VALIDÉE "
                        "correspondante dans le registre")

    statut, raisons = agreger_gate(composants)
    return {"composants": composants, "statut": statut, "raisons": raisons}


def agreger_gate(composants):
    """Agrégation mécanique des composants : REJECTED domine HOLD domine
    PASS. Renvoie (statut, raisons des composants bloquants)."""
    statut = GATE_OK
    for c in composants.values():
        if c["statut"] == "REJECTED":
            statut = GATE_REJECTED
            break
    if statut == GATE_OK:
        for c in composants.values():
            if c["statut"] == "HOLD":
                statut = GATE_HOLD
                break
    raisons = ([f"{cle} : {c['detail']}"
                for cle, c in composants.items()
                if c["statut"] not in ("PASS", "N_A")]
               if statut != GATE_OK else [])
    return statut, raisons


def lignes_gate(composants):
    """Rendu markdown de la section FINAL_GATE (une ligne par composant)."""
    lignes = []
    for cle, c in composants.items():
        lignes.append(f"- {cle}: {c['statut']} — {c['detail']}")
    return lignes


def statut_livrable_public(etat):
    """LE statut public du livrable (16/11/2026, req. 1) : celui du FINAL_GATE
    quand il existe — UNE seule vérité. Le statut mécanique du contrôle de
    marqueurs (LIVRABLE_OK = la pièce est bien formée) ne s'affiche jamais
    comme statut final quand le gate est calculé : il reste un détail du
    composant final_format."""
    gate = etat.get("gate_final") or {}
    if gate.get("statut"):
        return gate["statut"]
    controle = etat.get("controle_livrable") or {}
    return controle.get("statut")


# ------------------------------------------------------------- résumés (injection)


def resume_modele(modele, max_tokens=1200):
    """Résumé compact du modèle canonique injecté dans le prompt système de
    CHAQUE agent à CHAQUE tour (l'état vit dans etat — il échappe au
    fenêtrage de l'historique). Budget 1 token ≈ 4 caractères."""
    l = ["## Modèle canonique de la mission (imposé — ne pas modifier implicitement)"]
    # En construction dégradée, mission_question = la mission entière : ne pas
    # la réinjecter (la mission est déjà dans le prompt système, la doubler
    # exploserait le budget de contexte).
    if modele["mission_question"] and len(modele["mission_question"]) <= 400:
        l.append("**Question exacte** : " + modele["mission_question"])
    if modele["actors"]:
        l.append("**Acteurs** :")
        for a in modele["actors"]:
            l.append(f"- {a['nom']} — {a['definition'][:140]}")
    if modele["flow"]:
        l.append("**Flux** :")
        for e in modele["flow"]:
            etiquette = f" ({e['etiquette']})" if e["etiquette"] else ""
            l.append(f"- {e['de']} -> {e['vers']}{etiquette}")
    if modele["invariants"]:
        l.append("**Invariants** (en vigueur jusqu'à changement approuvé) :")
        for i in modele["invariants"]:
            l.append(f"- {i['id']}. {i['texte'][:200]}")
    if modele["structural_hypotheses"]:
        l.append("**Hypothèses structurantes** (réfutables, jamais des faits) :")
        for h in modele["structural_hypotheses"]:
            l.append(f"- {h['id']} : {h['texte'][:200]}")
    if modele["forbidden_ambiguities"]:
        l.append("**Vocabulaire imposé** (les termes bannis ne s'emploient jamais seuls) :")
        for terme, remp in modele["forbidden_ambiguities"].items():
            if remp:
                l.append(f"- « {terme} » → utiliser : " + ", ".join(remp))
    if modele["approved_model_changes"]:
        l.append("**Changements de modèle approuvés** (les analyses antérieures doivent être relues) :")
        for c in modele["approved_model_changes"][-3:]:
            l.append(f"- {c.get('nouveau', '')[:120]} (preuve : {c.get('preuve', '')[:100]})")
    texte = "\n".join(l)
    limite = max_tokens * 4
    if len(texte) <= limite:
        return texte
    lignes, gardees, cumul = texte.split("\n"), [], 0
    for ligne in lignes:
        if gardees and cumul + len(ligne) + 1 > limite:
            break
        gardees.append(ligne)
        cumul += len(ligne) + 1
    return "\n".join(gardees) + "\n[…modèle tronqué au budget de contexte…]"


def resume_controles(journal, limite=5):
    """Derniers verdicts du Model Guardian (injection compacte dans le prompt
    système) — les agents voient ce que le garde a relevé, même si le
    feedback du fil est sorti de la fenêtre glissante."""
    if not journal:
        return ""
    lignes = ["## Derniers contrôles du Model Guardian"]
    for e in journal[-limite:]:
        statut = e["verdict"]
        detail = ""
        if e.get("violations"):
            detail = e["violations"][0]["detail"][:160]
        elif e.get("pivots"):
            detail = e["pivots"][0]["detail"][:160]
        elif e.get("escalations"):
            detail = e["escalations"][0]["detail"][:160]
        elif e.get("avertissements"):
            detail = e["avertissements"][0]["detail"][:160]
        lignes.append(f"- [{statut}] {e['agent']} (tour {e['tour']})" +
                      (f" — {detail}" if detail else ""))
    return "\n".join(lignes)
