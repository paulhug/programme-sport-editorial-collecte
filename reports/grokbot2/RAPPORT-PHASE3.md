# Grok Bot 2 — Phase 3 (point de contrôle 1)

Branche : `grokbot/editorial-citations-2027`. Départ vérifié : `f35a6384b4d134944c78fbce82be32943d1a88bd`. Rien n’a été poussé sur `main` ni sur `grok/*` ; aucun merge, aucun force-push. Les fichiers de Grok classique n’ont pas été modifiés.

Statistiques recalculées depuis le dépôt : `reports/grokbot2/stats-phase3.json` et `reports/grokbot2/status-registry.json` (régénérable avec `python3 tools/grokbot2/phase3/registry.py .`).

## 1. Les 3 fiches D (décisions : `reports/grokbot2/decisions-phase3-D.json`)
| Fiche | Décision | Preuve |
|---|---|---|
| Montaigne, « Je veux que la mort me trouve plantant mes choux » | D → **E, exclue** ; texte exact versé en nouvelle fiche (lot 9012, A) | Essais I, 19, éd. Michaud 1907 (Wikisource oldid 14242508) : « Ie veux qu’on agisse […] et que la mort me treuue plantant mes choux » |
| Shackleton, « Better a live donkey than a dead lion » | D → **E, exclue** ; formulation de Mill versée (lot 9012, B) | H. R. Mill, *The Life of Sir Ernest Shackleton* (1923), p. 159 (OCR Internet Archive) : « I thought you would like a living donkey better than a dead lion. » |
| Jaws, « hot lunch », attribuée à Brody | **reste D, exclue** | Le scénario (IMSDb) donne une réplique voisine à Hooper ; pas de transcription officielle du film pour trancher |

Les trois fiches restent dans `data/candidates.jsonl`, avec dans leurs `uncertainties` la mention « EXCLUE de tout export public ». Le registre de statut les classe `exclue`.

## 2. Audit des fiches de la phase 1 qui n’avaient pas encore été auditées (`reports/grokbot2/audit-phase3.json`)
Les 88 fiches restantes ont été auditées. Les 153 fiches de la phase 1 sont donc toutes auditées.
- **A : 1** (Orwell, *1984*, vérifié sur Project Gutenberg Australia ; l’ellipse de la fiche remplace l’incise « wrote Winston »).
- **C : 87.** La recherche de l’expression exacte dans le Wikisource de la langue n’a rien donné. Pour les films, les scénarios IMSDb disponibles ont été consultés sans trouver de correspondance. Marc Aurèle : la traduction anglaise de la fiche n’est ni celle de Long ni celle de Casaubon (Gutenberg 2680 et 15877).
- Ces fiches sont surtout des répliques de films ou séries protégés (61) et des proverbes (26). Aucune source primaire légale n’existe pour la plupart. Elles restent `à_revoir (vérification)`.

## 3. Collecte (lots 9012–9018)
223 fiches acceptées, 2 doublons rejetés à l’ingestion (Strickland, déjà présente ; Sherlock « sociopath », déjà dans l’index officiel) et 1 quasi-doublon retiré à la main (variante du proverbe de l’omelette, proche d’une fiche Disco Elysium).

| Lot | Contenu | Acceptées |
|---|---|---|
| 9012 | Corrections Montaigne et Shackleton + discours de banquet Nobel de littérature 1952–2022 | 31 |
| 9013 | Discours de banquet Nobel de physique et de médecine | 31 |
| 9014 | Conférences Nobel de la paix 1950–2023 | 35 |
| 9015 | Correspondances : Van Gogh (édition Van Gogh Museum/Huygens) et Darwin (Darwin Correspondence Project) | 30 |
| 9016 | Séries et films britanniques contemporains, scénarios publiés par BBC Writersroom | 29 |
| 9017 | Grands discours parlementaires (site de l’Assemblée nationale), 1789–1999 | 38 |
| 9018 | Séries britanniques, 2e série (BBC Writersroom) | 29 |

- **Domaines** : nobelprize.org 95, bbc.co.uk 58, assemblee-nationale.fr 38, vangoghletters.org 23, darwinproject.ac.uk 7, Wikisource 1, archive.org 1. **Sources distinctes : 209** (208 primaires ou institutionnelles, 1 secondaire).
- **Notes** : A 222, B 1 (Shackleton/Mill). D et E : 0 parmi les nouvelles fiches.
- **Ce que veut dire « A » ici** : le texte a été retrouvé mot pour mot dans la source en ligne officielle ou scientifique citée (Fondation Nobel, BBC, Assemblée nationale, éditions scientifiques). **Aucune fiche n’a été contrôlée sur fac-similé ni sur édition imprimée.** Le niveau de témoin est indiqué fiche par fiche (« Niveau de témoin : … ») et dans le registre :
  - transcription officielle en ligne : Fondation Nobel ;
  - scénario publié, version diffusée non contrôlée : BBC ;
  - transcription institutionnelle, Journal officiel non contrôlé : Assemblée nationale ;
  - édition scientifique en ligne : Van Gogh et Darwin ;
  - OCR d’un fac-similé, page imprimée non revue : Mill ;
  - transcription Wikisource consultée, fac-similé non contrôlé : Montaigne.
