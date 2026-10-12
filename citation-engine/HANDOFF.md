# HANDOFF — moteur aléatoire de citations

Pour Mistral Audit, puis Cursor. Pas d'interface Android. Pas d'APK. Pas de fusion vers `main`.

## Périmètre

Seul le tirage est livré. Le catalogue `consolidation/export/citations.jsonl` n'est pas recopié ni régénéré.

Branche : `grok/citation-engine-2027`.
Base de la PR : `grok/consolidation-editoriale-2027`.
Catalogue consulté au HEAD `395d849958ed8fce0f00975088afda19a9215563`.

## Contrat

- `CitationEngine(records, store=None, rng=None)`
- `draw()` sans argument. Refus explicite de tout contexte sportif.
- `replace_catalog(records)` pour un ajout, un retrait ou un blocage.
- `JsonFileHistory(path)` pour survivre au redémarrage.
- `NoEligibleCitation` si rien n'est éligible. Aucun texte n'est inventé.

## Politique d'éligibilité

| Statut ou niveau | Tirage |
|---|---|
| `PRIVATE_USE_REVIEWED` et A ou B | oui |
| `PUBLIC_DOMAIN_CONFIRMED` et A ou B | oui |
| `RIGHTS_UNCERTAIN` | non |
| `SOURCE_OR_RIGHTS_BLOCKED` | non |
| D ou E | non |
| texte vide | non |

`PUBLIC_DISTRIBUTION_REVIEW_REQUIRED` ne sert pas au tirage.

## Assouplissement

0 grappe, auteur (3), œuvre (3), franchise (3), thème (2) ; 1 sans thème ; 2 sans franchise ; 3 sans œuvre ; 4 sans auteur ; 5 sans grappe ; 6 nouveau cycle.

Une métadonnée absente n'est pas une clé commune. Le thème est `theme` s'il existe, sinon `medium`.

## Tests exécutés

`python3 -m unittest citation-engine/tests/test_engine.py`

Couvre le cycle, la diversité, les graines, la persistance, le redémarrage, l'ajout, le blocage, le catalogue d'une fiche, le catalogue vide, les métadonnées absentes, les variantes, et 30 tirages sur l'export réel.

## Non fait

Pas d'écran, pas de stockage Android, pas de branche Cursor, pas d'audit Mistral. Les deux restent à faire par leurs responsables.
