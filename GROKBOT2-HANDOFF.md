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

---

## Phase 3 — point de reprise (checkpoint 1, 11/10/2026 vers 23:20 heure de Paris)

- Rapport : `reports/grokbot2/RAPPORT-PHASE3.md`. Statistiques : `reports/grokbot2/stats-phase3.json`. Statuts par fiche : `reports/grokbot2/status-registry.json`, à régénérer avec `python3 tools/grokbot2/phase3/registry.py .` après chaque lot.
- Fiches D : décisions dans `reports/grokbot2/decisions-phase3-D.json` (2 en E, 1 reste D ; toutes exclues).
- Audit : les 153 fiches de la phase 1 sont toutes auditées (`audit-phase2.json` pour 65, `audit-phase3.json` pour 88).
- Lots publiés : 9012 à 9018, 223 fiches acceptées. **Prochain lot : 9019.**
- Outils : `tools/grokbot2/phase3/webbuild.py`, constructeur générique pour les sources web, PDF et TXT, avec la note A–E et le niveau de témoin dans `uncertainties` ; `wsbuild.py` pour Wikisource ; `nobel.py` et `nobel_lec.py` ; `dlg.py` et `get.sh` pour les scénarios BBC ; `an/ok.json` pour les URL des discours de l’Assemblée nationale.
- Procédure par lot :
  1. écrire `l90NN.py` ;
  2. `python3 webbuild.py l90NN.py 90NN <ref> <ISO> in90NN.json` ;
  3. `python3 tools/grokbot2/dedup.py in90NN.json` ;
  4. `python3 tools/collect.py ingest in90NN.json` ;
  5. `verify` ;
  6. `registry.py` ;
  7. commit et push sur cette branche uniquement.
- Pistes de collecte restantes :
  - proverbes créoles (Gutenberg 44866, avec les gloses françaises de Hearn de 1885 : traduction attestée), en respectant le budget de 25 mots par URL ;
  - autres scénarios BBC Writersroom (une URL PDF par épisode) ;
  - discours de banquet Nobel de chimie et d’économie ;
  - lettres du Darwin Correspondence Project ;
  - textes de vie-publique.fr et elysee.fr (discours présidentiels).
- Qualité restant à faire : contrôle sur fac-similé ou édition imprimée (aucun fait à ce jour) ; langue originale des 27 fiches `und`.

## Phase 3 — checkpoint 3 (lots 9024-9028, 11/10/2026)

- Branche : `grokbot/editorial-citations-2027` ; HEAD avant ce commit : `0bebd8e09ddb25d781303723ad93f70cd563a8b9`.
- Lots ajoutés : 9024 (30), 9025 (32), 9026 (27), 9027 (27), 9028 (29) = 145 acceptées, 0 doublon rejeté par l’outil, 0 doublon flou (dedup.py contre notre corpus et celui de Grok classique).
- Phase 3 cumulée (lots 9012-9028) : 549 acceptées (A 533, B 16). Corpus Grok Bot 2 total (9001-9028) : 820 (A 679, B 29, C 109, D 1, E 2).
- Nouvelles sources :
  - Scénarios publiés par le distributeur Sony Pictures Classics (`sonyclassics.com/assets/screenplays/<slug>/<slug>-screenplay.pdf`) : The Teachers' Lounge, I'm Still Here, Parallel Mothers, The Room Next Door (versions anglaises, langue du film notée dans original_language). Deadline « Read the Screenplay » : Anatomie d'une chute (VF), Zone of Interest, Past Lives, Parasite, Triangle of Sadness (B).
  - Conférences Nobel de littérature en langue originale (`nlit/crawl.py`, `nlit/lect.json` non versionné) : pt, es, fr, tr, de, ru, nn, ko.
  - Darwin Correspondence Project : `dcp/yr.py` extrait les citations des pages « Darwin in letters » et les vérifie dans le texte de chaque lettre (`DCP-LETT-n.xml`).
  - elysee.fr (de Gaulle 1967, Sarkozy 2007 x2, Macron 2017/2024, Hollande 2015), Cahier (italiens, français, russes, écossais), Tiraboschi (bergamasque), Kraszewski, Dal.
- Audit C : les 109 notes C restantes ont déjà été tentées en phase 3 (notes d’audit dans les incertitudes). Nouvelle recherche Wikisource plein texte (21 requêtes) : aucune source indépendante trouvée. Pas de relèvement de note.
- Reprise exacte : lot suivant = 9029. Scripts dans `tools/grokbot2/phase3/` ; lancer depuis `/workspace/wq/p2` (ou une copie) : `python3 webbuild.py lXXXX.py LOT REF NOW inLOT.json`, puis `dedup.py` (corpus + `R=<candidates Grok classique>`), puis `tools/collect.py ingest`, `verify`, tests, `registry.py`.
- Attention : le budget de 25 mots par source est cumulatif (Hearn Gombo Zhèbes, Cahier pages déjà utilisées, conférences Nobel déjà citées sont presque épuisés) ; utiliser de nouvelles sections ou URL.
- Pistes non exploitées : autres scénarios Sony Pictures Classics (tester d’autres slugs), versions originales Nobel (Tokarczuk, Kertész, Müller : URL à trouver), Dal (≈150 sections restantes), discours vie-publique.fr.

