# Mission 333 — Q4 : bras après-A graine 0, CORRIGÉ (plan unique, dimensions nominales) — opérateur, suite directe de la 332

## MODÈLE CANONIQUE DE LA MISSION

### Acteurs

- **Documentaliste** : vérifie les retours d'outils (lire_resultats, quota) ; publie les empreintes SHA-256 côte à côte en fin de session.
- **Concepteur** : soumet la phase A au tour 1 puis la phase B au tour 2 via soumettre_developpement (hypothese_id=533, cle_etat « q4-a-g0 »).
- **Critique** : vérifie chaque retour contre I2-I4 (dimensions, plan unique, empreintes, formes des tenseurs) sans bloquer les soumissions.

### Question exacte

> Q4 — bras après-A graine 0, corrigé : phase A au tour 1 (entraîner A 1500 pas, checkpoint + SHA-256 dans etat/, contrat à plan unique), phase B au tour 2 (recharger, vérifier le SHA-256, entraîner B 400 pas), cle_etat q4-a-g0.

### Invariants

I1. CONTINUITÉ — NE PAS REDÉBATTRE. Pilote VALID (389, EXPERIMENT_VALID), seuil P1 consigné = 0,597677. La 390 est INVALID pour DEUX causes connues et corrigées ici : (a) contrat à témoins/valeurs contrastées incompatible avec le garde « état vierge » de cle_etat (chaque exécution secondaire partage le même etat/ et échoue) ; (b) architecture réécrite par le dev-agent (V=3 au lieu de 5). L'analyse de 388-390 est CLOSE. Cette mission EXÉCUTE les deux phases et RIEN d'autre.

I2. CONTRAINTES COMMUNES AUX DEUX SOUMISSIONS — dimensions NOMINALES du pilote 389, à écrire telles quelles dans les variables_controlees du contrat : V=5, D=192, MAXLEN=65, N_BLOCS=1, LR=0.08, BATCH=32 ; les 16 tenseurs nus exactement — tok_emb (5,192), pos_emb (65,192), ln1_g (192), ln1_b (192), Wq (192,192), Wk (192,192), Wv (192,192), Wo (192,192), W1 (192,512), b1 (512), W2 (512,192), b2 (192), ln2_g (192), ln2_b (192), W_out (192,5), b_out (5) — mis à jour par `nom -= LR * nom.grad` sous torch.no_grad(), ces MÊMES 16 noms dans poids_concernes ; jeu de test FIXE (TEST_SEED=1234, 400 exemples) ; loss cible = positions cibles valides SEULEMENT. AUCUN témoin, AUCUNE valeur contrastée : chaque contrat a UNE SEULE exécution (le plan = l'exécution principale seule) — obligatoire avec cle_etat (cf. 390 : toute exécution secondaire échoue sur le garde état-vierge).

I3. PHASE A — TOUR 1, soumission 1/2 (cle_etat « q4-a-g0 », hypothese_id=533) : phase unique « phase_A ». Le code : (1) vérifie que etat/ est VIDE (s'il contient déjà un fichier, le script s'arrête et le signale) ; (2) entraîne le modèle (dimensions et motif d'écriture de I2) sur A = Dyck n_paires=8, 1500 pas ; (3) écrit etat/checkpoint.npz = les 16 tenseurs via np.savez (clés = les 16 noms exacts, ordre déclaré dans le contrat) et etat/sha256-checkpoint.txt = SHA-256 de checkpoint.npz (chemins littéraux « etat/… ») ; (4) metrics.json : {"seed", "phase", "pas_total", "sha256_checkpoint"}. TRANSMETTRE le code de 389 dans le champ contexte (lire_resultats(389, voir_code=true)) avec la consigne : « conserver l'architecture et les dimensions EXACTES de ce code ; ne changer QUE n_paires (16→8), le nombre de pas (400→1500) et ajouter l'écriture du checkpoint ».

I4. PHASE B — TOUR 2, soumission 2/2 (MÊME cle_etat « q4-a-g0 », hypothese_id=533) : phases « phase_chargement » puis « phase_B ». Le code : (1) NE PAS vérifier que etat/ est vide (il contient le checkpoint — c'est normal et voulu) ; (2) lit UNIQUEMENT etat/checkpoint.npz et etat/sha256-checkpoint.txt ; (3) VÉRIFIE les formes des tenseurs chargés contre les formes nominales de I2 — si une forme diffère, arrêt propre (bras INVALIDE, jamais NÉGATIF PROPRE ni censure) ; (4) recrée les 16 noms et y copie les valeurs chargées ; (5) RECALCULE le SHA-256 de checkpoint.npz et publie {"sha256_consigne", "sha256_recalcule", "sha256_identique"} — si non identique, arrêt (bras INVALIDE) ; (6) sinon entraîne B = Dyck n_paires=16, 400 pas, et publie la courbe complète {"seed", "pas", "loss_cible", "loss_0", "tokens_vus", "tokens_au_seuil"} : loss_0 = loss à zéro pas après chargement (MÊME grandeur que le seuil 0,597677), loss_cible toutes les 20 pas sur le jeu de test FIXE, seuil_p1 passé en ARGUMENT = 0,597677 (première attestation réelle du chemin tokens_au_seuil).

I5. PAS DE DÉLIBÉRATION. Tour 1 = soumission phase A (I3). Tour 2 = soumission phase B (I4). Tours 3-4 = consigner les deux retours et rendre la décision. Aucune autre soumission, aucun autre sujet. Toute contribution qui ne soumet pas (tours 1-2) ou ne consigne pas (tours 3-4) est une violation. Un quota inutilisé en fin de session est une violation.

I6. DÉCISION (tour 4 au plus tard) : « DECISION P1 : NON_CONCLUANTE — bras après-A graine 0 acquis (empreintes publiées côte à côte), la paire P1 complète exige les graines 1-2 (missions suivantes), le verdict Q4 local reste réservé » — avec sha256_checkpoint (phase A), sha256_consigne et sha256_recalcule (phase B) publiés côte à côte, et la courbe B (loss_0, pas de franchissement du seuil). SOUTENUE/REFUTEE ne sont pas recevables cette session (une seule graine).

I7. RÉGIME ET PÉRIMÈTRE. Régime A. Aucune nouvelle hypothèse. Aucun marqueur de résultat sans fait du registre. Graines 1-2, bras depuis-zéro graines 1-2, bras A′, paire P2 : hors périmètre. Budget Q4 restant ≈ 12,6 $ sur 20.

### Hors périmètre

Les graines 1-2 ; le bras depuis-zéro des graines 1-2 ; le bras après-A′ ; la paire P2 (COPIE) ; Q1-Q3 ; recalibrer le banc ; rouvrir memoire-test ; toute nouvelle hypothèse.

### Ce que vous avez à faire

1. Tour 1 : soumettre la phase A corrigée (I2-I3).
2. Tour 2 : soumettre la phase B (I2, I4).
3. Tours 3-4 : consigner les deux retours (empreintes côte à côte, courbe B) et rendre la décision (I6).

### Contraintes

Quota : 2 soumissions (affiché par la session), corrections techniques 2. Contrat 10 points obligatoire à chaque soumission, plan unique (aucun témoin, aucune valeur contrastée). Format marqué des affirmations uniquement pour des faits du registre. Régime A.
