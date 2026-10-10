# Repérage automatisé, session du 10 octobre 2026

Les fichiers `research/discovery/` conservent des pistes, sans admission automatique parmi les candidats. Le repérage est plafonné à un cycle par minute : une recherche, une éventuelle recherche de secours si le titre ne correspond pas au sujet, et au plus deux ouvertures. Cette cadence borne le budget fournisseur ; les erreurs d’accès ne sont pas relancées. Les URL déjà utilisées ou reportées sont exclues.

Seuls les titres, URL, références de récupération et au plus un fragment cité de 10 mots par URL sont conservés. Les pages et œuvres complètes ne sont pas archivées. Les fragments extraits doivent encore être relus : une citation dans une page peut venir d’un commentaire, d’un titre ou d’un interlocuteur différent du sujet recherché. Aucun auteur, personnage, œuvre ou langue originale n’est déduit automatiquement de la requête.

Le statut `PENDING_ATTRIBUTION_REVIEW` signifie une piste documentaire, jamais une attribution confirmée. Les compteurs de candidats et preuves dans les rapports officiels de collecte excluent ces pistes. Chaque cycle est sauvegardé séparément pour permettre une reprise.