## Phase 3 — checkpoint 4 (lots 9029-9031, 11/10/2026)

- HEAD de départ vérifié : `ffbd049ae583093584879307938a236b3694eb63`.
- Lots ajoutés : 9029 (38, Dal : 10 nouvelles sections), 9030 (26 : conférences Nobel — Tokarczuk en polonais original, Pinter, Morrison, Lessing, Gurnah en anglais original — et 5 sections de Dal), 9031 (20 : scénarios Sony Pictures Classics « Living » et « Jockey », 4 sections de Dal) = 84 acceptées, toutes A (témoin en ligne consulté, correspondance automatique du texte), 0 doublon outil, 0 doublon flou (corpus + `origin/grok/editorial-citations-2027:data/candidates.jsonl`).
- Après dépassement du budget de 25 mots par URL, 12 lignes candidates ont été retirées avant ingestion (9029 : 7 ; 9031 : 3 + 2 Living).
- Phase 3 cumulée (9012-9031) : 633 acceptées. Corpus Grok Bot 2 (9001-9031) : 904 (A 763, B 29, C 109, D 1, E 2) ; statuts : prête 456, revue droits 336, revue vérification 109, exclue 3.
- Horodatages (horloge du box) : début 23:50:01, ingestions 9029 23:50:48, 9030 23:52:04, 9031 23:53:15 (UTC+2). Durées par étape non séparables.
- Limites : vie-publique.fr renvoie un défi JavaScript/cookies anti-robot ; non contourné, piste abandonnée. Versions originales Kertész (hongrois) et Müller (allemand) introuvables sur NobelPrize.org (seules les allocutions de banquet en allemand). Sony Pictures Classics : 39 slugs testés, seuls `living` et `jockey` nouveaux répondent 200.
- Outils : `dahlfetch.py SECTION…` (ajoute révision + texte à `dahl/dahl.json`), `nlit/get1.py URL`. Sections de Dal utilisées : voir clés de `dahl/dahl.json` (45) ; ≈120 sections restantes.
- Reprise exacte : lot suivant = 9032. Même procédure que checkpoint 3 ; dédoublonnage Grok classique : `git show origin/grok/editorial-citations-2027:data/candidates.jsonl > /tmp/gc.jsonl` puis `dedup.py` avec `R="/tmp/gc.jsonl"`.

## Phase 3 — checkpoint 5 (lots 9032-9037, 11-12/10/2026)

- HEAD de départ vérifié : `2f61fbb08e38da4627e51efdb292d714c8f61429`.
- Priorité diversité : **0 proverbe de Dal** dans ces lots (plafond fixé à 25 % par lot).
- Lots ajoutés (acceptées / soumises) :
  - 9032 (22/29) : Chamfort (éd. Auguis 1824), Sénèque en latin, Entretiens de Confucius en chinois, Lettres persanes ;
  - 9033 (19/32) : La Bruyère (éd. Flammarion 1880), Bierce, Kenkō en japonais ;
  - 9034 (24/24) : Gracián, Machiavel (texte relu sur it.wikisource), Kalîla wa Dimna en arabe (éd. Bûlâq 1937, OCR non relu), Multatuli en néerlandais (5e éd., 1881) ;
  - 9035 (16/16) : Martial, Vieira en portugais, Cervantes (éd. 1608, non relue), Mme de Sévigné (éd. Monmerqué) ;
  - 9036 (19/20) : conférences Nobel en langue originale (Claude Simon, Neruda, Paz, Dario Fo, Cela) et Candide (éd. Garnier 1877) ;
  - 9037 (22/22) : Sénèque, livres V à VII, Confucius, Xénies de 1797 (texte relu deux fois sur de.wikisource), Kozma Proutkov.
