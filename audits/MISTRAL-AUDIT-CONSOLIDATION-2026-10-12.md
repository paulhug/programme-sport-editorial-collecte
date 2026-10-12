# Audit Mistral — Consolidation éditoriale Grok (famille 14)

**Auditeur** : Mistral Audit · **Date** : 12 octobre 2026 · **Décision pour Cursor : CONFORME AVEC RÉSERVES — intégrable techniquement, sans présenter les fiches contestées comme vérifiées.**

Objet : `paulhug/programme-sport-editorial-collecte` · branche `grok/consolidation-editoriale-2027` · HEAD vérifié sur GitHub : **`395d849958ed8fce0f00975088afda19a9215563`** (conforme à l'annonce).

Méthode : vérification exhaustive automatisée des 8 443 fiches (parsing, identifiants, volumétrie, statuts, provenance, reproductibilité octet par octet) + correspondance champ à champ sur échantillons aléatoires des 4 collecteurs (work_2 300, grok_classique 200, grok_bot 200, claude 250 fiches) + contrôles documentaires manuels ciblés sur les cas contestés prioritaires et un échantillon de sources primaires (web). **Les 8 443 citations n'ont pas été vérifiées individuellement ; aucun contrôle URL systématique n'a été refait.**

## A. Intégrité des données — VÉRIFIÉE

| Chiffre annoncé | Vérifié par Mistral Audit | Verdict |
|---|---|---|
| 8 443 fiches collectées | 8 443 lignes, 8 443 ids uniques, 0 doublon d'id | ✅ exact |
| 8 436 uniques (grappes) | 8 436 cluster_id distincts ; 7 grappes multi (14 fiches) | ✅ exact |
| 2 823 vérifiées | 2 823 fiches grade A + `opened_text_match` + auteur/personnage | ✅ exact |
| 7 545 exploitables usage perso | 7 545 `PRIVATE_USE_REVIEWED` | ✅ exact |
| 896 incertaines | 896 `RIGHTS_UNCERTAIN` | ✅ exact |
| 2 bloquées | 2 `SOURCE_OR_RIGHTS_BLOCKED` | ✅ exact |
| 18 contestées | 18 entrées `citations-contestees.jsonl`, toutes `status: open` | ✅ exact |
| 1 872 sources primaires distinctes | 1 872 URLs primaires distinctes | ✅ exact |
| Niveaux A/B/C/D/E | A 3 161, B 4 385, C 881, D 14, E 2 | ✅ exact |
| 2 doublons exacts + 5 variantes | `doublons-variantes.jsonl` : 7 relations, aucune fiche supprimée | ✅ exact |

- **Reproductibilité prouvée** : relance complète de `consolidate.py` depuis les 4 commits sources fixés (`c03a2f4` work_2, `95dbfcf` grok_classique, `d10412e` grok_bot, `023b590` Claude) → export **identique octet par octet** au fichier livré (SHA-256 égal, 2 exécutions consécutives identiques). Les ids `cons-*` sont stables.
- **Provenance conservée** : chaque fiche porte `collector`, `source_branch`, `source_commit`, `source_candidate_id` — vérifié exhaustivement, jamais vide.
- **Aucune perte silencieuse** : couverture par collecteur claude 3 622 / grok_bot 1 591 / grok_classique 588 / work_2 2 642 = 8 443 ; correspondance champ à champ échantillonnée : **0 divergence** (texte, traduction, langue, auteur, personnage).
- **Encodage** : UTF-8 propre, 0 caractère U+FFFD ; `work_year` négatifs = dates antiques (convention cohérente, pas un défaut).
- **Tests** : `tests/test_consolidation.py` échoue en environnement neuf uniquement parce que `sources.json` code des chemins locaux (`/tmp/collecte`, `/tmp/claude-ed`) — le test lui-même (stabilité double exécution, schéma, ids) a été rejoué manuellement avec succès. Les « 21 tests annoncés réussis » par Grok ne sont pas reproduits tels quels ici ; le cœur (idempotence + intégrité) est prouvé indépendamment.

## B. Qualité documentaire — contrôles ciblés

- **Échantillons sources (5 contrôles web, dont 2 sources primaires)** : NASA podcast (transcription lue : citation Kayla Barron « Are you sure you have the right number? » présente, contexte conforme) ; cas contestés ci-dessous. Taux de conformité de l'échantillon : bon. Pas de généralisation au-delà de l'échantillon.
- **Traductions** : `translation_status` ne vaut jamais `official` (0 cas) — honnête ; 2 455 traductions = témoin (fiches dont le témoin est français), cohérent.
- **Confusions auteur/personnage** : les champs `author`/`character` sont distincts et renseignés de façon cohérente sur l'échantillon ; 1 199 fiches sans auteur ni personnage (proverbes etc.) — acceptable mais Cursor devra prévoir un affichage « origine inconnue » propre.

## C. Cas contestés prioritaires — constats

1. **Jaws « hot lunch » (`cons-grok_bot-w2-1e37b9ba...`, grade D)** : **l'attribution « Martin Brody » est erronée**. IMDb (fiche personnages et page quotes), le script du film (transcription Caltech), quotes.net et quoteslib attribuent tous la réplique à **Hooper**. La fiche est correctement marquée D/contestée/bloquée pour usage public, et Grok a refusé de remplacer le texte (correct de ne pas inventer), mais le champ `character` porte une attribution fausse. → **Anomalie 1 (majeure, propriétaire : Grok)** : corriger `character` vers Hooper avec la source IMDb/script, ou au minimum marquer explicitement l'attribution comme invalidée dans la fiche.
2. **Montaigne « plantant mes choux » (`cons-grok_bot-w2-dd7d84e7...`, grade E, bloquée)** : la forme courte est une condensation posthume ; la formulation attestée (Essais I, 20, éditions modernes) est « Je veux qu'on agisse, et qu'on allonge les offices de la vie tant qu'on peut, et que la mort me trouve plantant mes choux, mais nonchalant d'elle, et encore plus de mon jardin imparfait ». Le catalogue contient déjà la forme longue (fiche liée `314dfd70`) et la fiche courte est correctement E/bloquée. ✅ Traitement correct.
3. **Shackleton « Better a live donkey than a dead lion » (`bb9f3a11`, grade E, bloquée)** : le SPRI (source primaire) et Wikiquote montrent que la forme attestée est « I thought you'd rather have a live donkey than a dead lion » (propos rapportés à sa femme, 1909) ; la forme courte est une paraphrase ultérieure. ✅ Traitement correct (E, bloquée, non remplacée).
4. **« Got to. This America, man. » (The Wire, 2 fiches même cluster)** : attributions contradictoires correctement **non fusionnées** : une fiche attribue à David Simon + « Man On Stoop » (B), l'autre au personnage seul « Homme sur le perron » (C). Constat Mistral Audit : David Simon est le **créateur/scénariste** de la série, pas le locuteur ; la fiche B confond canevas (auteur) et interprétation (personnage) — les deux fiches citent la même URL. → **Anomalie 2 (moyenne, propriétaire : Grok)** : trancher l'attribution (le locuteur est le personnage ; Simon est au mieux co-scénariste de l'épisode) et documenter la décision.
5. **13 fiches Claude niveau D** (jeux vidéo/séries, références non concluantes) : toutes présentes, marquées D + contestées open + `keep_original` sans invention. ✅ Traitement correct ; le HANDOFF de Grok l'assume explicitement.

## D. Usage personnel — évaluation

Le catalogue distingue proprement fiabilité documentaire (A–E), exploitabilité technique (7 545 PRIVATE_USE_REVIEWED) et statut juridique (`public_distribution_status` uniformément REVIEW_REQUIRED, 0 domaine public confirmé — prudent et correct). Dans le cadre d'un usage strictement personnel sans distribution, **rien ne bloque l'intégration technique** : les 2 fiches bloquées et les 896 incertaines sont identifiables par statut, aucune n'est présentée comme vérifiée. Cursor doit simplement préserver les champs de statut à l'affichage et ne pas exposer le catalogue hors de l'appareil.

## E. Consommabilité pour Cursor — VÉRIFIÉE

- Schéma documenté (`SCHEMA.md`), stable, champs bornés ; ids déterministes `cons-{collecteur}-{id}` ; grappes explicites ; re-import reproductible (prouvé par relance octet-identique) ; doublons gérés par relation déclarée sans suppression ; statuts documentaires conservés ; encodage propre. **Cursor peut consommer `consolidation/export/citations.jsonl` en l'état.**
- Recommandation d'import : filtrer sur `personal_use_status != SOURCE_OR_RIGHTS_BLOCKED` pour l'affichage principal, conserver les 2 fiches bloquées hors catalogue visible ; traiter `documentary_grade in (D,E)` comme « non authentifiées » à l'UI.

## Anomalies ouvertes (propriétaires désignés)

| # | Anomalie | Sévérité | Propriétaire | État |
|---|---|---|---|---|
| 1 | Jaws « hot lunch » : `character` = Brody alors que toutes les sources concordantes donnent Hooper (fiche D contestée, mais attribution fausse conservée) | majeure (donnée fausse dans le catalogue) | **Grok** (consolidation) | ouverte |
| 2 | « Got to. This America, man. » : attribution David Simon (scénariste) vs personnage — confusion auteur/personnage non tranchée | moyenne | **Grok** | ouverte |
| 3 | `sources.json` code des chemins absolus locaux (`/tmp/collecte`, `/tmp/claude-ed`) : le test de non-régression échoue sur toute machine autre que celle de Grok | mineure (outillage) | **Grok** | ouverte |
| 4 | Registre des contestations : libellé générique « Niveau documentaire D ou E » ne distingue pas la nature de la contestation (attribution vs formulation vs droits) | mineure | **Grok** | ouverte |

Aucune de ces anomalies ne bloque l'intégration : elles portent sur des fiches déjà marquées D/E/contestées. **Décision : CONFORME AVEC RÉSERVES.** Cursor peut intégrer le catalogue immédiatement en respectant les statuts ; les corrections des anomalies 1–2 (fiches individuelles déjà isolées par `consolidation_status`/grades) pourront être reprises par un delta de consolidation sans re-import complet (ids stables).

## Preuves reproductibles

- Worktree d'audit sur HEAD `395d849` ; relance `consolidate.py` : compteur brut identique (`{"raw": 8443, "unique_clusters": 8436, "exact_duplicates": 2, "variants": 5, "contested": 18, "by_collector": {...}}`) et export SHA-256 identique au livré.
- Contrôles champ à champ : script de comparaison export vs blobs Git des 4 commits sources (échantillons 750 fiches, 0 divergence).
- Contrôles web : IMDb Jaws (2 pages), script Caltech, quotes.net, SPRI Shackleton, Wikiquote Shackleton, NASA podcast (transcription lue en intégralité pour la fiche échantillon).
