# Mission 134 — PROPOSITION DU LABO (validée mécaniquement, reprise de la pièce de la mission précédente)

## Proposition de mission suivante (134)
## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur un banc neuf, une clé de contrôle `contrat_present__<bras>` qui vaut `true` dans **tous** les bras — y compris un bras où le contrat sur disque a été délibérément altéré après écriture — sépare-t-elle encore les bras, ou est-elle un témoin non discriminant ? Peut-on, par l'outil du forum après exécution, distinguer « contrat présent » de « contrat conforme à ce qui a été écrit » ?

**Invariants**
- I1. ÉTAT = SOURCES VIVANTES ; ne pas reproposer le fil chemin/vérificateur.
- I2. NOUVEAUTÉ : 133 a montré que `contrat_present` est vrai dans les deux bras (fait consigné t8). 134 teste la **discrimination** de cette clé, pas l'audit d'écart (acquis) ni la persistance (prescrite).
- I3. Trois bras codés, tous argparse avec default : `conforme`, `renommee`, `altere` (contrat réécrit sur disque après écriture, avant la phase `audit`).
- I4. `contrat_present__<bras>` et `contrat_conforme__<bras>` évalués en phase distincte par relecture disque, jamais par la variable d'écriture (R144).
- I5. Métriques suffixées littérales (R141) ; `noms_absents_du_rendu` et `ecart_emission_liste__<bras>` conservés (R154) ; dénominateur exposant **défauts ET excès** (R151) : `n_declares`, `n_ecrits`.
- I6. Relecture forum des fichiers bruts + `voir_code=true` ; désaccord consigné, pas moyenné.
- I7. RÉFUTATION : si `contrat_present__altere=true` ET `contrat_conforme__altere=true`, c'est l'**instrument** qui est réfuté.
- Hors périmètre : audit rétrospectif large, réseau, réouverture 126→133.

**Ce que vous avez à faire** : écrire le banc à trois bras ; persister contrat puis artifacts ; altérer le contrat du bras `altere` avant audit ; publier `contrat_present__<bras>`, `contrat_conforme__<bras>`, `n_declares`, `n_ecrits` ; conclure selon I7 ; DECISION P1 sur sa propre ligne.
- Quota (ajout opérateur, contrainte mécanique de la série `max_soumissions_developpement: 6`) : au plus 6 soumissions de développement cette session.