- Bilan : 122 acceptées, toutes A, dont 12 en revue des droits (Nobel). 21 doublons officiels rejetés par l’outil (7 en 9032, 13 en 9033 dont 12 de Bierce, 1 en 9036). Environ 17 lignes retirées avant ingestion pour le budget de 25 mots par URL ; 3 passages introuvables écartés.
- Langues : fr 31, es 25, la 20, zh 18, en 8, it 6, ar 3, nl 3, ru 3, pt 2, de 2, ja 1. 23 auteurs, 54 œuvres, 72 URL sources.
- Corpus Grok Bot 2 (9001-9037) : 1 026 (A 885, B 29, C 109, D 1, E 2). Statuts : prête 566, revue droits 348, revue vérification 109, exclue 3.
- Horodatages (horloge du box, UTC+2) : début 23:54:01 ; ingestions 9032 23:55:18, 9033 23:56:47, 9034 23:57:49, 9035 23:58:33, 9036 23:59:49, 9037 00:00:54 (12/10). Durées par étape non séparables.
- Outils nouveaux : `wsx.py LANG "Titre"…` récupère la révision figée (`oldid`) et le texte dans `wsx/`. `wsh.py` fournit `WS(...)`, le constructeur générique Wikisource multilingue, utilisé par `l9032.py` à `l9037.py`.
- Leçons :
  - l’index officiel couvre largement Bierce et les maximes célèbres : viser des passages moins connus ;
  - ar.wikisource peut contenir de l’OCR non relu : ne retenir que des passages lisibles et le signaler ;
  - le japonais avec furigana (balises ruby) ne s’apparie pas : éviter ces passages.
- Pistes restantes : autres chapitres de Kalîla wa Dimna, Max Havelaar, Il Principe, Gracián (151-175, 201-300), Candide, Lettres persanes et Sévigné (volumes 4 à 14) ; livres VIII et suivants de Sénèque, livres III, IV et VI à XII de Martial ; Mo Yan et Han Kang (PDF en langue originale, Nobel), Gao (PDF chinois), Oe (PDF japonais), Soljenitsyne (PDF russe).
- Reprise exacte : **lot suivant = 9038**. Procédure inchangée. Pour le dédoublonnage Grok classique : `sed 's#^R=.*#R="/tmp/gc.jsonl"#' tools/grokbot2/dedup.py > /tmp/dedupgc.py`.

## Phase 3 — checkpoint 6 (lots 9038-9040, 12/10/2026)

- HEAD de départ vérifié : `9e7b08c00b0cf1c3b112a2fb1e8a892a86bec6d3`.
- Lots ajoutés (acceptées / soumises à l’outil) :
  - 9038 (13/13) : Sénèque livres VIII-X, Martial III-IV, Machiavel (chap. III, VI, XXIII), Candide (chap. 3, 22) ;
  - 9039 (9/14) : Gogol, *Le Révizor* (éd. académique 1951), Griboïedov, Molière (*L’Avare*, *Le Misanthrope*), discours de Gettysburg (copie Bliss, « validated »), Darwin 1859 ; 5 doublons officiels (Gogol « Чему смеетесь », Molière « manger pour vivre », Lincoln, Darwin x2) ; 2 doublons internes écartés avant ingestion (Griboïedov, déjà en C dans la phase 1 : candidats à reclasser A avec cette source) ;
  - 9040 (14/14) : Gogol actes II et IV (répliques moins connues), Molière *L’Avare* I, Gracián 151-250.
- Bilan : 36 acceptées, toutes A (transcriptions Wikisource figées par `oldid`, fac-similé non contrôlé), 0 en revue des droits. Écartées avant ingestion : 6 pour le budget de 25 mots par URL, 2 passages non appariés (tiret typographique, mauvais chapitre), 1 pour source déjà utilisée (Max Havelaar, chap. 1 : budget et manifeste figés).
- Corpus Grok Bot 2 (9001-9040) : 1 062 (A 921, B 29, C 109, D 1, E 2). Statuts : prête 602, revue droits 348, revue vérification 109, exclue 3. Phase 3 nouvelles acceptées : environ 791.
- Leçons : les citations célèbres (Lincoln, Darwin, Molière) sont déjà dans l’index officiel ; réutiliser une URL déjà au manifeste fait échouer l’ingestion (« Source changed ») ; les vers numérotés de Wikisource (« 580L’art ») ne s’apparient pas.
- Pistes : Gogol actes I/III/V (budget restant), Gracián 251-300, Sévigné vol. 4-14, Lettres persanes, Kalîla wa Dimna, PDF Nobel (Gao, Oe, Soljenitsyne, Mo Yan), Origin chap. IV-XIII ; reclasser en A les deux Griboïedov de phase 1 (`w2-f38768e6641f1aec1cf74844`, `w2-e1f6cd35230a752004dd515b`) via la page « Горе от ума (Грибоедов)/Версия 2 ».
- Reprise exacte : **lot suivant = 9041**. Lancer depuis `/workspace/wq/p2` ; `l9040.py` montre comment réutiliser les constructeurs (`exec` des en-têtes de `l9034.py`, `l9039.py`).

## Phase 3 — checkpoint 7 (lots 9041-9049, 12/10/2026) — jalon des 1 000 franchi

