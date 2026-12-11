# Mission 187 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

### MODÈLE CANONIQUE DE LA MISSION

### Question exacte

> À budget d'état scalaire total tenu constant, la part allouée au tampon de rejeu contingent (exemples de A réellement relus) change-t-elle la rétention de A après apprentissage de B, sur un petit banc apparié par graine, quand chaque composante du budget (k·d_in scalaires de tampon, |Ω| scalaires d'importance) est une grandeur réelle du réseau publiée ?

### Invariants

I1. ÉTAT = LES SOURCES VIVANTES. Lire d'abord `lire_archives` sur SYNTHESE-TECHNIQUE.md puis SYNTHESE-BANALISEE.md, puis `inventaire_experiences`. Ne pas ré-établir l'état depuis zéro ; ne contredire ces sources qu'avec un retour d'outil du jour.

I2. LE BRAS REJEU DOIT RELIRE DES EXEMPLES DE A, ET LE PROUVER DANS LE CODE. Publier `n_exemples_A_relus` par cellule et par graine : > 0 si le tampon est non vide, = 0 sinon. La métrique doit être **dérivée de l'objet effectivement itéré** dans la boucle d'acquisition B (R200), jamais écrite en dur. Un bras qui régularise vers `W_A` sans relire d'exemple (L2-SP, cf. expérience 322 : `tot_W1 += lam_rej*(W1-W1_A)`) NE PORTE PAS le rejeu et rend l'exécution EXPERIMENT_INVALID. Définition de référence : arXiv 2305.13622.

I3. IMPORTANCE À SIGNE ATTESTÉ, TERME DE PÉNALITÉ BORNÉ, VALEURS FINALES PUBLIÉES. Publier `omega_min` et `omega_max` **mesurés à la fin de l'acquisition B** (pas des maxima de trajectoire écrasés à chaque époque, comme dans 322) ; exiger `omega_min >= 0` composante par composante. Exiger en outre `lam_si > 0` vérifié dans le code exécuté : un Ω positif multiplié par un `lam_si` négatif reste répulsif. Toute violation rend l'exécution EXPERIMENT_INVALID.

I4. BUDGET D'ÉTAT SCALAIRE UNIQUE, DONT CHAQUE COMPOSANTE EST PUBLIÉE ET RÉELLE. `scalaires_tampon = k * d_in` (k = exemples stockés, `d_in` publiée) ; `scalaires_importance = |Ω|`, nombre de paramètres RÉELLEMENT couverts par Ω, avec la **liste des paramètres couverts** publiée. `n_params` total du réseau doit être publié : il vaut 161 sur l'architecture 8→16→1 de 322, donc une importance de pleine taille coûte 161 scalaires et le budget total doit être choisi en conséquence (ou l'importance déclarée partielle). Aucun scalaire de base, aucune constante forfaitaire : le « 17 » de 322 (`budget_etat_rejeu = 17 if rejeu == 1 else 0`) est un terme fantôme sans référent (R206). Publier `scalaires_tampon`, `scalaires_importance`, `budget_etat_total` par cellule ; le total doit être identique (±0) dans toutes les cellules de répartition. **Calibrage obligatoire** : la part tampon doit financer au moins 8 exemples de dimension `d_in` — une cellule finançant 0 ou 1 exemple ne teste pas la répartition et doit être remplacée.

I5. CELLULES ET TÉMOIN D'OUBLI NU. Au moins trois cellules de répartition à budget total constant, PLUS une cellule témoin `sans_mecanisme` (budget 0, aucun mécanisme) **sur la même architecture** (`d_in`, `n_hidden`, `n_out` et initialisation identiques), pour que la rétention soit comparée à l'oubli nu et non à un effet de budget total. 16 graines partagées entre toutes les cellules.

I6. RÉTENTION MESURÉE APRÈS UNE PHASE SANS MÉCANISME (R203). `old_mse` mesurée en trois moments étiquetés : (a) après A, (b) après B, (c) après une phase neutre de 100 pas sur B sans rejeu ni importance. Seul (c) soutient la conclusion ; (b) est publié pour comparaison. `new_mse` au moment (b) est publiée dans la même cellule (R208) : un `old_mse` élevé ne s'interprète jamais sans elle.

I7. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE, TROIS ISSUES DÉCLARÉES, MOYENNES ET IC PUBLIÉES. Sur `old_mse` au moment (c), apparié par graine, IC bootstrap 95 % : (i) **croissante** en la part de tampon (IC des extrêmes disjoints) ; (ii) **saturante** (rendement décroissant, cohérent avec MDPI 13/14/2257 qui documente un plateau pour le tampon seul) ; (iii) **plate ou non monotone**. Aucune de ces issues ne prédit la forme : les sources en main ne la tranchent pas, et le critère est déclaré comme critère de **clôture**, pas comme prédiction. **Obligation de publication** : les moyennes et les IC des quatre cellules doivent être publiés, faute de quoi « plate » et « non concluant par manque de puissance » seraient indiscernables et le fil se clorait sur une absence de puissance déguisée en réfutation. Chaque issue clôt le fil sur ce point ; aucune ne justifie un montage supplémentaire du même axe.

I8. AUCUNE EXÉCUTION PAR LA SESSION DE DÉCISION. Cette mission désigne seulement ; l'exécution appartient à la mission suivante.

### Hors périmètre

Exécution d'expérience dans la session de décision, soumission de développement, création d'hypothèse, dépenses externes, ré-analyse de 313/321/322 (closes par défaut d'instrument), audit de définition séparé.

### Ce que vous avez à faire

1. Lire les synthèses vivantes et l'inventaire (I1), établir l'état réel.
2. Écrire un banc à cellules de budget scalaire constant (I4), avec témoin d'oubli nu sur la même architecture (I5), rejeu contingent relisant réellement des exemples de A et le prouvant dans le code (I2), importance à Ω ≥ 0 et `lam_si > 0` attestés (I3).
3. Publier les trois moments de rétention (I6), `new_mse` au moment (b), `d_in`, `n_params`, `k`, `scalaires_tampon`, `scalaires_importance`, `budget_etat_total`, `n_exemples_A_relus`, `omega_min`, `omega_max` (valeurs finales), et le détail par graine (16 graines partagées).
4. Trancher selon le critère à trois issues écrit d'avance (I7), en nommant l'issue atteinte et en publiant les quatre moyennes et IC.

### Contraintes

Quota de développement : 0 pour la session de décision ; l'exécution relève de la mission suivante. Aucune nouvelle hypothèse dans la session de décision. Sources citées : MDPI Mathematics 13(14):2257 [CLAIM_SUPPORTE] (le gain du rejeu sature avec la taille du tampon) ; MDPI Electronics 15(18):4143 [CLAIM_SUPPORTE] (rejeu et régularisation paramétrique distincts et complémentaires) ; arXiv 2305.13622 (définition du rejeu) ; arXiv 2010.05595 (le bénéfice d'une technique de rétention dépend de la taille du tampon). Le contrat déclare les métriques sans placeholder (R201) et atteste chaque phase via `_labo.phase`.
