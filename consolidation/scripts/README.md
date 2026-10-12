# Scripts

`consolidate.py` relit les commits fixés dans `sources.json` et réécrit le catalogue.
Il ne modifie aucune branche source.

```bash
python3 consolidation/scripts/consolidate.py
```

Les fichiers Claude attendus sont ceux déjà ouverts dans le dossier indiqué par `sources.json` (`/tmp/claude-ed` pour cette exécution) : les `*.jsonl` du corpus, `verified.jsonl` et `AUDIT-SOURCED.md`.

Un lot nouveau d'un collecteur se prend en mettant à jour le commit dans `sources.json`, puis en relançant le script. Les identifiants `cons-{collecteur}-{id}` restent stables. Un statut `ready_for_review`, `rejected` ou `rights_blocked` déjà posé n'est pas recalculé.

Le script refuse les identifiants en double, un collecteur inconnu, une provenance vide ou un niveau documentaire absent.

Il ne fusionne pas les branches, ne produit pas d'APK et ne lance pas de collecte.