- HEAD de départ vérifié : `9c9cd65bf4cb8d701593b8453a315f1bcbd0367f` (local = origin).
- Lots ajoutés (acceptées / soumises à l’outil) :
  - 9041 (28/28) : Lettres persanes (lettres 28-144, éd. Lefèvre 1873, textes « validés »), Gracián 251-300 ;
  - 9042 (18/18) : Darwin, *Origin* chap. IV-XI ; Sévigné vol. 4-10 (auteur de chaque passage vérifié par l’en-tête de lettre de l’édition : 2 passages sont en réalité de Bussy-Rabutin et des Coulanges, attribués comme tels) ;
  - 9043 (17/17) : discours et lettres historiques (Lincoln ×3, Douglass, Washington, Kennedy, F. D. et T. Roosevelt, Zola « J’accuse…! », Jaurès 1903, Gambetta 1871, Galilée à Christine de Lorraine) ; Élisabeth Ire à Tilbury classée **B** (page sans source, texte connu par une lettre de 1691) ;
  - 9044 (20/22) : explorateurs et savants (Darwin, *Beagle* ; journal de Scott ; Franklin, *Autobiographie* ; Faraday, *Chemical History of a Candle*) ; 2 doublons officiels (Scott « awful place » et « may be some time », déjà dans l’index) ;
  - 9045 (28/28) et 9046 (25/25) : séries et films britanniques contemporains via les scénarios publiés par BBC Writersroom (Bodyguard, Detectorists, Happy Valley, Life on Mars, Luther, Made in Dagenham, Peaky Blinders II, People Just Do Nothing, Rev., Spooks, Ashes to Ashes, Line of Duty, The Night Manager, Years and Years, Normal People, The Mirror and the Light) : toutes `protected=true`, statut « à revoir (droits) » ; scénariste absent du PDF pour Life on Mars s1e4 et Spooks s6e1 (signalé dans `uncertainties`) ;
  - 9047 (36/36) et 9048 (32/32) : Leopardi, *Pensieri* (it.wikisource, « riletto e controllato » sur l’édition Laterza 1932), Lettres persanes (lettres 5-145) ;
  - 9049 (10/10) : Kalîla wa Dimna, 5 nouveaux chapitres (OCR non relu : seuls des passages lisibles retenus), Faraday leçons IV-V.
- Bilan de la session : **214 acceptées** (A 213, B 1), 216 soumises, 2 doublons officiels, 8 lignes retirées avant ingestion pour le budget de 25 mots par URL, 3 répliques d’abord non appariées (mauvais PDF Line of Duty) corrigées avant ingestion. 155 sources primaires distinctes (toutes nouvelles au manifeste), 0 source secondaire, 37 auteurs, 154 œuvres/épisodes. Langues : en 95, fr 59, it 46, ar 8, es 6. 155 traductions françaises de travail (non officielles). 53 fiches protégées (scénarios BBC) en revue des droits ; 161 prêtes pour un usage éventuel.
- **Phase 3 (lots 9012-9049) : 1 005 fiches acceptées** (A 988, B 17) — premier jalon atteint.
- Corpus Grok Bot 2 (9001-9049) : 1 276 (A 1 134, B 30, C 109, D 1, E 2). Statuts : prête 763, revue droits 401, revue vérification 109, exclue 3.
- Griboïedov : les deux fiches désignées au checkpoint 6 (`w2-f38768e6641f1aec1cf74844`, `w2-e1f6cd35230a752004dd515b`) ne sont **pas** des fiches C de phase 1 : elles appartiennent aux lots 9009 et 9011 et étaient déjà A. Corroboration par la page « Горе от ума (Грибоедов)/Версия 2 » documentée dans `reports/grokbot2/decisions-phase3-griboedov.json` ; aucune modification de fiche. Aucune fiche Griboïedov de phase 1 n’existe dans le registre.
- Gogol, actes I/III/V : non exploitables (URL déjà au manifeste depuis le lot 9039 ; réutiliser une URL fait échouer l’ingestion).
- Horodatages (horloge du box, UTC+2) : début 00:05:56 ; ingestions 9041 00:07:06, 9042 00:08:05, 9043 00:09:05, 9044 00:10:17, 9045 00:11:17, 9046 00:11:57, 9047 00:13:29, 9048 00:14:06, 9049 00:14:37. Ces intervalles paraissent très courts au regard du nombre d’opérations effectuées : à traiter avec prudence. Durées par étape non séparables.
- Outils : `run.sh LOT` (construction + dédoublonnage interne et Grok classique), `pub.sh LOT "message"` (vérification HEAD = origin, ingestion, verify, tests, registre, commit, push), `dl.py` (extraction des répliques d’un scénario BBC), `hdr.py` (en-tête de lettre Sévigné), `pick.py`, `srch.py`. `wsx.py` corrigé : les noms de fichiers incluent un hachage du titre (les longs titres se télescopaient).
- Pistes restantes : scénarios BBC non encore exploités (inside-no9 s1e2 et s3e2, still-game s7e1, men-behaving-badly s6e1, power-of-the-dog : format PDF non extrait par `dl.py`, à lire autrement) ; Sévigné vol. 11-14 (titres Wikisource à retrouver, l’API renvoie une erreur) ; Darwin *Origin* XII-XIII et *Beagle* autres chapitres ; Franklin sections 17+ ; Kalîla wa Dimna (autres chapitres, OCR) ; PDF Nobel (Gao, Oe, Soljenitsyne, Mo Yan) ; discours de Hugo (page « LA MISÈRE » ne contient pas le discours de 1849 attendu).
- Reprise exacte : **lot suivant = 9050**. Depuis `/workspace/wq/p2` : écrire `l9050.py`, puis `./run.sh 9050` et `./pub.sh 9050 "message"`.

