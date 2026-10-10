# Work 2 — lot 001 — 10 octobre 2026

**CANDIDAT — NON INTÉGRÉ.** Aucun message envoyé à Claude, aucun fichier applicatif ni branche officielle modifié. Aucun build, APK, CI ou fusion. Seul le dépôt indépendant de collecte a été créé.

Lecture du contrat et du modèle Editorial sur Claude `bf21d4a4af682295f9757fc7c4ed0f898c8110db`. Index de comparaison : 43 fichiers, 3 374 entrées, textes non recopiés dans cette réserve. HEAD Work observé avant et après collecte : `165d1bdca6e4dbf9c04417c009723305bf9dbed4` ; HEAD Claude inchangé à la seconde lecture. Ces SHA sont des références de lecture, pas nos commits.

Lot : **19 candidats**, **15 URLs de preuve distinctes**, 16 fiches sources (un article est primaire pour Baker et secondaire pour Aaron). **17 courts fragments contrôlés sur les pages ouvertes : 10 preuves primaires textuelles et 7 secondaires.** Deux pistes supplémentaires : une notice INA confirme titre/année d’archive mais pas les paroles ; l’incipit Dickinson reste découvert par recherche, avec ouverture bloquée. Aucune écoute ni visionnage revendiqué.

**9 doublons réellement repérés et rejetés** dans le corpus officiel. Journal sans recopie des textes. Pas de quota de volume, de qualité esthétique ou de sélection imposé. Le lot couvre jeux, cinéma, musique, littérature, humour/absurde, sciences/histoire, sport et réflexion ; il est surtout anglophone et ne prétend pas représenter déjà toutes les cultures.

17 preuves = présence des fragments sur les témoins écrits indiqués. Cela ne confirme pas automatiquement chaque auteur, personnage, date ou origine. Les champs contrôlés et les réserves figurent dans chaque fiche. Original absent pour les témoins anglais de Szymborska et Tampopo ; aucun polonais ou japonais reconstitué. Phrase du BFI sans locuteur explicite : personnage absent. Notice Barbara : année de chanson absente.

Reprise : vérifier les HEAD en lecture seule et rafraîchir les seules empreintes officielles ; ouvrir de nouvelles familles/aires linguistiques accessibles ; ingérer un petit lot, traiter doublons et voisinages, vérifier les preuves, produire le rapport, checkpoint. Lire README et INPUT-FORMAT. Les plafonds d’extraits sont des gardes documentaires, pas une licence de publication.

**GitHub : dépôt privé créé après le « oui » explicite de l’utilisateur.** Destination unique : `paulhug/programme-sport-editorial-collecte`, branche `main`. Publication de ce checkpoint avec les données, manifestes et outils ; le SHA distant est consultable dans l’historique GitHub. Aucun secret manipulé. Le paquet livré avant création demeure un checkpoint antérieur, avec publication en attente.

Le rapport JSON est recalculable hors réseau, les reçus lient chaque fragment à sa source et à son empreinte. Les tests concernent uniquement la collecte : preuve, langage original/traduction, dédoublonnage, idempotence, garde d’extraits et Retry-After. Aucune tâche récurrente n’a été programmée et aucun travail ne continue une fois ce tour terminé.

Validation locale : `python3 -m unittest discover -s tests -v` — **11 tests réussis** ; `collect.py report` — 19 fiches cohérentes, 15 URLs, 17 fragments contrôlés, 9 rejets ; aucun voisin signalé au seuil 0,65. Le contrôle offline vérifie la cohérence des fiches, pas à nouveau les sites externes. Les équivalents sémantiques et traductions proches restent à relire.
