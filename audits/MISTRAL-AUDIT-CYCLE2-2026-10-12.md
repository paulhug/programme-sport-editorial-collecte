# Mistral Audit — Cycle transversal n°2 — 12 octobre 2026

Auditeur : Mistral Audit. Destinataire principal : **Cursor**. Périmètre : les 3 dépôts, 16 familles, livraisons nouvelles non auditées prioritaires. Aucune fusion, aucun APK, aucune branche développeur modifiée. Les correctifs appliqués pendant l'audit le sont **exclusivement dans des worktrees locaux jetables** pour qualifier les tests — jamais poussés (le développeur reste propriétaire de la correction).

## 0. Photographie des HEAD audités (2026-10-12)

| Dépôt | Branche | SHA | Statut audit |
|---|---|---|---|
| programme-sport | main | b468ff3 | inchangé — non réaudit |
| programme-sport | chatgpt/samsung-health-android-043 | **66f0d04** | **Work a CLOS son mandat** (HANDOFF définitif `ca4105a`) — lecture passation |
| programme-sport | cursor/android-convergence-2027 | 32ea87b (PR #6 app) | audité (lecture lots 1-5) |
| programme-sport | claude/youthful-faraday-jfif | **c4415e1** | audité (famille 12 pédagogie) |
| programme-sport-lab | mistral/sport-2027 | 881530f | inchangé — non réaudit (1 396 verts, audit précédent) |
| programme-sport-lab | mistral/sport-extended-2027 | **ba1fc85→ee64333** (PR #5) | **AUDITÉ : NE COMPILE PAS + 17 échecs** |
| programme-sport-lab | mistral/sport-hardening-2027 | **48e6215** (PR #6 lab) | **AUDITÉ : NE COMPILE PAS + 25 échecs** |
| programme-sport-lab | grok/outdoor-2027 | **0a588e9** (PR #3) | delta 60dc729→0a588e9 audité : preuves émulateur logiciel |
| programme-sport-lab | rescue/mistral-wrong-branch, safety/... | b176c31, 4a9067a | branches de conservation, pas de livraison |
| editorial-collecte | grok/citation-engine-2027 | **5f205d2** (PR #3) | **AUDITÉ : CONFORME** (14 tests verts + intégration réelle) |
| editorial-collecte | grok/consolidation-editoriale-2027 | 395d849 | inchangé — audit n°1 référencé (conforme avec réserves) |

## 1. RÉSULTAT MAJEUR — Livraisons Mistral Sport familles 7-15 : BLOQUÉES

### 1a. Les deux branches lab Mistral NE COMPILENT PAS (P1)

Fait établi par exécution réelle (Gradle 9.6, JDK 17 toolchain, JDK 21 pour tests) :

**Erreurs de compilation du code principal** (identiques sur `mistral/sport-extended-2027` @ ee64333 et `mistral/sport-hardening-2027` @ 48e6215) :
1. `TrainingCalendar.kt:168` — **syntaxe** : parenthèse orpheline dans un template string `"... (${x ?: "y")}). L'identité..."` → tout le module engine-core refuse de compiler.
2. `TeachingEngine.kt:322` — référence `step.technique` **inexistante** sur `Step` du modèle (le champ est `tempo`).
3. `TeachingEngine.kt:372` — `ex.zones` (`Set<String>`) passé à `primaryMuscles: List<String>`.
4. `MultisourceActivities.kt:233` — `it.third?.origin.ordinal` appel non sûr sur `Origin?`.

**Erreurs de compilation des tests** (les « contre-tests » annoncés ne s'exécutent donc jamais) : `DataGuardTest.kt` (paramètre `supersedes` absent du helper), `FamiliesCrossTest.kt` (helper `activity()` incohérent avec le modèle : types `String`/`Long`, paramètre `sets` inexistant), `HardeningScenariosTest.kt` (`Int` vs `Long`, `state` absent), `SportHistoryTest.kt:195` (`Int` vs `Long`).

Le HANDOFF de la livraison (`FAMILLES-8-12-15-HANDOFF-AUDIT.md`) annonce « 25 contre-tests écrits » et « vérifications statiques documentées » : **les vérifications statiques ont raté 4+ erreurs de compilation évidentes**. Les annonces « 78 contre-tests » (7/9/10/13) et « 25 contre-tests » (8/12/15) sont des textes écrits, **jamais exécutés** — je confirme le point 3 du mandat : un test écrit mais non compilable n'est pas une validation.

### 1b. Après correction locale minimale (worktree jetable, non poussé) : échecs réels

Banc `engine-core` exécuté après mes correctifs locaux minimaux :
- **branche hardening (48e6215)** : 1 356 tests, **25 échecs** — dont 7/8 suites LiveSessionSupportTest (« Étape inactive », « Séance déjà terminée »), SportHistoryTest, RecoveryAdvisorTest, TrainingCalendarTest, FamiliesCrossTest, MultisourceActivitiesTest (2000 paires attendues → 1000 ; NPE).
- **branche extended (ba1fc85, familles 7/9/10/13 seules)** : 1 323 tests, **17 échecs** (les familles 8/12/15 en moins) — les échecs se concentrent donc sur les familles 9 (LiveSessionResume), 13 (SportHistory), 7 (RecoveryAdvisor), 10 (TrainingCalendar), déjà dans la première vague de livraison.
- Familles 1-5 et modules connexes : **inchangés et verts** (engine-core familles 1-5, domain-model 96, map-v2 15, route-safety 8, route-export 12, content 3, probe Robolectric 17 — les modules non-Mistral restent au vert).

**Défaut de logique exemplaire (famille 9)** : `SessionReducer.apply` exige `stage ∈ {WARMUP, WORK, COOLDOWN}` pour `VALIDATE`, mais après chaque `VALIDATE` le stage devient `REST` ou `TRANSITION` (le retour à une étape active exige un `READY` intermédiaire). Tous les scénarios de reprise qui rejouent des séries consécutives échouent avec « Étape inactive ». Soit le réducteur casse le flux naturel d'une séance réelle (P1 métier), soit les tests décrivent le contrat attendu et le moteur est trop strict — dans les deux cas la famille 9 est **non qualifiable en l'état**.

Autres échecs de fond : la fusion multisource ne joint que 1 000 paires sur 2 000 annoncées (déterminisme de correspondance à revoir, famille 8), NPE sur fenêtre capteur, incohérences de fuseau/weeks entre SportHistory et TrainingCalendar (famille 10↔13), reprise non idempotente.

**Décision : familles 7, 8, 9, 10, 12 (moteur), 13 (lab) = BLOQUÉES pour intégration.** Retour au développeur Mistral Sport pour correction sur SES branches. Les correctifs locaux de l'audit ne sont PAS une livraison : ils servent uniquement de preuve que les défauts sont circonscrits et corrigibles.

## 2. Moteur de citations Grok (PR #3 éditorial, 5f205d2) : CONFORME

- 14 tests unittest **exécutés par l'audit : 14/14 verts**.
- Test d'intégration indépendant de l'audit sur le catalogue réel (8 443 fiches) : éligibilité respectée (0 tirage D/E/bloqué/incertain sur 20 tirages), cycle sans répétition (20 ids distincts), persistance de l'historique via `JsonFileHistory` vérifiée au redémarrage.
- Contrat propre : refus de contexte sportif, `replace_catalog`, `NoEligibleCitation`, aucun texte inventé. Politique d'éligibilité = PRIVATE_USE_REVIEWED/PUBLIC_DOMAIN_CONFIRMED + A/B uniquement — cohérente avec l'audit n°1 de la consolidation.
- **Livrable acceptable pour intégration** (avec la consolidation 395d849, conforme avec réserves déjà publiées).

## 3. Delta Outdoor Grok (60dc729 → 0a588e9) : conforme, preuves honnêtes

335 lignes ajoutées : campagne instrumentée `EmulatorLocationCampaignTest` + dossier de qualification. Constats vérifiés sur les preuves archivées (`evidence/android-emulator/`) :
- Émulateur **logiciel TCG** (`-accel off`, Android 14 AVD probe34) — preuve `accel-off-proof.txt`. 5 tests instrumentés exécutés : **4 verts** (Guidance, TilePack PMTiles, RobustTracks, permission révoquée → moteur utilisable sans position), **1 rouge** (injection `addTestProvider`/`setTestProviderLocation` : 0 position reçue par le listener ET `getLastKnownLocation`, alors que `dumpsys location` voit la position — cause non établie, hypothèse restrictions processus d'instrumentation sans service foreground).
- Mesures TCG documentées comme indicatives (10-100× plus lent), suite complète interrompue (trop lente en TCG) — **honnêtement rapporté, non terminé**.
- RAS de cohérence : les niveaux de preuve annoncés (niveau 3 clos, niveaux 4-7 confiés) correspondent aux preuves. Le rouge localisation reste ouvert (à traiter côté Work/Cursor avec service foreground, rejoint la décision v8 vie privée).
- Familles 6 : toujours **intégrable sous réserve** du rouge instrumentation localisation et du MapStyleTest (déterminisme, audit n°1).

## 4. Work : mandat clos — passation vérifiée

`chatgpt/samsung-health-android-043` @ 66f0d04 : « Work terminé — transmission définitive à Cursor ». HANDOFF final `docs/WORK-FINAL-HANDOFF-CURSOR-20261012.md` (ca4105a) lu intégralement : base technique c761a0f, inventaire des 26 commits K→U avec preuves, 8 variantes locales anciennes explicitement non à recopier, limites ouvertes (Galaxy/GPS/GPU/Gemma réel/TalkBack/SEC-O2, SPORT-S-01/02, GEO-S-01), APK 0.46.0/code56 inchangée. **La chaîne officielle Développeurs → Mistral Audit → Cursor est activée : Work n'est plus destinataire.** Aucune action requise vers Work.

## 5. Cursor (PR #6 app, 32ea87b) : conforme en méthode, à surveiller sur 2 points

Lots 1-5 lus (carte retour, cache disque, brouillon course, temporaire abandonné, réouverture programme). Exécutions revendiquées Robolectric (362 tests app-ui verts, classe isolée 2×0 échec, suites 373+75+3 vertes) — **non rejouées par l'audit** (base Work déjà qualifiée par l'audit n°1 : mêmes modules). Constats :
- ✅ Base = branche Work U (merge 32ea87b propre), documentation de lot rigoureuse, aucune APK.
- ⚠️ Le flaky `RunningProgramsJourneyTest` (déjà signalé audit n°1) a été corrigé côté Cursor par reclic/attente sous-titre — mais le doc lot 5 signale que **Work a depuis remplacé la tuile par une autre navigation sur sa branche** : risque de conflit à la prochaine fusion Work↔Cursor. À arbitrer par Cursor.
- ⚠️ Les exécutions sont documentées avec un Gradle local `/opt/sport-banc/` : reproductibilité à confirmer sur environnement standard.

## 6. Claude famille 12 (c4415e1) : conforme en méthode, non exécuté ici

3 commits pédagogie (faits d'exercice, lexique sur place, explication de séance, fiche complète) + contrat `PEDAGOGY-2027.md` §8-§11 + HANDOFF pour Cursor. 1 275 insertions. Points vérifiés statiquement : méthode `experience-2027/pedagogy/` (PedagogyPlan, EssentialGuide, ExerciseSheets), 196 fiches essentielles + 5 guides complets, dose toujours portée par la séance (contrôle automatique annoncé), ordre de rédaction prescrit→complexe→chargé→sujet aux erreurs. **Non compilé/exécuté par cet audit** (base app-ui Work, banc déjà qualifié par ailleurs ; pas de regression signalée). À requalifier par Cursor à l'intégration. **Chevauchement à arbitrer** : la livraison Mistral familles 8/12/15 inclut un `TeachingEngine` (briefings, 13 concepts × 3 niveaux) — le contrat Claude PEDAGOGY-2027 décrit le même périmètre famille 12 côté UI. Contrats non contradictoires mais **frontière moteur/UI à faire expliciter** avant intégration simultanée.

## 7. Matrice des 16 familles (état consolidé après ce cycle)

| # | Famille | Livraison la plus récente | Tests exécutés (par l'audit) | État intégration | Risque |
|---|---|---|---|---|---|
| 1-5 | Coach/course/force/HYROX/multisport | lab mistral/sport-2027 @881530f (PR#4) | 1 396 verts (audit n°1, inchangé) | **Prête** (qualification formelle à confirmer par Cursor désormais, Work étant clos) | faible |
| 6 | Outdoor/GPS | grok/outdoor-2027 @0a588e9 (PR#3) | 1 438/1 rouge env. (n°1) + 4/5 instrumentés TCG verts (preuves vérifiées) | **Intégrable sous réserve** (rouge localisation, MapStyleTest, couplage fixture run52) | moyen |
| 7 | Santé/récupération | extended/hardening (RecoveryAdvisor) | **17 échecs réels** après correctifs locaux | **BLOQUÉE** (retour Mistral) | haut |
| 8 | Capteurs/santé connectée | extended/hardening (MultisourceActivities) | **échecs** (2000→1000, NPE) + incompilable livré | **BLOQUÉE** (retour Mistral) | haut |
| 9 | Séances en direct | extended/hardening (LiveSessionResume) | **7/8 suites en échec** (« Étape inactive ») | **BLOQUÉE** (retour Mistral) | haut |
| 10 | Calendrier | extended/hardening (TrainingCalendar) | incompilable livré + échecs replanification | **BLOQUÉE** (retour Mistral) | haut |
| 11 | Experience/accessibilité | Claude v2 @023b590 (intégré Work R) + app Work | banc Work qualifié (n°1) | Intégrée côté Work ; poursuite Claude possible | moyen |
| 12 | Pédagogie/anatomie | Claude c4415e1 (UI) + Mistral TeachingEngine (lab) | Claude : non exécuté ici ; Mistral : incompilable + échecs | Claude **intégrable après requalification** ; moteur Mistral **BLOQUÉ** ; chevauchement à arbitrer | moyen-haut |
| 13 | Statistiques/journal | extended/hardening (SportHistory) | **échecs réels** (tendance, périodes, fuseau) | **BLOQUÉE** (retour Mistral) | haut |
| 14 | Bibliothèque culturelle | consolidation @395d849 + moteur citations @5f205d2 | consolidation : volumétrie exacte, reproductible (n°1) ; moteur : **14/14 verts + intégration réelle** | **Intégrable** (statuts à respecter, anomalies Jaws/Wire chez Grok) | faible |
| 15 | Sécurité/données | extended/hardening (DataGuard) + invariants Work | DataGuard : incompilable livré (helper test) puis 2 échecs ; invariants Work : acquis | Moteur lab **BLOQUÉ** ; socle Work inchangé et sûr | haut (côté lab) |
| 16 | Android/intégration | Cursor PR#6 @32ea87b sur base Work U @66f0d04 | banc Work qualifié (n°1) ; Cursor : exécutions revendiquées non rejouées | **Cursor responsable unique** — conforme en méthode | moyen |

## 8. Défauts enregistrés (registre priorisé)

| ID | Sévérité | Défaut | Référence exacte | Propriétaire |
|---|---|---|---|---|
| MA-2026-10-12-01 | **P1** | Branches lab mistral/sport-extended-2027 et sport-hardening-2027 ne compilent pas (4 erreurs main + 9 erreurs tests) — les contre-tests annoncés n'ont jamais pu s'exécuter | TrainingCalendar.kt:168, TeachingEngine.kt:322/372, MultisourceActivities.kt:233, DataGuardTest.kt:73, FamiliesCrossTest.kt:161/176, HardeningScenariosTest.kt:101/239, SportHistoryTest.kt:195 | Mistral Sport |
| MA-2026-10-12-02 | **P1** | 17 échecs fonctionnels réels familles 7/9/10/13 (reprise « Étape inactive », tendance, fuseau, replanification, récupération) | LiveSessionSupportTest ×7, SportHistoryTest ×3, RecoveryAdvisorTest ×2, TrainingCalendarTest ×1, FamiliesCrossTest ×4 (banc ba1fc85 patché) | Mistral Sport |
| MA-2026-10-12-03 | **P1** | Famille 8 : correspondance multisource 1 000/2 000 + NPE fenêtre capteur | MultisourceActivitiesTest « charge volumineuse » et « metriques capteur » | Mistral Sport |
| MA-2026-10-12-04 | **P2** | HANDOFF 8/12/15 annonce des vérifications statiques qui ont raté des erreurs de compilation évidentes ; « tests écrits » présentés sans exécution possible | docs/evidence/mistral-sport/FAMILLES-8-12-15-HANDOFF-AUDIT.md | Mistral Sport |
| MA-2026-10-12-05 | P2 | Instrumentation localisation : 0 position reçue via test provider (cause non établie) — à rejouer avec service foreground | EmulatorLocationCampaignTest, preuves evidence/android-emulator/ | Cursor (avec décision v8) |
| MA-2026-10-12-06 | P2 | Chevauchement famille 12 : TeachingEngine (lab) vs PEDAGOGY-2027 (Claude) — frontière moteur/UI non arbitrée | docs/contracts/FAMILLES-8-12-15-MOTEURS.md vs docs/contracts/PEDAGOGY-2027.md | Cursor (arbitrage) + Mistral + Claude |
| MA-2026-10-12-07 | P2 | Conflit potentiel lot 5 Cursor vs refonte navigation Work (tuile programme) | docs/cursor/LOT-5-PROGRAMME-COURSE.md | Cursor |
| MA-2026-10-12-08 | P2 | Couplage fixture run52-public-trek : bancs lab Mistral dépendent d'une ressource livrée par la branche Grok — cassera main lab à la fusion | map-v2/route-export-v2 PublicTrek.kt | Mistral Sport (auto-contenir) |
| MA-2026-10-12-09 | P3 | Anomalies éditoriales n°1-4 (Jaws Hooper, The Wire Simon, sources.json chemins /tmp, registre contestations générique) | audits/MISTRAL-AUDIT-CONSOLIDATION-2026-10-12.md (audit n°1) | Grok Editorial |
| MA-2026-10-12-10 | P3 | MapStyleTest non déterministe (tuile Andorre optionnelle) | osm-topology-lab MapStyleTest.kt:65 | Grok Outdoor |

## 9. Ordre d'intégration recommandé pour Cursor

1. **Base** : branche Work `chatgpt/samsung-health-android-043` @ c761a0f (figée par le HANDOFF final) — déjà la base de la PR Cursor #6. Poursuivre les lots Cursor dessus.
2. **Famille 14** : consolidation éditoriale 395d849 + moteur de citations 5f205d2 — intégrables maintenant (statuts respectés, 2 fiches bloquées filtrées, D/E « non authentifiées »).
3. **Familles 1-5** : lab PR #4 @ 881530f (1 396 verts audités, inchangés depuis) — adoption derrière les contrats, oracles bancs de contre-exemples.
4. **Famille 6** : lab PR #3 @ 0a588e9 — après décision sur le rouge localisation (service foreground) et correction MapStyleTest côté Grok.
5. **Familles 7-13 lab** : **NE PAS intégrer** tant que MA-01/02/03 ne sont pas corrigés par Mistral Sport sur ses branches et re-audités (la re-audit sera incrémentale : diff + banc).
6. **Famille 12 Claude** : intégrable après requalification du banc app-ui et arbitrage MA-06 avec le moteur lab (une fois celui-ci corrigé).

Précautions : ne pas recopier les 8 variantes locales Work listées dans le HANDOFF final ; conserver les statuts documentaires du catalogue éditorial ; toute adoption moteur lab doit passer par les bancs de contre-exemples existants ; ne pas rejouer le reclic du lot 5 par-dessus la navigation Work refondue.

## 10. Tests réellement exécutés ce cycle (récapitulatif)

- lab hardening 48e6215 : compilation échouée (native), puis banc complet après correctifs locaux : engine-core **1 356/25 échecs**, probe 17 verts, map-v2 15, route-safety 8, route-export 12, domain-model 96, content 3.
- lab extended ba1fc85 : idem — engine-core **1 323/17 échecs**.
- éditorial citation-engine 5f205d2 : **14/14 verts** + intégration catalogue réel réussie.
- Non exécutés (inchangés ou hors périmètre utile) : familles 1-5 (lab @881530f, audit n°1), banc app Work (n°1), bancs Cursor (revendiqués, non rejoués), Claude c4415e1 (statique).
- Environnement : JDK 17/21, Gradle 9.6, SDK 37, Robolectric via SPORT_TEST_JAVA_HOME=21 ; **pas de KVM** → aucun instrumenté exécuté par l'audit ; aucun Galaxy.

## 11. Prochain cycle (auto-planifié)

1. Re-audit incrémental Mistral Sport dès nouveau commit sur extended/hardening (diff + banc complet).
2. Audit Claude c4415e1 approfondi (compilation app-ui, PEDAGOGY-2027 §8-11) si session suivante.
3. Surveillance nouveaux lots Cursor / réponses Grok aux anomalies 09/10.
