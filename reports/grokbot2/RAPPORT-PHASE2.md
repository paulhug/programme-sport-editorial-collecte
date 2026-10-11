# Grok Bot 2 — Rapport de phase 2 (11/10/2026, heure de Paris)

Branche : `grokbot/editorial-citations-2027`. HEAD au départ : `a2c39902504b097ebeafc346334b43cd3ffe8d7c` (vérifié).
Aucune modification de `main` ni de `grok/editorial-citations-2027`, aucun merge, aucun force-push.

## 1. Audit de 65 citations de la phase 1 (lots 9001-9006)

Échantillon : 36 répliques de fiction (cinéma, séries, romans, théâtre), 18 citations réelles (philosophie, histoire, science), 11 proverbes. Il contient 26 citations protégées.
Le détail par fiche se trouve dans `reports/grokbot2/audit-phase2.json`. Une note d’audit a été ajoutée à `uncertainties` pour chaque fiche auditée.

| Note | Nombre | Part |
|---|---|---|
| A — vérifiée dans une source primaire | 27 | 41,5 % |
| B — source secondaire indépendante solide | 13 | 20,0 % |
| C — Wikiquote seul (recherche faite, rien d’indépendant trouvé) | 22 | 33,8 % |
| D — contestée | 3 | 4,6 % |
| E — erreur démontrée | 0 | 0 % |

- **Sources primaires utilisées.** 4 textes Gutenberg : Macbeth, King Lear, Moby-Dick et la traduction de Gogol par Claud Field. 21 pages Wikisource tirées d’éditions identifiées : Pascal (éd. Desprez), Montaigne (éd. Musart 1847 et Michaud 1907), La Fontaine 1874, Molière (éd. Louandre 1910), Flaubert (éd. Charpentier), Douglass 1855, Marc Aurèle et Épictète en grec, lettre de Bolívar à Flores (1830), Dal 1862, *Refranes* de 1815, *浅井三代記*.
- **Sources secondaires indépendantes.** Scénarios IMSDb (Amadeus, Terminator, All About Eve, Citizen Kane, Gladiator, Chinatown), Institut Curie, Cambridge University Press, Scott Polar Research Institute, *Branwen* dans la version de Tegla Davies.
- **Les 3 citations classées D :**
  - Montaigne, « Je veux que la mort me trouve plantant mes choux » : le texte réel dit « Ie veux qu’on agisse […] et que la mort me treuue plantant mes choux ». La phrase de la fiche est condensée.
  - Jaws : le scénario donne la réplique « hot lunch » à Hooper, sous une autre forme. L’attribution à Brody est contestée.
  - Shackleton, « Better a live donkey than a dead lion » : le SPRI n’en donne qu’une paraphrase.
