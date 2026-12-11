# Mission 223 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (223)

### Question exacte

> Sur trois tâches A→B→C à pas SGD égaux entre bras, le rejeu contingent produit-il un compromis mesurable — rétention de A meilleure, gain d'acquisition sur C réduit — avec des écarts de signe homogène entre graines et une dispersion inter-graines sous 0,5 × leur magnitude ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, `inventaire_experiences`, et les enseignements injectés. Ne pas ré-établir l'état depuis zéro.

I2. NOVELTY-CHECK BORNÉ. Le SENS du compromis stabilité/plasticité est DÉJÀ ÉTABLI ([CLAIM_SUPPORTE] https://www.emergentmind.com/topics/stability-plasticity-trade-off : stabilité = rétention sur distributions antérieures, distincte de l'acquisition) : INTERDIT de proposer « le rejeu dégrade-t-il la plasticité ? ». La comparaison tampon équilibré/déséquilibré est DÉJÀ TRANCHÉE AU SENS et déjà proposée dans la littérature ([CLAIM_SUPPORTE] https://arxiv.org/pdf/2203.10317) : ne pas la reproposer. Ce qui est testé est la MESURABILITÉ CONJOINTE des deux dimensions dans la même exécution, sur notre montage P=17.

I3. VOCABULAIRE CONTRAINT. La quantité décisionnelle est un compromis **rétention de A / acquisition de C**. Le mot « plasticité » est INTERDIT dans le titre, la question et les conclusions : la MSE sur C mesure l'acquisition réalisée, pas la capacité à réapprendre.

I4. HYPOTHÈSE À CRÉER AVANT EXÉCUTION. Appeler `proposer_hypothese` — énoncé : « à pas SGD égaux sur A→B→C, le rejeu contingent abaisse la MSE de A après C et réduit le gain d'acquisition sur C, avec signe homogène entre graines » — puis rattacher le banc à cet identifiant. Sans hypothèse enregistrée, aucune exécution n'est recevable.

I5. CRITÈRE DE VALIDITÉ MÉCANIQUE SUR LA FORME DU FICHIER. Le fichier DOIT contenir, en clés NON suffixées par le nom du bras, une ligne par (graine × bras) : `mse_A_apres_A`, `mse_A_apres_C`, `mse_C_pas1`, `mse_C_final`, `n_pas_sgd_effectues`, `n_exemples_vus`, `n_exemples_reinjectes`. Si une clé manque, ou si une mesure n'existe qu'en clé suffixée par condition, le verdict est INVALIDE_METHODOLOGIQUEMENT. Fait établi sur 340 : `bras` décorative, MSE de rétention uniquement en colonnes suffixées, aucune mesure `mse_C_pas1`.

I6. MESURE D'ACQUISITION DÉFINIE SANS AMBIGUÏTÉ. `mse_C_pas1` est mesurée UNE SEULE FOIS, sur le réseau sorti de la phase B, AVANT tout pas sur C : cette valeur est donc IDENTIQUE entre bras à graine fixée (contrôle no-op : l'écart inter-bras de `mse_C_pas1` doit être exactement 0 sur 16/16 graines). Si ce contrôle échoue, le verdict est INVALIDE_METHODOLOGIQUEMENT.

I7. QUANTITÉS DÉCISIONNELLES, ORIENTÉES. Deux contrastes INTER-BRAS de quantités INTRA-BRAS, graines appariées, entre bras `rejeu` et bras `sans_rejeu` : d_ret = [mse_A_apres_C − mse_A_apres_A]_sans_rejeu − [idem]_rejeu (rétention gagnée) ; d_acq = [mse_C_pas1 − mse_C_final]_sans_rejeu − [idem]_rejeu (gain d'acquisition perdu). Un écart intra-bras seul n'est pas interprétable comme compromis.

I8. CONFONDANT DÉCLARÉ, PAS CACHÉ. Le rejeu change le NOMBRE D'EXEMPLES PAR PAS, pas le nombre de pas : le contraste est donc **à pas égaux, exemples vus différents**. Publier `n_exemples_vus` par bras et déclarer dans la conclusion que l'effet ne peut être attribué au seul mécanisme de rejeu sans un bras de contrôle à lot apparié (hors périmètre de cette mission).

I9. CRITÈRES ÉCRITS D'AVANCE. SOUTENUE si d_ret > 0 et d_acq > 0, IC bootstrap 95 % excluant zéro pour chacun, dispersion inter-graines ≤ 0,5 × la magnitude. RÉFUTÉE si les IC excluent zéro avec des signes opposés (aucun compromis). NON_CONCLUANTE si un critère de dispersion échoue — le fil « mesure conjointe rétention/acquisition sur P=17 » est alors DÉCLARÉ NON TRANCHABLE SUR P=17 et CLOS, sans quatrième passe (troisième mission sur ce fil : elle tranche ou elle clôt).

I10. GRAINE PUBLIÉE, APPARIÉE, ET `bras` RÉELLEMENT FILTRANT. `seed` non vide sur 100 % des enregistrements, graines identiques entre bras ; vérifier AVANT exécution qu'un filtre sur un bras ne rend QUE ce bras (leçon 340 : `bras` était une copie décorative).

I11. TROIS TÂCHES, PAS DEUX. Sur deux tâches, acquisition et rétention sont confondues. Une mesure à moment unique (`retention_pos3`-type) est INTERDITE comme mesure d'acquisition (leçon 213 : zéro par construction).

I12. PERTINENCE (I5), FORMULÉE SANS SURPROMESSE. Cette mission NE COMPOSE PAS deux mécanismes : elle établit un PRÉALABLE INSTRUMENTAL — rendre mesurable, dans la même exécution, la dimension d'acquisition sans laquelle la composition rejeu × importance paramétrique (295 VALID, non interprétable) restera indéchiffrable. Elle sert la finalité parce qu'elle crée la seconde dimension que toute composition au niveau 2 d'AMBITION.md devra lire, et qu'aucune expérience du registre ne mesure les deux dimensions ensemble.

I13. VALIDITÉ. Citer un résultat exige EXPERIMENT_VALID, le chemin `experiences_labo/...` et le SHA256 du manifeste ; un EXPERIMENT_VALID n'atteste que contrat↔code, ni l'activation du facteur, ni la lisibilité par l'axe d'enregistrement.

### Hors périmètre

Politique de tampon équilibré/déséquilibré (déjà tranchée au sens + 340) ; cinquième banc KV×rejeu ; réouverture du fil rejeu×SI (clos NON TRANCHABLE) ; séquences de 30+ tâches ; ré-exécution de 340 à graines nouvelles ; bras de contrôle à lot apparié (déclaré comme limite, pas exécuté) ; instrumentation pour elle-même.

### Ce que vous avez à faire

1. Lire les synthèses vivantes et l'inventaire (I1).
2. `proposer_hypothese` (I4) puis `decrire_experience` sur le banc visé — ne jamais supposer un paramètre depuis son nom.
3. Écrire et exécuter le banc trois tâches / deux bras `rejeu` / `sans_rejeu`, pas SGD égaux, graines 0..15 minimum, avec les clés non suffixées d'I5 et le contrôle no-op d'I6.
4. Publier d_ret et d_acq (I7) avec IC bootstrap, dispersion et `n_exemples_vus` par bras (I8), appliquer I9, rendre un verdict tranché, rapporter le chemin du dossier et le SHA256 du manifeste.

### Contraintes

Quota de développement : 1 soumission au maximum (0 correction technique attendue). Aucune nouvelle hypothèse au-delà de celle d'I4. Le rapport final contient le livrable complet et fermé ET la décision P1.
