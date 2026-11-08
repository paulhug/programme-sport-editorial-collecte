# Réception éditoriale du 8 novembre 2026 — préintégration, sans impact V1

## État et périmètre

**Décision : mise en qualification, PAS import automatique dans l'APK.** Le propriétaire veut enrichir l'application avec les collectes des agents après la coupure MiniMax, mais seulement **après contrôles**. Cette branche est isolée du dépôt Android \`paulhug/programme-sport\` et de la candidate finale #285 (\`fcd8159878bd6d65fa31a23efea317c04be87ec1\`). Aucune modification Android, aucune fusion ni nouvelle construction ne sont autorisées par cette réception.

Source MiniMax : \`minimax/editorial-citations-5000-20261108\` (six lots 9201–9206). Les entrées nouvelles sont réparties en fichiers \`data/candidates-minimax*.jsonl\` : **5 460 candidats déclarés**. Les six rapports / lots indiquent :

| Lot | Candidats | Source principale |
| --- | ---: | --- |
| 9201 | 1 239 | Gutenberg, théâtre et littérature |
| 9202 | 65 | Wikiquote, écran et séries |
| 9203 | 1 940 | Gutenberg et ouvrages |
| 9204 | 88 | Wikiquote, séries |
| 9205 | 1 717 | Gutenberg, livres et théâtre |
| 9206 | 411 | Wikiquote, cinéma, séries, animation |
| **Total** | **5 460** | |

Lecture indépendante des 40 fichiers de candidats **par groupes** : 1 239 + 2 093 + 2 128 = 5 460 lignes JSON interprétables, IDs uniques et textes normalisés uniques *à l'intérieur de chaque groupe contrôlé* ; aucune erreur de parsing ou de présence d'URL/proof SHA dans les groupes contrôlés. **Ce n'est pas une qualification cryptographique de chaque preuve**, ni une vérification indépendante de toutes les sources externes. Le contrôle exhaustif inter-lots et des empreintes est livré ci-dessous, à exécuter sur clone complet.

La passation MiniMax annonce 2 947 sources et 5 460 candidats, dont 4 281 sous revue des droits. Son rapport \`reports/audit-resume.json\` annonce **15 229 textes normalisés distincts** dans une union historisée de 34 303 fiches répétées entre branches. Le registre \`reports/registre-doublons-curation.jsonl\` porte **57 cas** d'attribution, variante, extrait ou traduction à revoir. Le total 15 229 est un **résultat de son audit**, pas encore un export applicatif approuvé. L'index de 3 374 empreintes « officiel » de la collecte n'est pas le contenu de l'APK.

**Constat critique côté APK candidate V1 :** \`editorial-2027/src/main/resources/editorial/shards.txt\` liste **13 fichiers, 664 entrées embarquées** (décompte indépendant sur \`fcd81598\`). Le schéma Android de \`:editorial-2027\` exige un vrai \`EditorialEntry\` JSONL compact à clés \`t\`, \`k\`, \`r\`, \`use\`, \`cat\`, \`tone\`, etc. **Les JSONL MiniMax ne sont pas directement compatibles**, et l'index officiel de la collecte ne garantit pas l'unicité avec l'APK. Ne pas confondre « citations recensées », « citations utilisables » et « citations déjà disponibles dans l'application ».

## Défauts de qualité effectivement repérés

Des exemples ponctuels de candidats ont été lus dans plusieurs lots. Ils prouvent que \`opened_text_match\` signifie **extrait retrouvé**, pas « réplique à afficher » :

- Une ligne de générique d'acteurs de *Futurama* est enregistrée comme citation, sans auteur.
- Une attribution à Oscar Wilde a été classée comme contenu de série, alors qu'il s'agit d'une référence littéraire.
- *Airplane!* (film) peut être classé \`SERIES\`.
- Plusieurs fragments de narration n'ont aucun sens autonome dans « Mes phrases ».
- Des références Gutenberg sont conservées avec \`caractère -1\`, ce qui ne constitue pas un offset de localisation confirmé.
- Les pages Wikiquote sont des témoins **secondaires** ; aucun film n'a été visionné/validé pour ces fiches.
- Les textes anglais nécessitent une traduction française attribuée ou une décision explicite de la direction éditoriale.
- Les œuvres dites protégées doivent passer la revue de droits (et l'usage privé/public doit rester distingué).

**Interdiction :** ne pas importer automatiquement les 5 460 phrases dans le tirage quotidien, car les phrases génériques et les erreurs de provenance dilueraient la bibliothèque existante.

## Outil livré et preuve

- \`tools/qualify_citations.py\` : lecture non destructive des parties de MiniMax, validation des 6 lots, identité, présence de source dans les manifestes, URL, SHA256 du texte témoin, normalisation intra-lots, contrôle exact sur index officiel disponible ; marqueurs de revue métier (droits, témoin secondaire, attribution, offset -1, traduction, crédits acteurs, catégorie film/série).
- \`tests/test_qualify_citations.py\` : trois scénarios unitaires (normalisation, détection d'erreurs évidentes de crédits/provenance, erreur de SHA256) exécutés avec succès dans un environnement Python local. **Pas d'exécution revendiquée de cet outil sur un clone complet privé**, faute de clone complet dans le présent environnement.

Sur clone complet du dépôt éditorial, depuis cette branche :

\`\`\`bash
python3 -m unittest -v tests/test_qualify_citations.py
python3 tools/qualify_citations.py . --output /tmp/editorial-intake
# éventuellement : --baseline /chemin/vers/export-citations-autre-branche.jsonl
\`\`\`

Les résultats sont \`summary.json\` et \`review.jsonl\`. Aucune écriture dans les fichiers de production ni dans le dépôt Android. Un statut \`STRUCTURAL_GATE_PASSED_REVIEW_REQUIRED\` n'est **pas** un GO d'intégration.

## Suite exécutable pour Work/Codex après stabilisation V1

1. Sur cette branche éditoriale isolée, exécuter réellement l'outil sur les **5 460** fiches, constater les éventuelles erreurs fatales, corriger les données à l'origine **sans écraser** les lots historiques ni falsifier les preuves ; préserver \`id\`, \`source_id\`, localisateurs et SHAs.
2. Reconstituer le **catalogue consolidé à partir des vrais fichiers** de Claude, Work 2, Grok, GrokBot et MiniMax, avec l'index des 664 entrées **effectivement** dans la candidate V1 ; ne jamais additionner naïvement les branches. Rapprocher les 57 cas, les erreurs de genres et traductions ; conserver les relations sans suppression de témoins.
3. Exclure du tirage public/téléchargeable les données sans provenance fiable, droits non tranchés, traductions sans origine et phrases non pertinentes. Permettre des statuts de qualité \`accepted\`, \`held\`, \`rejected\` avec motif. Les 266 fiches provisoires du ZIP GrokBot V17 restent **hors intégration** : elles ne sont pas versées intégralement au GitHub ; seuls \`imports/grokbot-popculture-v17/README.md\` et \`reception-summary.json\` identifient l'archive.
4. Produire une **conversion dédiée**, source-versionnée et déterministe, vers \`editorial-2027\` (\`EditorialEntry\`). Préserver les **664 IDs** déjà embarqués ; la mise à jour n'efface jamais historique/favoris ; pas de doublon visible entre anciens et nouveaux IDs.
5. Sur une **branche Android nouvelle et isolée**, et **après l'APK finale / visa Claude**, ajouter uniquement les shards de données approuvées et leur index dans \`shards.txt\` ; si le total est élevé, mesurer temps de chargement, recherche, RAM et taille du paquet. Tests ciblés : \`EditorialCorpus.validate\`, recherche, historique/favoris, tirages anti-répétition, parsing complet ; qualifier l'APK via Work/Codex, sans rouvrir la PR #285.
6. Claude / propriétaire arbitrent l'ensemble diffusé, les droits et les entrées litigieuses. Une V1.1 privée distincte est préférable à une altération de dernière minute de la candidate V1 signée.

**Aucune citation n'est automatiquement ajoutée à la V1 par le présent rapport.** Il existe une vraie qualification préalable et un chemin de réception, sans compromettre la livraison.
