# Programme Sport — réserve culturelle Work 2

**CANDIDATS — NON INTÉGRÉS — NON NORMATIFS.** Claude sélectionne librement. Aucun importateur vers l’application, aucune fusion, aucun workflow Android, aucun contact avec Claude.

Dépôt privé indépendant : https://github.com/paulhug/programme-sport-editorial-collecte. Créé le 10 octobre 2026 après autorisation explicite ; visibilité privée et accès en écriture vérifiés. Ce lot est destiné à la relecture libre de Claude.

## Lire le lot

- `data/candidates.jsonl` : textes, témoins linguistiques, traduction française de travail, attribution, référence, réserves et preuve consultée.
- `reports/lot-001.tsv` : relecture en français ; aucune sélection proposée.
- `reports/lot-001.json` : compteurs et limites, calculés par le script.
- `sources/manifest.json` : URLs, nature des preuves, versions lorsque disponibles.
- `cache/` : reçus de lecture et empreintes des seuls fragments ; aucune œuvre intégrale. Le texte de preuve n’est stocké qu’une fois, dans la fiche candidate.
- `data/rejected.jsonl` : doublons référencés par identifiant et empreinte, sans recopier leur texte.
- `reference/official-index.json` : empreintes du corpus consulté en lecture seule, sans reproduire son contenu ni ses scripts.
- `CHECKPOINT.md` : limites de ce lot et reprise.

Les champs inconnus restent `null`. `witness_language` est la langue du texte réellement lu ; `original_language` est la langue de l’œuvre. Le témoin anglais d’un texte polonais ou japonais ne devient pas son original. Les traductions françaises sont **Work 2, traductions de travail non validées par Claude**, jamais le doublage officiel.

`opened_text_match` signifie que le court fragment a été lu sur la page signalée, pas que l’audio, le film ou l’édition imprimée a été contrôlé. `opened_metadata_only` n’établit pas les paroles. `search_snippet_only` reste une piste. Primaire/secondaire décrit la preuve de la phrase, pas le prestige du site. Les catégories et tons sont des suggestions indépendantes ; aucune règle officielle n’est modifiée.

## Reprendre sans modèle pour le travail répétitif

Python 3.11+, bibliothèque standard, aucun paquet externe. Aucun appel réseau par défaut.

```bash
python3 tools/collect.py verify
python3 tools/collect.py report
python3 tools/collect.py report --lot 002
python3 -m unittest discover -s tests
python3 tools/collect.py ingest /chemin/lot-prochain.json
```

`ingest` accepte un objet `{sources: [...], proposals: [...]}`. Une proposition contient le texte court, son `source_id`, un `locator` stable et ses métadonnées. Exemple structurel dans `docs/INPUT-FORMAT.md`. Le script n’invente ni attribution, ni traduction, ni preuve : ces champs viennent de l’opérateur qui a consulté la source. Il dédoublonne, refuse les champs incohérents, applique les budgets d’extraits et conserve un journal de rejets. Relancer le même lot est idempotent. Il ajoute des candidats, sans exporter de corpus applicatif.

Une modification d’une fiche ne réattribue jamais son identifiant : modifier explicitement cette fiche et mettre à jour son reçu de preuve, puis `verify`. Les IDs dérivent de la source et du locator, indépendamment de la traduction. Les voisins à forte similarité sont signalés, jamais rejetés automatiquement comme équivalents d’idées. Les empreintes du corpus officiel sont datées : refaire l’index en lecture seule avant un lot ultérieur, sans toucher aux branches.

Le budget de citation est compté sur **toutes les propositions soumises**, doublons inclus : 25 mots par page non lyrique et 10 mots par chanson/page lyrique (plafonds conservateurs). Une œuvre protégée reste à 45 mots par extrait, 15 extraits / 400 mots par œuvre sur l’ensemble de la réserve. Ces plafonds documentaires ne constituent aucune autorisation juridique de publication. La disponibilité web ne prouve pas une licence ; `rights_review_required` le rappelle sans prétendre rendre un avis juridique.

## Accès et budgets

Ce lot utilise la recherche et l’ouverture de pages publiques, puis un traitement local par lots. Pas de scraping direct non autorisé, pas de contournement, pas de vidéos téléchargées. La file `sources/deferred.json` conserve les blocages. Une 429 future doit enregistrer le délai `Retry-After` et reporter la source ; le script sait calculer ce délai (secondes ou date HTTP), sans relancer ni dormir. Les fournisseurs de recherche n’exposent pas ici leurs quotas : arrêter sur erreur et passer à une autre famille. Les checkpoints intermédiaires sauvegardent les lots ; ils ne terminent pas la session. aucun travail permanent ou planifié en arrière-plan n’est annoncé.

Licence du code : MIT (`LICENSE`). **Les textes et documents cités ne sont pas couverts par cette licence.** Leurs auteurs et droits sont conservés dans les fiches.

## Lots et bilan cumulatif

Une entrée de lot ajoute `lot: "002"` (puis "003", etc.). Les IDs existants restent inchangés et les anciennes fiches sans ce champ appartiennent au lot 001. `batches/lot-NNN.json` conserve les IDs acceptés/rejetés. `report --lot NNN` produit une vue du seul lot ; `report` produit `reports/cumulative.json` et `.tsv`. Les compteurs de source du manifeste incluent les fiches conservées même après rejet. Les voisins sont proposés par index inversé, sans comparaison exhaustive de toutes les paires.
