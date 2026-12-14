import numpy as np


CAPACITE = 12
K_PAS = 3
PAS_APPRENTISSAGE = 0.5
N_HYPERPARAMETRES_REGLES = 2
SEUIL_MSE = 100.0


def creer(dim_entree, dim_sortie):
    dim_entree = int(dim_entree)
    dim_sortie = int(dim_sortie)
    return {
        'dim_entree': dim_entree,
        'dim_sortie': dim_sortie,
        'capacite': CAPACITE,
        'clefs': np.zeros((CAPACITE, dim_entree), dtype=np.float64),
        'valeurs': np.zeros((CAPACITE, dim_sortie), dtype=np.float64),
        'occupe': np.zeros(CAPACITE, dtype=bool),
        'recence': np.zeros(CAPACITE, dtype=np.float64),
        'horloge': 0.0,
        'n_passes_ecriture': 0,
        'n_operations_ecriture': 0,
        'n_ecritures_cellules': 0,
        'n_hyperparametres_regles': N_HYPERPARAMETRES_REGLES,
    }


def _cle(entree):
    e = np.asarray(entree, dtype=np.float64)
    c = np.sign(e)
    c[c == 0.0] = 1.0
    return c


def _trouver_ou_allouer(proto, cle):
    capacite = proto['capacite']
    for i in range(capacite):
        if proto['occupe'][i] and np.array_equal(proto['clefs'][i], cle):
            return i
    for i in range(capacite):
        if not proto['occupe'][i]:
            proto['clefs'][i] = cle.copy()
            proto['valeurs'][i] = np.zeros(proto['dim_sortie'], dtype=np.float64)
            proto['occupe'][i] = True
            proto['recence'][i] = 0.0
            return i
    i = int(np.argmin(proto['recence']))
    proto['clefs'][i] = cle.copy()
    proto['valeurs'][i] = np.zeros(proto['dim_sortie'], dtype=np.float64)
    proto['occupe'][i] = True
    proto['recence'][i] = 0.0
    return i


def apprendre(proto, exemples, rng):
    for ex in exemples:
        entree = ex[0]
        cible = np.asarray(ex[1], dtype=np.float64)
        cle = _cle(entree)
        idx = _trouver_ou_allouer(proto, cle)
        v = proto['valeurs'][idx]
        for _ in range(K_PAS):
            v = v - PAS_APPRENTISSAGE * (2.0 * (v - cible))
            proto['n_passes_ecriture'] += 1
            proto['n_operations_ecriture'] += proto['dim_sortie']
        proto['valeurs'][idx] = v
        proto['n_ecritures_cellules'] += 1
        perte = float(np.mean((v - cible) ** 2))
        if not np.isfinite(perte) or perte > SEUIL_MSE:
            raise ValueError(
                "dépassement d'ordre de grandeur : MSE de reconstruction aberrante = {:.6g}".format(perte)
            )
        proto['horloge'] += 1.0
        proto['recence'][idx] = proto['horloge']
    return proto


def repondre(proto, entree):
    cle = _cle(entree)
    idxs = np.where(proto['occupe'])[0]
    if idxs.size == 0:
        return np.zeros(proto['dim_sortie'], dtype=np.float64)
    meilleur = -1
    meilleur_score = -1
    for i in idxs:
        score = int(np.sum(proto['clefs'][i] == cle))
        if score > meilleur_score:
            meilleur_score = score
            meilleur = int(i)
    return proto['valeurs'][meilleur].copy()


def _verifier(proto):
    for nom in ('n_passes_ecriture', 'n_operations_ecriture',
                'n_ecritures_cellules', 'n_hyperparametres_regles'):
        v = proto[nom]
        if not np.isfinite(float(v)) or float(v) < 0.0:
            raise ValueError(
                "dépassement d'ordre de grandeur : compteur aberrant {} = {}".format(nom, v)
            )
    if not np.all(np.isfinite(proto['valeurs'])):
        raise ValueError("dépassement d'ordre de grandeur : valeur de cellule non finie")


def etat_vers(proto):
    _verifier(proto)
    return {
        'clefs': proto['clefs'].copy(),
        'valeurs': proto['valeurs'].copy(),
        'occupe': proto['occupe'].copy(),
        'recence': proto['recence'].copy(),
        'horloge': np.asarray(proto['horloge'], dtype=np.float64),
        'dim_entree': np.asarray(proto['dim_entree'], dtype=np.int64),
        'dim_sortie': np.asarray(proto['dim_sortie'], dtype=np.int64),
        'capacite': np.asarray(proto['capacite'], dtype=np.int64),
        'n_passes_ecriture': np.asarray(proto['n_passes_ecriture'], dtype=np.int64),
        'n_operations_ecriture': np.asarray(proto['n_operations_ecriture'], dtype=np.int64),
        'n_ecritures_cellules': np.asarray(proto['n_ecritures_cellules'], dtype=np.int64),
        'n_hyperparametres_regles': np.asarray(proto['n_hyperparametres_regles'], dtype=np.int64),
    }


def etat_depuis(etat):
    return {
        'dim_entree': int(etat['dim_entree']),
        'dim_sortie': int(etat['dim_sortie']),
        'capacite': int(etat['capacite']),
        'clefs': np.asarray(etat['clefs'], dtype=np.float64),
        'valeurs': np.asarray(etat['valeurs'], dtype=np.float64),
        'occupe': np.asarray(etat['occupe'], dtype=bool),
        'recence': np.asarray(etat['recence'], dtype=np.float64),
        'horloge': float(etat['horloge']),
        'n_passes_ecriture': int(etat['n_passes_ecriture']),
        'n_operations_ecriture': int(etat['n_operations_ecriture']),
        'n_ecritures_cellules': int(etat['n_ecritures_cellules']),
        'n_hyperparametres_regles': int(etat['n_hyperparametres_regles']),
    }
