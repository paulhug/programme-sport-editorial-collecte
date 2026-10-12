# Mistral Audit — Cycle 7 (12 octobre 2026)

Toutes les dates de ce rapport suivent les horodatages Git réels (rectification des libellés « 13 octobre » antérieurs — voir NOTE-DATES.md).

## Priorité 0 — Publication corrigée

Constat : PR #19 fusionnée à 15:55 UTC, AVANT le commit `db565d4` (16:22 UTC) — les fiches du cycle 6 n'entraient jamais dans la branche canonique. **Correctif** : nouvelle branche `handoff/audit-cycle6-verdicts` basée sur le HEAD canonique `e8970c6` → **PR #22** (ouverte, brouillon, à fusionner par Cursor) contenant L-GK-10, L-CL-07, L-ML-05, L-GK-11 et la note de dates. Aucune modification des registres de Cursor.

**Chronologie réconciliée par les preuves** : commits d'audit cycles 5-6 = 12 octobre 15:29-16:22 UTC ; commits sources = 12 octobre 11:46-15:28 UTC. L'affirmation antérieure « contrôles le 13 octobre après minuit » était une erreur d'attribution de session — aucune preuve d'un contrôle après le 12/10. **Décompte corrigé : cinq lots** PRÊT À INTÉGRER à l'issue du cycle 6 (l'annonce « six » comptait RV-14 comme lot ou incluait à tort L-ML-01).

## Priorité 1 — Nouvelles qualifications

### L-ML-05 @ de18852 (PR doc #20) — PRÊT À INTÉGRER, MA-08 clôturé

Tests différentiels en environnement **propre** (aucune intervention de l'audit sur la fixture, contrairement aux cycles 4-5) : map-v2 **15/15** (dont les 9 MapEngineTest autrefois rouges — cause racine éliminée), route-export-v2 12/12, route-safety-v2 8/8. Annonce de 1 549 tests confirmée sur la partie différentielle ; banc complet non rejoué (moteur inchangé depuis `2e6cba8` qualifié). Droits documentés (PROVENANCE.md : IGN Géoportail, Licence Ouverte 2.0 Etalab, aucune donnée personnelle). Import depuis la branche Grok en lecture seule — conforme. **Conséquence : la condition « MA-08 avant fusion lab » de L-ML-04 est levée ; Cursor peut adopter le lab à `de18852`.**

### L-GK-11 @ 715d2cc / code e13251b (PR doc #21) — PRÊT À INTÉGRER sous conditions

- `LocationIntakeTest` **5/5 exécutés par l'audit** (indépendant des 5/5 annoncés) ; code relu : admission pure sans lecture GPS/service/permission, refus explicites (révoquée/absente/pérée/imprécise), pas de rewind, position révoquée non retenue.
- `ProbeLocationService` : service de premier plan `FOREGROUND_SERVICE_TYPE_LOCATION` (sonde uniquement, hors produit) — réponse architecturale au rouge « 0 position » du cycle 2. **Instrumentation compilée par l'audit** (assembleDebugAndroidTest BUILD SUCCESSFUL).
- Distinctions maintenues : qualification de code (oui), compilation d'instrumentation (oui), **exécution instrumentée (non — pas de KVM), GPS réel (non), Galaxy (non)**. Le rejeu de la campagne avec ce service est la condition d'intégration, à Cursor.

## Anomalies — état

Clôturées ce cycle : **MA-08** (P2, ouvert depuis le cycle 2 — fixture auto-contenue, exécution propre). RV-13/15/16 (cycle 6) et RV-14 (techniquement levé par L-CL-07) confirmés.
Ouvertes : rouge localisation en exécution instrumentée (la preuve finale dépend de L-GK-11 chez Cursor) · MA4-04 instrumentés · MA-09-4 (P3 contestations) · RV-12 (Claude) · captures 360dp/sombre des écrans Mistral Lab après ListRow (E) · L-CL-05 compilation Android (E) · G46-MAP-01/02/05 (Grok, hors périmètre du lot).

## File restante et surveillance

L-ML-06+ (toute livraison lab Mistral nouvelle) · L-GK-12+ (GEO/Outdoor) · preuves de compilation Android Claude/Cursor (L-CL-05, autres) · captures post-ListRow · exécution instrumentée Outdoor. L'audit reprendra chaque candidat dès livraison, par diff + tests ciblés.

## Conséquences pour Cursor

Sept lots qualifiés PRÊT À INTÉGRER à ce jour (cinq du cycle 5-6 + L-ML-05 + L-GK-11 sous conditions), tous dans la PR #22 avec fiches complètes et conditions explicites. La référence d'adoption lab Mistral passe de `2e6cba8` à `de18852` (moteur identique + fixture résolue). Pour le rouge localisation : assembler avec `ProbeLocationService` et rejouer la campagne — c'est la dernière preuve manquante du périmètre Outdoor.
