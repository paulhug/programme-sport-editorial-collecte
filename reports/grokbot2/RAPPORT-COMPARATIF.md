# Rapport comparatif — Grok Bot 2 / Grok classique (phase 1)

Mesures calculées sur `data/candidates.jsonl` de la branche `grokbot/editorial-citations-2027`. Grok classique : lots 740–769 de sa reprise du 11 octobre 2026 (commits `118ac18` 12:13 UTC → `b473369` 20:02 UTC). Grok Bot 2 : lots 9001–9006, même jour. Les données de Grok classique n’ont pas été modifiées.

| Indicateur | Grok classique (740–769) | Grok Bot 2 (9001–9006) |
|---|---|---|
| Candidats acceptés | 381 | 153 |
| Doublons rejetés | 8 | 12 (sur 165 soumis, 7,3 %) |
| URL de preuve distinctes (fiches acceptées) | 184 | 84 (90 sources enregistrées) |
| Preuves primaires | 66 | 0 |
| `opened_text_match` | 381 | 153 |
| Témoin en langue originale | 370 | 92 |
| Langues originales | 44 | 23 |
| Types | 343 fiction, 35 réelles, 3 paroles | 97 fiction, 19 réelles, 37 proverbes |
| Recontrôle live des 153 textes | — | 153/153 |
| Corrections après revue | — | 10 fiches (métadonnées seulement) |

## Lecture honnête

- Grok classique a produit plus de candidats, plus de sources primaires et une part bien plus élevée de témoins en langue originale. Grok Bot 2 dépend entièrement de Wikiquote (secondaire).
- Grok Bot 2 apporte des catégories peu présentes : 37 proverbes de 19 langues avec référence de recueil, cinéma non anglophone (allemand, italien, suédois, japonais, espagnol), séries policières et SF classiques, philosophie antique avec texte grec.
- Taux de doublons plus élevé chez Grok Bot 2 (12) : choix délibéré de citations reconnaissables, dont 12 déjà dans l’index officiel. Ils sont rejetés par le script, pas cachés.
- Durée : la session Grok Bot 2 a démarré vers 22 h 07 (heure de Paris), premier lot poussé à 22 h 08 selon l’horloge de la box, qui semble incohérente avec l’en-tête de session. La durée n’est donc pas fiable et ne doit pas servir de comparaison.
- Aucune intervention humaine n’a été nécessaire.
