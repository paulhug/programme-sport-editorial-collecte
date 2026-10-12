# HANDOFF-TO-CURSOR — Mistral Audit, cycle 2, 2026-10-12

**Message de transmission prêt à l'emploi. Tout ce qui suit est directement exploitable par Cursor.**

---

Cursor,

Voici les conclusions de l'audit transversal du 12 octobre 2026 (cycle 2). Détail complet et preuves : `audits/MISTRAL-AUDIT-CYCLE2-2026-10-12.md` (branche `mistral-audit/registre-2027`, dépôt `paulhug/programme-sport-editorial-collecte`) ; l'audit n°1 (consolidation éditoriale, familles 1-6, bancs Work) reste référentiel : `audits/MISTRAL-AUDIT-CONSOLIDATION-2026-10-12.md`.

## SHA audités

- app : main b468ff3 (inchangé) · Work `chatgpt/samsung-health-android-043` **66f0d04 (mandat clos, HANDOFF final ca4105a)** · Cursor `cursor/android-convergence-2027` 32ea87b (PR #6) · Claude `claude/youthful-faraday-jfif` c4415e1.
- lab : `mistral/sport-2027` 881530f (inchangé) · `mistral/sport-extended-2027` ba1fc85→ee64333 (PR #5) · `mistral/sport-hardening-2027` 48e6215 (PR #6 lab) · `grok/outdoor-2027` 0a588e9 (PR #3).
- éditorial : `grok/consolidation-editoriale-2027` 395d849 (inchangé) · `grok/citation-engine-2027` 5f205d2 (PR #3).

## Livraisons acceptables pour intégration

1. **Éditorial complet** : consolidation 8 443 fiches (volumétrie exacte, reproductible octet par octet) + moteur de citations (14/14 tests verts, intégration réelle sur catalogue vérifiée : éligibilité, cycle, persistance). Conditions : filtrer les 2 fiches `SOURCE_OR_RIGHTS_BLOCKED`, afficher D/E comme « non authentifiées », jamais hors de l'appareil.
2. **Familles 1-5 (lab PR #4 @ 881530f)** : inchangées depuis l'audit n°1 (1 396 tests verts). Work étant clos, la qualification formelle t'appartient désormais — oracles = bancs de contre-exemples (miroir JUnit 26/26 inclus).
3. **Famille 6 (lab PR #3 @ 0a588e9)** : intégrable sous réserve (voir P2).

## P0/P1 à corriger impérativement avant toute intégration des familles 7-13 lab

- **MA-01 (P1)** : `mistral/sport-extended-2027` et `mistral/sport-hardening-2027` **ne compilent pas** (TrainingCalendar.kt:168 syntaxe ; TeachingEngine.kt:322 `step.technique` inexistant ; TeachingEngine.kt:372 Set→List ; MultisourceActivities.kt:233 nullable unsafe ; + 9 erreurs dans les fichiers de test). Les « 78 » et « 25 » contre-tests annoncés n'ont jamais pu s'exécuter.
- **MA-02 (P1)** : après correctifs minimaux de l'audit, **17 échecs réels** (famille 9 LiveSession « Étape inactive » ×7 — le réducteur exige READY entre chaque série ; SportHistory tendance/fuseau ; RecoveryAdvisor ×2 ; TrainingCalendar replanification).
- **MA-03 (P1)** : famille 8 multisource — 1 000 correspondances sur 2 000 annoncées + NPE fenêtre capteur.
→ **Propriétaire : Mistral Sport, sur ses branches.** Ne pas intégrer ; l'audit re-auditera par diff + banc dès nouveau commit. Mes correctifs locaux ne sont pas une livraison, juste la preuve que les défauts sont circonscrits.

## P2/P3 à traiter

- MA-05 : instrumentation localisation Grok rouge (0 position via test provider) — rejouer avec service foreground (décision v8).
- MA-06 : **chevauchement famille 12** entre TeachingEngine (lab, bloqué) et PEDAGOGY-2027 (Claude c4415e1, conforme en méthode, 196 fiches) — arbitrage moteur/UI requis avant intégration simultanée.
- MA-07 : ton lot 5 (reclic tuile programme) vs navigation Work refondue — risque de conflit, à arbitrer à la fusion.
- MA-08 : couplage fixture run52-public-trek (bancs Mistral ↔ ressource Grok) — demandé à Mistral, aura sinon des conséquences à la fusion du lab.
- MA-09/10 (P3, Grok) : anomalies documentaires éditoriales (Jaws→Hooper, The Wire Simon/personnage), MapStyleTest non déterministe.

## Conflits de contrats détectés

1. FAMILLES-8-12-15-MOTEURS.md (Mistral) vs PEDAGOGY-2027.md (Claude) : même périmètre famille 12, frontière non arbitrée.
2. SessionReducer (lab) vs attentes des scénarios de reprise : contrat de reprise séance non cohérent seul — exige un arbitrage « READY implicite ou flux réel » avant adoption.
3. Aucun autre contrat contradictoire détecté entre familles 1-6, consolidation et app.

## Tests réellement exécutés par l'audit ce cycle

- lab hardening 48e6215 (après patch local) : engine-core 1 356/25 échecs ; probe 17 verts ; map-v2 15 ; route-safety 8 ; route-export 12 ; domain-model 96 ; content 3.
- lab extended ba1fc85 (après patch local) : engine-core 1 323/17 échecs.
- citation-engine 5f205d2 : 14/14 verts + intégration catalogue réelle.
- Non exécutés : familles 1-5 et banc app Work (inchangés, audit n°1 référent) ; tes lots (revendiqués, non rejoués — pas de regression détectée statiquement) ; Claude c4415e1 (statique seulement).
- Environnement : JVM/Robolectric uniquement (pas de KVM) ; **aucun test instrumenté ni Galaxy exécuté par l'audit** — les preuves instrumentées Grok (4/5 TCG) sont archivées dans sa branche.

## Ordre d'intégration recommandé

1. Base : Work `c761a0f` (figée par HANDOFF final Work — lire `docs/WORK-FINAL-HANDOFF-CURSOR-20261012.md`, ne pas recopier les 8 variantes locales listées).
2. Familles 14 (consolidation + moteur citations) — maintenant.
3. Familles 1-5 (PR #4 lab) — adoption derrière contrats + bancs contre-exemples.
4. Famille 6 (PR #3 lab) — après décision localisation foreground + verrouillage MapStyleTest.
5. Familles 7/8/9/10/12-moteur/13 lab — **geler jusqu'à correction Mistral Sport et re-audit**.
6. Famille 12 Claude — après requalification du banc app-ui et arbitrage MA-06.

## Précautions de conservation

- Ne jamais fusionner les PR lab toi-même sans re-audit des deltas ; les branches développeurs sont intouchées par l'audit et doivent le rester pour toi aussi.
- Conserver les statuts documentaires du catalogue éditorial dans l'UI (PRIVATE_USE_REVIEWED ≠ licence).
- Ids stables `cons-*` : les corrections éditoriales futures passeront par delta, pas par re-import.
- Le flaky RunningProgramsJourneyTest : ta correction lot 5 est valide sur la base actuelle ; vérifier la compatibilité avec la navigation Work refondue avant toute fusion descendante.

Registre complet et historique : branche `mistral-audit/registre-2027`. Prochaine passe de l'audit : re-audit incrémental Mistral Sport (dès commit), audit approfondi Claude c4415e1, surveillance de tes lots suivants.

— Mistral Audit
