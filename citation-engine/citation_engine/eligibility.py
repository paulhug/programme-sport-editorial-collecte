"""Qui peut être tiré.

Éligible : statut PRIVATE_USE_REVIEWED ou PUBLIC_DOMAIN_CONFIRMED,
et niveau documentaire A ou B, et texte non vide.

Exclu :
- SOURCE_OR_RIGHTS_BLOCKED
- RIGHTS_UNCERTAIN
- niveaux D et E
- texte vide ou identifiant vide

PUBLIC_DISTRIBUTION_REVIEW_REQUIRED ne bloque pas : il décrit la
distribution publique, pas l'usage personnel. Le moteur ne s'en sert pas.
"""

from __future__ import annotations

from citation_engine.model import Citation

ELIGIBLE_STATUSES = frozenset({"PRIVATE_USE_REVIEWED", "PUBLIC_DOMAIN_CONFIRMED"})
ELIGIBLE_GRADES = frozenset({"A", "B"})


def is_eligible(citation: Citation) -> bool:
    if not citation.id or not citation.text:
        return False
    if citation.grade not in ELIGIBLE_GRADES:
        return False
    return citation.personal_use_status in ELIGIBLE_STATUSES
