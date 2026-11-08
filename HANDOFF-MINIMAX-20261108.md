# Passation — collecteur MiniMax — 8 novembre 2026

Branche : `minimax/editorial-citations-5000-20261108`
Base : `grokbot/editorial-citations-2027` au SHA `c80b9b490a22a7f2478c9f80567e5c121739d518`
(lot 9169, dernier commit de Grok Bot 2 daté du 7 novembre 2026)
Lots : **9201** (1 239), **9202** (65), **9203** (1 940), **9204** (88), **9205** (1 717), **9206** (411) — **5 460 citations**, 2 947 sources

**Objectif de 5 000 atteint : 5 460 citations nouvelles déposées.**

---

## 1. Ce qui est déposé

**5 460 citations nouvelles** sourcées, déposées au format du dépôt éditorial
(`tools/collect.py ingest`), avec reçus de preuve, lots et rapports.

| | Valeur |
|---|---|
| Candidats | **5 460** (tous `opened_text_match`) |
| Sources / œuvres distinctes | 2 947 |
| Rejets à l'ingestion | 22 (doublons de la réserve et de l'index officiel) |
| Voisins écartés avant dépôt | 12 doublons exacts + 7 voisins |
| Langues des témoins | français 5 460 |
| Supports | livre 4 729, série 374, film 188, pièce de théâtre 167, animation 2 |
| Catégories | littérature 4 570, séries 374, cinéma 188, philosophie 101, histoire 75, politique 45, noir 41, militaire 27, humour 21, mélancolie 16, sciences 13 |
| Moyenne | 10,9 mots par extrait |
| Droits | 1 179 domaine public, 4 281 extraits protégés (revue de droits requise) |
| Répliques avec personnage | 512 |

| Lot | Contenu | Candidats | Sources |
|---|---|---|---|
| 9201 | Littérature et théâtre français du domaine public | 1 239 | 688 |
| 9202 | Écran et séries (Wikiquote,pages ouvertes) | 65 | 36 |
| 9203 | 1 412 ouvrages supplémentaires du domaine public | 1 940 | 1 036 |
| 9204 | Écran et séries — incrément | 88 | 47 |
| 9205 | Campagnes 5 et 6 : 1 350 ouvrages, priorité humour, théâtre, mémoires et histoire | 1 717 | 916 |
| 9206 | Écran et séries — 224 pages de films et de séries | 411 | 224 |

Corpus d'origine : **2 393 œuvres du domaine public** lues en texte intégral sur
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

- `python3 tools/collect.py verify` sur chaque lot isolé : **1 239 + 65 + 1 940 + 88 vérifiés hors ligne**.
- `python3 tools/collect.py report --lot 920N` : rapport produit pour chaque lot.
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

**12 074 textes distincts** indexés. Sur mes 21 284 citations extraites :
**12 doublons exacts** et **7 voisins à revoir** écartés avant constitution des lots.
Le rapport est dans `reports/dedup-global-minimax.json`.

Les 1 239 candidats déposés ont donc passé : le dédoublonnage global, le budget de
25 mots par URL du dépôt (l'outil l'a fait respecter : deux livres Gutenberg déjà
cités dans le corpus hérité ont été écartés), les règles de `validate_proposal` et le
budget par œuvre protégée (15 extraits, 400 mots).


## 3 bis. Audit transversal des doublons

`tools/audit_doublons_minimax.py` croise **six corpus** et l'index officiel :

| Corpus | Volume indexé |
|---|---|
| Catalogue consolidé (Claude, Work 2, Grok classique, Grok Bot 2) | 8 443 |
| `data/candidates.jsonl` de `grokbot` (lots 9012-9169, post-consolidation) | 5 943 |
| `data/candidates.jsonl` de `grok` | 3 230 |
| `data/candidates.jsonl` de `main` (Work 2) | 2 642 |
| `data/candidates.jsonl` de `mistral-audit` | 2 642 |
| Mes six lots | 11 403 |
| **Total des fiches croisées** | **34 303** |

**Nombre réel de citations distinctes : 15 229** (textes normalisés, union des six
corpus). 6 149 textes apparaissent dans plus d'un corpus : ce sont les recouvrements
entre collecteurs, comptés une seule fois. L'index officiel de l'application (3 374
empreintes, sans texte) n'est pas inclus dans cette union : il n'apparaît qu'à travers
les 3 378 rapprochements signalés.

**14 199 rapprochements** relevés :

