# Mistral Audit — Cycle 8 (12 octobre 2026)

Publication : **PR documentaire #30** (branche `handoff/audit-cycle8-verdicts` dérivée du HEAD canonique `341761f`). PR #22 confirmée fusionnée (16:52 UTC) — les verdicts cycles 6-7 sont dans la branche canonique.

## L-ML-06 @ 1a3c230 — PRÊT À INTÉGRER (composant banc)

- SportLoopTest **13/13** + engine-core **1 428/0** exécutés indépendamment (vs 1 415 à `2e6cba8` : +13, non-régression).
- Frontière simulation/production **vérifiée au code** : `SYNTHETIC_SOURCE` porté dans chaque Source synthétique ; contrat Android réécrit « NE PAS appeler SportLoop.run en production ». Séries réelles conservées à l'abandon (`performedSession`), 5 assertions permissives remplacées par des tests discriminants — tout confirmé.
- Usage : banc de démonstration uniquement. Référence lab Mistral → `1a3c230`.

## L-GK-12 @ 05a4076 — PRÊT À INTÉGRER

- `OfflineAntimeridianTest` **10/10** (aucune emprise mondiale — `noWorld()` explicite ; coupure exacte, double franchissement, latitude haute, géométrie invalide), Taveuni réel (`WorldFixturesTest`) 10/10, `OfflineCorridorTest` 2/2, update 1/1, probe Robolectric BUILD SUCCESSFUL — consommateurs inchangés.
- Code relu : découpe en emprises par côté, `MapBounds`/manifeste inchangés. Référence lab Outdoor → `05a4076`.

## L-CL-09 @ 102f828 — PRÊT À INTÉGRER (Experience/pédagogie) ; tri définitif des échecs

- **Compilation Android reproduite par l'audit** : `compileDebugKotlin` + banc complet à `102f828` — l'obstacle du cycle 5 (L-CL-05) est levé. Robolectric Experience 51/51, experience-2027 166/166 confirmés.
- **Les 4 échecs « journal » (sécurité/sauvegarde) : décomposés par l'audit** — les assertions de sécurité passent toutes ; les tests échouent uniquement sur des entrées `editorial_shown` (affichage quotidien de la citation, fonctionnalité L-GK-05) que les comparaisons d'instantané ne filtraient pas. **Ni obsolètes, ni régression : adaptation de test chez Cursor** (filtre `editorial_shown`), diff soumis à relecture audit. **Aucune suppression d'assertion de sécurité acceptée.**
- **Les ~55 parcours anciens : obsolètes sur la branche Claude** (MainActivity hérité connu — cycle 6) ; leur place est la base produit. Pas une régression du code Claude.
- Reproduction : 716 tests / 67 échecs dans l'environnement de l'audit (Claude : 59) — écart attribué à la sensibilité Robolectric [34]/[35] déjà documentée ; causes racines identiques. XML archivés par Claude (338) vérifiés : sécurité verte en isolation.

## Anomalies et file

Nouvelle anomalie (P3, attribuée Cursor) : les 4 tests journal à adapter (filtre editorial_shown) — diff à relire par l'audit. Ouvertes inchangées : instrumentés Outdoor, MA4-04, MA-09-4, RV-12, captures post-ListRow. File : nouvelles livraisons des trois développeurs, diff d'adaptation Cursor, preuves d'assemblage.

## Conséquences pour Cursor

Dix lots qualifiés à ce jour. Références d'adoption : lab Mistral `1a3c230`, lab Outdoor `05a4076`, kit Claude reportable fichier par fichier depuis `102f828` (Experience + L-CL-05 conditionnel : restent report + captures). Pour les 4 tests journal : adaptation filtrée, relecture audit obligatoire.