- **Langues originales** : en 131, fr 47, es 3, ru 3, it 2, de 2, zh 2, pl, pt, hu, ar, ko, fa (1 chacune), **und 27**. Ces 27 sont surtout des lettres de Van Gogh, écrites en néerlandais ou en français : la langue de chaque lettre n’a pas été contrôlée. Langues des témoins : en 182, fr 41.
- **Traductions** : 182 traductions françaises de travail de Grok Bot 2, toutes marquées non officielles. Aucune n’est présentée comme doublage ou sous-titrage. Pour les discours Nobel prononcés dans une autre langue, le témoin est la version anglaise publiée par la Fondation Nobel, et c’est indiqué dans la fiche.
- **Droits** : 187 fiches protégées (`rights_review_required`), toutes des extraits courts : discours contemporains, scénarios BBC, traduction anglaise de l’édition Van Gogh. Elles sont classées `à_revoir (droits)`.

## 4. Statuts (registre `status-registry.json`)
| | Phase 3 (223) | Toutes les fiches Grok Bot 2 (494) |
|---|---|---|
| Collectées | 223 | 494 |
| Réellement vérifiées (A ou B) | 223 | 382 |
| À revoir : vérification (C) | 0 | 109 |
| À revoir : droits (A/B protégées) | 187 | 199 |
| Prêtes pour un usage éventuel (A/B, non protégées) | 36 | 183 |
| Exclues (D/E) | 0 | 3 |

Notes de toutes les fiches Grok Bot 2 : A 368, B 14, C 109, D 1, E 2.

## 5. Grok classique
Aucune nouvelle erreur de Grok classique documentée pendant cette phase. Les deux doublons rejetés correspondaient à des fiches existantes, sans erreur constatée.

## 6. Durées réelles (horloge de la box, Europe/Paris ; `tools/grokbot2/phase3/timing3.log` et heures des commits)
- Début de la phase 3 : 22:58:46. Lot 9012 publié à 23:03:47, lot 9018 publié à 23:18:54.
- Soit environ 20 min de l’ouverture au 7e lot publié, pour 223 fiches acceptées. Cette mesure ne compte que l’horloge murale. Les téléchargements en lot (Nobel, BBC, Assemblée nationale) ont tourné en arrière-plan pendant la sélection. Le temps de rédaction de ce rapport est noté à part dans le journal.
- Pas de découpage fiable entre recherche, vérification et normalisation : ces étapes ont été entrelacées par lot.

## 7. Limites
- Corpus encore dominé par l’anglais (témoins). Les proverbes ne sont presque pas couverts dans cette phase. Le budget de 25 mots par URL limite fortement les recueils imprimés (Gutenberg). Piste pour la suite : recueils créoles de Hearn, *Gombo Zhèbes* (Gutenberg 44866), quelques proverbes par recueil.
- Aucun contrôle sur fac-similé ni sur édition imprimée : c’est la prochaine marche de qualité.
- Les scénarios BBC peuvent différer de la version diffusée.
- La langue originale de 27 fiches n’est pas déterminée.
- Le premier jalon de 1000 nouvelles fiches acceptées n’est pas atteint (223 en phase 3, 494 au total pour Grok Bot 2).

## Checkpoint 3 — lots 9024 à 9028

145 citations acceptées (A 132, B 13), 0 doublon. Cinéma contemporain via scénarios publiés par le distributeur (Sony Pictures Classics, note A, témoin anglais pour des films allemand, portugais et espagnol) et par Deadline (note B) ; toutes ces citations sont protégées et marquées pour revue juridique. Discours présidentiels elysee.fr (dont deux phrases controversées de N. Sarkozy, avec leur contexte). Conférences Nobel de littérature en langue originale (Saramago, Vargas Llosa, Modiano, Ernaux, García Márquez, Pamuk, Handke, Jelinek, Grass, Le Clézio, Alexievitch, Fosse, Han Kang). 22 lettres de Darwin vérifiées dans l’édition du Darwin Correspondence Project. Proverbes : Dal, Cahier, Tiraboschi, Kraszewski.
Les 109 notes C ne sont pas relevées : aucune source indépendante trouvée. Les durées ne sont pas mesurables (horloge de la machine incohérente).

## Complément — lots 9029-9031 (checkpoint 4)

| Lot | Contenu | Acceptées | Note |
|---|---|---|---|
| 9029 | Proverbes russes de Dal (10 sections) | 38 | A |
| 9030 | Conférences Nobel (pl original ; en original) + Dal (5 sections) | 26 | A |
| 9031 | Scénarios Sony Pictures Classics (Living, Jockey) + Dal (4 sections) | 20 | A |

Total 84 (A 84), 0 doublon, 12 lignes retirées pour budget de citation. Œuvres protégées (revue juridique) : 15 (Nobel 10, scénarios 5). Langues : ru 69, en 13, pl 2. Corpus Grok Bot 2 : 904 fiches. Limites : vie-publique.fr protégé par défi anti-robot (non contourné) ; originaux Kertész/Müller introuvables. Aucun contrôle sur fac-similé.
