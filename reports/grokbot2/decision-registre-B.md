# Décision — registre de statut : niveau B jamais « prête » sans revue (12/10/2026, session 5)

Problème signalé au checkpoint 9 : `registry.py` rangeait toute fiche A **ou B** non protégée en `prête_pour_usage_éventuel`.
Une fiche B (source secondaire indépendante, original non contrôlé) ne doit pas être présentée comme prête sans revue humaine.

Correction (`tools/grokbot2/phase3/registry.py`) :
- A non protégée → `prête_pour_usage_éventuel` ; A protégée → `à_revoir (droits)` ;
- B non protégée → `à_revoir (preuve B)` ; B protégée → `à_revoir (preuve B + droits)` ;
- C → `à_revoir (vérification)` ; D/E → `exclue`. Aucune fiche de données modifiée.

Recalcul sur 1 512 fiches (9001-9073) :
| statut | avant | après |
|---|---|---|
| prête_pour_usage_éventuel | 983 | 976 |
| à_revoir (droits) | 417 | 391 |
| à_revoir (preuve B) | — | 7 |
| à_revoir (preuve B + droits) | — | 26 |
| à_revoir (vérification) | 109 | 109 |
| exclue | 3 | 3 |

Les 33 fiches B sortent toutes du statut « prête » (7 l’étaient à tort, dont Bolívar et Martí ×2 du lot 9069).
Rappel : « prête » = A, non protégée, validateurs OK ; aucune n’a pour autant été contrôlée sur édition imprimée sauf mention contraire.
