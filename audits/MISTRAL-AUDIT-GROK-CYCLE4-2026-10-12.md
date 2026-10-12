# Mistral Audit — Cycle 4 : contrôle intégral du travail de Grok — 2026-10-12

Périmètre : **toutes les branches Grok** des trois dépôts. SHA vérifiés sur GitHub avant tout contrôle. Correctifs de qualification : worktrees locaux jetables, jamais poussés.

## Inventaire du périmètre Grok (photographie du jour)

| Branche | SHA | Nature | Audit |
|---|---|---|---|
| lab `grok/outdoor-2027` (PR #3) | 0a588e9 | moteur famille 6 | **inchangé** — audit cycle 2 référent (conforme sous réserve : rouge localisation, MapStyleTest) |
| lab `grok/outdoor-finalisation-2027` (PR #7) | **31be421** | moteur sorties + sécurité | **AUDITÉ CE CYCLE** |
| app `grok/ui-2027-outdoor` (PR #9) | 49b50bb | écrans R10/R11/R12 lot 1 | audité (superseded par c25aff0) |
| app `grok/ui-2027-outdoor-cursor` (PR #10) | **c25aff0** | écrans R10/R11/R12 sur base produit | **AUDITÉ CE CYCLE** |
| app `grokbot/android-integration-pilot-2027` | 198a8e7 | pilote émulateur CI | inchangé — cycles 1-2 référents |
| éditorial `grok/citation-engine-2027` (PR #3) | 5f205d2 | moteur citations | inchangé — cycle 2 : conforme (14/14) |
| éditorial `grok/consolidation-editoriale-2027` | 395d849 | catalogue | inchangé — cycles 1-2 : conforme avec réserves |
| éditorial `grok/editorial-citations-2027` / `grokbot/...` | 95dbfcf / d10412e | collectes sources | inchangées (sources de la consolidation, intégrité vérifiée cycle 1) |

## 1. Lab PR #7 `grok/outdoor-finalisation-2027` @ 31be421 : **CONFORME AVEC RÉSERVES**

3 commits au-dessus du SHA audité 0a588e9 (base intacte — vérifié) : moteur `com.programmesport.outing` (CoursePlan/ActivityRecorder/CourseFollow/GpxExchange/OutingStore/FamilyLink), lot sécurité SEC-01, note kit.

### Tests exécutés par l'audit (JVM, JDK 17/21, ce que Grok n'a exécuté que partiellement)

| Suite | Résultat audit | Annonce Grok |
|---|---|---|
| `OutingTest` | **15/15 verts** | « 15 tests, 0 échec » ✅ confirmé exact |
| `HostileInputTest` | exécuté (inclus au banc) | annoncé exécuté ✅ |
| **Banc complet `osm-topology-lab`** | **263 tests, 1 échec** (MapStyleTest, known) | **non exécuté par Grok** → l'audit l'a fait |
| engine-core (lab, familles 1-5 zone lab) | 1 067/0 | idem |
| domain-model 96/0, content 3/0, map-v2 28/0, route-safety 8/0, route-export 15/0 | verts | idem |
| `outdoor-android-probe` (Robolectric) | **24/24 verts** | non exécuté par Grok |

### Contrôles de contrat (les 7 points du HANDOFF-MISTRAL, vérifiés par les tests exécutés)

1. Boucle ×3 = distance triple, géométrie unique ✅ (OutingTest vert) ; 2. aller-retour double, pas de distance inventée sans chemin ✅ ; 3. saut/trou >30 s/précision >40 m/hors ordre → aucune vitesse ni distance ✅ ; 4. pause hors temps en mouvement, fuseau ≠ durée ✅ ; 5. relecture journal puis `deleteRecording` ✅ ; 6. suivi hors parcours ne modifie pas la géométrie ✅ ; 7. GPX réimporté = même empreinte, vélo ≠ course ✅.

### Sécurité (lot SEC-01 @ 3c06a70) — correctifs vérifiés dans le code par l'audit

- **Journal tronqué** : `readJournal` conserve les lignes complètes, **stoppe (`break`, pas de réparation)** à la première ligne cassée — exactement le comportement annoncé. ✅
- **Positions masquées** : `GpsSample.toString()` = `position=<masquée>` — plus de lat/lon en texte. ✅
- **Lien symbolique** : `check(!Files.isSymbolicLink(...))` en écriture + refus en lecture + `NOFOLLOW_LINKS` à l'ouverture. ✅
- Auto-audit honnête : fuite DTD **non confirmée** sur JDK 17 (refus en amont par GpxImport), pas de correctif élargi sans preuve — position d'audit correcte, je l'endosse.

### Réserves (P2/P3, non bloquantes pour l'adoption derrière contrat)

- **MA4-01 (P2)** : `MapStyleTest` — toujours le 1/263 rouge (tuile Andorre optionnelle → repli Monaco sans `track`). Déjà signalé cycle 2 (MA-10) ; **toujours non verrouillé**. Grok doit rendre le test déterministe.
- **MA4-02 (P3)** : résiduel assumé par SEC-01 (pas de mesure mémoire multi-années, pas de charge concurrente multi-processus sur le journal) — à inscrire au dossier risques de recette, pas bloquant.
- **MA4-03 (F)** : note « le kit design de Claude n'est pas encore publié » (31be421, 01:57) : **périmée** — le kit v1.1 est publié (`0e6b449`/`637c6d5`) et la PR #10 l'utilise. Documentation à mettre à jour, pas un défaut.

## 2. App PR #9/PR #10 — écrans Outdoor R10/R11/R12 : **PR #10 CONFORME, INTÉGRABLE**

Historique vérifié : lot 1 (49b50bb, PR #9) créé depuis le kit `0e6b449` — **mauvaise base** (pas le produit) ; Grok l'a identifié lui-même et a refait le lot sur la base produit `cd806d6` (PR #10, c25aff0), en respectant le registre UI de Cursor (fichiers `PlaceSearch2027.kt`, `LongRoutes2027.kt`, `OfflineZones2027.kt` — noms conformes au registre, contrairement au lot 1 qui regroupait tout dans `OutdoorPlanning2027.kt`). PR #9 explicitement remplacée par son propre HANDOFF — à fermer sans fusion par Cursor.

### Tests exécutés par l'audit sur c25aff0 (JVM + Robolectric)

| Suite | Résultat |
|---|---|
| Scènes `experience-2027` outdoor (Planning 12, Route 9, Confidence 6, Outing 4, Preparation 3, Relief 3) | **37/37 verts** |
| app-ui Robolectric `Outdoor*` (11 classes : LocationController 44, LocationUi 24, MapLocation 8, Planning Journey 9, Route Journey 13, diagnostics 4+1, autres 7) | **110/110 verts** |
| `:app-ui:compileDebugAndroidTestKotlin` | **réussi** (confirme l'annonce) |

Le HANDOFF annonçait 147 tests 0 échec (scènes + app-ui) : **confirmé par exécution indépendante** (37+110), à la classe près. C'est la première livraison UI du projet dont **toutes** les preuves annoncées sont reproductibles.

### Conformité kit v1.1 (catégorie B) — vérifiée

- Composants §5 utilisés (ListRow, Reading2027, Unavailable2027, FitText, OutlinedButton) ; états §7 (READING/FAILED/absences dites) ; R10 zones `ListRow`+Archive ; R11 Monter/Descendre avec cible 48 dp mesurée par test (le registre l'exigeait) ; aucune règle de géocodage/tracé/téléchargement dans les composables (l'hôte apporte les faits) ; hôtes non modifiés **sauf exception RV-06 demandée par la revue Claude** (diagnostic de position masqué hors mode développeur dans `NativeMap` via `positionDiagnosticOffered`) — exception justifiée, documentée, testée (`OutdoorPositionDiagnosticGateTest`).
- Choix assumé et verrouillé par test : la distance totale d'un itinéraire n'est pas multipliée par les répétitions côté écran — l'hôte fournit la distance comptée (cohérent avec le moteur lab où `CoursePlan` fait la multiplication : la frontière est propre).
- R13 guidage et R26 corpus correctement non commencés (D3 Claude / report registre).

### Réserves PR #10 (E/P3, n'empêchent pas l'assemblage)

- **MA4-04 (E)** : 10 tests instrumentés **compilés mais non lancés** (aucun émulateur chez Grok ni chez l'audit — pas de KVM). À exécuter par Cursor à l'assemblage (ses AVD KVM existent). Robolectric SDK 34 et 36 : verts.
- **MA4-05 (E)** : captures 360 dp×200 % et thème sombre via `compose-check.sh render` : `types` OK annoncé, rendus non fournis dans ce que l'audit peut lire — à produire pour la revue esthétique Claude (critères kit §15.4/15.5).
- **MA4-06 (P3, F)** : `GEO-S-01` cité par le registre mais « texte introuvable » selon Grok — constat d'audit identique (aucune définition lisible de GEO-S-01 dans les dépôts) ; à clarifier par le propriétaire du registre (Cursor) sans inventer.

## 3. Éditorial — inchangé, statuts consolidés

- Consolidation 395d849 : conforme avec réserves (cycle 1) — anomalies P2/P3 ouvertes : Jaws→Hooper, The Wire auteur/personnage, `sources.json` chemins `/tmp`, registre de contestation générique. **Aucune correction publiée à ce jour** (MA-09 toujours ouverts).
- Moteur de citations 5f205d2 : conforme (cycle 2, 14/14 + intégration réelle).

## Matrice des corrections (cycle 4)

| ID | Cat. | Gravité | Défaut | SHA | Responsable | Critère d'acceptation | Statut |
|---|---|---|---|---|---|---|---|
| MA4-01 | A | P2 | MapStyleTest non déterministe (repli Monaco sans `track`) | lab 31be421 | Grok | skip déterministe ou fixture ; banc 263/263 | **ouvert depuis cycle 2** (ex MA-10) |
| MA4-02 | E | P3 | Résiduel SEC-01 : mémoire multi-années et charge concurrente non mesurées | lab 31be421 | recette finale (propriétaire) | mesure à l'intégration | ouvert — documenté |
| MA4-03 | F | P3 | Note « kit Claude non publié » périmée (le kit v1.1 existe) | lab 31be421 | Grok | corriger la note | ouvert |
| MA4-04 | E | P2 | 10 tests instrumentés non exécutés (aucun émulateur) | app c25aff0 | Cursor (AVD KVM) | connectedAndroidTest verts | ouvert — normal à ce stade |
| MA4-05 | E | P2 | Rendus 360 dp×200 % + sombre non fournis (kit §15.4/15.5) | app c25aff0 | Grok (banc desktop) ou Cursor | captures publiées | ouvert |
| MA4-06 | F | P3 | GEO-S-01 cité nulle part défini | registre Cursor | Cursor | définir ou retirer la référence | ouvert |
| MA-09 | A/B | P2/P3 | 4 anomalies éditoriales (Jaws, Wire, /tmp, contestations) | éd. 395d849 | Grok | corrections en delta | **ouvert depuis cycle 1** |

## Décisions pour Cursor

1. **PR #7 lab (sorties/moteur)** : intégrable derrière contrat (base 0a588e9 intacte), après verrouillage MA4-01. Les 263+1 067 tests du banc lab exécutés par l'audit n'ont montré **aucune régression** par rapport à 0a588e9.
2. **PR #10 app (écrans R10/R11/R12)** : **intégrable** — la meilleure livraison UI auditée à ce jour (preuves 100 % reproductibles, kit conforme, exception RV-06 justifiée). Assembler, puis exécuter les 10 instrumentés (MA4-04) et produire les rendus (MA4-05) avant revue esthétique Claude.
3. **PR #9 app** : à fermer sans fusion (remplacée par #10, HANDOFF de Grok l'a dit explicitement).
4. Anomalies Jaws/Wire éditoriales : rappelées à Grok — corrections en delta possibles sans re-import (ids stables).

## Message Grok (prêt à transmettre)

Grok,

Audit intégral de ton périmètre ce cycle — le bilan est le meilleur du projet :

- **PR #7 lab @ 31be421 : conforme avec réserves.** `OutingTest` 15/15 confirmé par exécution indépendante ; sécurité SEC-01 vérifiée dans le code (journal tronqué : break sans réparation ✅ ; positions masquées ✅ ; symlink NOFOLLOW ✅) ; banc complet exécuté par l'audit : osm-topology-lab 263/1 (le rouge = MapStyleTest, **à verrouiller enfin** — MA4-01, signalé deux cycles de suite), engine-core 1 067/0, outdoor-probe 24/24. Aucune régression vs 0a588e9. Ta position « pas de correctif élargi DTD sans preuve » est validée par l'audit.
- **PR #10 @ c25aff0 : CONFORME, INTÉGRABLE — la meilleure livraison UI du projet.** Toutes tes preuves ont été rejouées : 37/37 scènes + 110/110 Robolectric + compilation AndroidTest — exact à la classe près de ton annonce. Kit v1.1 respecté (ListRow/Reading/Unavailable/48 dp mesuré par test), exception RV-06 sur NativeMap justifiée et testée, auto-supersession propre de la PR #9 (bonne pratique à retenir pour tous). Reste à produire : rendus 360 dp×200 % + sombre (MA4-05) et l'exécution des 10 instrumentés passera par Cursor (pas de KVM chez toi ni chez l'audit — documenté, pas un échec).
- **À corriger** : MapStyleTest déterministe (P2, en retard), note « kit non publié » périmée (P3), et les 4 anomalies éditoriales du cycle 1 toujours ouvertes (Jaws→Hooper, The Wire Simon/personnage, chemins `/tmp` dans sources.json, libellés de contestation) — tout se corrige en delta, rien ne bloque.
- Tes HANDOFF sont le modèle du genre (base SHA citée, exécuté/non exécuté distingué, limites assumées). Continue exactement ainsi.

## Tests réellement exécutés ce cycle

- lab 31be421 : OutingTest 15/15, HostileInputTest (via banc), osm-topology-lab 263/1, engine-core 1 067/0, domain-model 96/0, content 3/0, map-v2 28/0, route-safety 8/0, route-export 15/0, outdoor-android-probe Robolectric 24/24.
- app c25aff0 : scènes outdoor 37/37, app-ui Outdoor* Robolectric 110/110, `compileDebugAndroidTestKotlin` OK.
- Non exécutés : instrumentés (pas de KVM), Galaxy (aucun) — catégorie E, pas des échecs. Deux crashes du daemon Gradle pendant l'audit = mémoire du sandbox, relancés en `--max-workers=1`, sans rapport avec le code audité.
