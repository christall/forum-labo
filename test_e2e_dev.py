import sys
sys.path.insert(0, '.')
import json
import time
import forum

etat = {'config': {'forum': {'outils_experimentaux': True, 'budget_dev_agent_usd': 0.5}}}
import dev_agents_opencode
etat['dev_agent'] = dev_agents_opencode.OpenCodeAdapter(provider='pollinations', modele='openai')
import registre
etat['registre_con'] = registre.connecter('registre.sqlite')
agent = {'nom': 'Experimentateur'}

instructions = """Ecris un script Python autonome (numpy UNIQUEMENT, aucune autre dependance externe) qui teste si une protection par importance de connexion preserve mieux une ancienne association qu'une reduction uniforme du taux d'apprentissage.

Specification exacte, a suivre a la lettre :
- Matrice de poids C, forme (2,4), initialisee a zero.
- Cues : e0=[1,0,0,0], e1=[0,1,0,0] (anciens), e2=[0,0,1,0], e3=[0,0,0,1] (nouveaux). Cibles : e0 et e2 -> [.5,0] ; e1 et e3 -> [0,.5].
- Phase 1 (500 pas) : alterner e0/e1, regle delta eta=0.05 : C += eta * outer(cible - C@cue, cue).
- Apres phase 1 : calculer importance[i,j] = somme sur les 500 pas de gradient[i,j]**2, ou gradient = -2*outer(cible-C@cue, cue) (gradient de la perte 0.5*||C@cue-cible||**2 par rapport a C ; declarer ce signe en commentaire).
- masque_importance = 1 la ou importance <= mediane(importance), 0 ailleurs (poids proteges = 0 = geles).
- Phase 2 (500 pas, alterner e2/e3), 3 conditions separees en reinitialisant C a l'etat fin-phase-1 a chaque fois :
  1. 'aucune_protection' : C += eta*outer(cible-C@cue,cue) sans masque.
  2. 'protection_importance' : C += eta*outer(cible-C@cue,cue) * masque_importance (mise a jour multipliee element par element par le masque).
  3. 'reduction_uniforme' : C += (eta*0.5)*outer(cible-C@cue,cue) sur tous les poids.
- Apres phase 2, pour chaque condition : old_mse = moyenne((C@e0-[.5,0])**2 concatene avec (C@e1-[0,.5])**2) ; new_mse = moyenne((C@e2-[.5,0])**2 concatene avec (C@e3-[0,.5])**2).
- Ecrire un fichier 'resultats.json' dans le dossier courant (pas d'argument --out, pas d'argparse) contenant {"condition": {"old_mse": ..., "new_mse": ...}} pour les 3 conditions, plus "mediane_importance": valeur.
- print() le contenu de resultats.json a la fin.
- Un seul fichier .py, pas de commentaire explicatif superflu, pas de main() guard necessaire si le code s'execute directement."""

print("=== Appel soumettre_developpement (OpenCode reel, pollinations) ===")
t0 = time.monotonic()
r = forum.executer_outil('soumettre_developpement', {
    'instructions': instructions,
    'hypothese_id': 6,
    'justification': 'Suite directe de mission006 : tester importance-par-connexion vs reduction uniforme, avec une tache auto-contenue au lieu des scripts banc/ existants (qui ne le permettent pas).',
}, etat, agent, 1)
print(f"(duree: {time.monotonic()-t0:.1f}s)")
print(r)
