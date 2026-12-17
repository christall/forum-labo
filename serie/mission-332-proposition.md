# Mission 332 — Q4 : bras après-A graine 0 (phase A au tour 1, phase B au tour 2, cle_etat q4-a-g0) — opérateur, suite directe de la 331

## MODÈLE CANONIQUE DE LA MISSION

### Acteurs

- **Documentaliste** : vérifie les retours d'outils (lire_resultats, quota) ; publie les deux empreintes SHA-256 côte à côte en fin de session.
- **Concepteur** : soumet la phase A au tour 1 puis la phase B au tour 2 via soumettre_developpement (hypothese_id=533, cle_etat « q4-a-g0 »).
- **Critique** : vérifie chaque retour contre I2-I3 (état vierge, canal unique, empreintes, courbe) sans bloquer les soumissions.

### Question exacte

> Q4 — produire le bras après-A graine 0 : phase A (entraîner A 1500 pas, écrire checkpoint + SHA-256 dans etat/) au tour 1, phase B (recharger, vérifier le SHA-256, entraîner B 400 pas) au tour 2, cle_etat q4-a-g0.

### Invariants

I1. CONTINUITÉ — NE PAS REDÉBATTRE. Pilote VALID (exp. 389, EXPERIMENT_VALID), seuil P1 consigné = 0.597677 (loss cible au pas 200, jeu de test fixe 400, positions cibles valides). Cette mission EXÉCUTE les deux phases du bras après-A graine 0 et RIEN d'autre. L'analyse de 388/389 est CLOSE. Quota de cette session : 2 soumissions, pas une de plus — les deux sont planifiées ci-dessous.

I2. PHASE A — TOUR 1, soumission 1/2 (soumettre_developpement, hypothese_id=533, cle_etat « q4-a-g0 ») : contrat 10 points, phase unique « phase_A ». Le code : (1) vérifie que etat/ est VIDE au départ (s'il contient déjà un fichier, le script s'arrête et le signale) ; (2) entraîne le modèle — MÊME architecture que 389 (16 tenseurs nus nommés tok_emb, pos_emb, ln1_g, ln1_b, Wq, Wk, Wv, Wo, W1, b1, W2, b2, ln2_g, ln2_b, W_out, b_out, mis à jour par `nom -= LR * nom.grad` sous torch.no_grad(), ces MÊMES noms dans poids_concernes) — sur A = Dyck n_paires=8, 1500 pas, loss cible = positions cibles valides seulement ; (3) écrit etat/checkpoint.npz = les 16 tenseurs via np.savez dans un ORDRE FIXE déclaré dans le contrat, et etat/sha256-checkpoint.txt = SHA-256 de checkpoint.npz (chemins littéraux « etat/… ») ; (4) metrics.json : {"seed", "phase", "pas_total", "sha256_checkpoint"}. TRANSMETTRE le code de 389 dans le champ contexte (lire_resultats(389, voir_code=true)) : le dev-agent ne change QUE n_paires (16→8), le nombre de pas (400→1500) et ajoute l'écriture du checkpoint — jamais l'architecture ni le motif d'écriture.

I3. PHASE B — TOUR 2, soumission 2/2 (MÊME cle_etat « q4-a-g0 », hypothese_id=533) : contrat 10 points, phases « phase_chargement » puis « phase_B ». Le code : (1) lit UNIQUEMENT etat/checkpoint.npz et etat/sha256-checkpoint.txt ; (2) recrée les 16 noms et y copie les valeurs chargées ; (3) RECALCULE le SHA-256 de checkpoint.npz et publie {"sha256_consigne", "sha256_recalcule", "sha256_identique"} — si sha256_identique est faux, le script s'arrête (bras INVALIDE, jamais NÉGATIF PROPRE ni censure) ; (4) sinon entraîne B = Dyck n_paires=16, 400 pas, et publie la courbe complète {"seed", "pas", "loss_cible", "loss_0", "tokens_vus", "tokens_au_seuil"} : loss_0 = loss à zéro pas après chargement (MÊME grandeur que le seuil 0.597677), loss_cible évaluée toutes les 20 pas sur le jeu de test FIXE (TEST_SEED=1234, 400 exemples), seuil_p1 passé en ARGUMENT = 0.597677 (le chemin tokens_au_seuil devient enfin exercé — c'est la première attestation réelle de ce mécanisme).

I4. PAS DE DÉLIBÉRATION. Tour 1 = soumission phase A (I2). Tour 2 = soumission phase B (I3). Tours 3-4 = consigner les deux retours et rendre la décision. Aucune autre soumission, aucun autre sujet. Toute contribution qui ne soumet pas (tours 1-2) ou ne consigne pas (tours 3-4) est une violation de cette mission. Un quota inutilisé en fin de session est une violation.

I5. DÉCISION (tour 4 au plus tard) : « DECISION P1 : NON_CONCLUANTE — bras après-A graine 0 acquis (empreintes publiées côte à côte), la paire P1 complète exige encore les bras depuis-zéro et après-A des graines 1-2 (missions suivantes), le verdict Q4 local reste réservé » — avec les deux empreintes SHA-256 publiées côte à côte. SOUTENUE/REFUTEE ne sont recevables que si les 3 graines appariées sont acquises, ce que le quota de cette session rend impossible : NON_CONCLUANTE est la décision attendue.

I6. RÉGIME ET PÉRIMÈTRE. Régime A. Aucune nouvelle hypothèse. Aucun marqueur de résultat sans fait du registre (le marqueur E389 VALID est posable). Graines 1-2, bras depuis-zéro graines 1-2, bras A′, paire P2 : hors périmètre (missions suivantes). Budget Q4 restant ≈ 13 $ sur 20.

### Hors périmètre

Les graines 1-2 ; le bras depuis-zéro des graines 1-2 ; le bras après-A′ ; la paire P2 (COPIE) ; Q1-Q3 ; recalibrer le banc ; rouvrir memoire-test ; toute nouvelle hypothèse.

### Ce que vous avez à faire

1. Tour 1 : soumettre la phase A (I2).
2. Tour 2 : soumettre la phase B (I3).
3. Tours 3-4 : consigner les deux retours (empreintes côte à côte, courbe B) et rendre la décision (I5).

### Contraintes

Quota : 2 soumissions (affiché par la session), corrections techniques 2. Contrat 10 points obligatoire à chaque soumission. Format marqué des affirmations uniquement pour des faits du registre. Régime A.