## Phase 3 — checkpoint 8 (lots 9050-9063, 12/10/2026)

- HEAD de départ vérifié : `9934fd658856faa9ef99f5e25bf7b192193ef927` (local = origin).
- Dédoublonnage Grok classique rafraîchi (lecture seule) : `origin/grok/editorial-citations-2027` = `f2ce19c` (lot 792, 3 176 lignes dans `data/candidates.jsonl`). Recontrôle des lots 9041-9049 (216 propositions) contre ce snapshot : **0 recoupement** (exact ou flou, `dedup.py`). Lots 9050-9063 : 0 recoupement avec Grok classique.
- Lots ajoutés (acceptées / soumises à l’outil) :
  - 9050 (11/11) : Darwin, *Origin* XII-XIII ; Franklin, *Autobiographie* sections 17-18 ; Collodi, *Pinocchio* (ch. 4, 16) ; Tchekhov, « La Mort d’un fonctionnaire » ;
  - 9051 (17/17) : *Pinocchio* (ch. 1, 5, 17, 18) ; Tchekhov (« Le Malfaiteur », « Un nom de cheval », « Le Registre des réclamations », « Le Sous-officier Prichibéïev ») ;
  - 9052 (10/10) : Hašek, *Švejk* (éd. 1983) ; Larra, « Vuelva usted mañana », « El castellano viejo » ;
  - 9053 (11/11) : *Švejk*, 8 autres chapitres (locuteur vérifié dans le contexte ; répliques d’attribution incertaine écartées) ;
  - 9054 (19/19) : *Pinocchio*, 17 autres chapitres (« riletto e controllato ») ;
  - 9055 (14/14) et 9056 (15/15) : Machado de Assis, *Memórias Póstumas de Brás Cubas* (éd. 1881) ;
  - 9057 (14/14) : Tucholsky (*Weltbühne* 1932), Kraus (*Fackel* 1911), Mühsam (1904), Hebbel (*Gartenlaube* 1887), Kafka (éd. Brod 1931) ;
  - 9058 (9/9) : Lu Xun (« Ah Q », « Kong Yiji ») en chinois ; Caragiale en roumain (pages OCR non relues, passages lisibles) ;
  - 9059 (6/6) : scénarios BBC Writersroom restants (Men Behaving Badly s6e1, Inside No. 9 s3e2, Still Game s7e1) — `protected=true` ; nouveau parseur `dl2.py` (format « NOM: ») ;
  - 9060 (4/5) : conférences Nobel en PDF original, Mo Yan (chinois) et Han Kang (coréen) — `protected=true` ; 1 doublon de réserve rejeté par l’outil (Han Kang) ;
  - 9061 (5/5) : Hugo, discours « Détruire la misère » (1849, page d’extraits sans édition source : signalé) et « Liberté de l’enseignement » (1850, *Actes et paroles*, Hetzel) ;
  - 9062 (11/11) : Kalîla wa Dimna (3 chapitres nouveaux, OCR) ; Darwin, *Beagle* (7 chapitres nouveaux) ;
  - 9063 (9/9) : Krasicki, *Bajki i przypowieści* (éd. Sanok 1856), en polonais.
