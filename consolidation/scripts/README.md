# Scripts

`consolidate.py` relit les commits fixés dans `sources.json` et réécrit le catalogue.
`qualify.py` pose les grappes, le statut d'usage personnel et les qualifications.
Aucun des deux ne modifie une branche source.

```bash
python3 consolidation/scripts/consolidate.py
python3 -m unittest tests/test_consolidation.py
```

Les fichiers Claude attendus sont dans le dossier indiqué par `sources.json`.

Un lot nouveau se prend en avançant le commit dans `sources.json`, puis en relançant le script.
Les identifiants `cons-...` restent stables. Un statut `ready_for_review`, `rejected` ou `rights_blocked` déjà posé n'est pas recalculé.

Le script refuse un identifiant en double, un domaine public non démontré, une provenance vide ou un niveau absent.
Il ne fusionne pas les branches, ne produit pas d'APK et ne lance pas de collecte.

`PRIVATE_USE_REVIEWED` n'est pas une licence. `PUBLIC_DOMAIN_CONFIRMED` n'est pas attribué sans preuve.