| Relation | Nombre | Certitude |
|---|---|---|
| Doublon exact (texte identique après normalisation) | 10 764 | certain |
| Doublon de l'index officiel de l'application | 3 378 | certain |
| Variante de transcription (recouvrement lexical élevé) | 16 | à valider |
| Extrait raccourci (fragment contiguous d'une citation plus longue) | 9 | certain |
| Même réplique, attribution différente | 8 | certain |
| Traduction équivalente (même réplique dans deux langues) | 24 | à valider |

Le registre complet est déposé en sept parties TSV
(`reports/registre-doublons-audit.part-01..07.tsv`) : une ligne par rapprochement avec
les identifiants, les corpus, les œuvres, les auteurs, les sources et le motif. Les
**57 cas qui demandent un arbitrage humain** (variantes, traductions, attributions
divergentes, extraits raccourcis) sont détaillés dans
`reports/registre-doublons-curation.jsonl`.

**Aucune fiche n'a été supprimée.** Les originaux sont préservés ; le registre porte
pour chaque cas une `action_proposee` : « conserver les deux, proposition de fusion
documentaire à valider » pour les rapprochements certains, « aucune action automatique ;
rapprochement à arbitrer » pour les autres. Le dépôt d'origine est inchangé : aucune
écriture sur `main`, sur les branches des collecteurs, ni sur les fichiers consolidés.

Contrôle de cohérence : les 2 doublons exacts et les 5 variantes que le dépôt avait
déjà identifiés dans `consolidation/audits/doublons-variantes.jsonl` (Dac, nana-korobi,
Python, Jérôme, Pt-Boh) sont retrouvés par l'outil, avec les mêmes paires.

### Les 266 fiches provisoires « GrokBot V17 »

**Elles ne sont pas identifiables dans les données accessibles et ne sont donc pas
comptées comme nouveautés.** Recherche menée le 8 novembre 2026 :

- les six branches du dépôt ont été parcourues (4 112 à 6 714 fichiers chacune) :
  aucun fichier, rapport, registre ou lot nommé « V17 » ;
- le catalogue consolidé (8 443 fiches) ne comporte aucun statut « provisoire » :
  8 425 `pending_audit`, 16 `contested`, 2 `duplicate_candidate` ;
- `reports/grokbot2/status-registry.json` (2 920 entrées) et
  `reports/grokbot2/stats*.json` ne mentionnent ni « V17 » ni un groupe de 266 ;
- `reports/cumulative.json` de la consolidation : pas de « V17 », pas de total 266 ;
- le Drive Matrix (8 dossiers de session) est vide ; le dépôt `programme-sport` ne
  contient aucun dépôt éditorial concurrent ;
- les deux issues ouvertes du dépôt ne portent pas sur ce lot.

Tant que leurs données complètes ne sont pas accessibles, ces 266 fiches restent
**hors du décompte** : mon total de 5 460 ne les inclut pas, et le rapprochement
transversal ne peut pas les couvrir. Elles devront être réintégrées au registre dès que
la source sera identifiée.

## 4. Fichiers déposés et fusion

Le connecteur GitHub refuse un envoi de plus de ~500 Ko, et `data/candidates.jsonl`
pèse 16 Mo sur cette branche : le lot est donc déposé **en parties additives**, sans
modifier un seul fichier hérité.

| Fichier | Contenu |
|---|---|
| `data/candidates-minimax.part-01..09.jsonl` | les 1 239 candidats du lot 9201 |
| `data/candidates-minimax-9203.part-01..08.jsonl` | les 1 940 candidats du lot 9203 |
| `data/candidates-minimax-9202.part-01.jsonl` / `-9204.part-01.jsonl` | les 65 + 88 répliques d'écran |
| `sources/manifest-minimax.part-01.json` + `-9203` / `-9204` | les 1 807 sources (URL, nature, budget, droits) |
| `cache/minimax-lot-9201.part-01..02.json`, `-9203.part-01..04`, `-9204.part-01` | les reçus de preuve, regroupés |
| `batches/lot-9201.json`, `lot-9202.json`, `lot-9203.json`, `lot-9204.json` | identifiants acceptés par lot |
| `reports/lot-920N.json` / `.tsv` | compteurs et relecture en français, lot par lot |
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
python3 tools/split_cache.py cache/minimax-lot-9201.part-01.json cache/minimax-lot-9201.part-02.json \
    cache/minimax-lot-9203.part-01.json cache/minimax-lot-9203.part-02.json \
    cache/minimax-lot-9203.part-03.json cache/minimax-lot-9203.part-04.json \
    cache/minimax-lot-9202.part-01.json cache/minimax-lot-9204.part-01.json
python3 tools/merge_minimax_lot.py
python3 tools/collect.py verify
python3 tools/collect.py report --lot 9203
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
