# Mistral Audit — Dispositif de détection des nouveautés

L'audit n'est pas déclenché automatiquement : Mistral Audit s'exécute en sessions, sans surveillance continue de GitHub. Le dispositif ci-dessous est **reproductible manuellement au début de chaque session** et documente ce qu'il faudrait pour l'automatiser.

## Procédure de détection (à exécuter à chaque session)

```bash
# 1. Photographier les HEAD distants des 3 dépôts
for r in paulhug/programme-sport paulhug/programme-sport-lab paulhug/programme-sport-editorial-collecte; do
  git ls-remote --heads "https://github.com/$r" ; done > /tmp/heads-$(date +%F).txt
# 2. Comparer avec la photographie précédente (delta = nouvelles livraisons)
diff /tmp/heads-precedent.txt /tmp/heads-$(date +%F).txt
# 3. Pour chaque branche nouvelle ou SHA changé : lecture du HANDOFF/commit, puis audit incrémental
#    (diff SHA + tests ciblés + rejeu du banc concerné si code moteur touché).
# 4. PR ouvertes : gh pr list --repo <r> --state open --json number,title,headRefOid,updatedAt
```

Le registre `audits/REGISTRE-AUDIT.md` conserve la dernière photographie consolidée (SHA audités par composant), ce qui rend l'audit incrémental possible sans état externe.

## Automatisation (conditions, non déployées)

Un déclenchement automatique exigerait un scheduler hors sandbox (GitHub Actions cron sur un workflow en lecture seule, ou réveil périodique de l'agent). Conditions : workflow gratuit (pas de dépense), lecture seule des `git ls-remote`/API, création d'un ticket d'audit (issue) en cas de delta — l'audit réel resterait exécuté en session. **Aucune infrastructure n'a été déployée** conformément aux frontières : Mistral Audit ne prétend pas surveiller GitHub entre les sessions.
