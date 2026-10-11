# Consolidation éditoriale 2027

Espace d'accueil unique pour les citations déjà collectées par Grok classique, les Grok Bots, Work 2 et Claude.

Cette étape crée seulement l'arborescence. Elle ne collecte rien, ne copie aucune fiche et ne fusionne aucune branche.

## Règles

- Les originaux restent sur les branches des collecteurs.
- `main` n'est pas modifié.
- Aucune citation n'est inventée ni recopiée ici pour l'instant.
- Les fichiers `.jsonl` vides sont valides : zéro enregistrement.
- Une copie ultérieure devra conserver l'identifiant d'origine, la branche et le commit source.
- Les traductions de travail ne deviennent pas des traductions officielles.
- Les textes cités ne sont pas couverts par la licence MIT du code.
- Aucun lien avec l'application Android, aucun APK.

## Lecture

- `catalogue/schema.json` décrit une fiche, une source, un doublon, une contestation et une note de droits.
- `catalogue/citations-consolidees.jsonl` recevra les fiches. Il est vide.
- `provenance/registre-sources.jsonl` recevra les sources. Il est vide.
- `audits/` recevra les contrôles. Les trois journaux sont vides.
- `rapports/` constate l'état de cette étape, sans audit des textes.
