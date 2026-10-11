# Grok Bot 2 — HANDOFF / checkpoint de branche

Branche exclusive : `grokbot/editorial-citations-2027`. Créée le 11 octobre 2026 à partir de `origin/grok/editorial-citations-2027` au commit vérifié `b473369233fe1c34f7090e1560585189f8c0cd11` (lot 769 de Grok classique, `verify` OK, 17 tests OK). Aucune écriture sur `main` ni sur `grok/editorial-citations-2027`, aucune fusion, aucun force-push, aucun nouveau dépôt. Ce fichier n’écrase aucun document existant (`CHECKPOINT.md`, `README.md`, `reports/cumulative.*` non modifiés).

**Statut : première phase terminée (150 visés). Collecte arrêtée en attente de validation, comme demandé.**

## Numérotation des lots

Les lots Grok Bot 2 portent les numéros **9001 à 9006** pour ne jamais entrer en collision avec les lots séquentiels de Grok classique (770, 771…). Le format numérique exigé par `tools/collect.py` est respecté. Tous les candidats ont `retrieval_ref` = `grokbot2-2026-10-11-lot900N` et des `source_id` préfixés `gb2-`.

| Lot | Thème | Soumis | Acceptés | Doublons officiels |
|---|---|---|---|---|
| 9001 | Cinéma (US, UK, Japon, 1941–2000) | 31 | 28 | 3 (sunset-des-visages, lawrence-petits-commencements, rashomon-mentir) |
| 9002 | Séries TV (drame, polar, SF, sitcom, animation) | 30 | 30 | 0 |
| 9003 | Littérature, théâtre, philosophie, histoire, humour | 36 | 30 | 6 (Parker, Groucho, Renard ×2, Guitry, Desproges) |
| 9004 | Proverbes de 19 langues | 37 | 37 | 0 |
| 9005 | Cinéma non anglophone, histoire, sciences, littérature, animation | 27 | 24 | 3 (Lovelace, Ailes du désir, Labyrinthe de Pan) |
| 9006 | Complément (4 répliques sur sources déjà ouvertes au lot 9005) | 4 | 4 | 0 |
| **Total** | | **165** | **153** | **12** |

Rejets avant ingestion (non comptés comme candidats) : 6 lignes retirées pour respecter le budget de 25 mots par URL (Citizen Kane/Bernstein, Rashomon/prêtre, Pascal n° 2, Breaking Bad S4/Mike n° 1, Lost/Jack, Cent ans de solitude n° 2). Pages déjà utilisées par Grok classique écartées d’office (Yes Minister, Tontons flingueurs, Kaamelott, Dîner de cons, OSS 117, Iron Giant, films français déjà couverts).

## Méthode

1. Ouverture des pages Wikiquote par l’API MediaWiki `action=parse` (révision figée, `oldid` conservé dans l’URL de preuve). Texte HTML aplati localement.
2. Choix manuel des répliques dans le texte ouvert ; le script `tools/grokbot2/build.py` refuse toute citation absente de la page (recherche exacte après normalisation des apostrophes) et recopie le texte **tel qu’il figure sur la page**.
3. Personnage vérifié par l’en-tête de section ou le préfixe de dialogue de la page ; quand ce n’était pas le cas, retrait du champ des `verified_fields` (revue qualité, 8 fiches).
4. Pour les citations réelles et proverbes, référence bibliographique citée par la page reportée dans `reference` (ce sont des sources secondaires non consultées : signalé dans `uncertainties`).
5. Dédoublonnage : (a) `tools/grokbot2/dedup.py` avant ingestion (Jaccard > 0,5 ou inclusion, sur témoin **et** traduction française, contre tout `data/candidates.jsonl`, y compris les 3 023 fiches de Grok classique / Work 2) — aucun voisin trouvé ; (b) index officiel par `collect.py ingest` — 12 doublons rejetés et journalisés dans `data/rejected.jsonl`.
6. `python3 tools/collect.py verify` et `python3 -m unittest discover -s tests` (17 tests) après chaque lot : OK.
7. Recontrôle externe final : les 153 textes retrouvés à l’identique sur les 84 révisions `oldid` citées (rechargement live, 11 octobre 2026).

## Règles de traduction appliquées

- 92 fiches ont un témoin dans la langue originale (grec ancien, japonais, russe, arabe, yiddish, coréen, gallois, etc.).
- 143 fiches portent une `translation_fr` marquée « Grok Bot 2 — traduction française de travail, non officielle, ni doublage ni édition publiée ». **Aucune n’est présentée comme doublage ou traduction publiée.** Aucune VF officielle n’a été recherchée dans cette phase.
- Les 10 fiches en français original n’ont pas de traduction.

## Limites

- Toutes les preuves sont **secondaires** (Wikiquote) : aucune source primaire (script, édition, archive) n’a été ouverte dans cette phase. Films et séries non visionnés, pas de timecode.
- Les références bibliographiques des citations réelles et des proverbes proviennent de Wikiquote et n’ont pas été consultées.
- Quelques fiches restent faibles et sont signalées : fragment partiel (Twin Peaks, sirop d’érable), extraits tronqués (Toussaint Louverture, Ibn Battuta), proverbes sans référence propre sur la ligne (4).
- Aucune erreur d’attribution n’a été relevée dans le corpus de Grok classique pendant cette phase (pas de fichier d’anomalies à ouvrir).
- `reports/cumulative.*` n’a pas été régénéré pour ne pas écraser le document commun ; seuls `reports/lot-900N.*` sont produits.

## Reprise exacte

```bash
git fetch origin && git checkout grokbot/editorial-citations-2027
python3 tools/collect.py verify && python3 -m unittest discover -s tests
# prochain lot Grok Bot 2 : 9007 ; outils et spécifications de lot : tools/grokbot2/
```

Pages Wikiquote déjà consommées par Grok Bot 2 : voir les `source_id` `gb2-*` de `sources/manifest.json` (budget de 25 mots par URL appliqué). Statistiques : `reports/grokbot2/stats.json`. Corrections de revue : `reports/grokbot2/corrections-revue-qualite.json`. Rapport comparatif : `reports/grokbot2/RAPPORT-COMPARATIF.md`.


---

## Phase 2 (11/10/2026) — point d’arrêt stable

- Point de départ vérifié : `a2c39902504b097ebeafc346334b43cd3ffe8d7c`.
- **Audit :** 65 fiches de la phase 1 auditées. Notes : A 27, B 13, C 22, D 3, E 0. Détail dans `reports/grokbot2/audit-phase2.json`, et une note d’audit dans `uncertainties` de chaque fiche concernée.
- **Collecte :** lots 9007 à 9011, 118 acceptés, tous sur témoins primaires Wikisource avec `oldid` figé. 23 doublons officiels, 42 pistes écartées avant soumission.
- **Rapport :** `reports/grokbot2/RAPPORT-PHASE2.md`. Statistiques : `reports/grokbot2/stats-phase2.json`.
- **Outils et entrées :** `tools/grokbot2/phase2/`. `wsbuild.py` construit un lot à partir d’une spécification, `disc.py` sert au repérage, `recheck.py` à la revérification. On y trouve aussi les journaux `timing.log` et `recheck.json`.
- **Reprise :** le prochain lot libre est le 9012. Il faut réutiliser l’entrée existante du manifeste quand une page source est déjà connue, sinon l’erreur « Source changed » apparaît. Il faut aussi vérifier le budget de 25 mots par page, y compris l’usage passé.
- **Pas de phase 3 engagée.**
