"""_labo.py — protocole d'évidence du laboratoire, injecté par le bac à sable.

À utiliser dans le script d'expérience (import _labo) pour attester ce qui
s'est RÉELLEMENT passé à l'exécution : phases dans l'ordre, métriques et leur
moment, graines. Sans ces appels, verifier_experience ne peut pas valider la
structure de l'expérience (fail-closed) : un script qui n'atteste rien n'est
pas une expérience vérifiée. Écrit _labo_evidence.jsonl dans le répertoire
courant (une ligne JSON par événement, horodatée)."""
import json
import time


def _ecrire(entree):
    entree["t"] = time.time()
    with open("_labo_evidence.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entree, ensure_ascii=False) + "\n")


def phase(nom):
    """Déclare qu'une phase expérimentale commence MAINTENANT (ordre réel)."""
    _ecrire({"type": "phase", "nom": nom})


def metrique(nom, valeur):
    """Déclare la valeur d'une métrique au moment où elle est mesurée."""
    _ecrire({"type": "metrique", "nom": nom, "valeur": valeur})


def graine(valeur):
    """Déclare la graine aléatoire de l'exécution (comparabilité des témoins)."""
    _ecrire({"type": "graine", "valeur": valeur})


def parametre(nom, valeur):
    """Déclare la valeur effective d'un paramètre de l'exécution."""
    _ecrire({"type": "parametre", "nom": nom, "valeur": str(valeur)})


def serie(nom, valeurs, cibles=None):
    """Archive une SÉRIE de valeurs au moment où elle est produite (ex.
    prédictions par exemple : valeurs=y_pred, cibles=y_vrai). Écrit
    _labo_series.jsonl dans le répertoire courant — c'est le SEUL artefact
    qui permet de vérifier l'IDENTITÉ des prédictions par exemple : une MSE
    agrégée ne suffit jamais (I5 des missions). valeurs et cibles doivent
    être JSON-sérialisables (nombres ou listes de nombres)."""
    entree = {"type": "serie", "nom": nom, "valeurs": valeurs}
    if cibles is not None:
        entree["cibles"] = cibles
    entree["t"] = time.time()
    with open("_labo_series.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entree, ensure_ascii=False) + "\n")
