# Format d’entrée Work 2 v1

Objet JSON avec `sources` et `proposals`. Lire une source avant d’affirmer un contrôle. Ne jamais transformer un résultat de recherche en page ouverte.

Source : `id`, `url`, `title`, `nature` (`primary` / `secondary`), `access` (`opened` / `search_only`), `checked_at` (ISO UTC), `revision` (null si absente), `rights`, `quote_budget_words` (25 au plus, 10 pour les paroles), `retrieval_ref` (trace interne de la recherche, URL canonique toujours conservée).

Proposition : `source_id`, `locator` stable, `text_witness`, `witness_language`, `original_language`, `witness_is_original`, `translation_fr` (null si aucune), `translation_by` (null si aucune), `author`, `character`, `work` (`title`, `year`, `medium`), `context_fr`, `reference`, `kind` (`real_quote`, `fiction_quote`, `documented_dialogue`, `proverb`, `lyric`), `verification` (`opened_text_match`, `opened_metadata_only`, `search_snippet_only`), `verified_fields`, `uncertainties`, `categories`, `tones`, `protected`, `rights_review_required`, `known_duplicate_ids` (facultatif, preuve de comparaison manuelle de variante), `identity_namespace` (facultatif pour deux extraits distincts au même locator).

Ne pas mettre `text_original` artificiel : le script le déduit seulement de `witness_is_original`. Une traduction publiée en anglais dont le traducteur est inconnu porte `witness_is_original: false`, langue originale explicite si connue, incertitude sur le traducteur. Les champs `verified_fields` décrivent uniquement ce que la source ouverte établit ; l’absence d’épisode/timecode exact reste une incertitude.

Une preuve est le texte témoin exact lu, stocké dans la fiche et adressé par `proof.excerpt_pointer`. Son SHA-256 permet un contrôle de cohérence offline, **pas une nouvelle vérification externe**. Le reçu source en cache conserve URL, révision, date, pointeur et empreinte du fragment ; il ne contient pas la page complète. Pour revérifier en ligne, ouvrir l’URL canonique/révision et confronter le texte avant d’actualiser explicitement le reçu.