- Bilan de la session : **155 acceptées** (toutes A), 156 soumises, 1 doublon outil. Écartées avant ingestion : 6 pour le budget de 25 mots par URL (9050 : 4 ; 9052 : 1 ; 9058 : 1), 1 phrase non appariée (Mo Yan : phrase coupée par un saut de ligne du PDF). 109 URL sources nouvelles (toutes primaires), 0 secondaire, 22 auteurs, 107 œuvres/chapitres/épisodes. Langues : it 30, pt 29, en 18, cs 17, de 14, ru 12, pl 9, zh 7, fr 5, es 4, ro 4, ar 4, ko 3 ; 151 traductions françaises de travail (non officielles). 10 fiches protégées en revue des droits ; 145 prêtes pour un usage éventuel.
- **Phase 3 (lots 9012-9063) : 1 160 fiches acceptées.** Corpus Grok Bot 2 (9001-9063) : 1 431 (A 1 289, B 30, C 109, D 1, E 2). Statuts : prête 908, revue droits 411, revue vérification 109, exclue 3.
- Horodatages (horloge du box, UTC+2) : début 00:15:37 ; ingestions 9050 00:16:24, 9051 00:17:01, 9052 00:17:40, 9053 00:18:15, 9054 00:19:07, 9055 00:20:14, 9056 00:20:29, 9057 00:21:18, 9058 00:22:03, 9059 00:22:58, 9060 00:23:56, 9061 00:24:30, 9062 00:25:09, 9063 00:25:46. Même réserve qu’au checkpoint 7 : ces intervalles paraissent courts au regard des opérations ; durées par étape non séparables.
- Limites : aucune vérification sur fac-similé par Grok Bot 2 (le niveau « relu » cité est celui des contributeurs Wikisource) ; Caragiale et Kalîla wa Dimna = OCR non relu ; Oe (PDF japonais) et Gao (PDF chinois) non extractibles (texte image) ; Soljenitsyne : PDF partiel (OCR, césures) écarté ; Inside No. 9 « Silent Night » quasi sans dialogue ; scénarios BBC désormais épuisés (toutes les URL de `bbc/l_*.txt` utilisées).
- Pistes : autres nouvelles de Tchekhov et chapitres de *Švejk* (≈15 non utilisés), autres fables de Krasicki (≈50), *Brás Cubas* (≈70 chapitres non utilisés), Lu Xun (autres nouvelles de 《呐喊》), Caragiale (Momente și schițe), de.wikisource catégorie « Aphorismus » (Lichtenberg « Die Natur »), Kalîla wa Dimna (خطبة الكتاب, باب برزويه : OCR).
- Reprise exacte : **lot suivant = 9064**. Depuis `/workspace/wq/p2` : écrire `l9064.py`, puis `./run.sh 9064` et `./pub.sh 9064 "message"`. Avant reprise : `git show origin/grok/editorial-citations-2027:data/candidates.jsonl > /tmp/gc.jsonl` puis `sed 's#^R=.*#R="/tmp/gc.jsonl"#' tools/grokbot2/dedup.py > /tmp/dedupgc.py`.
- Contrôle final (après publication) contre `origin/grok/editorial-citations-2027` = `27ddd05` (lot 793, 3 180 lignes) pour les lots 9041-9063 : aucun doublon exact ; 2 rapprochements flous à 0,55 pour *Brás Cubas* XVI (« Viver não é a mesma coisa que morrer »), dus à la formule française « n’est pas la même chose que » dans des traductions sans rapport : faux positifs, aucune action.

## Phase 3 — checkpoint 9 (lots 9064-9073, 12/10/2026)

- HEAD de départ vérifié : `e693d1f17691d63dda56e2415bad0de0f9b21c41` (local = origin). Aucune écriture sur `main` ni `grok/editorial-citations-2027`, aucune fusion, aucun force-push.
- Dédoublonnage Grok classique (lecture seule) : snapshot de départ `27ddd05` (3 180 lignes) ; contrôle final contre `b1c216e` (3 183 lignes) : 0 recoupement pour les 10 lots.
- Lots (acceptées / soumises à l’outil, toutes acceptées, 0 doublon outil) :
  - 9064 (16) : Tchekhov, 8 nouvelles (« Caméléon », « Le Gros et le Maigre », « Une nature molle », « Chirurgie », « L’Orateur », « Trop salé », « Une fille d’Albion », « Le Masque ») ;
  - 9065 (12) : *Brás Cubas*, 12 chapitres nouveaux ;
  - 9066 (8) : Lu Xun, « Le Pays natal », « Le Remède », « Tempête dans une tasse de thé », « Fête des bateaux-dragons », « Journal d’un fou » (zh) ;
  - 9067 (4) : *Švejk*, « Anabase de Budějovice », « Švejk simulateur » ;
  - 9068 (6) : Poincaré, Claude Bernard, Lavoisier, Galilée (éd. Favaro), Louise Michel (défense de 1883) ;
  - 9069 (4) : Darwin, *Descent of Man* (fac-similé contrôlé par Grok Bot 2) ; Bolívar (Angostura) et Martí (« Nuestra América ») **classés B** : pages Wikisource sans édition source ;
  - 9070 (12) : Krasicki, 12 fables nouvelles ;
  - 9071 (6) : scénarios Sony Pictures Classics, *The Father* (2020) et *The Climb* (2019) — protégés, revue des droits ;
  - 9072 (7) : proverbes bergamasques (Tiraboschi, 1875 ; transcription non relue) ;
  - 9073 (6) : Tchekhov, « L’Homme à l’étui » (texte de *Русская мысль*, 1898), « Les Groseilles », « La Chérie », « Le Français stupide ».
