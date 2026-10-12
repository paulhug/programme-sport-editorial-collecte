# Export citations v1

Fichier : `consolidation/export/citations.jsonl`. UTF-8, une fiche JSON par ligne.
Destiné à une lecture locale ultérieure. Ce n'est pas un import Android et ce n'est pas un APK.

| Champ | Sens |
|---|---|
| `id` | Identifiant stable `cons-{collecteur}-{id source}` |
| `cluster_id` | Grappe. Plusieurs fiches peuvent partager une grappe. Aucune n'est supprimée. |
| `text_witness` | Texte lu. Non réécrit même si une qualification propose autre chose. |
| `text_original` | Original lorsqu'il est distinct du témoin. Sinon null. |
| `translation_fr` | Traduction française de travail, ou null. |
| `translation_status` | `none`, `working`, `official` ou `unknown` |
| `author`, `character` | Peuvent rester null. |
| `work_title`, `work_year`, `medium` | Œuvre telle que la source l'a donnée. |
| `original_language`, `witness_language` | Langue de l'œuvre et langue du témoin. |
| `source_url`, `source_revision`, `source_nature` | Preuve. `primary` n'est pas une URL quelconque. |
| `documentary_grade` | A à E. |
| `verification` | `opened_text_match` seulement si le fragment a été lu. |
| `personal_use_status` | Usage privé examiné, incertain, ou bloqué. Jamais une licence. |
| `public_distribution_status` | Toujours `PUBLIC_DISTRIBUTION_REVIEW_REQUIRED` dans cette version. |
| `collector`, `source_branch`, `source_commit`, `source_candidate_id` | Provenance. |

Relancer `python3 consolidation/scripts/consolidate.py` reconstruit ce fichier. Les identifiants ne changent pas si les commits sources ne changent pas.
