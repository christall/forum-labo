import sys
sys.path.insert(0, '.')
import time
import forum

etat = {'config': {'forum': {'outils_experimentaux': True, 'budget_dev_agent_usd': 0.5}}}
import dev_agents_opencode
etat['dev_agent'] = dev_agents_opencode.OpenCodeAdapter(provider='pollinations', modele='openai')
import registre
etat['registre_con'] = registre.connecter('registre.sqlite')
agent = {'nom': 'Experimentateur'}

instructions = """Ecris un script Python autonome (numpy UNIQUEMENT, aucune autre dependance externe) qui teste si une protection par importance de connexion preserve mieux une ancienne association qu'une reduction uniforme du taux d'apprentissage, QUAND les taches ancienne et nouvelle PARTAGENT des colonnes de poids (sinon la comparaison est vide de sens : verifie deja une fois, cause trouvee).

Specification exacte, a suivre a la lettre :
- Matrice de poids C, forme (2,4), initialisee a zero.
- Cues ANCIENS (phase 1) : e0=[1,0,0,0], e1=[0,1,0,0]. Cibles : e0->[.5,0], e1->[0,.5].
- Cues NOUVEAUX (phase 2), qui RECOUVRENT DELIBEREMENT les colonnes 0 et 1 pour creer une vraie interference possible : e2=[0.6,0,0.8,0], e3=[0,0.6,0,0.8]. Cibles : e2->[.5,0], e3->[0,.5] (memes cibles que les anciens correspondants).
- Phase 1 (500 pas, alterner e0/e1), regle delta eta=0.05 : C += eta * outer(cible - C@cue, cue).
- Apres phase 1 : calculer importance[i,j] = somme sur les 500 pas de gradient[i,j]**2, ou gradient = -2*outer(cible-C@cue, cue) (gradient de perte 0.5*||C@cue-cible||**2 par rapport a C ; mettre ce choix de signe en commentaire d'une ligne).
- masque_importance = 1 la ou importance <= mediane(importance (sur les 8 coefficients de C)), 0 ailleurs (poids proteges = 0 = geles). Si la mediane donne un masque tout a 1 ou tout a 0, l'ecrire quand meme tel quel dans le resultat (ne pas corriger artificiellement).
- Phase 2 (500 pas, alterner e2/e3), 3 conditions INDEPENDANTES, en repartant de l'etat EXACT de fin de phase 1 a chaque fois (sauvegarder une copie de C apres phase 1 avant de lancer les 3 conditions) :
  1. 'aucune_protection' : C += eta*outer(cible-C@cue,cue), aucun masque.
  2. 'protection_importance' : C += eta*outer(cible-C@cue,cue) * masque_importance (multiplication element par element par le masque -- les poids a 0 dans le masque ne sont JAMAIS mis a jour).
  3. 'reduction_uniforme' : C += (eta*0.5)*outer(cible-C@cue,cue), sur tous les poids, aucun masque.
- Apres phase 2 de CHAQUE condition : old_mse = moyenne concatenee de (C@e0-[.5,0])**2 et (C@e1-[0,.5])**2 ; new_mse = moyenne concatenee de (C@e2-[.5,0])**2 et (C@e3-[0,.5])**2.
- Ecrire 'resultats.json' dans le dossier courant (pas d'argument --out, pas d'argparse) : {"<condition>": {"old_mse": float, "new_mse": float}} pour les 3 conditions, plus "mediane_importance": float, plus "masque_importance": liste des 8 valeurs (0 ou 1) aplaties.
- print() le contenu de resultats.json a la fin.
- Un seul fichier .py. Pas de commentaire explicatif superflu (sauf la ligne sur le signe du gradient demandee ci-dessus). Code qui s'execute directement sans argument."""

print("=== Appel soumettre_developpement, essai 2 (cues qui se recouvrent) ===")
t0 = time.monotonic()
r = forum.executer_outil('soumettre_developpement', {
    'instructions': instructions,
    'hypothese_id': 7,
    'justification': 'Correction du defaut de conception de l essai 1 (cues orthogonaux rendaient old_mse trivialement invariant) : cues qui partagent des colonnes de poids, pour une vraie possibilite d interference.',
}, etat, agent, 1)
print(f"(duree: {time.monotonic()-t0:.1f}s)")
print(r)
