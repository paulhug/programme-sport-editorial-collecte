# Moteur de citations culturelles

Tirage aléatoire, sans rapport avec le sport. Le moteur ne lit ni l'entraînement, ni l'humeur, ni la date.

```bash
python3 -m unittest citation-engine/tests/test_engine.py
```

`draw()` n'a aucun paramètre de contexte. Une graine `random.Random(seed)` rend un test reproductible. Sans graine, le tirage n'est pas une liste fixe.

## Éligibilité

Tiré : `PRIVATE_USE_REVIEWED` ou `PUBLIC_DOMAIN_CONFIRMED`, niveau A ou B, texte non vide.

Pas tiré : `SOURCE_OR_RIGHTS_BLOCKED`, `RIGHTS_UNCERTAIN`, niveaux D et E, texte vide.

## Cycle et diversité

Une fiche montrée ne revient qu'au cycle suivant. L'historique JSON survit au redémarrage.

Tant que c'est possible, le tirage évite la même grappe, le même auteur, la même œuvre, la même franchise et le même thème sur une fenêtre courte. L'export n'a pas de champ thème : le médium sert de substitut. Il n'y a pas de rotation imposée.

Si un niveau ne donne rien, le moteur lâche d'abord le thème, puis la franchise, l'œuvre, l'auteur, puis la grappe. Si le cycle est vide, un nouveau cycle commence. Une valeur absente ne bloque pas les autres fiches sans valeur.

Les citations bloquées ou ajoutées sont prises en compte au catalogue suivant, sans réécrire les identifiants.
