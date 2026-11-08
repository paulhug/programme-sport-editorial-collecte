# Passation — collecteur MiniMax — 8 novembre 2026

Branche : `minimax/editorial-citations-5000-20261108`
Base : `grokbot/editorial-citations-2027` au SHA `c80b9b490a22a7f2478c9f80567e5c121739d518`
(lot 9169, dernier commit de Grok Bot 2 daté du 7 novembre 2026)
Lots : **9201** (1 239 candidats, 688 sources) et **9202** (65 répliques d'écran et de séries, 36 sources)

---

## 1. Ce qui est déposé

**1 239 citations nouvelles** sourcées, déposées au format du dépôt éditorial
(`tools/collect.py ingest`), avec reçus de preuve, lot et rapports.

| | Valeur |
|---|---|
| Candidats | 1 239 (tous `opened_text_match`) |
| Sources | 688 (URL distinctes, 1 226 mots cités au total) |
| Rejets | 0 |
| Voisins (similarité ≥ 0,65) | 0 |
| Langues des témoins | français 1 239 |
| Langues originales | français 1 173, inconnue 66 (éditions françaises d'œuvres étrangères) |
| Supports | livre 1 092, pièce de théâtre 147 |
| Moyenne | 11,1 mots par extrait |
| Droits | 1 179 domaine public, 60 extraits protégés (auteurs morts après 1955) |

Corpus d'origine : **981 œuvres du domaine public** lues en texte intégral sur
Project Gutenberg (auteurs des XVe au XIXe siècles, français, plus quelques
traductions en français d'œuvres étrangères). Chaque candidat a été **découpé dans le
fichier source**, jamais dans un extrait de moteur : la preuve est le fichier ouvert,
son empreinte SHA-256 et l'offset du caractère dans le texte.

## 1 bis. Lot 9202 — écran, séries, films

**65 répliques** relevées sur **36 pages Wikiquote** ouvertes une à une (révision figée
`?oldid=` quand elle est connue), couvrant *The Wire*, *Fargo*, *True Detective*,
*House of the Dragon*, *The Sopranos*, *Rick and Morty*, *BoJack Horseman*,
*Malcolm in the Middle*, *Black Mirror*, *Sherlock*, *Daredevil*, *Ozark*, *Mr. Robot*,
*The White Lotus*, *The Bear*, *Breaking Bad*, *Fleabag*, *South Park*, *Game of Thrones*,
*Harry Potter* et leurs équivalents français (*Kaamelott*, *Les Deschiens*, *Les Tontons
flingueurs*, *Le Parrain*, *Casablanca*, *Pulp Fiction*, *La Classe américaine*…).

Chaque réplique est **retrouvée mot pour mot dans le texte de la révision citée**, le
personnage est celui que la page attribue, et le contexte (épisode, chapitre) est
reporté dans `context_fr`. Les réserves sont explicites : œuvre audiovisuelle non
visionnée, épisode ou timecode non contrôlé, témoin secondaire.

Ce lot complète le déficit du dépôt sur les répliques de fiction : Grok Bot 2 en avait
17 sur 5 943 fiches. La limite reste le budget de 25 mots par URL, donc 1 à 2 répliques
par page.

## 2. Contrôles exécutés

- `python3 tools/collect.py verify` sur le lot isolé : **1 239 vérifiés hors ligne**.
- `python3 tools/collect.py report --lot 9201` : rapport produit (compteurs, voisins).
- `python3 -m unittest discover -s tests` : **14 tests, OK**.
- `verify` et `report` rejoués séparément sur le lot 9202 : **65 vérifiés hors ligne**,
  36 sources, 0 doublon rejeté par l'ingestion.
- `python3 tools/collect.py ingest` : exécuté avec l'outil de référence du dépôt, sur
  un bac contenant le corpus hérité (5 943 candidats de Grok Bot 2) et l'index officiel.
  Le lot a été accepté sans rejet.

Deux limites honnêtes :

1. `verify` **échoue déjà sur le HEAD hérité** (`grokbot/editorial-citations-2027`) :
   cinq identifiants du lot 730 ne correspondent plus à `candidate_id()`. C'est un
   défaut antérieur, documenté dans le CHECKPOINT de la branche ; les fiches héritées
   n'ont pas été réécrites.
2. La vérification hors ligne porte sur **mon lot seul**. Revérifier les 5 943
   candidats hérités exigerait de télécharger leurs 3 735 reçus de preuve, soit
   3 735 appels API — au-delà du quota de la session. Les identifiants, sources et
   historiques hérités sont intacts.

## 3. Dédoublonnage global

`tools/global_dedup.py` reconstruit un index unifié avec la sémantique exacte du dépôt
(normalisation, empreinte, index inversé de grams, seuil de voisin 0,65) à partir de :

| Corpus | Volume indexé |
|---|---|
| `reference/official-index.json` (corpus intégré à l'application) | 3 374 fiches |
| `consolidation/export/citations.jsonl` (catalogue consolidé) | 8 443 fiches |
| `data/candidates.jsonl` de `main`, `grok`, `grokbot`, `mistral-audit` | 5 943 + 3 230 + 5 943 + 2 642 |

**12 074 textes distincts** indexés. Sur mes 17 952 citations extraites :
**11 doublons exacts** et **7 voisins à revoir** écartés avant constitution du lot.
Le rapport est dans `reports/dedup-global-minimax.json`.

Les 1 239 candidats déposés ont donc passé : le dédoublonnage global, le budget de
25 mots par URL du dépôt (l'outil l'a fait respecter : deux livres Gutenberg déjà
cités dans le corpus hérité ont été écartés), les règles de `validate_proposal` et le
budget par œuvre protégée (15 extraits, 400 mots).

## 4. Fichiers déposés et fusion

Le connecteur GitHub refuse un envoi de plus de ~500 Ko, et `data/candidates.jsonl`
pèse 16 Mo sur cette branche : le lot est donc déposé **en parties additives**, sans
modifier un seul fichier hérité.

| Fichier | Contenu |
|---|---|
| `data/candidates-minimax.part-01..09.jsonl` | les 1 239 candidats au schéma du dépôt |
| `sources/manifest-minimax.part-01.json` | les 688 sources (URL, nature, budget, droits) |
| `cache/minimax-lot-9201.part-01..02.json` | les 688 reçus de preuve, regroupés |
| `batches/lot-9201.json` | identifiants acceptés du lot |
| `reports/lot-9201.json` / `.tsv` | compteurs et relecture en français |
| `data/candidates-minimax-9202.part-01.jsonl` | les 65 répliques d'écran et de séries |
| `sources/manifest-minimax-9202.part-01.json` | les 36 pages Wikiquote (révision figée) |
| `cache/minimax-lot-9202.part-01.json` | reçus de preuve du lot 9202 |
| `batches/lot-9202.json` | identifiants acceptés du lot 9202 |
| `reports/lot-9202.json` / `.tsv` | compteurs et relecture du lot 9202 |
| `tools/build_lot_screen_minimax.py` | construction du lot 9202 depuis les pages ouvertes |
| `tools/wikiquote_minimax.py` | client Wikiquote (révisions figées, reprise sur 429) |
| `reports/dedup-global-minimax.json` | preuves de dédoublonnage global |
| `tools/build_lot_minimax.py` | construction du lot depuis les sources ouvertes |
| `tools/global_dedup.py` | index anti-doublons global |
| `tools/split_cache.py` | receipts → un fichier par source |
| `tools/merge_minimax_lot.py` | fusion du lot dans la réserve |

Pour intégrer le lot dans la réserve (clone local complet) :

```sh
python3 tools/split_cache.py cache/minimax-lot-9201.part-01.json cache/minimax-lot-9201.part-02.json
python3 tools/merge_minimax_lot.py
python3 tools/collect.py verify
python3 tools/collect.py report --lot 9201
```

## 5. La campagne « pop culture » du second GrokBot : introuvable

La branche attendue `grokbot/citations-popculture-20261107` **n'existe pas** dans le
dépôt. Recherche menée le 8 novembre 2026 :

- les 6 branches du dépôt sont `main`, `grok/editorial-citations-2027`,
  `grokbot/editorial-citations-2027`, `grok/consolidation-editoriale-2027`,
  `mistral-audit/registre-2027`, `grok/citation-engine-2027` — aucune n'est celle-là ;
- les 424 commits de `grokbot/editorial-citations-2027` ont été lus : la seule branche
  encore active au 7 novembre 2026 est celle de Grok Bot 2, et ses derniers commits
  sont des lots 9160-9169 de **phase 3** (Zhuangzi, Grimm, Machado de Assis, Eça de
  Queirós, Babička, Leopardi, Courteline, Twain, Bécquer) — littérature, pas pop
  culture ;
- `consolidation/rapports/couverture-collecteurs.md` ne mentionne aucune campagne pop
  culture : les quatre collecteurs consolidés sont Work 2, Grok classique, Grok Bot 2
  et Claude ;
- le Drive Matrix (8 dossiers de session) est vide ; le dépôt `programme-sport` ne
  contient pas de dépôt éditorial concurrent.

**Conclusion : les résultats de cette campagne ne sont pas dans ce dépôt.** Leur
destination reste inconnue ; il est possible que la production ait été perdue. En
conséquence, le dédoublonnage global ne peut pas garantir l'absence de doublon avec
elle — c'est la seule lacune non résolue.

## 6. Suites recommandées

1. **Campagne « par page » sur Wikisource** : le budget du dépôt est de 25 mots par
   URL, donc une URL = une page. Les chapitres de Wikisource (une page par chapitre,
   avec `oldid`) permettent de multiplier les extraits sans dépasser le plafond : c'est
   la voie pour passer de 1 239 à plusieurs milliers de fiches propres à ce dépôt.
   Lots à partir de **9202**.
2. **Écran, séries, films** : la réserve est forte en entretiens et en citations
   réelles, faible en répliques de fiction (147 sur 5 943 pour Grok Bot 2). Les
   références personnelles de la mission (Cartman, Fargo S3E8, Gomorra S4E12,
   *L'Immortale*, Vision dans *WandaVision*, *Sicario*) restent à instruire : obtenir
   les scénarios ou transcriptions, produire des fiches `SOURCED` avec localisateur
   précis.
3. **Droits** : `rights_review_required` est resté `true` pour les 60 extraits
   d'auteurs non tombés dans le domaine public ; la revue juridique revient à Claude.
4. **Reprendre le dédoublonnage** dès que le dépôt de consolidation sera à jour :
   `tools/global_dedup.py` se rejoue tel quel sur les corpus réimportés.

## 7. Fichiers de référence

| Fichier | Rôle |
|---|---|
| `reports/lot-9201.json` | compteurs du lot |
| `reports/lot-9201.tsv` | relecture en français, une ligne par candidat |
| `reports/dedup-global-minimax.json` | index global, doublons et voisins écartés |
| `sources/manifest-minimax.part-01.json` | les 688 sources, budgets et droits |
| `cache/minimax-lot-9201.part-0N.json` | reçus de preuve (empreinte du fragment) |
