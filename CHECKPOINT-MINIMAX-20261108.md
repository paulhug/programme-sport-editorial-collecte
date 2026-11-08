# Collecte MiniMax — checkpoint de reprise

Branche `minimax/editorial-citations-5000-20261108`, créée depuis
`grokbot/editorial-citations-2027` au SHA `c80b9b490a22a7f2478c9f80567e5c121739d518`
(lot 9169 de Grok Bot 2, dernier commit du 7 novembre 2026).

Lot **9201** déposé : 1 239 candidats, 688 sources, 0 rejet, 0 voisin à 0,65.
1 179 fiches en domaine public, 60 extraits courts d'auteurs non tombés dans le
domaine public. Corpus d'origine : 981 œuvres du domaine public lues en texte
intégral sur Project Gutenberg, chacun  extrait découpé dans le fichier source et
retrouvé par empreinte et offset.

Contrôles : `collect.py verify` sur le lot isolé (1 239 vérifiés hors ligne),
`collect.py report --lot 9201` produit, `unittest discover -s tests` 14 tests OK,
`collect.py ingest` exécuté avec l'outil de référence sur un bac contenant le corpus
hérité. Dédoublonnage global : 12 074 textes distincts indexés (index officiel,
catalogue consolidé, branches des collecteurs) ; 11 doublons exacts et 7 voisins
écartés sur mes 17 952 citations extraites.

Le lot est déposé **en parties additives** (`data/candidates-minimax.part-*.jsonl`,
`sources/manifest-minimax.part-01.json`, `cache/minimax-lot-9201.part-*.json`) : le
connecteur refuse les envois de plus de ~500 Ko et `data/candidates.jsonl` pèse 16 Mo
sur la branche. `tools/merge_minimax_lot.py` et `tools/split_cache.py` font la fusion
locale. Aucun fichier hérité n'a été modifié.

Deux réserves : `verify` échoue déjà sur le HEAD hérité (cinq identifiants du lot 730
ne correspondent plus à `candidate_id()`) — défaut antérieur, fiches non réécrites ;
la vérification hors ligne ne porte que sur mon lot, les 3 735 reçus de preuve
hérités exigerant autant d'appels API.

La campagne « pop culture » du second GrokBot (`grokbot/citations-popculture-20261107`)
est **introuvable** : branche absente, aucun commit correspondant, aucune mention dans
le rapport de couverture des collecteurs, Drive vide. Détail dans
`HANDOFF-MINIMAX-20261108.md`.

Lot **9202** déposé : 65 répliques d'écran et de séries relevées sur 36 pages Wikiquote
ouvertes (The Wire, Fargo, True Detective, House of the Dragon, The Sopranos, Rick and
Morty, BoJack Horseman, South Park, Kaamelott, Le Parrain…), chacune retrouvée mot pour
mot dans la révision citée. `verify` et `report --lot 9202` : 65 vérifiés, 0 doublon.
Ces pages sont des sources secondaires : l'œuvre n'a pas été visionnée, réserve inscrite
sur chaque fiche.

Prochain lot : **9203**. Voie la plus productive : une page Wikisource par chapitre
(budget de 25 mots par URL), puis les répliques de séries et de films.
