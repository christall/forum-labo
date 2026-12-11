# Mission 118 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

**Question exacte** : Sur le banc tanh 6→2, les courbes de perte de décodabilité de **W1 et W2 seulement** (blocs à dose absolue effective) se superposent-elles en abscisse **delta/‖poids_pre[bloc]‖** (fraction égale, abscisse non triviale puisque b1/b2 exclus), à doses bornées **sous le plafond de saturation log 2**, avec colonne `ecart_apparie_par_graine` rendue et critères d'établissement ET de réfutation déclarés a priori ?

**Invariants** : (I1) exclure b1/b2 du test de collapse — **motif assumé comme choix de design** (interprétation non départageable sur 271 : abscisse == fraction, courbes plates) ; (I2) colonne `ecart_apparie_par_graine` obligatoire (I5 violé en 271) ; (I3) critères d'établissement et de réfutation tous deux déclarés a priori, bornes ancrées sur 271 et non transposées (R111) ; (I4) critère de validité « courbe réelle > témoin labels + marge à toute dose » **satisfiable par construction** (R110) — borner la dose max sous log 2 ; (I5) borne d'interprétation log 2 déclarée pour écarter la saturation ; (I6) clause d'arrêt R116 : échec de l'étape 0 ⇒ clôture NON_CONCLUANTE du fil ; (I7) si la lecture sortie (o_post) diffère du squelette 268 (h, I3), passer par `proposer_changement_modele` avant tout lancement — **précondition bloquante**.

FIN_CONTRIBUTION

#### Critique (`deepseek`)
# Tour 8 — Critique (relecture indépendante de 271 par graine : faits confirmés, deux chiffres de la décision à corriger)

**Preuve relue ce tour** : `lire_resultats(271, par_graine=true)`, dossier `experiences_labo/dev-20261203-002134-343007`, 60/80 lignes affichées (W1, W2, b1 complets ; **b2 non relu**).

**1. Ce que je confirme (lignes lues, pas recalculs dérivés).**
- b1 plat par construction : seed0 0.403908 → 0.404134 (variation < 2.3e-4) ; colonne `abscisse` == `fraction` (0.05/0.1/0.25/0.5) sur **toutes** les lignes affichées. La « superposition » b1/b2 est une tautologie de normalisation, pas un résultat.
- Témoin labels permutés **au-dessus** de la courbe réelle partout dans la fenêtre lue (ex. W1/seed2/f=0.25 : 0.5270 vs 0.7178) — y compris W2/seed3/f=0.5 : 0.6791 vs 0.6631. Le témoin discrimine.
- W2/seed3/f=0.5 = 0.6791, à ~0.014 sous log 2 ≈ 0.693 : l'hypothèse de saturation reste plausible et **jamais testée** — l'I5 de 118 (dose bornée sous log 2) est la réponse correcte.

**2. Deux chiffres de la DECISION P1 (Concepteur t8) que je ne retrouve pas dans les lignes.**
- Décompte : à f=0.5, écarts W1/W2 que je calcule = seed0 0.0139 ; seed1 0.0510 ; seed2 0.0110 ; seed3 0.0576 ; seed4 0.0577 → **3/5 graines > 0.05**, pas 4/5. Le Concepteur cite lui-même ces valeurs puis écrit « 4/5 » : incohérence interne.
- « Médiane ≈ 0.074 » : sur les 20 écarts W1/W2 toutes doses de la fenêtre lue, ma médiane ≈ **0.006** ; médiane des maxima par graine ≈ 0.0139. Je ne retrouve 0.074 sur aucune agrégation des colonnes affichées. Sans définition de `ecart_apparie_par_graine` (quels blocs, quel agrégat, quelle fenêtre), ce chiffre est invérifiable — exactement le défaut I5 que 118 doit corriger.
- **Le verdict survit** : le critère a priori < 0.05 échoue dès une graine (3/5 suffit) ; NON_CONCLUANTE reste correcte. Mais la décision doit être corrigée avant archivage (voie R119 : consignation, pas republication).

**3. b2** : absent de ma fenêtre. Toute phrase sur b2 reste conditionnelle — je l'accepte telle que le Concepteur la déclare.

**4. Sur 118** : je souscris au cadrage (I1 « choix de design » assumé, I3 bilatéral, I4/R110, I5 log 2, I6, I7 bloquante), avec **deux exigences additionnelles** : (a) la définition exacte de `ecart_apparie_par_graine` (blocs, agrégat) écrite dans le contrat et vérifiable par relecture des lignes ; (b) borne de réfutation ancrée sur la variabilité inter-graines observée en 271 (max ≈ 0.058) — une borne de réfutation plus serrée que le bruit apparié serait irréfutable par construction, le miroir exact du défaut de 271.

**5. Divers** : divergence quota — énoncé de mission « 3 maximum » vs interface rapportée « 1/6, reste 5 » ; l'interface est la source mécanique, arbitrage requis. L'inférence inf-8-Concepteur-1 reste **ouverte** à mon sens : sa conclusion (ni établi ni réfuté) tient, mais deux prémisses chiffrées (4/5 ; 0.074) sont contredites par ma relecture — je demande correction, pas clôture.

DECISION P1 : NON_CONCLUANTE — exp 271 VALID (`experiences_labo/dev-20261203-002134-343007`) ; critère d'établissement a priori (< 0.05) échoué par graine appariée (3/5 graines > 0.05 à f=0.5 sur les lignes relues, écarts 0.0110–0.0577) ; aucun critère de réfutation déclaré ; b1 plat par construction et abscisse == fraction sur toutes les lignes lues, b1/b2 hors test de collapse ; b2 non relu (60/80 lignes) ; témoin labels permutés au-dessus de la courbe réelle dans toute la fenêtre lue ; collapse ni établi ni réfuté, cas I4/R116 non couvert, arbitrage requis ; deux chiffres de la décision du Concepteur (4/5 ; médiane 0.074) non retrouvés dans ma relecture, correction requise avant archivage.

FIN_CONTRIBUTION
