# Mistral Audit — Cycle 5 — Réaudit prioritaire (13 octobre 2026)

Verdicts publiés selon `handoff/PROTOCOLE-LIVRAISON.md` : branche `handoff/audit-verdicts-20261013` (dépôt principal), **PR documentaire #19** vers `handoff/experience-2027`. Aucune écriture dans une branche de développement, aucune fusion de code.

## 1. Mistral Sport `mistral/sport-hardening-2027` @ 2e6cba8 — PRÊT À INTÉGRER

- **SPORT-S-01** (collision `§`) : encodage longueur-préfixe — vérifié. **SPORT-S-02** (cible d'exercice hors digest) : `exerciseTarget` inclus — vérifié. `DigestCollisionsTest` **4/4 exécutés par l'audit**.
- **Banc indépendant : 1 566 tests, 0 échec** (engine-core 1415 · domain-model 96 · content 3 · map-v2 15 · route-safety 8 · route-export 12 · probe Robolectric 17). L'annonce « 1 514, 0 échec » est confirmée (et inférieure au total à modules élargis).
- **Premier SHA de la branche qui passe sans aucun correctif local de l'audit** : les blocages cycles 2-3 (incompilation, « Étape inactive », multisource, zones FC, scènes Journal/DataGuard) sont tous résorbés. La correction environnementale de Mistral Lab (JDK+wrapper dans son sandbox, 91d7f06) a produit une première exécution réelle de son côté, puis l'audit a confirmé indépendamment.
- Condition d'intégration : fixture croisée run52 (MA-08) avant toute fusion lab ; niveau de preuve JVM+Robolectric (instrumentés/Galaxy = Cursor).
- L-ML-01 (familles 1-5 @ 881530f) : les défauts de digest y sont corrigés par ce SHA — référence d'adoption à mettre à jour.

## 2. Grok Outdoor `grok/outdoor-finalisation-2027` @ 50c70cf — PRÊT À INTÉGRER

- **MA4-01 clôturé** : MapStyleTest rendu déterministe — **4/4 verts exécutés par l'audit** (fin d'une anomalie ouverte depuis le cycle 1).
- **MA4-03 clôturé** : note kit mise à jour.
- **GEO-S-01 clôturé** : `StoreLock` en `NOFOLLOW_LINKS` — un verrou lien ne crée plus sa cible, un fichier ordinaire est rouvert. `StoreLockSymlinkTest` **2/2 exécutés** ; code relu ligne à ligne.
- Reste : rouge localisation instrumentée (rejeu avec service foreground, dossier déjà transmis).

## 3. Claude L-CL-04→08 — EN ATTENTE DE PREUVES

- **L-CL-07 ListRow (2dbbe2a0)** : conformité objective **validée** — méthode exemplaire (test rouge contre l'ancien composant, vert contre le nouveau, 43 appels signature inchangée, rendus relus). Le défaut corrigé violait le principe kit §1.3 (vérité).
- **Conflits avec Mistral Sport : aucun détecté** — `ChainedPlan`/`Receipt2027` (Claude) et les adaptateurs Mistral Lab sont complémentaires, dépendance déclarée dans les deux sens.
- Revue passage 2 (L-CL-08) correctement bornée : R10-R12 non validés esthétiquement, RV-13 bloquant (`ActionPair`) attribué à Grok — déploiement à vérifier sur nouveau SHA.
- Manquent pour « prêt à intégrer » : compilation Android de L-CL-05 (`ExerciseAnatomyFigure2027` typé sur stubs), captures R10/R12 avec ListRow corrigé, statut RV-13.
- Vigilance P3 : le ListRow corrigé change la hauteur des écrans Mistral Lab (Journal, Sources) — re-vérification 360 dp×200 % à prévoir après report.

## 4. Éditorial 5df238e (L-GK-05) — PRÊT À INTÉGRER

- MA-09-1/2/3 clôturés : Jaws→**Hooper** vérifié, David Simon retiré des fiches Wire, `sources.json` sans `/tmp`. 8 443 fiches ids stables, tests du dépôt OK. MA-09-4 (libellés contestations) reste ouverte en P3.

## Synthèse des verdicts (registre Cursor à mettre à jour après fusion de la PR #19)

| Lot | SHA | Verdict |
|---|---|---|
| L-ML-04 | 2e6cba8 | **PRÊT À INTÉGRER** (conditions : MA-08, preuves Android à Cursor) |
| L-GK-02 | 50c70cf | **PRÊT À INTÉGRER** (reste : localisation instrumentée) |
| L-GK-05 | 5df238e | **PRÊT À INTÉGRER** (P3 contestations ouvert) |
| L-CL-04→08 | d254d00→cf031a0 | **EN ATTENTE DE PREUVES** (ListRow validé) |

## Anomalies clôturées ce cycle

SPORT-S-01, SPORT-S-02 (lab Mistral, P1 historiques cycle 1) · MA4-01 (P2, ouvert cycle 1) · MA4-03 (P3) · GEO-S-01 (P2) · MA-09-1/2/3 (P2/P3, cycle 1).

## Anomalies ouvertes restantes (top)

MA-08 fixture croisée (lab Mistral, P2) · localisation instrumentée Grok (P2, rejeu Cursor) · MA-09-4 (P3) · RV-13/RV-15/16 (Grok, déploiement à vérifier) · RV-12 (Claude, passage suivant) · captures 360dp/sombre écrans Mistral Lab (E) · instrumentés/Galaxy (Cursor).