- Bilan de la session : **81 acceptées** (A 78, B 3), 81 soumises, 0 doublon outil. Écartées avant ingestion : 6 pour le budget de 25 mots par URL (Brás Cubas 2, Švejk 2, Tiraboschi 2), 1 non appariée (Lu Xun, « 故鄉 » : caractère invisible U+200B dans la transcription). 6 fiches protégées (revue des droits).
- Corpus Grok Bot 2 (9001-9073) : **1 512** (A 1 367, B 33, C 109, D 1, E 2). Statuts : prête 983, revue droits 417, revue vérification 109, exclue 3. Phase 3 (9012-9073) : 1 241 fiches. NB : le registre range les fiches B non protégées en « prête » ; les 3 B de cette session (Bolívar, Martí ×2) devraient être revues avant toute exploitation.
- Ré-audit périodique : 45 fiches tirées au hasard (graine 20261012) dans les lots 9012-9063, rechargement live des URL de preuve : 45/45 retrouvées. Contrôle sur fac-similé (image DjVu lue directement) : 8 fiches, 8 conformes ; une coquille de transcription validée détectée chez Darwin (« indedible » pour « indelible »). Détail : `reports/grokbot2/audit-phase3-session4.json`.
- Horodatages (horloge du box, UTC+2) : début 00:26:45 ; ingestions 9064 00:27:21 … 9073 00:35:38 (voir `tools/grokbot2/phase3/timing3.log`). Même réserve que précédemment : ces intervalles paraissent très courts au regard du travail effectué ; durées par étape non séparables ; ne pas en tirer de cadence.
- Pistes : Tchekhov (autres nouvelles ; préférer les pages « ПСС 1975 »), Krasicki (≈150 fables non utilisées), *Brás Cubas* (≈55 chapitres), Tiraboschi (autres sections, budget 25 mots par section), autres scénarios Sony Pictures Classics (URL `assets/screenplays/<slug>/<slug>-screenplay.pdf`), Poincaré/Claude Bernard (autres chapitres), Caragiale. Corriger éventuellement le contrôle live (ne pas insérer d’espace aux balises pour le chinois).
- Reprise exacte : **lot suivant = 9074**, même procédure (`l9074.py`, `./run.sh 9074`, `./pub.sh 9074 "message"` depuis `/workspace/wq/p2`).

<!-- REPRISE-COURANTE-START -->
## REPRISE COURANTE

Les lignes plus anciennes qui annoncent le lot 9074 sont périmées. Reprendre ici.

