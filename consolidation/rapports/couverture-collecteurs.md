# Couverture des collecteurs

Aucune branche source n'a été modifiée. Les fichiers d'origine n'ont pas été déplacés.

| Agent | Dépôt | Branche | HEAD consulté | Importées | Exclues |
|---|---|---|---|---|---|
| Work 2 | `paulhug/programme-sport-editorial-collecte` | `main` | `c03a2f4c180f003f3ce3b644af7a26e9eadd879b` | 2642 | rejets d'ingestion 52 |
| Grok classique | `paulhug/programme-sport-editorial-collecte` | `grok/editorial-citations-2027` | `95dbfcfc9de6d9313d0ef123ddc74cdcd2c9ebb2` | 588 | rejets 61 ; les fiches déjà sur main ne sont pas comptées une seconde fois |
| Grok Bot 2 | `paulhug/programme-sport-editorial-collecte` | `grokbot/editorial-citations-2027` | `d10412ef9ea989c09026e421c78a89f134d28f5d` | 1591 | rejets 128 ; la copie des fiches Work 2 et Grok classique présentes sur cette branche n'est pas réattribuée |
| Claude | `paulhug/programme-sport` | `claude/v2-specialized-systems` | `023b59080614570f4e13e55ec57191ec62b5cd80` | 3622 | mécanismes d'affichage Kotlin non importés ; `shards.txt` ignoré |
| non importé | `paulhug/programme-sport` | `claude/dreamy-ride-lzuhsy` | `1d3aa88e6368e0edb909d3e94b4e4da26441785f` | 0 | Pas de dossier editorial-2027/src/main/resources/editorial. |
| non importé | `paulhug/programme-sport` | `claude/programme-sport-handoff-jjr9go` | `ea6f0028eb18de3d89ec02586fe5c7b92f05df38` | 0 | Pas de dossier editorial-2027/src/main/resources/editorial. |
| non importé | `paulhug/programme-sport` | `main` | `b468ff3edd1947f2838dcbdac5544bd78143cb71` | 0 | Le corpus éditorial n'est pas sur main de l'application. |
| non importé | `paulhug/programme-sport-lab` | `grok/outdoor-2027` | `0a588e9df14ab3cabaedb0c4d843ce137796f4f9` | 0 | Dépôt outdoor. content/ est un module d'application, pas un registre de citations. |
| non importé | `paulhug/programme-sport-lab` | `mistral/sport-2027` | `881530f13a49f7563c0cc949b82688b51b01a980` | 0 | Dépôt sport, autre département. Pas de registre de citations culturelles à la racine de content/. |

## Fichiers analysés

- Work 2, Grok classique, Grok Bot 2 : `data/candidates.jsonl`, `sources/manifest.json`, `data/rejected.jsonl`. HANDOFF Bot : `GROKBOT2-HANDOFF.md`, `reports/grokbot2/RAPPORT-PHASE2.md`.
- Claude : `editorial-2027/src/main/resources/editorial/*.jsonl`, `tools/editorial/verified.jsonl`, `docs/generated/editorial/AUDIT-SOURCED.md`.
- Les branches Claude `dreamy-ride-lzuhsy` et `programme-sport-handoff-jjr9go` n'ont pas ce dossier.
- `programme-sport-lab` : dépôts outdoor et sport, sans registre culturel importable à l'examen de `content/`.

## Actualisation

`python3 consolidation/scripts/consolidate.py` relit les commits fixés dans `consolidation/scripts/sources.json`.
Un lot nouveau se prend en avançant le commit du collecteur dans ce fichier, puis en relançant le script.
Une fiche déjà présente garde son statut s'il vaut `ready_for_review`, `rejected` ou `rights_blocked`.
Les autres statuts sont recalculés. Les identifiants `cons-...` ne changent pas.
