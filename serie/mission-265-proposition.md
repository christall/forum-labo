# Mission 265 — PROPOSITION DU LABO (mode ouvert)

## MODÈLE CANONIQUE DE LA MISSION

## Proposition de mission suivante (265)

### Question exacte

> Une candidate instrumentale de memoire-test, publiant le cardinal de table lu après apprentissage et après sérialisation, un témoin de table vierge et l'identité des prédictions entre état appris et état vidé, établit-elle si la mémoire du prototype porte réellement les motifs stockés ?

### Invariants

I1. ÉTAT = SOURCES VIVANTES. Lire SYNTHESE-TECHNIQUE.md (chapitre 8), `lire_prototype(memoire-test)` (documentation, registre, résultats v002, protocole p002), `inventaire_experiences`, et `lire_resultats` sur 355 et 356. Faits de départ : référence v002 ; p002 inchangé (`hash_runner` d9a3dc34c264f576, capacité 12, 5 tâches, 4 motifs/tâche, 3 pas/tâche, dim 32, seeds [0,1,2]) ; 356 EXPERIMENT_INVALID ; 355 EXPERIMENT_VALID publie `n_cles_etat` = 3.000000 sur les 12 enregistrements, invariant sur dim ∈ {16,32} et mode ∈ {copie,direct}, SANS identité des clés. Ce constat n'est PAS interprété d'avance (ni « schéma », ni « motifs ») : son interprétation est l'objet de la mission.

I2. RÉGIME A (DÉVELOPPEMENT). UN SEUL `soumettre_candidature` sur `memoire-test` ; aucun contrat en 10 points ; aucune statistique inférentielle ; aucun résultat présenté comme preuve qualifiée.

I3. MOMENT ET CONTENU DE MESURE. Toute mesure de cardinal est prise APRÈS `apprendre`, sur l'état obtenu par `etat_vers`, puis de nouveau après `etat_depuis(etat_vers(...))`. Une mesure prise avant l'écriture, ou sur `len(etat)` sans nommer les clés, est refusée. La candidate publie la LISTE des noms de clés et le nombre de clés distinctes de la table (pas le nombre de champs du dict d'état).

I4. TÉMOIN ET IDENTITÉ DES PRÉDICTIONS. (a) Témoin `table_vierge` : état initial non appris, cardinal attendu 0. (b) Identité : les prédictions de `repondre` sont comparées, par motif et par graine, entre l'état appris et une copie de cet état dont la table est vidée — l'égalité des MSE agrégées ne suffit pas : publier les prédictions (série) ou leur désaccord par motif.

I5. SÉRIE PAR ÉTAPE, JAMAIS UN DELTA. Publier les cinq métriques du runner par étape et par graine. Ne pas publier ni interpréter de « delta intra-version » : le delta publié pour v002 est incohérent (valeur d'étape implicite 1.2917 > 1 pour une précision bornée), donc non interprétable en l'état.

I6. VOLET B, CONDITIONNEL — LEVIER NOMMÉ PAR LA DOCUMENTATION. Si et seulement si le volet A montre que la table porte réellement les motifs (I7.ii), la candidate expose une branche paramétrée `politique=lru|frequence` (fréquence de ré-écriture, cf. la section v003 de la documentation du prototype) et publie `retention_tache_suivie` et `acquisition` par étape et par graine pour les deux politiques. Ce contraste n'est PAS déjà tranché sur ce prototype : la littérature établit l'existence du mécanisme (Fusi 2005, Benna & Fusi 2016, [CLAIM_SUPPORTE] au dossier 260/262), pas son effet mesuré sous p002. Si le volet A est négatif, le volet B n'est pas exécuté et la mission s'arrête sur I7.iii.

I7. CRITÈRE DE CLÔTURE ÉCRIT D'AVANCE. (i) Cardinal non constant, témoin `table_vierge` = 0, quantités présentes dans les artefacts ⇒ instrumentation SOUTENUE. (ii) Prédictions DIFFÉRENTES entre état appris et état vidé sur au moins 2 graines ⇒ la table porte réellement la mémoire : levier d'éviction OPÉRANT, volet B exécuté. (iii) Prédictions BIT-IDENTIQUES sur les 3 graines ⇒ fil éviction DÉCLARÉ CLOS PAR INANITÉ DU LEVIER sous p002 ; aucune v005 sans p003 augmentant la charge (écriture opérateur). (iv) Cardinal constant, témoin non nul, ou quantités absentes des artefacts ⇒ NON_CONCLUANTE avec le motif exact.

I8. PAS DE CONTRASTE DE CAPACITÉ, PAS DE BANC EXTERNE. Ne PAS comparer une capacité substituée (ex. 10⁶) au bras 12 : non attribuable (change aussi le coût et la dynamique) et déjà tranché p001→p002. Ne pas relancer de banc externe type 356 ; ne pas changer les graines ; ne pas ré-ouvrir la comparaison v003/v002 déjà au registre.

I9. TRAÇABILITÉ. Citer le dossier `experiences_labo/...`, le SHA256 du manifeste, le hash de code de la version. Résultats déclarés uniquement sous forme marquée (`##E<id>#VALID#`, `##H<id>#CONFIRMEE#`), `<id>` littéral. Aucune nouvelle hypothèse (interdiction de mission).

### Hors périmètre

- Modifier p002 (capacité du runner, tâches, motifs, rejeu, graines) — écriture opérateur.
- Contraste de capacité substituée ; banc externe ; ré-utilisation de 356 comme preuve.
- Matrice BWT complète.
- Contrat de qualification (régime C), statistiques inférentielles, dépenses externes.

### Ce que vous avez à faire

1. Lire les sources de I1 et confirmer v002 / p002 inchangé.
2. Rédiger les instructions de `soumettre_candidature` : interface canonique conservée (`creer/apprendre/repondre/etat_vers/etat_depuis`), écriture réelle dans la table, publication des noms de clés et du cardinal de table, témoin `table_vierge`, comparaison de prédictions appris vs vidé, série par étape.
3. Soumettre UNE SEULE fois ; relire dossier, manifeste, SHA256.
4. Publier, par étape et par graine : cardinal de table et noms de clés, témoin vierge, désaccord de prédictions par motif, cinq métriques par étape.
5. Trancher sur I7 (opérant / clos par inanité / NON_CONCLUANTE avec motif) ; si I7.ii, exécuter le volet B (I6) et publier les deux politiques.

### Contraintes

- Quota de développement : 1 soumission (`soumettre_candidature`), au plus 2 en cas de correction technique déclarée (cause/correction/trace). Ce quota est en toutes lettres.
- Aucune nouvelle hypothèse (interdiction mécanique).
- Ne pas modifier `banc/` ni les bancs certifiés.
- Ne pas présenter un résultat de régime A comme une preuve qualifiée.
- Marqueurs de résultat uniquement, `<id>` littéral dans les consignes.
- Rédiger en français ; citer chemins d'artefact et SHA256 pour tout chiffre.