- Branche exclusive : `grokbot/editorial-citations-2027` (fast-forward uniquement, pas de PR, pas de fusion).
- Dernier lot publié : **9129**
- SHA de ce lot : `daf984c4db63261055fa2996d522d3d93960e176`
- Parent avant le lot : `d2c2914666c2612bfb8e514ccff024b3713bdfdd`
- Phrases prêtes dans le fichier d'entrée : 14 ; langues : fr ; mots témoins : 160
- Œuvres du lot : Les Misérables
- Prochain lot : **9130**
- Filtre de sélection : `gnomic-v1` (phrases générales, 8–24 mots, page Wikisource rouverte). Ce n'est pas une sélection éditoriale finale.
- Préfixes sans pages ou déjà parcourus : Madame Bovary/, Salammbô/
- Faible rendement (laissés de côté) : aucun
- Pages ouvertes sans phrase retenue (ne pas les rouvrir avec le même filtre) : 166
- Prochaines pistes : fr:L’Éducation sentimentale; fr:Bouvard et Pécuchet; fr:Trois contes; fr:Le Rouge et le Noir; fr:La Chartreuse de Parme; fr:Les Misérables; fr:Notre-Dame de Paris; fr:L’Homme qui rit; fr:Les Travailleurs de la mer; fr:Quatrevingt-treize; fr:Germinal; fr:L’Assommoir; Puis : Zola (La Curée, Pot-Bouille, L'Œuvre), Balzac suite, Dumas, Sand, Maupassant (Bel-Ami, Une vie), Dickens suite, Tolstoï Guerre et paix, Proust si pages séparées, Aozora (Ōgai, Higuchi, Nakajima, Kajii), Eça (O Crime do Padre Amaro), Pirandello novelle, Strindberg, Lagerlöf.
- Outil : `tools/grokbot2/phase3/pipe.py` ; file : `queue_works.json` ; état : `reports/grokbot2/queue-state.json`.
- Contrôle au moment du push : `python3 tools/collect.py verify` et `python3 -m unittest discover -s tests`.
- Correction durable : `w2-8370557de28142f199346310` est l’épigraphe de Chamfort (« toute idée publique »), lue dans le Dictionnaire des idées reçues, pas une phrase de Flaubert. Si la page nomme un autre auteur juste après la phrase, ne pas garder l’auteur du volume.
- Lecture humaine obligatoire avant ingestion : le filtre `gnomic-v1` laisse passer du récit. Écarter les phrases coupées, les pages d’apparat (notes, presse, procès, « auteurs contemporains ») et les épigraphes mal attribuées.
- Titres Wikisource sans chapitres séparés (ne pas insister) : L’Éducation sentimentale, Trois contes.
- Session 9083–9085 : 79 fiches A, roman français. Ne pas enchaîner un autre roman français du XIXe.
- Lot 9086 : Voltaire, Dictionnaire philosophique, 41 fiches A, SHA `cd0c3ac92ff6225fd10f24b99d3ee0d8a6a76e3d`.
- Lot 9087 : Bacon, Essays, 36 fiches A (message de commit « 37 » inexact), SHA `8c3b9fd3727d6f5bef84981015664e766480138f`, traductions de travail. « Revenge is a kind of wild justice » déjà à l’index officiel.
- Lot 9088 : Pascal, Pensées, Desprez 1670, 25 fiches A, SHA `7e426f4e63267227a53f3ce5d792360604904f2c`.
- Lot 9089 : Bierce, The Devil’s Dictionary, 26 fiches A, SHA `8f82952ee4dc51075436daa7701f064426f73440`. Réutiliser les sources du lot 9033 sans les réécrire ; respecter le budget déjà entamé. Ne pas reprendre l’entrée « AFRICAN ».
- Pudd’nhead Wilson : épigraphes du calendrier déjà dans l’index officiel, sauf quelques phrases trop longues pour 25 mots. Lichtenberg et Goethe Maximen : pas de sous-pages. Gracián : une douzaine d’URL. Reste utile en pages uniques (25 mots) : Vauvenargues (3), La Rochefoucauld, Wilde Phrases and Philosophies, Pascal XXVIII–XXXII. Outil : `maxims.py`.
- SHA antérieurs : 9083 `59c4667b4d4f6e26f8bec6f05fe052a3c73ce63c`, 9084 `3716e46790a04ad3312788d206b14c5ab7f3b852`, 9085 `33e0ba7c614c9dea9e26e727f6cf8a427a7ede91`.
- Session 9122–9129 : 9122 Voltaire, *Candide* (Beuchot 1829), 12, `acd6164714ba8057ae6e7a009ba28b866ea42df7` ; 9123 Tolstoï, *Anna Karénine* I, 14, `0a6a4ea7a85a7007dad584c84874411983547cf6` ; 9124 Hugo, *Les Misérables* I.1–2, 14, `524b501850e6b393b43befad73f6c11cead52983` ; 9125 Stevenson, *Treasure Island*, 14, `d61589c1ca5b5cd6d85eee7ab6deb6df5d7aa00f` ; 9126 Dickens, *A Tale of Two Cities*, 14, `1d1bbbcebd8e1613fff698f59dfcf29db296bd24` ; 9127 Gogol, *Âmes mortes* I, 12, `f6200b06096b0467d921c0b1176049e3a2f46083` ; 9128 *Anna Karénine* II, 14, `feb526c0fb017c336753a25d703d8caa813d8d6e` ; 9129 *Misérables* I.4–5, 14, `daf984c4db63261055fa2996d522d3d93960e176`.
- *Guerre et paix* : chaque « chapitre » Wikisource contient tout le livre (même phrase partout) : ne pas moissonner ainsi. *Tristram Shandy* : phrases trop longues, l’en-tête « Laurence Sterne » pollue le plus court extrait. *Quichotte* 1842 : 5 phrases courtes sur 30 chapitres. *Huckleberry Finn*, *Gulliver*, *Werther* : pas de chapitres séparés sur les préfixes vus. Pour Tolstoï et Gogol, le nom est dans le titre de la page. Prochain lot **9130**.
- Session 9096–9101 : Confucius (Legge) 19 `5d0d50d` ; Marc Aurèle (Long) 17 `32f3628` ; Wilde pièces 14 entrées `91430c8` ; Épictète I–III (Long) `d4d3559`, `43f57a4`, `2050cee`.
- Session 9114–9121 : Moby 82-135 14 `5dfe088` ; Fortunata 14 `3564b3f` ; Eyre suite 13 `8904ba3` ; Austen suite 12 `097ec04` ; Promessi suite 12 `3ff819f` ; Dostoïevski I-II `ac4957b`, III-IV `7815ed5`, V-VI `081442a`, 12 chacun. Le nom est dans le titre de page, pas dans le corps. Épilogue sans phrase courte. Prochain lot 9122.
<!-- REPRISE-COURANTE-END -->





























































