- **Variantes relevées et documentées :**
  - Douglass : virgule au lieu de point-virgule.
  - Dal : « Алтынного вора вешают, полтинного чествуют », sans « а ».
  - Épictète : la fiche reprend une variante orthographique de la traduction Higginson (« Practise… Heaven's »).
  - Chinatown : « even dumber » et « anybody ».
  - Taxi Driver : le scénario porte « cannot sleep ».
- **Confirmations apportées par l’audit :** locuteur Philinte (Misanthrope, v. 325), Old Salieri, Karen et Margo (All About Eve), Commodus.

Limite : un scénario IMSDb est un état du texte, pas le film monté. Il ne vaut donc que B.

## 2. Nouvelle collecte : lots 9007 à 9011

Méthode : Wikiquote ne sert qu’à repérer des pistes (`disc.py`). Chaque citation est ensuite recherchée par expression exacte dans Wikisource, dans la même langue. Le texte du témoin est **extrait de la page Wikisource elle-même** (révision `oldid` figée) et non recopié depuis Wikiquote. Toutes les sources sont marquées `nature: primary`. Les résolutions qui tombaient sur une source secondaire (revue, histoire littéraire, commentaire, article citant) ont été écartées à la main.

| Lot | Acceptés | Doublons officiels |
|---|---|---|
| 9007 | 26 | 3 |
| 9008 | 23 | 3 |
| 9009 | 19 | 11 |
| 9010 | 27 | 0 |
| 9011 | 23 | 6 |
| **Total** | **118** | **23** |

- **Entonnoir :** 183 pistes, 141 propositions soumises, 118 acceptées.
- **42 pistes écartées avant soumission :** texte introuvable dans Wikisource, seule attestation secondaire (Lanson, Belinski, Almazov, *Al-Risala*, renvoi en note), dépassement du budget de 25 mots par source, ou fragment tronqué en milieu de mot.
- **Doublons officiels :** 23 rejets par l’index officiel, auxquels s’ajoute 1 quasi-doublon interne (Pan Tadeusz).
- **Diversité :** 109 pages sources distinctes, 42 auteurs, 88 œuvres. Langues originales : fr 46, en 34, ru 10, es 9, it 9, de 5, la 3, zh 1, pt 1.
- **Traductions :** 72 traductions françaises de travail, toutes marquées « Grok Bot 2 — traduction de travail, non officielle, non publiée ». Aucune n’est présentée comme un doublage ou une traduction publiée.
- **Droits :** 0 œuvre protégée. Tout relève du domaine public.
- **Revérification finale :** les 118 témoins ont été rechargés depuis leur `oldid` Wikisource et comparés avec des frontières de mot strictes : 118 sur 118 conformes.
- **Points d’attention documentés dans les fiches :**
  - Balzac présente « Les lois sont des toiles d’araignées… » comme « un mot de Montesquieu ».
  - Machiavel rapporte l’avis de Tite-Live pour le discuter.
  - Swift renvoie à « a certain writer ».
  - Maupassant cite un mot connu (« Dieu a fait l’homme à son image… »).
  - Kozma Proutkov est un auteur fictif collectif.
  - Les fragments sont signalés comme tels.
- **Limite :** une transcription Wikisource reste communautaire. Elle n’a pas été collationnée avec le fac-similé, même quand la page renvoie à un DjVu.

## 3. Durées (horloge réelle du box, `date`, heure de Paris)

| Étape | Début | Fin | Durée |
|---|---|---|---|
| Audit : recherche et vérification | 22:25:32 | 22:28:00 | ≈ 2 min 30 |
| Audit : normalisation, validation et publication | 22:28:08 | ≈ 22:28:12 | quelques secondes |
| Collecte : recherche, vérification, normalisation et publication | 22:28:19 | 22:47:12 | ≈ 18 min 53 |
| Revérification finale | 22:47:12 | 22:48:14 | ≈ 1 min |

- **Horodatage de publication des lots :** 9007 à 22:31:24, 9008 à 22:42:41, 9009 à 22:44:24, 9010 à 22:45:35, 9011 à 22:47:12.
- **Ce qui n’est pas mesurable :** la recherche, la vérification et la normalisation sont entrelacées dans chaque lot et n’ont pas été chronométrées séparément.
- **Le temps de collecte inclut une attente passive d’environ 10 minutes**, le temps qu’un script de repérage s’exécute en tâche de fond (entre 9007 et 9008).
- **Débit brut :** 118 citations fiables en 18,9 min, soit environ 375 par heure en temps mural. Sans l’attente, environ 8,9 min, soit à peu près 800 par heure.
- **Ces chiffres sont des mesures d’horloge**, pas une productivité généralisable : le gros du travail porte sur des classiques du domaine public déjà transcrits.

## 4. Comparaison objective avec Grok classique

Données comparables disponibles : 3 023 fiches non-Grok Bot 2 dans `data/candidates.jsonl`.

| | Grok classique (corpus) | Grok Bot 2, phase 1 | Grok Bot 2, phase 2 |
|---|---|---|---|
| Sources primaires | 1 493 (49 %) | 0 | 118 (100 %) |
| Sources secondaires | 1 530 (51 %) | 153 | 0 |
| Œuvres protégées | (non recalculé) | 87 | 0 |

Ce qui n’est pas comparable :
- Je n’ai pas les durées de Grok classique.
- Le périmètre diffère : Grok classique couvre beaucoup de cinéma et de séries protégés, pour lesquels il n’existe souvent aucune source primaire libre.
- Les 23 doublons de la phase 2 montrent que Grok classique avait déjà couvert une bonne part des classiques les plus célèbres (Sénèque, Juvénal, Dante, Descartes, Figaro, Chamfort…).

Je n’en tire aucune supériorité. Le type de source est différent, le volume et le périmètre aussi.

## 5. Difficultés et améliorations

- **Titres de pages Wikisource imprévisibles.** Corrigé par une recherche d’expression exacte filtrée sur le titre de l’œuvre. Ce filtre a besoin d’un contrôle humain : sans lui, il remonte des articles qui citent l’œuvre.
- **Fragments tronqués en milieu de mot** (« mistress » pour « mistresses »). Corrigé en imposant une frontière de mot, puis contrôlé sur les 118 fiches.
- **Budget de 25 mots par URL.** Il pousse à n’utiliser qu’une ou deux citations par page. Wikisource s’y prête bien, puisqu’une page correspond à un chapitre.
- **Pour une éventuelle suite** (non engagée, pas de phase 3) : collationner avec le fac-similé, et trouver des scénarios officiels publiés pour faire passer en A les fiches cinéma actuellement en B ou C.
